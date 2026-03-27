"""BuilderAgent: executes build and test commands, parses results.

This agent is purely deterministic (no LLM) -- it runs commands and
parses output to produce structured build/test results.
"""

from __future__ import annotations

import logging
import subprocess
import time
from typing import Any

from langchain_core.messages import AIMessage

from ..state import BuildResult, RepoInfo, UpgradeState
from ..tools.build_tools import classify_error, parse_build_result, run_build, run_clean, run_tests

logger = logging.getLogger(__name__)


def _capture_working_diff(repo_path: str, max_chars: int = 4000) -> str:
    """Capture the current working-tree diff (staged + unstaged) as a compact summary."""
    try:
        result = subprocess.run(
            ["git", "diff", "HEAD", "--stat"],
            cwd=repo_path, capture_output=True, text=True, timeout=30,
        )
        stat = result.stdout.strip()
        result2 = subprocess.run(
            ["git", "diff", "HEAD", "--no-color", "-U2"],
            cwd=repo_path, capture_output=True, text=True, timeout=60,
        )
        diff = result2.stdout.strip()
        if len(diff) > max_chars:
            diff = diff[:max_chars] + f"\n... (truncated, {len(result2.stdout)} chars total)"
        return f"{stat}\n\n{diff}" if stat else "(no changes)"
    except Exception as e:
        return f"(failed to capture diff: {e})"


def run_build_and_test(state: UpgradeState) -> dict[str, Any]:
    """Execute build and test commands for the current repository.

    Returns updated state with build/test results and error_log for the
    CoderAgent if fixes are needed.
    """
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    idx = state["current_repo_idx"]
    repo = repos[idx]
    iteration = state.get("iteration", 0)

    logger.info(f"BuilderAgent: building {repo.repo_name} (iteration {iteration})")

    if iteration == 0 and repo.clean_commands:
        logger.info(f"BuilderAgent: cleaning build artifacts for {repo.repo_name}")
        run_clean.invoke({
            "repo_path": repo.local_path,
            "clean_commands": repo.clean_commands,
            "env": repo.env,
        })

    build_result = _do_build(repo)

    existing_build = state.get("build_results", {})
    existing_test = state.get("test_results", {})
    fix_history = list(state.get("fix_history", []))

    # Capture the diff that Coder applied this iteration
    current_diff = _capture_working_diff(repo.local_path)

    if not build_result.success:
        repo.status = "build_fail"
        repos[idx] = repo
        existing_build[repo.repo_name] = build_result.to_dict()
        error_type = classify_error(build_result.error_summary)

        fix_history.append({
            "iteration": iteration,
            "diff": current_diff,
            "error_log": build_result.error_summary[:3000],
            "error_type": error_type,
            "phase": "build",
        })

        return {
            "repos": [r.to_dict() for r in repos],
            "build_results": existing_build,
            "error_log": build_result.error_summary,
            "error_type": error_type,
            "fix_history": fix_history,
            "messages": [
                AIMessage(
                    content=f"[BuilderAgent] Build FAILED for {repo.repo_name} "
                    f"(iteration {iteration}). Error type: {error_type}\n\n"
                    f"## Error Summary\n{build_result.error_summary[:3000]}"
                )
            ],
        }

    repo.status = "build_ok"
    existing_build[repo.repo_name] = build_result.to_dict()
    logger.info(f"BuilderAgent: build OK for {repo.repo_name}")

    test_result = _do_test(repo)
    existing_test[repo.repo_name] = test_result.to_dict()

    if not test_result.success:
        repo.status = "test_fail"
        repos[idx] = repo
        error_type = classify_error(test_result.error_summary)

        fix_history.append({
            "iteration": iteration,
            "diff": current_diff,
            "error_log": test_result.error_summary[:3000],
            "error_type": error_type,
            "phase": "test",
        })

        return {
            "repos": [r.to_dict() for r in repos],
            "build_results": existing_build,
            "test_results": existing_test,
            "error_log": test_result.error_summary,
            "error_type": error_type,
            "fix_history": fix_history,
            "messages": [
                AIMessage(
                    content=f"[BuilderAgent] Tests FAILED for {repo.repo_name} "
                    f"(iteration {iteration}). Error type: {error_type}\n\n"
                    f"## Error Summary\n{test_result.error_summary[:3000]}"
                )
            ],
        }

    repo.status = "pass"
    repos[idx] = repo
    logger.info(f"BuilderAgent: tests OK for {repo.repo_name}")

    return {
        "repos": [r.to_dict() for r in repos],
        "build_results": existing_build,
        "test_results": existing_test,
        "error_log": "",
        "error_type": "",
        "fix_history": fix_history,
        "messages": [
            AIMessage(
                content=f"[BuilderAgent] Build and tests PASSED for {repo.repo_name} "
                f"(iteration {iteration})."
            )
        ],
    }


def _do_build(repo: RepoInfo) -> BuildResult:
    """Execute build commands for a repo."""
    if not repo.build_commands:
        return BuildResult(success=True, phase="build")

    start = time.time()
    raw = run_build.invoke({
        "repo_path": repo.local_path,
        "build_commands": repo.build_commands,
        "env": repo.env,
        "timeout": repo.timeout_build,
    })
    elapsed = time.time() - start

    success, error_summary, full_log = parse_build_result(raw)
    return BuildResult(
        success=success,
        phase="build",
        return_code=0 if success else 1,
        error_summary=error_summary,
        full_log=full_log,
        duration_sec=elapsed,
    )


def _do_test(repo: RepoInfo) -> BuildResult:
    """Execute test commands for a repo."""
    if not repo.test_commands:
        return BuildResult(success=True, phase="test")

    start = time.time()
    raw = run_tests.invoke({
        "repo_path": repo.local_path,
        "test_commands": repo.test_commands,
        "env": repo.env,
        "timeout": repo.timeout_test,
    })
    elapsed = time.time() - start

    success, error_summary, full_log = parse_build_result(raw)
    return BuildResult(
        success=success,
        phase="test",
        return_code=0 if success else 1,
        error_summary=error_summary,
        full_log=full_log,
        duration_sec=elapsed,
    )
