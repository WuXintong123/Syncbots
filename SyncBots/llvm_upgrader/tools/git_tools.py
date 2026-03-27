"""Git operations for the LLVM upgrade pipeline.

Provides LangChain-compatible tools for git checkout, submodule update,
diff extraction, and repository state management.
"""

from __future__ import annotations

import logging
import os
import re
import subprocess
import threading
import time
from typing import Optional

from langchain_core.tools import tool

logger = logging.getLogger(__name__)


def run_cmd(
    cmd: str,
    cwd: str,
    timeout: int = 300,
    env: Optional[dict[str, str]] = None,
    stream: bool = False,
) -> tuple[int, str, str]:
    """Execute a shell command, returning (returncode, stdout, stderr).

    When *stream* is True the command's stdout/stderr are printed to the
    logger in real-time so that long-running builds produce visible progress.
    The full output is still captured and returned.
    """
    run_env = os.environ.copy()
    if env:
        run_env.update(env)

    if not stream:
        try:
            result = subprocess.run(
                cmd,
                shell=True,
                executable="/bin/bash",
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=timeout,
                encoding="utf-8",
                errors="replace",
                env=run_env,
            )
            return result.returncode, result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return -1, "", f"Command timed out after {timeout}s: {cmd}"
        except Exception as e:
            return -1, "", str(e)

    return _run_cmd_streaming(cmd, cwd, timeout, run_env)


def _run_cmd_streaming(
    cmd: str,
    cwd: str,
    timeout: int,
    run_env: dict[str, str],
) -> tuple[int, str, str]:
    """Run a command with real-time line-by-line output to the logger."""
    stdout_lines: list[str] = []
    stderr_lines: list[str] = []

    try:
        proc = subprocess.Popen(
            cmd,
            shell=True,
            executable="/bin/bash",
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=run_env,
        )
    except Exception as e:
        return -1, "", str(e)

    def _reader(pipe, dest: list[str], prefix: str) -> None:
        try:
            for line in iter(pipe.readline, ""):
                stripped = line.rstrip("\n")
                dest.append(line)
                logger.info(f"    {prefix}| {stripped}")
            pipe.close()
        except Exception:
            pass

    t_out = threading.Thread(target=_reader, args=(proc.stdout, stdout_lines, "out"), daemon=True)
    t_err = threading.Thread(target=_reader, args=(proc.stderr, stderr_lines, "err"), daemon=True)
    t_out.start()
    t_err.start()

    deadline = time.monotonic() + timeout
    while proc.poll() is None:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            proc.kill()
            t_out.join(timeout=5)
            t_err.join(timeout=5)
            return -1, "".join(stdout_lines), f"Command timed out after {timeout}s: {cmd}"
        t_out.join(timeout=min(remaining, 1.0))

    t_out.join(timeout=10)
    t_err.join(timeout=10)

    return proc.returncode, "".join(stdout_lines), "".join(stderr_lines)


def git_cmd(args: str, cwd: str, timeout: int = 300) -> tuple[int, str, str]:
    """Run a git command in the given directory."""
    return run_cmd(f"git {args}", cwd, timeout=timeout)


@tool
def git_get_current_hash(repo_path: str, ref: str = "HEAD") -> str:
    """Get the full commit hash for a git ref in the given repository."""
    rc, out, err = git_cmd(f"rev-parse {ref}", repo_path)
    if rc != 0:
        return f"ERROR: {err.strip()}"
    return out.strip()


@tool
def git_get_submodule_hash(repo_path: str, submodule_path: str, ref: str = "HEAD") -> str:
    """Get the commit hash that a submodule points to at a given ref."""
    rc, out, err = git_cmd(f"ls-tree {ref} {submodule_path}", repo_path)
    if rc != 0:
        return f"ERROR: {err.strip()}"
    parts = out.strip().split()
    if len(parts) >= 3:
        h = parts[2]
        if re.fullmatch(r"[0-9a-f]{40}", h):
            return h
    return "ERROR: could not parse submodule hash"


@tool
def git_checkout(repo_path: str, ref: str) -> str:
    """Checkout a specific ref (branch, tag, or commit) in the repository."""
    rc, out, err = git_cmd(f"checkout {ref}", repo_path)
    if rc != 0:
        return f"ERROR: checkout failed: {err[:500]}"
    return f"OK: checked out {ref}"


@tool
def git_submodule_update(repo_path: str, submodule_path: str, target_hash: str) -> str:
    """Update a git submodule to point to a specific commit hash.

    This enters the submodule directory, fetches the target, checks it out,
    then stages the submodule pointer change in the parent repo.
    """
    sub_abs = os.path.join(repo_path, submodule_path)
    if not os.path.isdir(sub_abs):
        return f"ERROR: submodule path does not exist: {sub_abs}"

    rc, _, err = git_cmd("fetch origin", sub_abs, timeout=600)
    if rc != 0:
        rc2, _, err2 = git_cmd(f"fetch origin {target_hash}", sub_abs, timeout=600)
        if rc2 != 0:
            return f"ERROR: fetch failed: {err[:300]} / {err2[:300]}"

    rc, _, err = git_cmd(f"checkout {target_hash}", sub_abs)
    if rc != 0:
        return f"ERROR: checkout {target_hash[:12]} in submodule failed: {err[:500]}"

    rc, _, err = git_cmd(f"add {submodule_path}", repo_path)
    if rc != 0:
        return f"WARNING: git add submodule failed: {err[:300]}"

    return f"OK: submodule {submodule_path} updated to {target_hash[:12]}"


@tool
def git_diff_stat(repo_path: str, from_ref: str, to_ref: str) -> str:
    """Get a diffstat summary between two commits in a repository."""
    rc, out, err = git_cmd(f"diff --stat {from_ref}..{to_ref}", repo_path, timeout=120)
    if rc != 0:
        return f"ERROR: {err[:500]}"
    return out[:5000]


@tool
def git_diff_files(repo_path: str, from_ref: str, to_ref: str, path_filter: str = "") -> str:
    """Get the list of changed files between two commits, optionally filtered by path."""
    filter_arg = f"-- {path_filter}" if path_filter else ""
    rc, out, err = git_cmd(
        f"diff --name-only {from_ref}..{to_ref} {filter_arg}", repo_path, timeout=120
    )
    if rc != 0:
        return f"ERROR: {err[:500]}"
    return out[:5000]


@tool
def git_diff_content(
    repo_path: str, from_ref: str, to_ref: str, path_filter: str = "", max_lines: int = 500
) -> str:
    """Get the actual diff content between two commits for specific paths.

    Use path_filter to focus on specific directories (e.g., 'mlir/include').
    Output is truncated to max_lines to avoid overwhelming context.
    """
    filter_arg = f"-- {path_filter}" if path_filter else ""
    rc, out, err = git_cmd(
        f"diff -U3 {from_ref}..{to_ref} {filter_arg}", repo_path, timeout=120
    )
    if rc != 0:
        return f"ERROR: {err[:500]}"
    lines = out.splitlines()
    if len(lines) > max_lines:
        return "\n".join(lines[:max_lines]) + f"\n... (truncated, {len(lines)} total lines)"
    return out


@tool
def git_log_oneline(repo_path: str, from_ref: str, to_ref: str, max_count: int = 50, path_filter: str = "") -> str:
    """Get one-line commit log between two refs, optionally filtered by path."""
    filter_arg = f"-- {path_filter}" if path_filter else ""
    rc, out, err = git_cmd(
        f"log --oneline --no-merges -n {max_count} {from_ref}..{to_ref} {filter_arg}",
        repo_path,
        timeout=60,
    )
    if rc != 0:
        return f"ERROR: {err[:500]}"
    return out[:5000]


@tool
def git_stash_save(repo_path: str) -> str:
    """Stash any uncommitted changes including untracked files."""
    rc, out, err = git_cmd("stash --include-untracked", repo_path)
    if rc != 0:
        return f"ERROR: {err[:300]}"
    return out.strip()


@tool
def git_stash_pop(repo_path: str) -> str:
    """Pop the most recent stash."""
    rc, out, err = git_cmd("stash pop", repo_path)
    if rc != 0:
        return f"WARNING: {err[:300]}"
    return out.strip()


@tool
def git_status(repo_path: str) -> str:
    """Get the current git status (porcelain format) of the repository."""
    rc, out, err = git_cmd("status --porcelain", repo_path)
    if rc != 0:
        return f"ERROR: {err[:300]}"
    return out[:3000] if out else "(clean working tree)"


def recover_repo_state(repo_path: str) -> None:
    """Best-effort recovery of git state (abort merges/rebases, clean conflicts)."""
    for abort_cmd in ["merge --abort", "rebase --abort", "cherry-pick --abort"]:
        git_cmd(abort_cmd, repo_path)

    rc, out, _ = git_cmd("status --porcelain", repo_path)
    if rc != 0:
        return

    has_unmerged = any(
        len(line) >= 2 and ("U" in line[:2]) for line in out.splitlines()
    )
    if has_unmerged:
        logger.warning("Detected unmerged index, auto-cleaning")
        git_cmd("reset --hard HEAD", repo_path)
        git_cmd("clean -fd", repo_path)
