#!/usr/bin/env python3
"""Read-only batch supervision with aggregate snapshots, never raw diagnostics."""

import argparse
import collections
import json
import os
from pathlib import Path
import re
import time


def read_rows(path):
    rows = []
    if not path.is_file():
        return rows
    for line in path.read_text(errors="replace").splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            pass
    return rows


def snapshot(output, baseline, stream, repo, total, test_category="syncbots"):
    rows = {row["instance_id"]: row for row in read_rows(output / "results.jsonl")}
    old = {row["instance_id"]: row for row in read_rows(baseline) if row.get("repo") == repo}
    paired = rows.keys() & old.keys()
    transitions = collections.Counter(
        f"{old[instance_id]['status']}->{rows[instance_id]['status']}" for instance_id in paired
    )
    text = stream.read_text(errors="replace") if stream.is_file() else ""
    progress = re.findall(
        r"\[(\d+)/(\d+)\]\s+([\w.-]+__[\w.-]+-[0-9a-f]{12})\s+\("
        + re.escape(repo) + r"\)", text,
    )
    current = progress[-1][2] if progress else ""
    active_commands = {}
    completed_commands = 0
    reconnects = 0
    model_warnings = 0
    last_event = ""
    segment = text[text.rfind(f"] {current} ("):] if current else text
    for line in segment.splitlines():
        if "missing field `models`" in line:
            model_warnings += 1
        if "codex| " not in line:
            continue
        try:
            event = json.loads(line.split("codex| ", 1)[1])
        except ValueError:
            continue
        last_event = event.get("type", "")
        item = event.get("item") or {}
        if last_event == "error" and "Reconnecting" in event.get("message", ""):
            reconnects += 1
        if item.get("type") != "command_execution":
            continue
        if last_event == "item.started":
            command = item.get("command", "")
            kind = "inspection"
            if "build_mlir.sh" in command:
                kind = "dependency_build"
            elif "cmake --build" in command or "ninja" in command:
                kind = "build_or_probe"
            elif "llvm-lit" in command or "ctest" in command:
                kind = "test_or_probe"
            active_commands[item.get("id")] = kind
        elif last_event == "item.completed":
            active_commands.pop(item.get("id"), None)
            completed_commands += 1
    status = {}
    audits = []
    if current:
        directory = output / "three-way-mcp-v3" / test_category / current
        path = directory / "validation_status.json"
        if path.is_file():
            try:
                status = json.loads(path.read_text())
            except ValueError:
                pass
        audits = read_rows(directory / "knowledge_mcp_calls.jsonl")
    alerts = []
    if len(status.get("active", [])) > 1:
        alerts.append("overlapping_full_validations")
    budget = status.get("budget", {})
    if budget.get("build_attempts", 0) >= 3 and budget.get("test_attempts", 0) == 0:
        alerts.append("build_budget_used_tests_not_started")
    if "Too many pending requests" in text:
        alerts.append("provider_backpressure_seen")
    return {
        "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "repo": repo,
        "test_category": test_category,
        "planned": total, "completed": len(rows),
        "passed": sum(row.get("status") == "pass" for row in rows.values()),
        "failed": sum(row.get("status") != "pass" for row in rows.values()),
        "paired_with_baseline": len(paired), "paired_transitions": dict(transitions),
        "current_instance": current, "current_completed": current in rows,
        "current_budget": budget, "active_validation_count": len(status.get("active", [])),
        "current_kb_calls": len(audits),
        "completed_command_events": completed_commands,
        "active_command_classes": list(active_commands.values()),
        "last_codex_event": last_event,
        "provider_reconnect_events": reconnects,
        "model_catalog_warnings": model_warnings,
        "log_age_seconds": round(time.time() - stream.stat().st_mtime, 1) if stream.is_file() else None,
        "source_searches": sum("source_search_status" in row for row in audits),
        "source_hits": sum(row.get("source_evidence_hits", 0) for row in audits),
        "stop_reasons": dict(collections.Counter(row.get("codex_stop_reason", "") for row in rows.values())),
        "alerts": alerts,
    }


def process_is_running(pid):
    try:
        with open(f"/proc/{pid}/stat", encoding="utf-8") as source:
            state = source.read().rsplit(")", 1)[1].split()[0]
        return state != "Z"
    except (FileNotFoundError, OSError, IndexError):
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--stream", type=Path, required=True)
    parser.add_argument("--pid", type=int, required=True)
    parser.add_argument("--total", type=int, required=True)
    parser.add_argument("--interval", type=int, default=15)
    parser.add_argument("--repo", default="openxla/stablehlo")
    parser.add_argument("--test-category", choices=("category1", "category2", "syncbots"), default="syncbots")
    args = parser.parse_args()
    previous = ""
    while True:
        state = snapshot(args.output, args.baseline, args.stream, args.repo, args.total, args.test_category)
        running = process_is_running(args.pid)
        state["batch_running"] = running
        temporary = args.output / "live_status.tmp"
        temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2))
        os.replace(temporary, args.output / "live_status.json")
        signature = json.dumps({key: value for key, value in state.items() if key not in {"time", "log_age_seconds"}}, sort_keys=True)
        if signature != previous:
            print(json.dumps(state, ensure_ascii=False), flush=True)
            previous = signature
        if not running:
            break
        time.sleep(max(args.interval, 1))


if __name__ == "__main__":
    main()
