#!/usr/bin/env python3
"""Ordered model batches with cross-process repository exclusion and in-flight adoption."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def now():
    return datetime.now(timezone.utc).isoformat()


def write_json(path, value):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)


def process_identity(pid):
    try:
        fields = (Path("/proc") / str(pid) / "stat").read_text().rsplit(")", 1)[1].split()
        return None if fields[0] == "Z" else fields[19]
    except FileNotFoundError:
        return None


def process_alive(pid, identity):
    return identity is not None and process_identity(pid) == identity


@contextmanager
def repository_lock(directory, repo, on_wait=lambda _: None):
    directory.mkdir(parents=True, exist_ok=True)
    name = hashlib.sha256(repo.encode()).hexdigest()[:24]
    lockfile = directory / (name + ".lock")
    ownerfile = directory / (name + ".json")
    # Never unlink lock files: all workers must keep using the same inode.
    with lockfile.open("a+") as lock:
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                on_wait("waiting_for_repository")
                time.sleep(2)
        try:
            # A legacy adopted task cannot inherit the new FD. If its adopting
            # coordinator dies, its recorded PID still blocks the next holder.
            previous = json.loads(ownerfile.read_text()) if ownerfile.exists() else {}
            while previous.get("task_pid") and process_alive(previous["task_pid"], previous.get("task_identity")):
                on_wait("waiting_for_previous_task")
                time.sleep(2)
            yield lock.fileno(), ownerfile
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--platform", type=Path, required=True)
    parser.add_argument("--api-key-file", type=Path, required=True)
    parser.add_argument("--api-index", type=int, choices=(1, 2), required=True)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--adopt-pid", type=int)
    parser.add_argument("--adopt-task")
    parser.add_argument("--previous-root", type=Path)
    parser.add_argument("--stop-on-error", action="store_true",
                        help="Stop the queue on API/tool protocol errors; ordinary repair failures continue")
    args = parser.parse_args()
    if bool(args.adopt_pid) != bool(args.adopt_task):
        parser.error("adopt-pid and adopt-task must be specified together")
    root = args.root.resolve()
    output = root / "tasks"
    output.mkdir(exist_ok=True)
    lock_dir = args.platform.resolve() / "workdir/rq3-repository-locks"
    lock_dir.mkdir(parents=True, exist_ok=True)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root / ".runner/scripts"))
    import run_retrieval_pilot as r
    conf = r.runner.load_config(str(root / "repos.yaml"))
    dataset = args.platform.resolve() / "data/qualified-dataset-iree70-v1-20260917/all-qualified.jsonl"
    selected = r.select_related_tasks([json.loads(line) for line in dataset.read_text().splitlines() if line.strip()])
    lookup = {t["instance_id"]: t for t in selected}
    queue = json.loads(args.queue.read_text())
    if len(queue) != len(set(queue)) or any(t not in lookup for t in queue):
        raise ValueError("Queue must contain unique fixed task IDs")
    frozen = r.related_inputs(conf, dataset)
    manifest = {"status": "starting", "model": conf["codex"]["connection"]["model"],
                "api_index": args.api_index, "task_order": queue, "methods": ["syncbots"],
                "inputs": frozen, "output_token_policy": "omit_max_output_tokens",
                "max_requests": 0, "request_limit_policy": "unlimited", "max_builds": 3, "max_validations": 4,
                "repository_locks": str(lock_dir), "started_at": now()}
    manifest_path = root / "scheduler.json"
    last_status = None

    def event(state, **details):
        nonlocal last_status
        marker = (state, details.get("instance_id"))
        if marker == last_status:
            return
        last_status = marker
        manifest.update(status=state, updated_at=now(), **details)
        write_json(manifest_path, manifest)
        line = {"event": state, "at": now(), **details}
        print(json.dumps(line), flush=True)
        with (root / "scheduler-events.jsonl").open("a") as stream:
            stream.write(json.dumps(line) + "\n")

    def progress():
        records = []
        for task in selected:
            task_id = task["instance_id"]
            current = output / "syncbots" / task_id / "result.json"
            previous = args.previous_root / "tasks/syncbots" / task_id / "result.json" if args.previous_root else None
            result = current if current.exists() else previous
            data = json.loads(result.read_text()) if result and result.exists() else {"status": "pending", "passed": False}
            records.append({"instance_id": task_id, "repo": task["repo"], "status": data["status"],
                            "passed": data["passed"], "result_path": str(result) if result and result.exists() else None,
                            "output_token_policy": "legacy_12000" if previous and result == previous else "omit_max_output_tokens"})
        write_json(root / "progress.json", {"scope": "operational progress", "tasks": records,
                   "completed": sum(t["status"] == "completed" for t in records),
                   "passed": sum(t["passed"] for t in records),
                   "errors": sum(t["status"] == "error" for t in records),
                   "pending": sum(t["status"] == "pending" for t in records)})
        if not args.previous_root:
            summary = r.summarize_related(output, selected, ["syncbots"])
            for row in summary["table"]:
                group = [t for t in records if row["repo"] == "Overall" or t["repo"] == row["repo"]]
                if any(t["status"] != "completed" for t in group):
                    for key in ("pass", "pass@1", "pass@2", "pass@3", "mean_rounds", "mean_requests", "mean_cost_usd"):
                        row[key] = None
            write_json(output / "summary.json", summary)

    with (lock_dir / f"api-{args.api_index}.lock").open("a+") as api_lock:
        fcntl.flock(api_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            progress()
            if args.adopt_task:
                task = lookup[args.adopt_task]
                with repository_lock(lock_dir, task["repo"], lambda state: event(state, instance_id=args.adopt_task)) as (_, ownerfile):
                    identity = process_identity(args.adopt_pid)
                    write_json(ownerfile, {"repo": task["repo"], "model": manifest["model"], "worker_pid": os.getpid(),
                                          "task_pid": args.adopt_pid, "task_identity": identity, "adopted": True})
                    event("adopting_running_task", instance_id=args.adopt_task, task_pid=args.adopt_pid, repo=task["repo"])
                    while process_alive(args.adopt_pid, identity):
                        time.sleep(2)
                    if not (output / "syncbots" / args.adopt_task / "result.json").exists():
                        raise RuntimeError("Adopted task exited without a result")
                    event("adopted_task_finished", instance_id=args.adopt_task, repo=task["repo"])
                progress()
            for task_id in queue:
                task = lookup[task_id]
                existing = output / "syncbots" / task_id
                if (existing / "result.json").exists():
                    continue
                if existing.exists():
                    raise RuntimeError("Unfinished workspace requires inspection: " + task_id)
                if r.related_inputs(conf, dataset) != frozen:
                    raise RuntimeError("Frozen inputs changed")
                with repository_lock(lock_dir, task["repo"], lambda state: event(state, instance_id=task_id, repo=task["repo"])) as (fd, ownerfile):
                    command = [sys.executable, "-u", str(root / ".runner/scripts/run_retrieval_pilot.py"), "related",
                               "--action", "run", "--method", "syncbots", "--instance-id", task_id,
                               "--config", str(root / "repos.yaml"), "--dataset", str(dataset),
                               "--api-key-file", str(args.api_key_file.resolve()), "--api-index", str(args.api_index),
                               "--output", str(output), "--max-requests", "0", "--timeout", "7200"]
                    child = subprocess.Popen(command, pass_fds=(fd, api_lock.fileno()))
                    write_json(ownerfile, {"repo": task["repo"], "model": manifest["model"], "worker_pid": os.getpid(),
                                          "task_pid": child.pid, "task_identity": process_identity(child.pid), "instance_id": task_id})
                    event("task_start", instance_id=task_id, repo=task["repo"], task_pid=child.pid)
                    code = child.wait()
                    event("task_finished", instance_id=task_id, repo=task["repo"], exit_code=code)
                progress()
                if not (existing / "result.json").exists():
                    raise RuntimeError("Task failed before recording a result: " + task_id)
                if args.stop_on_error:
                    result = json.loads((existing / "result.json").read_text())
                    if code != 0 or result.get("status") == "error":
                        raise RuntimeError("Task infrastructure/protocol error: " + task_id + ": " + str(result.get("error")))
            event("finished")
        except Exception as error:
            event("stopped_on_error", error=str(error))
            raise


if __name__ == "__main__":
    main()
