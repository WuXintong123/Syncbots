#!/usr/bin/env python3
"""Run dynamic before/dependency-only validation for collector candidates."""

from __future__ import annotations

import argparse
import json
import logging
import os
import subprocess
import sys
from typing import Optional

logger = logging.getLogger(__name__)


def _read_jsonl(path: str) -> list[dict]:
    if not os.path.isfile(path):
        return []
    records: list[dict] = []
    with open(path, encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                logger.warning("Skipping invalid JSON at %s:%d: %s", path, line_number, exc)
    return records


def _append_jsonl(path: str, record: dict) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", encoding="utf-8") as output:
        output.write(json.dumps(record, ensure_ascii=False) + "\n")


def _last_validation(results_dir: str, instance_id: str) -> Optional[dict]:
    path = os.path.join(results_dir, "validation-results.jsonl")
    matched = None
    for record in _read_jsonl(path):
        if record.get("instance_id") == instance_id:
            matched = record
    return matched


def _validation_count(results_dir: str, instance_id: str) -> int:
    path = os.path.join(results_dir, "validation-results.jsonl")
    return sum(
        record.get("instance_id") == instance_id for record in _read_jsonl(path)
    )


def _save_process_log(
    results_dir: str, instance_id: str, stdout: str, stderr: str
) -> str:
    output_dir = os.path.join(results_dir, instance_id)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "validation-process.log")
    with open(path, "w", encoding="utf-8") as output:
        if stdout:
            output.write("===== stdout =====\n")
            output.write(stdout)
            if not stdout.endswith("\n"):
                output.write("\n")
        if stderr:
            output.write("===== stderr =====\n")
            output.write(stderr)
            if not stderr.endswith("\n"):
                output.write("\n")
    return os.path.abspath(path)


def run_platform_validation(
    *,
    instance: dict,
    data_dir: str,
    results_dir: str,
    platform_dir: str,
    config: Optional[str],
    build_timeout: int,
    test_timeout: int,
    process_timeout: int,
) -> dict:
    instance_id = instance["instance_id"]
    script = os.path.join(platform_dir, "scripts", "validate_instance.py")
    if not os.path.isfile(script):
        return {
            "instance_id": instance_id,
            "validation_status": "invalid",
            "qualified": False,
            "validation_error": f"Validation entry point not found: {script}",
        }

    cmd = [
        sys.executable,
        "-u",
        script,
        "--data-dir",
        data_dir,
        "--results-dir",
        results_dir,
        "--instance-id",
        instance_id,
        "--build-timeout",
        str(build_timeout),
        "--test-timeout",
        str(test_timeout),
    ]
    if config:
        cmd.extend(["--config", config])

    stdout = ""
    stderr = ""
    previous_result_count = _validation_count(results_dir, instance_id)
    try:
        completed = subprocess.run(
            cmd,
            cwd=platform_dir,
            capture_output=True,
            text=True,
            timeout=process_timeout,
        )
        stdout, stderr = completed.stdout, completed.stderr
        validation = (
            _last_validation(results_dir, instance_id)
            if _validation_count(results_dir, instance_id) > previous_result_count
            else None
        )
        if validation is None:
            validation = {
                "instance_id": instance_id,
                "validation_status": "runner_error",
                "qualified": False,
                "validation_error": (
                    f"Validator exited with {completed.returncode} without a result"
                ),
            }
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        validation = {
            "instance_id": instance_id,
            "validation_status": "timeout",
            "qualified": False,
            "validation_error": f"Validation timed out after {process_timeout}s",
        }
    except Exception as exc:
        validation = {
            "instance_id": instance_id,
            "validation_status": "runner_error",
            "qualified": False,
            "validation_error": str(exc),
        }

    log_path = _save_process_log(results_dir, instance_id, stdout, stderr)
    validation["failure_log_path"] = log_path
    if validation.get("qualified"):
        validation["failure_log_available"] = os.path.getsize(log_path) > 0
    return validation


def validate_candidates(
    *,
    input_file: str,
    output: str,
    platform_dir: str,
    results_dir: str,
    config: Optional[str] = None,
    rejected_output: Optional[str] = None,
    build_timeout: int = 7200,
    test_timeout: int = 3600,
    process_timeout: Optional[int] = None,
    limit: Optional[int] = None,
) -> dict:
    """Validate candidates and write only qualified cases to the output."""
    input_file = os.path.abspath(input_file)
    output = os.path.abspath(output)
    data_dir = os.path.dirname(input_file)
    rejected_output = rejected_output or output + ".rejected"
    process_timeout = process_timeout or (2 * (build_timeout + test_timeout) + 1800)

    already_done = {
        record.get("instance_id")
        for path in (output, rejected_output)
        for record in _read_jsonl(path)
        if record.get("instance_id")
    }
    candidates = _read_jsonl(input_file)
    if limit is not None:
        candidates = candidates[:limit]

    stats = {
        "total": len(candidates),
        "qualified": 0,
        "rejected": 0,
        "skipped": 0,
    }
    for index, instance in enumerate(candidates, 1):
        instance_id = instance.get("instance_id", "")
        if not instance_id:
            logger.warning("Skipping candidate without instance_id")
            stats["rejected"] += 1
            continue
        if instance_id in already_done:
            stats["skipped"] += 1
            continue

        logger.info("[%d/%d] validating %s", index, len(candidates), instance_id)
        validation = run_platform_validation(
            instance=instance,
            data_dir=data_dir,
            results_dir=os.path.abspath(results_dir),
            platform_dir=os.path.abspath(platform_dir),
            config=os.path.abspath(config) if config else None,
            build_timeout=build_timeout,
            test_timeout=test_timeout,
            process_timeout=process_timeout,
        )
        enriched = dict(instance)
        enriched.update(validation)
        if validation.get("qualified"):
            _append_jsonl(output, enriched)
            stats["qualified"] += 1
        else:
            _append_jsonl(rejected_output, enriched)
            stats["rejected"] += 1

    logger.info(
        "Validation complete: qualified=%d rejected=%d skipped=%d",
        stats["qualified"],
        stats["rejected"],
        stats["skipped"],
    )
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", help="Candidate dataset JSONL")
    parser.add_argument("output", help="Verified dataset JSONL")
    parser.add_argument("--platform-dir", required=True)
    parser.add_argument("--results-dir", required=True)
    parser.add_argument("--config", default=None)
    parser.add_argument("--rejected-output", default=None)
    parser.add_argument("--build-timeout", type=int, default=7200)
    parser.add_argument("--test-timeout", type=int, default=3600)
    parser.add_argument("--process-timeout", type=int, default=None)
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )
    stats = validate_candidates(**vars(args))
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
