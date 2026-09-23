"""Offline integration tests: scripted model responses, actual Git/C++ validation."""
import importlib.util
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("baselines", ROOT / "scripts/run_baselines.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
import run_retrieval_pilot as platform_runner


def message(content):
    return [{"type": "message", "content": [{"type": "output_text", "text": content}]}]


class ScriptedClient:
    def __init__(self, responder):
        self.responder = responder
        self.calls = 0
        self.usage = []
        self.connection = {"model": "offline-scripted"}
        self.payloads = []
        self.require_tool_history = []

    def request(self, messages, instructions, tools=None, *, require_tool=False):
        self.calls += 1
        self.payloads.append(messages)
        self.require_tool_history.append(require_tool)
        return self.responder(self.calls, messages)


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo, self.upstream, self.output = [self.root / x for x in ("repo", "upstream", "output")]
        self.output.mkdir()
        for path in (self.repo, self.upstream):
            path.mkdir()
            b.git(path, "init", "-q")
            b.git(path, "config", "user.email", "fixture@localhost")
            b.git(path, "config", "user.name", "Offline fixture")
        self.header = self.upstream / "mlir/include/API.h"
        self.header.parent.mkdir(parents=True)
        self.header.write_text("#pragma once\ninline int old_value(int x) {return x+1;}\ninline int old_other(int x) {return x+2;}\n")
        b.git(self.upstream, "add", ".")
        b.git(self.upstream, "commit", "-qm", "old")
        before = b.git(self.upstream, "rev-parse", "HEAD")
        self.header.write_text(self.header.read_text().replace("old_", "new_"))
        b.git(self.upstream, "commit", "-qam", "new")
        after = b.git(self.upstream, "rev-parse", "HEAD")
        self.code = '#include "API.h"\nint main() {\n int a=old_value(40);\n int c=old_other(40);\n return a==41 && c==42 ? 0 : 1;\n}\n'
        (self.repo / "main.cpp").write_text(self.code)
        (self.repo / "anchor.txt").write_text(after)
        (self.repo / "tests").mkdir()
        (self.repo / "tests/input.mlir").write_text("initial")
        b.git(self.repo, "add", ".")
        b.git(self.repo, "commit", "-qm", "client")
        self.task = {"instance_id": "fixture", "repo": "fixture/cpp", "llvm_hash_before": before, "llvm_hash_after": after}
        self.diff = b.extract_version_diff(str(self.upstream), before, after)
        self.tools = b.RepositoryTools(self.repo, self.upstream, self.task, "anchor.txt", self.diff, self.output)
        self.build = "g++ -fmax-errors=1 -I" + shlex.quote(str(self.header.parent)) + " main.cpp -o program"
        self.validation = b.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)

    def diagnostic(self):
        run = subprocess.run(self.build, shell=True, cwd=self.repo, capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        return run.stderr

    def byam_client(self):
        def respond(number, messages):
            payload = json.loads(messages[0]["content"])
            # Script deliberately fixes only the first diagnosed API per batch.
            symbol = "old_value" if "old_value" in payload["compiler_or_test_errors"] else "old_other"
            content = payload["full_file"].replace(symbol, symbol.replace("old_", "new_"))
            return message(json.dumps({"content": content}))
        return ScriptedClient(respond)

    def test_byam_iterative_real_build_and_source_lines(self):
        client = self.byam_client()
        batches = b.run_byam(client, self.tools, self.validation, self.diagnostic())
        self.assertTrue(self.validation.passed())
        self.assertEqual(len(batches), 2)
        self.assertEqual(self.validation.build_count, 2)
        first = json.loads((self.output / "first_batch.json").read_text())
        self.assertFalse(first["passed"])
        payload = json.loads(client.payloads[0][0]["content"])
        self.assertEqual(payload["error_lines"][0]["source"], " int a=old_value(40);")

    def test_byam_single_batch_does_not_consume_more_feedback(self):
        client = self.byam_client()
        b.run_byam(client, self.tools, self.validation, self.diagnostic(), iterative=False)
        self.assertEqual(client.calls, 1)
        self.assertEqual(len(self.validation.rounds), 1)
        self.assertFalse(self.validation.passed())

    def test_fk_tool_loop_real_build(self):
        edits = {"path": "main.cpp", "old": self.code, "new": self.code.replace("old_", "new_")}
        sequence = [{"operation": "read", "path": "main.cpp"},
                    {"operation": "check_replace", **edits},
                    {"operation": "replace", **edits}, {"operation": "validate"}]
        client = ScriptedClient(lambda n, _: [{"type": "function_call", "name": "repository",
            "call_id": str(n), "arguments": json.dumps(sequence[n-1])}])
        b.run_tool_agent(client, self.tools, self.validation, "fk-mlir", self.diagnostic())
        self.assertTrue(self.validation.passed())
        self.assertEqual(self.validation.build_count, 1)
        self.assertEqual(client.calls, 4)

    def test_three_failed_builds_exhaust_budget(self):
        for _ in range(3):
            self.assertFalse(self.validation.validate()["passed"])
        self.assertTrue(self.validation.validate()["budget_exhausted"])
        self.assertEqual(self.validation.build_count, 3)

    def test_default_request_budget_allows_repair_after_forty_calls(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                (self.repo / "main.cpp").write_text(self.code)
                validation = b.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                def respond(n, _):
                    operation = {"operation": "read", "path": "main.cpp"}
                    if n == 42:
                        operation = {"operation": "replace", "path": "main.cpp", "old": self.code,
                                     "new": self.code.replace("old_", "new_")}
                    elif n == 43:
                        operation = {"operation": "validate"}
                    return [{"type": "function_call", "name": "repository", "call_id": str(n),
                             "arguments": json.dumps(operation)}]
                client = ScriptedClient(respond)
                implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertEqual(client.calls, 43)
                self.assertTrue(validation.passed())
                self.assertEqual(validation.build_count, 1)

    def test_explicit_request_cap_still_stops(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                validation = b.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                client = ScriptedClient(lambda n, _: [{"type": "function_call", "name": "repository",
                    "call_id": str(n), "arguments": json.dumps({"operation": "read", "path": "main.cpp"})}])
                implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic(), max_requests=2)
                self.assertEqual(client.calls, 2)
                self.assertEqual(validation.build_count, 1)

    def test_narration_continues_without_spending_a_build(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                (self.repo / "main.cpp").write_text(self.code)
                validation = implementation.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                def respond(n, messages):
                    if n == 1:
                        return message("Let me verify the target contract before editing.")
                    if n == 2:
                        self.assertEqual(validation.build_count, 0)
                        self.assertEqual(messages[-1]["role"], "user")
                        operation = {"operation": "replace", "path": "main.cpp", "old": self.code,
                                     "new": self.code.replace("old_", "new_")}
                    else:
                        operation = {"operation": "validate"}
                    return [{"type": "function_call", "name": "repository", "call_id": str(n),
                             "arguments": json.dumps(operation)}]
                client = ScriptedClient(respond)
                implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertTrue(validation.passed())
                self.assertEqual(client.require_tool_history, [False, True, False])
                self.assertEqual(validation.build_count, 1)

    def test_failed_validation_then_text_gets_feedback_and_repairs(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                (self.repo / "main.cpp").write_text(self.code)
                validation = implementation.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                def respond(n, messages):
                    if n == 2:
                        self.assertEqual(messages[-1]["type"], "function_call_output")
                        self.assertFalse(json.loads(messages[-1]["output"])["passed"])
                        return message("Let me inspect the compile error.")
                    operation = {"operation": "validate"}
                    if n == 3:
                        feedback = json.loads(messages[-1]["content"])
                        self.assertIn("old_value", feedback["latest_diagnostic"])
                        self.assertEqual(feedback["builds_used"], 1)
                        operation = {"operation": "replace", "path": "main.cpp", "old": self.code,
                                     "new": self.code.replace("old_", "new_")}
                    return [{"type": "function_call", "name": "repository", "call_id": str(n),
                             "arguments": json.dumps(operation)}]
                client = ScriptedClient(respond)
                implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertTrue(validation.passed())
                self.assertEqual(validation.build_count, 2)
                self.assertEqual(client.calls, 4)

    def test_missing_required_tool_is_protocol_error_without_build(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                validation = implementation.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                client = ScriptedClient(lambda *_: message("Let me check the source."))
                with self.assertRaisesRegex(RuntimeError, "Tool-call protocol error"):
                    implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertEqual(client.require_tool_history, [False, True])
                self.assertEqual(validation.build_count, 0)

    def test_thinking_mode_without_required_support_continues_text(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                (self.repo / "main.cpp").write_text(self.code)
                validation = implementation.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                def respond(n, _):
                    if n <= 2:
                        return message("Let me inspect the target API.")
                    operation = ({"operation": "replace", "path": "main.cpp", "old": self.code,
                                  "new": self.code.replace("old_", "new_")} if n == 3 else {"operation": "validate"})
                    return [{"type": "function_call", "name": "repository", "call_id": str(n),
                             "arguments": json.dumps(operation)}]
                client = ScriptedClient(respond)
                client.connection["supports_required_tool_choice"] = False
                implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertTrue(validation.passed())
                self.assertEqual(validation.build_count, 1)
                self.assertEqual(client.calls, 4)

    def test_unsupported_required_tool_choice_is_omitted(self):
        import io
        for implementation in (b, platform_runner):
            client = implementation.ResponsesClient({"model": "mock", "base_url": "https://unused",
                "supports_required_tool_choice": False}, self.output, "fixture")
            raw = json.dumps({"status": "completed", "output": [], "usage": {}}).encode()
            with patch.object(implementation.urllib.request, "urlopen", return_value=io.BytesIO(raw)):
                client.request([], "repair", implementation.repository_schema("fk-mlir"), require_tool=True)
            body = json.loads((self.output / "request-001.json").read_text())
            self.assertNotIn("tool_choice", body)
            self.assertEqual(body["reasoning"]["effort"], "high")

    def test_unlimited_requests_stop_at_three_failed_builds(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                validation = implementation.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                client = ScriptedClient(lambda n, _: [{"type": "function_call", "name": "repository",
                    "call_id": str(n), "arguments": json.dumps({"operation": "validate"})}])
                implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertEqual(client.calls, 3)
                self.assertEqual(validation.build_count, 3)
                self.assertFalse(validation.passed())

    def test_fourth_test_only_round_remains_available(self):
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                validation = implementation.ValidationBudget(self.tools, [self.build], ["./program"], dict(os.environ), self.output, 30)
                validation.build_count = 3
                validation.built_state = self.tools.fingerprint(compile_only=True)
                validation.rounds = [{"state": self.tools.fingerprint(), "passed": False, "diagnostic": "test failed"}] * 3
                client = ScriptedClient(lambda n, _: [{"type": "function_call", "name": "repository",
                    "call_id": str(n), "arguments": json.dumps({"operation": "validate"})}])
                with patch.object(validation, "execute", return_value=(True, "")) as execute:
                    implementation.run_tool_agent(client, self.tools, validation, "fk-mlir", self.diagnostic())
                self.assertTrue(validation.passed())
                self.assertEqual(validation.build_count, 3)
                self.assertEqual(len(validation.rounds), 4)
                execute.assert_called_once_with(["./program"], "test", 4)

    def test_required_tool_flag_is_sent_without_output_cap(self):
        import io
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                client = implementation.ResponsesClient({"model": "mock", "base_url": "https://unused"}, self.output, "fixture")
                raw = json.dumps({"status": "completed", "output": [], "usage": {}}).encode()
                with patch.object(implementation.urllib.request, "urlopen", return_value=io.BytesIO(raw)):
                    client.request([], "repair", implementation.repository_schema("fk-mlir"), require_tool=True)
                body = json.loads((self.output / "request-001.json").read_text())
                self.assertEqual(body["tool_choice"], "required")
                self.assertNotIn("max_output_tokens", body)

    def test_test_only_fourth_round_and_success_invalidation(self):
        self.tools.replace("main.cpp", self.code, self.code.replace("old_", "new_"))
        with patch.object(self.validation, "execute", side_effect=[(True, ""), (False, "test failure"),
                (False, "test failure"), (False, "test failure"), (True, "")]) as execute:
            self.validation.validate()
            for value in ("second", "third", "fourth"):
                old = (self.repo / "tests/input.mlir").read_text()
                self.tools.replace("tests/input.mlir", old, value)
                self.validation.validate()
            self.assertTrue(self.validation.passed())
            self.assertEqual(self.validation.build_count, 1)
            self.assertEqual(len(self.validation.rounds), 4)
            self.assertEqual(execute.call_count, 5)
        self.tools.replace("main.cpp", "return a==41", "return a==40")
        self.assertFalse(self.validation.passed())
        self.assertTrue(self.validation.validate()["budget_exhausted"])

    def test_check_and_reset_preserve_anchor_and_budget(self):
        self.validation.validate()
        args = {"path": "main.cpp", "old": "old_value", "new": "new_value"}
        self.assertTrue(self.tools.call({"operation": "check_replace", **args}, self.validation)["applicable"])
        self.assertEqual((self.repo / "main.cpp").read_text(), self.code)
        self.tools.call({"operation": "replace", **args}, self.validation)
        self.tools.call({"operation": "reset"}, self.validation)
        self.assertEqual((self.repo / "main.cpp").read_text(), self.code)
        self.assertEqual(self.validation.build_count, 1)
        with self.assertRaises(ValueError):
            self.tools.read("anchor.txt")
        with self.assertRaises(ValueError):
            self.tools.read(".git/config")

    def test_upstream_versions_are_pinned(self):
        old = self.tools.call({"operation": "upstream_read", "path": "mlir/include/API.h", "version": "before"}, self.validation)
        new = self.tools.call({"operation": "upstream_read", "path": "mlir/include/API.h"}, self.validation)
        self.assertIn("old_value", old["text"])
        self.assertIn("new_value", new["text"])
        self.assertNotEqual(old["revision"], new["revision"])

    def test_prepare_shallow_source_with_unadvertised_pinned_commit(self):
        shallow = self.root / "shallow-source"
        subprocess.run(["git", "clone", "--depth=1", self.upstream.as_uri(), str(shallow)],
                       check=True, capture_output=True)
        before = self.task["llvm_hash_before"]
        subprocess.run(["git", "-C", str(shallow), "fetch", "--depth=1", str(self.upstream), before],
                       check=True, capture_output=True)
        head = b.git(shallow, "rev-parse", "HEAD")
        for implementation in (b, platform_runner):
            with self.subTest(runner=implementation.__name__):
                destination = self.root / ("prepared-" + implementation.__name__)
                implementation.prepare_related_tree(shallow, destination, before, shallow, "", "")
                self.assertEqual(b.git(destination, "rev-parse", "HEAD"), before)
                self.assertIn("old_value", (destination / "mlir/include/API.h").read_text())
                self.assertEqual(b.git(shallow, "rev-parse", "HEAD"), head)

    def test_malformed_byam_output_never_applies_partial_content(self):
        client = ScriptedClient(lambda *_: message('{"content":"truncated'))
        batches = b.run_byam(client, self.tools, self.validation, self.diagnostic(), iterative=False)
        self.assertEqual((self.repo / "main.cpp").read_text(), self.code)
        self.assertTrue(batches[0]["errors"])

    def test_ambiguous_basename_is_not_guessed(self):
        self.tools.files.update({"other/main.cpp"})
        self.assertEqual(b.diagnostic_files(self.tools, "main.cpp:3: error"), ["main.cpp"])
        self.assertEqual(b.diagnostic_files(self.tools, "/unknown/main.cpp:3: error"), [])
        self.assertEqual(b.diagnostic_files(self.tools, "/old/checkout/other/main.cpp:3: error"), ["other/main.cpp"])
        self.assertEqual(b.diagnostic_files(self.tools, "notmain.cpp:3: error"), [])

    def test_api_incomplete_is_generation_limit_and_usage_is_retained(self):
        raw = json.dumps({"status": "incomplete", "incomplete_details": {"reason": "max_output_tokens"},
                          "usage": {"input_tokens": 10, "output_tokens": 100}, "output": []}).encode()
        import io
        client = b.ResponsesClient({"model": "mock", "base_url": "https://unused"}, self.output, "not-a-real-key")
        with patch.object(b.urllib.request, "urlopen", return_value=io.BytesIO(raw)):
            with self.assertRaises(b.ModelOutputLimit):
                client.request([], "repair")
        self.assertEqual(client.calls, 1)
        self.assertEqual(client.usage[0]["output_tokens"], 100)
        self.assertNotIn("not-a-real-key", (self.output / "request-001.json").read_text())
        self.assertNotIn("max_output_tokens", json.loads((self.output / "request-001.json").read_text()))


class ReportingTests(unittest.TestCase):
    def test_errors_and_missing_attempts_do_not_produce_final_rates(self):
        with tempfile.TemporaryDirectory() as temporary:
            out = Path(temporary)
            task = {"instance_id": "fixture", "repo": "fixture/cpp"}
            for method, status in [("syncbots", "completed"), ("fk-mlir", "error")]:
                path = out / method / "fixture"
                path.mkdir(parents=True)
                b.write_json(path / "result.json", {"protocol": b.RELATED_PROTOCOL, "method": method,
                    "instance_id": "fixture", "configuration_id": "same", "status": status, "passed": False})
            summary = b.summarize_related(out, [task])
            self.assertEqual(summary["paired"][0]["status"], "incomplete")
            self.assertIsNone(next(r for r in summary["table"] if r["method"] == "fk-mlir")["pass"])

    def test_unknown_price_and_missing_usage_are_not_zero_cost(self):
        self.assertIsNone(b.estimate_related_cost([{"input_tokens": 1, "output_tokens": 1}], "other-model"))
        self.assertIsNone(b.estimate_related_cost([None], b.FROZEN_PRICING["model"]))

    def test_output_parser_rejects_non_objects(self):
        for raw in ('[]', 'null', '{"content":""}'):
            with self.assertRaises(ValueError):
                b.parse_byam_output(raw)


if __name__ == "__main__":
    unittest.main()
