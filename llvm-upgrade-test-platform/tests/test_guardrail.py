import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from codex_kb_runner.guardrail import (  # noqa: E402
    RepeatedFailureGuard,
    normalize_failure,
)


def command_event(
    output: str,
    exit_code: int = 1,
    command: str = "ninja -C build",
) -> str:
    return json.dumps({
        "type": "item.completed",
        "item": {
            "id": "item-1",
            "type": "command_execution",
            "command": command,
            "aggregated_output": output,
            "exit_code": exit_code,
            "status": "failed" if exit_code else "completed",
        },
    })


class RepeatedFailureGuardTest(unittest.TestCase):
    def test_normalizes_changed_source_locations_to_same_fingerprint(self):
        first = normalize_failure(
            "/repo/lib/a.cpp:42:7: error: no member named 'oldApi' in 'Thing'"
        )
        second = normalize_failure(
            "/repo/lib/a.cpp:99:3: error: no member named 'oldApi' in 'Thing'"
        )

        self.assertIsNotNone(first)
        self.assertEqual(first[0], second[0])

    def test_stops_on_second_failed_command_with_same_root_error(self):
        with tempfile.TemporaryDirectory() as temp:
            audit = Path(temp) / "guardrail.jsonl"
            guard = RepeatedFailureGuard(limit=2, audit_path=str(audit))
            first = command_event(
                "/repo/a.cpp:10:2: error: use of undeclared identifier 'value'"
            )
            second = command_event(
                "/repo/a.cpp:11:9: error: use of undeclared identifier 'value'"
            )

            self.assertIsNone(guard.observe_json_line(first))
            stop = guard.observe_json_line(second)

            self.assertIsNotNone(stop)
            self.assertTrue(stop["stop"])
            self.assertEqual(stop["occurrence"], 2)
            records = [json.loads(line) for line in audit.read_text().splitlines()]
            self.assertEqual(len(records), 2)
            self.assertEqual(
                records[-1]["stop_reason"],
                "same_root_failure_consecutive_without_source_change",
            )

    def test_source_change_restarts_consecutive_count(self):
        snapshots = iter(("before", "after", "after"))
        guard = RepeatedFailureGuard(
            limit=2, source_snapshot=lambda: next(snapshots),
        )
        failure = "/repo/a.cpp:10:2: error: same root cause"

        self.assertIsNone(guard.observe_json_line(command_event(failure)))
        self.assertIsNone(guard.observe_json_line(command_event(failure)))
        stop = guard.observe_json_line(command_event(failure))

        self.assertIsNotNone(stop)
        self.assertEqual(stop["consecutive_occurrence"], 2)
        self.assertTrue(stop["source_changed"] is False)

    def test_serial_reproduction_is_audited_but_does_not_stop(self):
        guard = RepeatedFailureGuard(limit=2)
        failure = "/repo/a.cpp:10:2: error: same root cause"

        self.assertIsNone(guard.observe_json_line(command_event(failure)))
        serial = guard.observe_json_line(command_event(
            failure, command="/bin/bash -lc 'cmake --build build -- -j1'",
        ))
        self.assertIsNone(serial)
        self.assertTrue(guard.consecutive_occurrences >= 2)

        stop = guard.observe_json_line(command_event(failure))
        self.assertIsNotNone(stop)
        self.assertFalse(stop["serial_reproduction"])

    def test_different_errors_do_not_share_budget(self):
        guard = RepeatedFailureGuard(limit=2)

        self.assertIsNone(guard.observe_json_line(command_event(
            "/repo/a.cpp:1:1: error: first root cause"
        )))
        self.assertIsNone(guard.observe_json_line(command_event(
            "/repo/a.cpp:1:1: error: second root cause"
        )))

    def test_ignores_non_build_probe_failure_and_success(self):
        guard = RepeatedFailureGuard(limit=2)

        self.assertIsNone(guard.observe_json_line(command_event("", exit_code=1)))
        self.assertIsNone(guard.observe_json_line(command_event(
            "/repo/a.cpp:1:1: error: hidden by successful command", exit_code=0,
        )))


if __name__ == "__main__":
    unittest.main()
