#!/usr/bin/env python3
"""Read-only safety and LLVM-anchor checks for a downstream upgrade."""

from __future__ import annotations

import argparse
import configparser
import json
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

HASH_PATHS = (
    "build_tools/llvm_version.txt",
    "cmake/llvm-hash.txt",
    "cmake/llvm_hash.txt",
    "llvm_version.txt",
    "llvm-hash.txt",
)


@dataclass
class Check:
    level: str
    code: str
    message: str


def run(argv: list[str], cwd: Path | None = None) -> tuple[int, str, str]:
    try:
        result = subprocess.run(
            argv,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=20,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except (OSError, subprocess.SubprocessError) as exc:
        return -1, "", str(exc)


def add(checks: list[Check], level: str, code: str, message: str) -> None:
    checks.append(Check(level, code, message))


def check_git(repo: Path, base_ref: str | None, checks: list[Check]) -> bool:
    rc, output, error = run(["git", "rev-parse", "--is-inside-work-tree"], repo)
    if rc or output != "true":
        add(checks, "BLOCK", "git", error or "Not a Git worktree")
        return False

    rc, output, error = run(
        ["git", "status", "--porcelain=v1", "--untracked-files=all"], repo
    )
    if rc:
        add(checks, "BLOCK", "status", error)
    elif output:
        add(checks, "BLOCK", "dirty", ", ".join(output.splitlines()[:8]))
    else:
        add(checks, "OK", "clean", "Index and worktree are clean")

    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "rebase-merge", "rebase-apply"):
        rc, raw_path, _ = run(["git", "rev-parse", "--git-path", marker], repo)
        if rc or not raw_path:
            continue
        marker_path = Path(raw_path)
        if not marker_path.is_absolute():
            marker_path = repo / marker_path
        if marker_path.exists():
            add(checks, "BLOCK", "git_operation", marker)

    if base_ref:
        rc, _, error = run(
            ["git", "rev-parse", "--verify", f"{base_ref}^{{commit}}"], repo
        )
        add(checks, "BLOCK" if rc else "OK", "base_ref", error or base_ref)
    return True


def submodule_candidates(repo: Path) -> list[str]:
    gitmodules = repo / ".gitmodules"
    if not gitmodules.is_file():
        return []
    parser = configparser.ConfigParser()
    try:
        parser.read(gitmodules, encoding="utf-8")
    except (OSError, configparser.Error):
        return []

    candidates: list[str] = []
    for section in parser.sections():
        path = parser.get(section, "path", fallback="").strip()
        url = parser.get(section, "url", fallback="").lower()
        identity = f"{section} {path.lower()} {url}"
        if path and ("llvm-project" in identity or path.lower().rstrip("/") == "llvm"):
            candidates.append(path)
    return candidates


def discover_anchor(repo: Path, checks: list[Check]) -> tuple[str, str] | None:
    submodules = submodule_candidates(repo)
    hash_files = [path for path in HASH_PATHS if (repo / path).is_file()]
    candidates = [("submodule", path) for path in submodules]
    candidates.extend(("hash_file", path) for path in hash_files)
    if len(candidates) == 1:
        return candidates[0]
    if not candidates:
        add(checks, "BLOCK", "anchor", "No LLVM submodule or known hash file found")
    else:
        add(checks, "BLOCK", "anchor", f"Ambiguous LLVM anchors: {candidates}")
    return None


def check_anchor(repo: Path, checks: list[Check]) -> None:
    discovered = discover_anchor(repo, checks)
    if discovered is None:
        return
    dep_type, dep_path = discovered
    anchor = repo / dep_path
    add(checks, "OK", "anchor", f"{dep_type}: {dep_path}")

    if dep_type == "hash_file":
        value = anchor.read_text(encoding="utf-8").strip()
        valid = bool(re.fullmatch(r"[0-9a-fA-F]{7,40}", value))
        add(
            checks,
            "OK" if valid else "BLOCK",
            "anchor_hash",
            value if valid else "Hash file does not contain one revision",
        )
        return

    rc, checked_out, error = run(["git", "-C", str(anchor), "rev-parse", "HEAD"])
    if rc:
        add(checks, "BLOCK", "submodule", error or "Checkout unavailable")
        return
    rc, tree, error = run(["git", "ls-tree", "HEAD", "--", dep_path], repo)
    fields = tree.split()
    committed = fields[2] if not rc and len(fields) >= 3 else ""
    if not committed:
        add(checks, "BLOCK", "gitlink", error or "Missing committed gitlink")
    elif committed != checked_out:
        add(checks, "BLOCK", "gitlink", f"HEAD={committed}, checkout={checked_out}")
    else:
        add(checks, "OK", "gitlink", committed)

    rc, upstream, _ = run(["git", "remote", "get-url", "origin"], anchor)
    add(
        checks,
        "WARN" if rc else "OK",
        "llvm_upstream",
        "Resolve from build or CI metadata" if rc else upstream,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only LLVM upgrade preflight")
    parser.add_argument("--repo", required=True)
    parser.add_argument("--target-llvm")
    parser.add_argument("--base-ref")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    checks: list[Check] = []
    repo = Path(args.repo).expanduser().resolve()
    if not shutil.which("git"):
        add(checks, "BLOCK", "git", "Missing from PATH")
    elif not repo.is_dir():
        add(checks, "BLOCK", "repo", f"Missing directory: {repo}")
    elif check_git(repo, args.base_ref, checks):
        check_anchor(repo, checks)

    if args.target_llvm:
        valid = bool(re.fullmatch(r"[0-9a-fA-F]{40}", args.target_llvm))
        add(
            checks,
            "OK" if valid else "WARN",
            "target",
            "Full hash" if valid else "Resolve the requested revision upstream",
        )
    else:
        add(checks, "WARN", "target", "Resolve the configured upstream branch tip")

    blockers = sum(item.level == "BLOCK" for item in checks)
    warnings = sum(item.level == "WARN" for item in checks)
    payload = {
        "ready": not blockers and not warnings,
        "blockers": blockers,
        "warnings": warnings,
        "checks": [asdict(item) for item in checks],
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for item in checks:
            print(f"[{item.level}] {item.code}: {item.message}")
        print(f"Summary: {blockers} blocker(s), {warnings} warning(s).")
    return 2 if blockers else (1 if warnings else 0)


if __name__ == "__main__":
    sys.exit(main())
