#!/usr/bin/env python3
"""Validate that an LLVM dependency update breaks a previously healthy checkout.

This entry point deliberately does not run an upgrade/fix tool.  It checks the
parent commit with the old LLVM revision first, then checks the same parent
commit with only the LLVM dependency changed to the new revision.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime

from run_instance import (
    KNOWN_LLVM_ANCHORS,
    _CST,
    configure_repo_environment,
    find_instance,
    get_build_test_commands,
    load_config,
    prepare_repo,
    run_build,
    run_test,
)


def classify_failure(error: str, phase: str) -> str:
    """Classify a build/test failure using stable, dataset-facing labels."""
    text = error or ""
    rules = (
        (r"timeout after|timed? out", "timeout"),
        (r"(?:cmake error|cmake configure|could not find.*(?:llvm|mlir))", "CMake error"),
        (r"(?:tablegen|tblgen)", "TableGen error"),
        (r"(?:filecheck|check-[a-z]+:|llvm-lit|\blit\b.*failed)", "lit/FileCheck test failure"),
        (r"(?:segmentation fault|core dumped|runtime error|assertion.*failed)", "runtime test failure"),
        (r"(?:mlir::|mlir/|mlir api|no member named.*mlir|use of undeclared identifier.*mlir)", "MLIR API error"),
        (r"(?:fatal error:|:\d+:\d+: error:|undefined reference|ninja: build stopped)", "C++ compile error"),
    )
    for pattern, label in rules:
        if re.search(pattern, text, re.IGNORECASE):
            return label
    return "test failure" if phase == "test" else "build error"


def _dependency_value(instance: dict, side: str) -> str:
    """Prefer a precise LLVM commit and fall back to a released version."""
    aliases = (
        f"llvm_hash_{side}",
        f"llvm_version_{side}",
        "old_llvm_commit_or_version" if side == "before"
        else "new_llvm_commit_or_version",
    )
    for key in aliases:
        value = str(instance.get(key, "") or "").strip()
        if value:
            return value
    return ""


def verify_dependency_state(
    repo_path: str, llvm_dep_type: str, llvm_dep_path: str, expected: str
) -> None:
    """Fail unless preparation actually selected the requested dependency."""
    path = os.path.join(repo_path, llvm_dep_path)
    if llvm_dep_type == "hash_file":
        if not os.path.isfile(path):
            raise RuntimeError(f"LLVM dependency file not found after preparation: {path}")
        with open(path, encoding="utf-8") as source:
            actual = source.read().strip()
        if actual != expected:
            raise RuntimeError(
                f"LLVM dependency mismatch: expected {expected}, found {actual}"
            )
        return

    if llvm_dep_type == "submodule":
        if not os.path.isdir(path):
            raise RuntimeError(f"LLVM submodule not found after preparation: {path}")
        current = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=path,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        resolved = subprocess.run(
            ["git", "rev-parse", f"{expected}^{{commit}}"],
            cwd=path,
            capture_output=True,
            text=True,
        )
        expected_commit = resolved.stdout.strip() if resolved.returncode == 0 else expected
        if current != expected_commit and not current.startswith(expected):
            raise RuntimeError(
                f"LLVM submodule mismatch: expected {expected}, found {current}"
            )
        return

    raise RuntimeError(f"Unsupported LLVM dependency type: {llvm_dep_type}")


def apply_dependency_patch(repo_path: str, patch: str) -> None:
    """Apply the collector-provided dependency-only diff to a clean parent."""
    if not patch.strip():
        raise RuntimeError("Dependency patch is empty")
    completed = subprocess.run(
        ["git", "apply", "--whitespace=nowarn", "-"],
        cwd=repo_path,
        input=patch,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(f"Applying dependency patch failed: {completed.stderr.strip()}")
    changed = subprocess.run(
        ["git", "diff", "--name-only"],
        cwd=repo_path,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    if not changed:
        raise RuntimeError("Dependency patch applied without changing a tracked file")


def run_phase(
    *,
    repo_name: str,
    repo_path: str,
    parent_commit: str,
    llvm_value: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    clean_commands: list[str],
    syncbots_path: str,
    build_timeout: int,
    test_timeout: int,
    repo_environment: dict | None = None,
    dependency_patch: str = "",
    apply_patch_only: bool = False,
) -> dict:
    """Prepare and execute one complete build-and-test phase."""
    started = datetime.now(_CST)
    result = {
        "build_ok": None,
        "test_ok": None,
        "failure_phase": "",
        "error_message": "",
        "started_at": started.isoformat(),
        "conda_env": str((repo_environment or {}).get("conda_env", "") or ""),
    }
    try:
        prepare_repo(
            repo_path,
            parent_commit,
            llvm_value,
            llvm_dep_type,
            llvm_dep_path,
            clean_commands,
        )
        if llvm_dep_type == "patch":
            if apply_patch_only:
                apply_dependency_patch(repo_path, dependency_patch)
        else:
            verify_dependency_state(repo_path, llvm_dep_type, llvm_dep_path, llvm_value)
        build_commands, test_commands, env = get_build_test_commands(
            repo_name, repo_path, syncbots_path
        )
        env = configure_repo_environment(env, repo_environment)
        if not build_commands:
            raise RuntimeError(f"No build commands configured for {repo_name}")
        if not test_commands:
            raise RuntimeError(f"No test commands configured for {repo_name}")

        build_ok, build_error = run_build(
            repo_path, build_commands, env, timeout=build_timeout
        )
        result["build_ok"] = build_ok
        if not build_ok:
            result["failure_phase"] = "build"
            result["error_message"] = build_error
            return result

        test_ok, test_error = run_test(
            repo_path, test_commands, env, timeout=test_timeout
        )
        result["test_ok"] = test_ok
        if not test_ok:
            result["failure_phase"] = "test"
            result["error_message"] = test_error
        return result
    except Exception as exc:
        result["failure_phase"] = "prepare"
        result["error_message"] = str(exc)
        return result
    finally:
        ended = datetime.now(_CST)
        result["ended_at"] = ended.isoformat()
        result["duration_sec"] = round((ended - started).total_seconds(), 2)


def validate_instance(
    instance: dict,
    repo_conf: dict,
    syncbots_path: str = "",
    build_timeout: int = 7200,
    test_timeout: int = 3600,
) -> dict:
    """Return evidence for the healthy-before/broken-after invariant."""
    repo_name = instance.get("repo", "")
    commit_hash = instance.get("commit_hash", "")
    parent_commit = instance.get("parent_commit") or instance.get("before_commit", "")
    llvm_before = _dependency_value(instance, "before")
    llvm_after = _dependency_value(instance, "after")
    instance_id = instance.get("instance_id", "")

    anchor = KNOWN_LLVM_ANCHORS.get(repo_name, {})
    dependency_patch = instance.get("dependency_patch", "")
    dependency_file = instance.get("dependency_update_file", "")
    llvm_dep_type = (
        repo_conf.get("llvm_dep_type")
        or anchor.get("llvm_dep_type", "")
        or ("patch" if dependency_patch else "")
    )
    llvm_dep_path = (
        repo_conf.get("llvm_dep_path") or anchor.get("llvm_dep_path", "") or dependency_file
    )
    local_path = repo_conf.get("local_path", "")

    required = {
        "repo": repo_name,
        "commit_hash": commit_hash,
        "before_commit": parent_commit,
        "old_llvm_commit_or_version": llvm_before,
        "new_llvm_commit_or_version": llvm_after,
        "local_path": local_path,
        "llvm_dep_type": llvm_dep_type,
        "llvm_dep_path": llvm_dep_path,
        "dependency_patch": dependency_patch if llvm_dep_type == "patch" else "not-required",
    }
    missing = [key for key, value in required.items() if not value]
    if missing:
        return {
            "instance_id": instance_id,
            "validation_status": "invalid",
            "qualified": False,
            "validation_error": f"Missing required fields/config: {', '.join(missing)}",
        }
    if llvm_before == llvm_after:
        return {
            "instance_id": instance_id,
            "validation_status": "invalid",
            "qualified": False,
            "validation_error": "LLVM dependency did not change",
        }
    if not os.path.isdir(local_path):
        return {
            "instance_id": instance_id,
            "validation_status": "invalid",
            "qualified": False,
            "validation_error": f"Repository directory not found: {local_path}",
        }

    common = dict(
        repo_name=repo_name,
        repo_path=local_path,
        parent_commit=parent_commit,
        llvm_dep_type=llvm_dep_type,
        llvm_dep_path=llvm_dep_path,
        clean_commands=repo_conf.get("clean_commands", []),
        syncbots_path=syncbots_path,
        build_timeout=build_timeout,
        test_timeout=test_timeout,
        dependency_patch=dependency_patch,
        repo_environment=repo_conf,
    )
    print(f"=== before: {parent_commit[:12]} with LLVM {llvm_before[:12]} ===", flush=True)
    before = run_phase(llvm_value=llvm_before, **common)
    before_healthy = before["build_ok"] is True and before["test_ok"] is True
    if not before_healthy:
        return {
            "instance_id": instance_id,
            "validation_status": "before_failed",
            "qualified": False,
            "before_validation": before,
            "dependency_only_validation": None,
            "failure_type": "",
            "failure_log_available": False,
        }

    print(f"=== dependency-only: {parent_commit[:12]} with LLVM {llvm_after[:12]} ===", flush=True)
    dependency_only = run_phase(
        llvm_value=llvm_after,
        apply_patch_only=llvm_dep_type == "patch",
        **common,
    )
    dependency_broke = (
        dependency_only["build_ok"] is False
        or (
            dependency_only["build_ok"] is True
            and dependency_only["test_ok"] is False
        )
    )
    qualified = before_healthy and dependency_broke
    failure_phase = dependency_only.get("failure_phase", "")
    error = dependency_only.get("error_message", "")
    if qualified:
        validation_status = "qualified"
    elif failure_phase == "prepare":
        validation_status = "dependency_prepare_failed"
    else:
        validation_status = "dependency_update_passed"
    return {
        "instance_id": instance_id,
        "validation_status": validation_status,
        "qualified": qualified,
        "before_validation": before,
        "dependency_only_validation": dependency_only,
        "failure_type": classify_failure(error, failure_phase) if qualified else "",
        "failure_log_available": bool(qualified and error.strip()),
    }


def _append_jsonl(path: str, value: dict) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", encoding="utf-8") as output:
        output.write(json.dumps(value, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate parent commit, then retry it with only LLVM updated."
    )
    parser.add_argument("--data-dir", default="./data")
    parser.add_argument("--results-dir", default="./validation-results")
    parser.add_argument("--config", default=None)
    parser.add_argument("--instance-id", required=True)
    parser.add_argument("--build-timeout", type=int, default=7200)
    parser.add_argument("--test-timeout", type=int, default=3600)
    args = parser.parse_args()

    if not os.path.isdir(args.data_dir):
        print(f"Data directory not found: {args.data_dir}", file=sys.stderr)
        sys.exit(2)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    config_path = args.config or os.path.join(root_dir, "config", "repos.yaml")
    config = load_config(config_path)
    instance = find_instance(os.path.abspath(args.data_dir), args.instance_id)
    if not instance:
        print(f"Instance not found: {args.instance_id}", file=sys.stderr)
        sys.exit(2)

    repo_name = instance.get("repo", "")
    repo_conf = dict(config.get("repos", {}).get(repo_name, {}))
    repo_conf.setdefault("conda_executable", config.get("conda_executable", "conda"))
    result = validate_instance(
        instance,
        repo_conf,
        syncbots_path=config.get("syncbots_path", ""),
        build_timeout=args.build_timeout,
        test_timeout=args.test_timeout,
    )
    result.update({
        "repo": repo_name,
        "before_commit": instance.get("before_commit") or instance.get("parent_commit", ""),
        "old_llvm_commit_or_version": _dependency_value(instance, "before"),
        "new_llvm_commit_or_version": _dependency_value(instance, "after"),
    })
    result["validated_at"] = datetime.now(_CST).isoformat()
    result_path = os.path.join(os.path.abspath(args.results_dir), "validation-results.jsonl")
    _append_jsonl(result_path, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result.get("qualified") else 1)


if __name__ == "__main__":
    main()
