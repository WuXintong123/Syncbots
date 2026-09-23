import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from codex_kb_runner.source_evidence import search_target_source
from codex_kb_runner.session_status import SessionStatus
from codex_kb_runner import mcp_server
from codex_kb_runner.integration import render_upgrade_prompt


class SourceEvidenceTest(unittest.TestCase):
    def test_search_is_revision_pinned_bounded_and_not_history(self):
        revision = "a" * 40
        output = "\n".join(
            f"{revision}:mlir/include/mlir/IR/Example{number}.h:12:ExampleAPI value;"
            for number in range(40)
        )
        with patch("codex_kb_runner.source_evidence.subprocess.run", side_effect=[
            subprocess.CompletedProcess([], 0, revision + "\n", ""),
            subprocess.CompletedProcess([], 0, output, ""),
        ]) as run:
            result = search_target_source(
                {"llvm_repo": "/target", "llvm_after": revision},
                {"symbols": ["ExampleAPI"]},
            )
        self.assertEqual(result["status"], "found")
        self.assertEqual(len(result["hits"]), 24)
        command = run.call_args.args[0]
        self.assertIn(revision, command)
        self.assertIn("grep", command)
        self.assertNotIn("HEAD", command)
        self.assertNotIn("log", command)

    def test_missing_or_invalid_revision_never_guesses_head(self):
        with patch("codex_kb_runner.source_evidence.subprocess.run") as run:
            for revision in ("", "HEAD", "--all"):
                result = search_target_source(
                    {"llvm_repo": "/target", "llvm_after": revision}, {"symbols": ["API"]},
                )
                self.assertEqual(result["status"], "unavailable")
        run.assert_not_called()

    def test_no_source_match_stays_no_match(self):
        revision = "a" * 40
        with patch("codex_kb_runner.source_evidence.subprocess.run", side_effect=[
            subprocess.CompletedProcess([], 0, revision, ""),
            subprocess.CompletedProcess([], 1, "", ""),
        ]):
            result = search_target_source(
                {"llvm_repo": "/target", "llvm_after": revision}, {"symbols": ["MissingAPI"]},
            )
        self.assertEqual(result["status"], "no_match")
        self.assertEqual(result["hits"], [])

    def test_fallback_opt_in_and_rejected_card_search_audit(self):
        evidence = {"status": "found", "hits": [{"file": "mlir/include/Example.h", "line": 1}]}
        request = {"id": 1, "method": "tools/call", "params": {
            "name": mcp_server.TOOL_NAME, "arguments": {"search_source": True, "symbols": ["ExampleAPI"]},
        }}
        with tempfile.TemporaryDirectory() as temporary:
            audit = Path(temporary) / "audit.jsonl"
            with patch.object(mcp_server, "_focused_cards", return_value=[{"card_id": "generic"}]), patch(
                "codex_kb_runner.source_evidence.search_target_source", return_value=evidence,
            ) as search:
                disabled = mcp_server.handle_request(request, {"cards": []}, audit)
                search.assert_not_called()
                enabled = mcp_server.handle_request(request, {
                    "cards": [], "_retrieval_backend": {"source_fallback": True},
                }, audit)
                search.assert_called_once()
            self.assertNotIn("target_source_evidence", disabled["result"]["content"][0]["text"])
            self.assertIn("target_source_evidence", enabled["result"]["content"][0]["text"])
            records = [json.loads(line) for line in audit.read_text().splitlines()]
            self.assertEqual(records[-1]["source_evidence_hits"], 1)
            self.assertNotIn("ExampleAPI", audit.read_text())

    def test_empty_card_result_automatically_searches_source(self):
        request = {"id": 1, "method": "tools/call", "params": {
            "name": mcp_server.TOOL_NAME, "arguments": {"symbols": ["MissingAPI"]},
        }}
        with patch.object(mcp_server, "_focused_cards", return_value=[]), patch(
            "codex_kb_runner.source_evidence.search_target_source",
            return_value={"status": "no_match", "hits": []},
        ) as search:
            mcp_server.handle_request(request, {
                "cards": [], "_retrieval_backend": {"source_fallback": True},
            }, None)
            search.assert_called_once()

    def test_focused_card_result_also_searches_source(self):
        request = {"id": 1, "method": "tools/call", "params": {
            "name": mcp_server.TOOL_NAME, "arguments": {"query": "wrong signature", "symbols": ["API"]},
        }}
        with patch.object(mcp_server, "_focused_cards", return_value=[{"card_id": "irrelevant"}]), patch(
            "codex_kb_runner.source_evidence.search_target_source",
            return_value={"status": "found", "hits": [{"file": "mlir/include/Example.h", "line": 1}]},
        ) as search:
            result = mcp_server.handle_request(request, {
                "cards": [], "_retrieval_backend": {"source_fallback": True},
            }, None)
            search.assert_called_once()
            payload = json.loads(result["result"]["content"][0]["text"])
            self.assertEqual(payload["target_source_evidence"]["status"], "found")

    def test_status_preserves_inflight_item_without_granting_more_budget(self):
        budget = {"build_attempts": 1, "validation_attempts": 1}
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "status.json"
            tracker = SessionStatus(str(path))
            item = {"id": "build-1", "type": "command_execution", "command": "sensitive-command"}
            tracker.observe({"type": "item.started", "item": item}, "build", False, budget)
            self.assertEqual(len(json.loads(path.read_text())["active"]), 1)
            self.assertNotIn("sensitive-command", path.read_text())
            tracker.observe({"type": "item.completed", "item": {**item, "exit_code": 0}}, "build", False, budget)
            state = json.loads(path.read_text())
            self.assertEqual(state["active"], [])
            self.assertEqual(state["completed"][0]["exit_code"], 0)
            self.assertEqual(state["budget"], budget)

    def test_policy_only_changes_opted_in_stablehlo_kb(self):
        for repo, category, enabled in (
            ("openxla/stablehlo", "syncbots", True),
            ("openxla/stablehlo", "category2", False),
            ("llvm/torch-mlir", "syncbots", False),
        ):
            prompt = render_upgrade_prompt(
                repo_name=repo, repo_path="/repo", llvm_dep_type="hash_file",
                llvm_dep_path="version.txt", llvm_before="a", llvm_after="b",
                test_category=category, build_commands=["cmake --build build"],
                test_commands=["ctest"], repair_policy="stablehlo-evidence-v2",
            )
            self.assertEqual("StableHLO evidence-v2 execution policy" in prompt, enabled)
            if enabled:
                self.assertIn("No reliable card means SEARCH", prompt)
                self.assertIn("SOURCE_SEARCH_EVIDENCE", prompt)
                self.assertIn("Reserve one complete test attempt", prompt)


if __name__ == "__main__":
    unittest.main()
