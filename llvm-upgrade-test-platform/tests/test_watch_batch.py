import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import mock_open, patch


spec = importlib.util.spec_from_file_location("watch_batch", Path(__file__).resolve().parents[1] / "scripts/watch_batch.py")
watch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(watch)


class WatchBatchTest(unittest.TestCase):
    def test_category2_reads_its_own_validation_status(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            instance_id = "openxla__stablehlo-000000000001"
            for category, attempts in (("category2", 1), ("syncbots", 3)):
                directory = output / "three-way-mcp-v3" / category / instance_id
                directory.mkdir(parents=True)
                (directory / "validation_status.json").write_text(json.dumps({
                    "budget": {"build_attempts": attempts}, "active": [],
                }))
            stream = output / "batch.log"
            stream.write_text(f"[1/1] {instance_id} (openxla/stablehlo)\n")
            state = watch.snapshot(
                output, output / "baseline.jsonl", stream, "openxla/stablehlo", 1,
                test_category="category2",
            )
            self.assertEqual(state["test_category"], "category2")
            self.assertEqual(state["current_budget"]["build_attempts"], 1)
            self.assertEqual(state["current_kb_calls"], 0)

    def test_catalog_warning_does_not_hide_active_build(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            stream = output / "batch.log"
            event = {"type": "item.started", "item": {
                "id": "build-1", "type": "command_execution",
                "command": "build_tools/build_mlir.sh private_path",
            }}
            stream.write_text('[1/1] openxla__stablehlo-000000000001 (openxla/stablehlo)\n'
                              'err| missing field `models`\n'
                              + 'codex| ' + json.dumps(event) + '\n')
            state = watch.snapshot(output, output / "baseline.jsonl", stream, "openxla/stablehlo", 1)
            self.assertEqual(state["model_catalog_warnings"], 1)
            self.assertEqual(state["active_command_classes"], ["dependency_build"])
            self.assertEqual(state["completed"], 0)
            self.assertNotIn("private_path", json.dumps(state))

    def test_current_instance_ignores_previous_instance_commands(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            stream = output / "batch.log"
            stream.write_text('[1/2] openxla__stablehlo-000000000001 (openxla/stablehlo)\n'
                              'codex| {"type":"error","message":"Reconnecting"}\n'
                              '[2/2] openxla__stablehlo-000000000002 (openxla/stablehlo)\n')
            state = watch.snapshot(output, output / "baseline.jsonl", stream, "openxla/stablehlo", 2)
            self.assertEqual(state["current_instance"], "openxla__stablehlo-000000000002")
            self.assertEqual(state["provider_reconnect_events"], 0)

    def test_process_name_can_contain_spaces(self):
        for state, expected in (("S", True), ("Z", False)):
            with patch('builtins.open', mock_open(read_data=f'123 (example process) {state} 1 0')):
                self.assertEqual(watch.process_is_running(123), expected)

    def test_completion_marker_preserves_instance_audit(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            instance_id = "openxla__stablehlo-000000000001"
            directory = output / "three-way-mcp-v3/syncbots" / instance_id
            directory.mkdir(parents=True)
            (directory / "validation_status.json").write_text(json.dumps({
                "budget": {"build_attempts": 2}, "active": [],
            }))
            (directory / "knowledge_mcp_calls.jsonl").write_text(json.dumps({
                "source_search_status": "success", "source_evidence_hits": 3,
            }) + "\n")
            (output / "results.jsonl").write_text(json.dumps({
                "instance_id": instance_id, "repo": "openxla/stablehlo",
                "status": "pass", "codex_stop_reason": "wall_clock_timeout",
            }) + "\n")
            stream = output / "batch.log"
            stream.write_text(
                f'[1/1] {instance_id} (openxla/stablehlo)\n'
                '[1/1] OK (12.0s)\n'
            )
            state = watch.snapshot(output, output / "baseline.jsonl", stream, "openxla/stablehlo", 1)
            self.assertEqual(state["current_instance"], instance_id)
            self.assertTrue(state["current_completed"])
            self.assertEqual(state["current_budget"]["build_attempts"], 2)
            self.assertEqual(state["current_kb_calls"], 1)
            self.assertEqual(state["source_hits"], 3)
            self.assertEqual(state["stop_reasons"], {"wall_clock_timeout": 1})

    def test_other_repository_does_not_replace_current_instance(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            stream = output / "batch.log"
            stream.write_text(
                '[1/2] openxla__stablehlo-000000000001 (openxla/stablehlo)\n'
                '[2/2] llvm__torch-mlir-000000000002 (llvm/torch-mlir)\n'
            )
            state = watch.snapshot(output, output / "baseline.jsonl", stream, "openxla/stablehlo", 1)
            self.assertEqual(state["current_instance"], "openxla__stablehlo-000000000001")
