import os
import json
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from unittest.mock import Mock, patch
from pathlib import Path

SCRIPTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, SCRIPTS_DIR)

import run_instance as runner
import run_batch as batch


class UpgradePromptTest(unittest.TestCase):
    def test_edit_only_java_session_blocks_build_command_events(self):
        for command in ('mvn test', './mvnw -q test', '/opt/jdk/bin/javac A.java',
                        "/bin/bash -lc 'mvn -q test'", 'JAVA_HOME=/jdk mvn compile'):
            self.assertTrue(runner._java_build_or_test_command(command), command)
        for command in ('jar tf library.jar', 'javap -classpath library.jar p.A',
                        "echo 'mvn test'", "rg 'mvn|java' README.md"):
            self.assertFalse(runner._java_build_or_test_command(command), command)
        with tempfile.TemporaryDirectory() as temp:
            event = json.dumps({'type': 'item.started', 'item': {
                'type': 'command_execution', 'command': 'mvn test'}})
            script = 'import time; print(' + repr(event) + ', flush=True); time.sleep(30)'
            with patch.object(runner, 'build_codex_command', return_value=[sys.executable, '-c', script]):
                code, _, _, metadata = runner.call_ai_tool(
                    'codex', temp, 'edit only', timeout=5, forbid_validation_commands=True)
            self.assertNotEqual(code, 0)
            self.assertEqual(metadata['reason'], 'host_owned_validation_only')
            self.assertEqual(metadata['build_attempts'], 0)

    def test_build_wrapper_preserves_output_exit_code_and_counts_only_exact_command(self):
        with tempfile.TemporaryDirectory() as temp:
            bin_dir = os.path.join(temp, "bin")
            os.makedirs(bin_dir)
            real = os.path.join(bin_dir, "ninja")
            with open(real, "w", encoding="utf-8") as output:
                output.write("#!/bin/sh\necho build-feedback\nexit 7\n")
            os.chmod(real, 0o755)
            wrapper_env, events = runner._install_validation_wrappers(
                temp, ("ninja -C build",), {"PATH": bin_dir},
            )
            wrapper = os.path.join(temp, ".validation-wrapper", "ninja")
            completed = subprocess.run(
                [wrapper, "-C", "build"], capture_output=True, text=True,
                env={**os.environ, **wrapper_env},
            )
            self.assertEqual(completed.returncode, 7)
            self.assertIn("build-feedback", completed.stdout)
            subprocess.run(
                [wrapper, "-C", "build", "circt-opt"], capture_output=True,
                text=True, env={**os.environ, **wrapper_env},
            )
            with open(events, encoding="utf-8") as records:
                lines = records.readlines()
            self.assertEqual(len(lines), 1)
    def test_validation_budget_is_external_in_prompt(self):
        prompt = runner._build_upgrade_prompt(
            "llvm/circt", "/repos/circt", "submodule", "llvm",
            "1" * 40, "2" * 40, test_category="category2",
            build_commands=["cmake --build build"],
            test_commands=["ninja -C build check-circt"],
        )
        self.assertIn("controls the validation budget externally", prompt)
        self.assertIn("override Skill command discovery", prompt)
        self.assertIn("cmake --build build", prompt)
        self.assertIn("ninja -C build check-circt", prompt)
        self.assertNotIn("at most 3 complete build attempts", prompt)
        self.assertNotIn("additional complete test run", prompt)

    def test_compile_driver_rejects_missing_commands(self):
        with self.assertRaisesRegex(ValueError, "concrete build and test"):
            runner._build_upgrade_prompt(
                "llvm/circt", "/repos/circt", "submodule", "llvm",
                "1" * 40, "2" * 40, test_category="category2",
            )

    def test_validation_command_classification(self):
        self.assertEqual(
            runner._classify_codex_validation_command(
                "cmake --build build", ("cmake --build build",), ()),
            ("build", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "ninja -C build check-circt", (), ("ninja -C build check-circt",)),
            ("test", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "llvm-lit -sv test/foo.mlir", ("cmake --build build",),
                ("llvm-lit -sv build/tests",)),
            ("test", True),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "ninja -C build -t commands", ("ninja -C build",), ()),
            ("", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "ninja -C build circt-opt", ("ninja -C build",), ()),
            ("", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "/bin/bash -lc 'ninja -C build > /tmp/build.log 2>&1; rc=$?; tail -160 /tmp/build.log; exit $rc'",
                ("ninja -C build",), ()),
            ("build", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "/bin/bash -lc 'ninja -C build check-circt > /tmp/test.log 2>&1; rc=$?; tail -80 /tmp/test.log; exit $rc'",
                (), ("ninja -C build check-circt",)),
            ("test", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "/bin/bash -lc \"rg -n 'cmake|ninja|lit' README.md | head -100\"",
                ("ninja -C build",), ("ninja -C build check-circt",)),
            ("", False),
        )
        self.assertEqual(
            runner._classify_codex_validation_command(
                "VAR=1 cmake --build build 2>&1 | tee /tmp/build.log",
                ("cmake --build build",), ()),
            ("build", False),
        )

    def test_validation_budget_allows_four_then_stops_on_next_trigger(self):
        validation_attempts = 0
        build_attempts = 0
        for kind in ("build", "test", "build", "test"):
            allowed, reason, attempt, limit = runner._validation_budget_decision(
                kind=kind,
                validation_attempts=validation_attempts,
                build_attempts=build_attempts,
                max_validations=4,
                max_builds=3,
            )
            self.assertTrue(allowed)
            self.assertEqual(reason, "")
            self.assertEqual(limit, 4)
            validation_attempts = attempt
            if kind == "build":
                build_attempts += 1

        allowed, reason, attempt, limit = runner._validation_budget_decision(
            kind="test", validation_attempts=validation_attempts,
            build_attempts=build_attempts, max_validations=4, max_builds=3,
        )
        self.assertFalse(allowed)
        self.assertEqual((reason, attempt, limit),
                         ("validation_budget_exhausted", 5, 4))

    def test_validation_budget_stops_fourth_build_at_build_limit(self):
        allowed, reason, attempt, limit = runner._validation_budget_decision(
            kind="build", validation_attempts=3, build_attempts=3,
            max_validations=4, max_builds=3,
        )
        self.assertFalse(allowed)
        self.assertEqual((reason, attempt, limit),
                         ("build_budget_exhausted", 4, 3))
    def test_category1_receives_knowledge_without_compile_driver(self):
        prompt = runner._build_upgrade_prompt(
            "llvm/circt",
            "/repos/circt",
            "submodule",
            "llvm",
            "1" * 40,
            "2" * 40,
            test_category="category1",
        )

        self.assertIn("Supplied LLVM migration knowledge", prompt)
        self.assertIn("get_migration_context", prompt)
        self.assertNotIn("/results/llvm_migration_context.json", prompt)
        self.assertIn("No compilation driver", prompt)
        self.assertIn("$upgrade-llvm-dependencies", prompt)
        self.assertIn("Do not run CMake", prompt)
        self.assertNotIn("Run these build steps", prompt)
        self.assertNotIn("llvm_api.diff", prompt)

    def test_category2_has_compile_driver_without_knowledge(self):
        prompt = runner._build_upgrade_prompt(
            "llvm/circt",
            "/repos/circt",
            "submodule",
            "llvm",
            "1" * 40,
            "2" * 40,
            test_category="category2",
            build_commands=["cmake --build build"],
            test_commands=["ninja -C build check-circt"],
        )

        self.assertIn("Knowledge ablation", prompt)
        self.assertNotIn("Supplied LLVM migration knowledge", prompt)
        self.assertNotIn("llvm_migration_context.json", prompt)
        self.assertIn("Compilation driver", prompt)
        self.assertIn("override Skill command discovery", prompt)
        self.assertIn("cmake --build build", prompt)
        self.assertIn("ninja -C build check-circt", prompt)
        self.assertIn("controls the validation budget externally", prompt)
        self.assertNotIn("2 failed command executions", prompt)
        self.assertNotIn("three times", prompt)

    def test_syncbots_has_knowledge_and_compile_driver(self):
        prompt = runner._build_upgrade_prompt(
            "llvm/circt", "/repos/circt", "submodule", "llvm",
            "1" * 40, "2" * 40,
            test_category="syncbots",
            build_commands=["build-command"],
            test_commands=["test-command"],
        )

        self.assertIn("Supplied LLVM migration knowledge", prompt)
        self.assertIn("Compilation driver", prompt)
        self.assertIn("build-command", prompt)
        self.assertIn("test-command", prompt)
        self.assertIn("No matching card does not imply", prompt)
        self.assertNotIn("only LLVM change source", prompt)


class BatchCategoryTest(unittest.TestCase):
    def test_existing_results_are_scoped_by_prompt_profile(self):
        with tempfile.TemporaryDirectory() as temp:
            rows = [
                {"instance_id": "original", "test_category": "category2",
                 "evaluation_protocol": "three-way-mcp-v3"},
                {"instance_id": "minimal", "test_category": "category2",
                 "evaluation_protocol": "three-way-mcp-v3", "prompt_profile": "minimal-no-skill-v1"},
            ]
            with open(os.path.join(temp, "results.jsonl"), "w") as output:
                output.write("".join(json.dumps(row) + "\n" for row in rows))
            self.assertEqual(batch.load_existing_ids(temp, "codex", "category2"), {"original"})
            self.assertEqual(batch.load_existing_ids(
                temp, "codex", "category2", prompt_profile="minimal-no-skill-v1"), {"minimal"})

    def test_batch_passes_profile_to_instance(self):
        with mock.patch.object(batch.subprocess, "run", return_value=mock.Mock(returncode=0)) as run:
            self.assertEqual(batch.run_one(
                "/scripts", "/data", "/results", "synthetic", "codex", 5400,
                None, "category2", 3, 4, "minimal-no-skill-v1"), 0)
            command = run.call_args.args[0]
            self.assertEqual(command[command.index("--prompt-profile") + 1], "minimal-no-skill-v1")
            self.assertEqual(command[command.index("--max-builds") + 1], "3")
            self.assertEqual(command[command.index("--max-validations") + 1], "4")

    def test_existing_results_are_scoped_by_category(self):
        with tempfile.TemporaryDirectory() as temp:
            with open(os.path.join(temp, "results.jsonl"), "w", encoding="utf-8") as output:
                output.write('{"instance_id":"one","tool":"codex","test_category":"category1","evaluation_protocol":"three-way-mcp-v3"}\n')
                output.write('{"instance_id":"legacy","tool":"codex","test_category":"category1"}\n')
                output.write('{"instance_id":"two","tool":"codex","test_category":"category2","evaluation_protocol":"three-way-mcp-v3"}\n')
                output.write('{"instance_id":"three","tool":"codex","test_category":"syncbots","evaluation_protocol":"three-way-mcp-v3"}\n')
                output.write('{"instance_id":"old-v2","tool":"codex","test_category":"syncbots","evaluation_protocol":"three-way-mcp-v2"}\n')

            category1 = batch.load_existing_ids(temp, "codex", "category1")
            category2 = batch.load_existing_ids(temp, "codex", "category2")
            syncbots = batch.load_existing_ids(temp, "codex", "syncbots")

        self.assertEqual(category1, {"one"})
        self.assertEqual(category2, {"two"})
        self.assertEqual(syncbots, {"three"})


class SingleRunTest(unittest.TestCase):
    def _run(
        self, *, build_ok=True, test_ok=True, test_category="category1",
        mcp_calls=1, stop_metadata=None, knowledge_transport="mcp",
        prompt_profile="standard",
    ):
        stop_metadata = stop_metadata or {}
        patches = [
            mock.patch.object(
                runner,
                "get_build_test_commands",
                return_value=(["build"], ["test"], {}),
            ),
            mock.patch.object(runner, "configure_repo_environment", return_value={}),
            mock.patch.object(runner, "validate_upgrade_skill"),
            mock.patch.object(
                runner,
                "_write_migration_context",
                return_value="/results/instance/llvm_migration_context.json",
            ),
            mock.patch.object(runner, "_reset_mcp_audit"),
            mock.patch.object(runner, "_count_mcp_calls", return_value=mcp_calls),
            mock.patch.object(runner, "_save_codex_prompt"),
            mock.patch.object(runner, "expose_skill_to_repository"),
            mock.patch.object(
                runner, "call_ai_tool", return_value=(0, "done", "", {}),
            ),
            mock.patch.object(runner, "_save_codex_log"),
            mock.patch.object(runner, "_get_changed_files", return_value=["lib/fix.cpp"]),
            mock.patch.object(
                runner,
                "run_build",
                return_value=(build_ok, "build failed" if not build_ok else ""),
            ),
            mock.patch.object(
                runner,
                "run_test",
                return_value=(test_ok, "test failed" if not test_ok else ""),
            ),
        ]
        started = [patch.start() for patch in patches]
        started[8].return_value = (0, "done", "", stop_metadata)
        self.addCleanup(lambda: [patch.stop() for patch in reversed(patches)])
        result = runner.run_codex_once(
            tool="codex",
            repo_name="llvm/circt",
            repo_path="/repos/circt",
            llvm_dep_type="submodule",
            llvm_dep_path="llvm",
            llvm_before="1" * 40,
            llvm_after="2" * 40,
            syncbots_path="/syncbots",
            output_dir="/results/instance",
            llvm_project_path="/llvm-project",
            knowledge_base_path="/kb",
            test_category=test_category,
            knowledge_transport=knowledge_transport,
            prompt_profile=prompt_profile,
        )
        return result, started

    def test_minimal_profile_skips_skill_and_kb_but_preserves_scoring_and_feedback(self):
        result, mocks = self._run(test_category="category2", prompt_profile="minimal-no-skill-v1")
        mocks[2].assert_not_called()
        mocks[3].assert_not_called()
        mocks[7].assert_not_called()
        mocks[8].assert_called_once()
        mocks[11].assert_called_once()
        mocks[12].assert_called_once()
        self.assertFalse(result["skill_enabled"])
        self.assertEqual(result["codex_skill"], "")
        self.assertFalse(result["knowledge_enabled"])
        self.assertTrue(result["compile_driver_enabled"])
        self.assertEqual(result["prompt_profile"], "minimal-no-skill-v1")
        self.assertEqual(result["final_build_runs"], 1)
        self.assertEqual(result["test_runs"], 1)
        self.assertEqual(mocks[8].call_args.kwargs["max_builds"], 3)
        self.assertEqual(mocks[8].call_args.kwargs["max_validations"], 4)
        self.assertEqual(mocks[8].call_args.kwargs["repeated_failure_limit"], 2)
        self.assertEqual(mocks[8].call_args.kwargs["migration_context_path"], "")
        self.assertEqual(
            mocks[8].call_args.kwargs["validation_status_path"],
            "/results/instance/validation_status.json",
        )

    def test_minimal_profile_preserves_final_build_failure_scoring(self):
        result, mocks = self._run(test_category="category2", prompt_profile="minimal-no-skill-v1", build_ok=False)
        self.assertFalse(result["upgrade_success"])
        self.assertEqual(result["final_build_runs"], 1)
        self.assertEqual(result["test_runs"], 0)
        mocks[11].assert_called_once()
        mocks[12].assert_not_called()

    def test_profile_persisted_in_result(self):
        with tempfile.TemporaryDirectory() as temp:
            result = runner._write_result(
                temp, "synthetic", "llvm/circt", "commit", "parent", "before", "after",
                "codex", runner.datetime.now(runner._CST), upgrade_data={
                    "test_category": "category2", "prompt_profile": "minimal-no-skill-v1",
                    "skill_enabled": False, "codex_skill": "", "upgrade_success": False,
                },
            )
            self.assertEqual(result["prompt_profile"], "minimal-no-skill-v1")
            self.assertFalse(result["skill_enabled"])
            self.assertEqual(result["codex_skill"], "")

    def test_codex_build_and_test_each_run_once(self):
        result, mocks = self._run()

        call_ai_tool = mocks[8]
        run_build = mocks[11]
        run_test = mocks[12]
        call_ai_tool.assert_called_once()
        run_build.assert_called_once()
        run_test.assert_called_once()
        self.assertTrue(result["upgrade_success"])
        self.assertEqual(result["codex_runs"], 1)
        self.assertEqual(result["test_runs"], 1)
        self.assertTrue(result["knowledge_enabled"])
        self.assertFalse(result["compile_driver_enabled"])
        self.assertEqual(result["knowledge_transport"], "mcp")
        self.assertEqual(result["knowledge_mcp_calls"], 1)
        self.assertTrue(result["knowledge_delivery_ok"])
        self.assertEqual(
            call_ai_tool.call_args.kwargs["migration_context_path"],
            "/results/instance/llvm_migration_context.json",
        )
        self.assertEqual(call_ai_tool.call_args.kwargs["repeated_failure_limit"], 0)

    def test_build_failure_is_not_fed_back_or_retried(self):
        result, mocks = self._run(build_ok=False)

        call_ai_tool = mocks[8]
        run_build = mocks[11]
        run_test = mocks[12]
        call_ai_tool.assert_called_once()
        run_build.assert_called_once()
        run_test.assert_not_called()
        self.assertFalse(result["upgrade_success"])
        self.assertEqual(result["codex_runs"], 1)
        self.assertEqual(result["test_runs"], 0)
        self.assertEqual(result["error_message"], "build failed")

    def test_empty_provider_session_skips_final_validation(self):
        result, mocks = self._run()
        mocks[8].return_value = (
            0,
            '{"type":"turn.completed","usage":{"input_tokens":0,'
            '"cached_input_tokens":0,"cache_write_input_tokens":0,'
            '"output_tokens":0,"reasoning_output_tokens":0}}\n',
            "", {},
        )
        # Re-run with the empty response wired before the invocation.
        with mock.patch.object(
            runner, "call_ai_tool", return_value=mocks[8].return_value
        ), mock.patch.object(runner, "run_build") as run_build:
            result = runner.run_codex_once(
                tool="codex", repo_name="llvm/circt", repo_path="/repos/circt",
                llvm_dep_type="submodule", llvm_dep_path="llvm",
                llvm_before="1" * 40, llvm_after="2" * 40,
                syncbots_path="/syncbots", output_dir="/results/instance",
                llvm_project_path="/llvm-project", knowledge_base_path="/kb",
                test_category="syncbots",
            )
        self.assertFalse(result["upgrade_success"])
        self.assertEqual(result["codex_stop_reason"], "empty_provider_session")
        self.assertEqual(result["final_build_runs"], 0)
        run_build.assert_not_called()

    def test_category2_has_no_knowledge_and_enables_compile_driver(self):
        result, mocks = self._run(test_category="category2")

        write_context = mocks[3]
        write_context.assert_not_called()
        self.assertFalse(result["knowledge_enabled"])
        self.assertTrue(result["compile_driver_enabled"])
        prompt = mocks[6].call_args.args[1]
        self.assertIn("Compilation driver", prompt)
        self.assertIn("Knowledge ablation", prompt)
        self.assertEqual(mocks[8].call_args.kwargs["migration_context_path"], "")
        self.assertEqual(mocks[8].call_args.kwargs["repeated_failure_limit"], 2)
        self.assertEqual(result["knowledge_transport"], "none")
        self.assertTrue(result["knowledge_delivery_ok"])

    def test_syncbots_retrieves_knowledge_and_enables_compile_driver(self):
        result, mocks = self._run(test_category="syncbots")

        write_context = mocks[3]
        write_context.assert_called_once_with(
            "/kb", "/repos/circt", "submodule", "llvm", "/llvm-project",
            "1" * 40, "2" * 40, "/results/instance", 30,
            source_fallback=False,
        )
        self.assertTrue(result["knowledge_enabled"])
        self.assertTrue(result["compile_driver_enabled"])
        prompt = mocks[6].call_args.args[1]
        self.assertIn("Supplied LLVM migration knowledge", prompt)
        self.assertIn("Compilation driver", prompt)
        self.assertNotIn("llvm_migration_context.json", prompt)
        self.assertEqual(mocks[8].call_args.kwargs["env"], {})
        self.assertEqual(mocks[8].call_args.kwargs["repeated_failure_limit"], 2)

    def test_repeated_failure_stop_is_recorded(self):
        result, _ = self._run(
            test_category="category2",
            stop_metadata={
                "reason": "same_root_failure_consecutive_without_source_change",
                "fingerprint": "abc123",
                "occurrence": 2,
                "consecutive_occurrence": 2,
                "source_changed": False,
                "serial_reproduction": False,
            },
        )

        self.assertEqual(
            result["codex_stop_reason"],
            "same_root_failure_consecutive_without_source_change",
        )
        self.assertEqual(result["repeated_failure_fingerprint"], "abc123")
        self.assertEqual(result["repeated_failure_occurrences"], 2)
        self.assertEqual(result["repeated_failure_consecutive_occurrences"], 2)
        self.assertFalse(result["repeated_failure_source_changed"])
        self.assertFalse(result["repeated_failure_serial_reproduction"])

    def test_cli_transport_records_delivery_without_native_registration(self):
        result, mocks = self._run(test_category="syncbots", knowledge_transport="mcp-cli")
        self.assertEqual(result["knowledge_transport"], "mcp-cli")
        self.assertTrue(result["knowledge_delivery_ok"])
        prompt = mocks[6].call_args.args[1]
        self.assertIn("mcp_client.py", prompt)
        self.assertIn("--audit /results/instance/knowledge_mcp_calls.jsonl", prompt)
        self.assertEqual(mocks[8].call_args.kwargs["migration_context_path"], "")
        self.assertEqual(mocks[8].call_args.kwargs["mcp_audit_path"], "")

    def test_missing_required_mcp_call_fails_knowledge_delivery(self):
        result, _ = self._run(test_category="category1", mcp_calls=0)

        self.assertFalse(result["upgrade_success"])
        self.assertTrue(result["test_ok"])
        self.assertFalse(result["knowledge_delivery_ok"])
        self.assertIn("MCP tool was not called", result["error_message"])




class RelatedWorkProtocolTests(unittest.TestCase):
    def setUp(self):
        import run_retrieval_pilot as related
        self.r = related
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        related.git(self.repo, 'init', '-q')
        related.git(self.repo, 'config', 'user.name', 'test')
        related.git(self.repo, 'config', 'user.email', 'test@localhost')
        (self.repo / 'test').mkdir()
        (self.repo / 'main.cpp').write_text('old_api();\n')
        (self.repo / 'test/check.mlir').write_text('// CHECK: old\n')
        related.git(self.repo, 'add', '.')
        related.git(self.repo, 'commit', '-qm', 'fixture')
        self.task = {'instance_id': 'task', 'repo': 'test/repo',
                     'llvm_hash_before': 'a'*40, 'llvm_hash_after': 'b'*40}
        self.tools = related.RepositoryTools(self.repo, self.repo, self.task, 'dependency',
                          {'hunks': [], 'before': 'a'*40, 'after': 'b'*40}, self.root)
        self.validation = related.ValidationBudget(self.tools, ['install-llvm', 'install-downstream'],
                                                   ['all-tests'], {}, self.root)

    def test_install_pair_and_tests_form_one_round(self):
        with patch.object(self.validation, 'execute', return_value=(True, '')) as execute:
            row = self.validation.validate()
        self.assertTrue(row['passed'])
        self.assertEqual(self.validation.build_count, 1)
        self.assertEqual(len(self.validation.rounds), 1)
        self.assertEqual(execute.call_args_list[0].args[0], ['install-llvm', 'install-downstream'])
        self.assertEqual(execute.call_count, 2)

    def test_fourth_round_retests_without_fourth_build(self):
        for n in range(3):
            (self.repo / 'main.cpp').write_text(f'api_{n}();\n')
            with patch.object(self.validation, 'execute', side_effect=[(True, ''), (False, 'check failed')]):
                self.validation.validate()
        (self.repo / 'test/check.mlir').write_text('// CHECK: new\n')
        with patch.object(self.validation, 'execute', return_value=(True, '')) as execute:
            last = self.validation.validate()
        self.assertEqual(execute.call_count, 1)
        self.assertFalse(last['build_executed'])
        self.assertEqual(self.validation.build_count, 3)
        self.assertEqual(len(self.validation.rounds), 4)
        self.assertTrue(last['passed'])

    def test_changed_cpp_cannot_use_fourth_test_only_round(self):
        for n in range(3):
            (self.repo / 'main.cpp').write_text(f'api_{n}();\n')
            with patch.object(self.validation, 'execute', side_effect=[(True, ''), (False, 'check failed')]):
                self.validation.validate()
        (self.repo / 'main.cpp').write_text('api_4();\n')
        with patch.object(self.validation, 'execute') as execute:
            last = self.validation.validate()
        self.assertTrue(last['budget_exhausted'])
        execute.assert_not_called()
        self.assertFalse(self.validation.passed())

    def test_initial_failing_build_consumes_budget(self):
        with patch.object(self.validation, 'execute', return_value=(False, 'error')):
            for _ in range(3):
                self.validation.validate()
            self.assertTrue(self.validation.validate()['budget_exhausted'])
        self.assertEqual(self.validation.build_count, 3)

    def test_success_invalidated_by_unvalidated_edit(self):
        with patch.object(self.validation, 'execute', return_value=(True, '')):
            self.validation.validate()
        self.assertTrue(self.validation.passed())
        self.tools.replace('main.cpp', 'old_api', 'new_api')
        self.assertFalse(self.validation.passed())

    def test_paths_history_symlinks_and_knowledge_denied(self):
        for path in ('../secret', '.git/config', '/etc/passwd', 'dependency/a.cpp'):
            with self.assertRaises(ValueError):
                self.tools.read(path)
        (self.repo / 'main.cpp').unlink()
        (self.repo / 'main.cpp').symlink_to('/etc/passwd')
        with self.assertRaises(ValueError):
            self.tools.read('main.cpp')
        with self.assertRaises(ValueError):
            self.tools.call({'operation': 'knowledge'}, self.validation)
        with self.assertRaises(ValueError):
            self.tools.call({'operation': 'skill_read', 'path': 'SKILL.md'}, self.validation)

    def test_byam_uses_diagnostic_files_and_full_source(self):
        client = Mock()
        client.calls = 0
        client.request.return_value = [{'type': 'message', 'content': [{'type': 'output_text',
                                      'text': json.dumps({'content': 'new_api();\n', 'rationale': 'rename'})}]}]
        with patch.object(self.validation, 'execute', return_value=(True, '')):
            batches = self.r.run_byam(client, self.tools, self.validation, 'main.cpp:1: error: old_api removed')
        self.assertEqual(batches[0]['files'], ['main.cpp'])
        payload = json.loads(client.request.call_args.args[0][0]['content'])
        self.assertEqual(payload['full_file'], 'old_api();\n')
        self.assertEqual(self.tools.read('main.cpp'), 'new_api();\n')
        self.assertTrue(self.validation.passed())

    def test_selection_ignores_results(self):
        rows = [{'instance_id': f'task-{i}', 'repo': 'r', 'created_at': f'2025-01-{i+1:02}T00:00:00Z',
                 'passed': i%2 == 0} for i in range(20)]
        before = [t['instance_id'] for t in self.r.select_related_tasks(rows)]
        for row in rows:
            row['passed'] = not row['passed']; row['patch'] = 'irrelevant'
        self.assertEqual(before, [t['instance_id'] for t in self.r.select_related_tasks(list(reversed(rows)))])

    def test_incomplete_matrix_has_no_final_success_rate(self):
        report = self.r.summarize_related(self.root, [self.task])
        self.assertTrue(all(row['pass'] is None for row in report['table']))
        self.assertTrue(all(row['pending'] == 1 for row in report['table']))

    def test_single_method_model_comparison_has_no_baseline_rows(self):
        report = self.r.summarize_related(self.root, [self.task], ['syncbots'])
        self.assertEqual(len(report['table']), 2)
        self.assertEqual({row['method'] for row in report['table']}, {'syncbots'})
        self.assertEqual(report['paired'], [])

    def test_hunk_selection_is_bounded_deterministic_and_empty_without_match(self):
        from codex_kb_runner.source_evidence import select_version_hunks
        diff = {'before': 'a', 'after': 'b', 'hunks': [
            {'file': f'{i}.h', 'text': 'ChangedSymbol ' + 'x'*50} for i in range(30)]}
        chosen = select_version_hunks(diff, 'ChangedSymbol', max_chars=150)
        self.assertLessEqual(chosen['selected_chars'], 150)
        self.assertTrue(chosen['truncated'])
        self.assertEqual(chosen, select_version_hunks(diff, 'ChangedSymbol', max_chars=150))
        self.assertEqual(select_version_hunks(diff, 'UnrelatedSymbol')['hunks'], [])

    def test_cost_deducts_cached_input_and_uses_request_specific_long_context(self):
        usage = [{'input_tokens': 1000, 'output_tokens': 100,
                  'input_tokens_details': {'cached_tokens': 500}},
                 {'input_tokens': 300000, 'output_tokens': 100,
                  'input_tokens_details': {'cached_tokens': 100000}}]
        expected = (500*4 + 500*.4 + 100*20 + 200000*8 + 100000*.8 + 100*30)/1e6
        self.assertAlmostEqual(self.r.estimate_related_cost(usage, 'GPT-5.6-Sol'), expected)
        self.assertIsNone(self.r.estimate_related_cost(usage, 'another-model'))

    def test_syncbots_tool_schema_exposes_only_its_own_knowledge_and_skill(self):
        for method in self.r.RELATED_METHODS:
            operations = self.r.repository_schema(method)[0]['parameters']['properties']['operation']['enum']
            self.assertEqual('knowledge' in operations, method == 'syncbots')
            self.assertEqual('skill_read' in operations, method == 'syncbots')

    def test_preparation_clones_without_modifying_source(self):
        before = self.r.git(self.repo, 'status', '--porcelain')
        revision = self.r.git(self.repo, 'rev-parse', 'HEAD')
        dest = self.root / 'fresh'
        self.r.prepare_related_tree(self.repo, dest, revision, self.repo, 'dependency', 'b'*40)
        self.assertEqual(self.r.git(dest, 'rev-parse', 'HEAD'), revision)
        self.assertEqual(self.r.git(self.repo, 'status', '--porcelain'), before)
        with self.assertRaises(RuntimeError):
            self.r.prepare_related_tree(self.repo, dest, revision, self.repo, 'dependency', 'b'*40)


if __name__ == '__main__':
    unittest.main()
