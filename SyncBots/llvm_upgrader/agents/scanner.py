"""ScannerAgent: scans repos for LLVM version anchors and queries upstream."""

from __future__ import annotations

import json
import logging
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage

from ..prompts.scanner import SCANNER_SYSTEM_PROMPT
from ..state import RepoInfo, UpgradeState
from ..tools.git_tools import git_cmd
from ..tools.llvm_tools import (
    classify_upgrade,
    query_llvm_latest_release,
    query_llvm_main_head,
    query_llvm_tags,
    resolve_local_llvm_hash,
)

logger = logging.getLogger(__name__)


def _parse_kv(text: str) -> dict[str, str]:
    """Parse key=value lines into a dict."""
    result = {}
    for line in text.strip().splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            result[k.strip()] = v.strip()
    return result


def scan_repos(state: UpgradeState) -> dict[str, Any]:
    """Scan all repos for current LLVM versions and determine upgrade targets.

    This is a deterministic node (no LLM needed) -- it directly uses tools
    to read local anchors and query upstream.
    """
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    target_hash = state.get("target_llvm_hash", "")
    target_version = state.get("target_llvm_version", "")

    if not target_hash:
        target_hash, target_version = _resolve_target(target_hash, target_version)

    llvm_repo_path = _find_llvm_repo(repos)

    updated_repos = []
    for repo in repos:
        if repo.base_ref:
            logger.info(f"  Checking out {repo.repo_name} to base ref: {repo.base_ref}")
            logger.info(f"  Resetting working tree before checkout...")
            git_cmd("reset --hard HEAD", repo.local_path)
            if repo.llvm_dep_type == "submodule":
                git_cmd(f"checkout HEAD -- {repo.llvm_dep_path}", repo.local_path)
            git_cmd("clean -fd", repo.local_path)

            rc, _, err = git_cmd(f"fetch origin {repo.base_ref}", repo.local_path, timeout=600)
            if rc != 0:
                logger.warning(f"  fetch specific ref failed, trying full fetch...")
                git_cmd("fetch origin", repo.local_path, timeout=600)
            rc, _, err = git_cmd(f"checkout {repo.base_ref}", repo.local_path)
            if rc != 0:
                logger.error(f"  Failed to checkout {repo.repo_name} to {repo.base_ref}: {err.strip()}")
                repo.status = "skipped"
                updated_repos.append(repo)
                continue

            _sync_llvm_dep(repo)

        if repo.base_llvm:
            repo.current_llvm_hash = repo.base_llvm
            logger.info(f"  Using explicit base LLVM: {repo.base_llvm[:12]}")
        else:
            repo.current_llvm_hash = resolve_local_llvm_hash(
                repo.local_path, repo.llvm_dep_type, repo.llvm_dep_path
            )
        repo.target_llvm_hash = target_hash

        if repo.current_llvm_hash and target_hash:
            repo.upgrade_type = classify_upgrade(repo.current_llvm_hash, target_hash, llvm_repo_path)
        else:
            repo.upgrade_type = "unknown"

        if not repo.current_llvm_hash:
            repo.status = "skipped"
            logger.warning(f"Could not read LLVM anchor for {repo.repo_name}, skipping")
        else:
            repo.status = "pending"

        logger.info(
            f"  {repo.repo_name}: {repo.current_llvm_hash[:12] if repo.current_llvm_hash else '?'} "
            f"-> {target_hash[:12] if target_hash else '?'} ({repo.upgrade_type}) [{repo.status}]"
        )
        updated_repos.append(repo)

    scan_summary = _build_summary(updated_repos, target_hash, target_version)

    return {
        "repos": [r.to_dict() for r in updated_repos],
        "target_llvm_hash": target_hash,
        "target_llvm_version": target_version,
        "messages": [AIMessage(content=f"[ScannerAgent] Scan complete.\n\n{scan_summary}")],
    }


def _sync_llvm_dep(repo: RepoInfo) -> None:
    """Sync the LLVM dependency to the version recorded in (or specified for) the repo.

    For submodule repos: run git submodule update to checkout the recorded LLVM commit.
    For hash_file repos with base_llvm: write the base_llvm hash into the hash file.
    """
    import os

    llvm_hash = repo.base_llvm  # explicit override takes priority

    if repo.llvm_dep_type == "submodule":
        sub_abs = os.path.join(repo.local_path, repo.llvm_dep_path)
        logger.info(f"  Syncing LLVM submodule at {repo.llvm_dep_path}")
        git_cmd("submodule sync", repo.local_path, timeout=60)
        rc, _, err = git_cmd(
            f"submodule update --init {repo.llvm_dep_path}",
            repo.local_path,
            timeout=600,
        )
        if rc != 0:
            logger.warning(f"  submodule update failed, trying fetch in submodule...")
            if os.path.isdir(sub_abs):
                git_cmd("fetch origin", sub_abs, timeout=600)
                git_cmd(
                    f"submodule update --init {repo.llvm_dep_path}",
                    repo.local_path,
                    timeout=600,
                )

        if llvm_hash:
            logger.info(f"  Overriding LLVM submodule to explicit base_llvm: {llvm_hash[:12]}")
            if os.path.isdir(sub_abs):
                git_cmd(f"fetch origin {llvm_hash}", sub_abs, timeout=600)
                rc, _, err = git_cmd(f"checkout {llvm_hash}", sub_abs)
                if rc != 0:
                    logger.warning(f"  checkout base_llvm in submodule failed: {err.strip()}")

    elif repo.llvm_dep_type == "hash_file" and llvm_hash:
        hash_file = os.path.join(repo.local_path, repo.llvm_dep_path)
        logger.info(f"  Writing base_llvm {llvm_hash[:12]} to {repo.llvm_dep_path}")
        try:
            with open(hash_file, "w") as f:
                f.write(llvm_hash + "\n")
        except OSError as e:
            logger.warning(f"  Failed to write hash file: {e}")


def _resolve_target(target_hash: str, target_version: str) -> tuple[str, str]:
    """Resolve the target LLVM hash if not explicitly provided."""
    if target_hash:
        return target_hash, target_version

    logger.info("No target hash specified, querying LLVM upstream...")

    main_info = query_llvm_main_head.invoke({})
    kv = _parse_kv(main_info)
    if "sha" in kv and not kv["sha"].startswith("ERROR"):
        target_hash = kv["sha"]
        logger.info(f"Using LLVM main HEAD: {target_hash[:12]}")

    release_info = query_llvm_latest_release.invoke({})
    kv_rel = _parse_kv(release_info)
    if "version" in kv_rel:
        target_version = kv_rel["version"]

    return target_hash, target_version


def _find_llvm_repo(repos: list[RepoInfo]) -> str | None:
    """Try to find a local llvm-project checkout for commit comparison."""
    import os

    candidates = [
        os.path.expanduser("~/llvm-project"),
        "/home/wuxintong/llvm-project",
    ]
    for repo in repos:
        if repo.llvm_dep_type == "submodule":
            sub_path = os.path.join(repo.local_path, repo.llvm_dep_path)
            candidates.append(sub_path)

    for path in candidates:
        if os.path.isdir(os.path.join(path, ".git")) or os.path.isdir(
            os.path.join(path, "mlir")
        ):
            return path
    return None


def _build_summary(repos: list[RepoInfo], target_hash: str, target_version: str) -> str:
    """Build a human-readable scan summary."""
    lines = [
        f"## Scan Summary",
        f"Target LLVM: {target_version or 'N/A'} ({target_hash[:12] if target_hash else '?'})",
        "",
        "| Repo | Current | Target | Type | Status |",
        "|------|---------|--------|------|--------|",
    ]
    for r in repos:
        cur = r.current_llvm_hash[:12] if r.current_llvm_hash else "?"
        tgt = r.target_llvm_hash[:12] if r.target_llvm_hash else "?"
        lines.append(f"| {r.repo_name} | {cur} | {tgt} | {r.upgrade_type} | {r.status} |")

    pending = sum(1 for r in repos if r.status == "pending")
    lines.append(f"\n{pending} repo(s) need upgrading.")
    return "\n".join(lines)
