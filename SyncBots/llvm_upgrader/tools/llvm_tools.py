"""LLVM-specific tools for querying upstream versions and analyzing changes.

Used by the ScannerAgent and AnalyzerAgent.
"""

from __future__ import annotations

import logging
import os
import re
from typing import Optional

import requests
from langchain_core.tools import tool

from .git_tools import git_cmd

logger = logging.getLogger(__name__)

GITHUB_API = "https://api.github.com"
LLVM_REPO = "llvm/llvm-project"


def _github_headers() -> dict[str, str]:
    headers = {"Accept": "application/vnd.github.v3+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    return headers


@tool
def query_llvm_latest_release() -> str:
    """Query the latest LLVM release from GitHub API.

    Returns a formatted string with tag name, version, date, and URL.
    """
    try:
        resp = requests.get(
            f"{GITHUB_API}/repos/{LLVM_REPO}/releases/latest",
            headers=_github_headers(),
            timeout=15,
        )
        resp.raise_for_status()
        data = resp.json()
        tag = data.get("tag_name", "unknown")
        version = tag.replace("llvmorg-", "")
        published = data.get("published_at", "unknown")
        url = data.get("html_url", "")
        return f"tag={tag}\nversion={version}\npublished={published}\nurl={url}"
    except Exception as e:
        return f"ERROR: {e}"


@tool
def query_llvm_main_head() -> str:
    """Query the latest commit on LLVM main branch from GitHub API.

    Returns the commit hash, date, and message summary.
    """
    try:
        resp = requests.get(
            f"{GITHUB_API}/repos/{LLVM_REPO}/commits/main",
            headers=_github_headers(),
            timeout=15,
        )
        resp.raise_for_status()
        data = resp.json()
        sha = data.get("sha", "unknown")
        commit = data.get("commit", {})
        author = commit.get("author", {})
        date = author.get("date", "unknown")
        message = commit.get("message", "").split("\n")[0]
        return f"sha={sha}\ndate={date}\nmessage={message}"
    except Exception as e:
        return f"ERROR: {e}"


@tool
def query_llvm_tags(count: int = 5) -> str:
    """Query the most recent LLVM tags from GitHub API."""
    try:
        resp = requests.get(
            f"{GITHUB_API}/repos/{LLVM_REPO}/tags",
            params={"per_page": count},
            headers=_github_headers(),
            timeout=15,
        )
        resp.raise_for_status()
        tags = resp.json()
        lines = []
        for t in tags:
            name = t.get("name", "unknown")
            sha = t.get("commit", {}).get("sha", "unknown")
            lines.append(f"{name} -> {sha[:12]}")
        return "\n".join(lines)
    except Exception as e:
        return f"ERROR: {e}"


@tool
def get_llvm_commit_info(commit_hash: str) -> str:
    """Get information about a specific LLVM commit from GitHub API."""
    try:
        resp = requests.get(
            f"{GITHUB_API}/repos/{LLVM_REPO}/commits/{commit_hash}",
            headers=_github_headers(),
            timeout=15,
        )
        resp.raise_for_status()
        data = resp.json()
        sha = data.get("sha", "unknown")
        commit = data.get("commit", {})
        date = commit.get("author", {}).get("date", "unknown")
        message = commit.get("message", "").split("\n")[0]
        return f"sha={sha}\ndate={date}\nmessage={message}"
    except Exception as e:
        return f"ERROR: {e}"


def resolve_local_llvm_hash(
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    ref: str = "HEAD",
) -> str:
    """Read the current LLVM commit hash from a local repository.

    Supports two dependency types:
      - submodule: reads the gitlink object
      - hash_file: reads the hash from a text file
    """
    if llvm_dep_type == "submodule":
        rc, out, err = git_cmd(f"ls-tree {ref} {llvm_dep_path}", repo_path)
        if rc != 0:
            return ""
        parts = out.strip().split()
        if len(parts) >= 3:
            h = parts[2]
            if re.fullmatch(r"[0-9a-f]{40}", h):
                return h
        return ""

    if llvm_dep_type == "hash_file":
        fpath = os.path.join(repo_path, llvm_dep_path)
        if not os.path.isfile(fpath):
            rc, out, err = git_cmd(f"show {ref}:{llvm_dep_path}", repo_path)
            if rc != 0:
                return ""
            content = out
        else:
            try:
                with open(fpath) as f:
                    content = f.read()
            except Exception:
                return ""

        m = re.search(r"\b[0-9a-f]{40}\b", content)
        if m:
            return m.group(0)
        m = re.search(r"\b[0-9a-f]{12,39}\b", content)
        return m.group(0) if m else ""

    return ""


def classify_upgrade(from_hash: str, to_hash: str, llvm_repo_path: Optional[str] = None) -> str:
    """Classify the upgrade type between two LLVM commits.

    If a local llvm-project repo is available, uses git log to count commits.
    Otherwise returns 'unknown'.
    """
    if from_hash == to_hash:
        return "sync"

    if not llvm_repo_path or not os.path.isdir(llvm_repo_path):
        return "unknown"

    rc, out, _ = git_cmd(
        f"rev-list --count {from_hash}..{to_hash}", llvm_repo_path, timeout=30
    )
    if rc != 0:
        return "unknown"

    try:
        count = int(out.strip())
    except ValueError:
        return "unknown"

    if count == 0:
        return "sync"
    if count < 50:
        return "patch"
    if count < 500:
        return "minor"
    return "major"
