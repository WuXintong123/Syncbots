#!/usr/bin/env python3
"""
Step 1：扫描仓库所有提交，将"疑似 LLVM 升级"的提交原始数据保存为 .jsonl 文件。

支持两种模式：
  --mode github  使用 GitHub REST API（需 --repo owner/name，可选 --token）
  --mode local   使用本地 git 仓库（需 --repo-path /path/to/repo）

输出：每行一个 JSON 对象，包含提交的元数据和 diff 文本。
"""

from __future__ import annotations

import argparse
import json
import logging
import os
from typing import Optional

from llvm_upgrade_collector.utils import (
    GitHubRepo,
    detect_llvm_upgrade,
    local_get_all_commits,
    local_get_diff,
    local_get_repo_name,
)

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────────────────────────────────────
# GitHub 模式
# ──────────────────────────────────────────────────────────────────────────────


def collect_github(
    repo_name: str,
    output: str,
    token: Optional[str] = None,
    branch: str = "HEAD",
    since: Optional[str] = None,
    until: Optional[str] = None,
    max_commits: Optional[int] = None,
    diff_filter: bool = True,
) -> int:
    """
    通过 GitHub API 收集疑似 LLVM 升级的提交，写入 output 文件。

    Args:
        repo_name: "owner/repo" 格式
        output: 输出 .jsonl 文件路径
        token: GitHub token
        branch: 从哪个分支/SHA 开始遍历
        since: ISO 8601 起始时间
        until: ISO 8601 截止时间
        max_commits: 最多扫描多少条提交（None = 全部）
        diff_filter: 兼容旧调用保留；筛选始终要求 LLVM 依赖变更和其他文件修改
    Returns:
        写入的记录数量
    """
    owner, name = repo_name.split("/", 1)
    repo = GitHubRepo(owner, name, token=token)

    # 读取已完成的 SHA，支持断点续传
    seen_shas: set[str] = set()
    if os.path.exists(output):
        with open(output) as f:
            for line in f:
                obj = json.loads(line)
                seen_shas.add(obj.get("sha", ""))
        logger.info(f"断点续传：跳过已记录的 {len(seen_shas)} 条提交")

    written = 0
    scanned = 0
    write_mode = "a" if os.path.exists(output) else "w"

    with open(output, write_mode) as fout:
        for raw_commit in repo.get_all_commits(
            branch=branch, since=since, until=until, max_commits=max_commits
        ):
            sha = raw_commit["sha"]
            scanned += 1

            if sha in seen_shas:
                continue

            message = (
                raw_commit.get("commit", {}).get("message", "") or ""
            )

            # 提交名称不参与判断；必须读取 diff 检查真实的 LLVM 依赖变更。
            diff = repo.get_commit_diff(sha)

            is_upgrade, reasons = detect_llvm_upgrade(message, diff)
            if not is_upgrade:
                continue

            commit_info = raw_commit.get("commit", {})
            author_info = commit_info.get("author", {})

            record = {
                "sha": sha,
                "parent_sha": (
                    raw_commit["parents"][0]["sha"]
                    if raw_commit.get("parents")
                    else ""
                ),
                "repo": repo_name,
                "author_name": author_info.get("name", ""),
                "author_email": author_info.get("email", ""),
                "created_at": author_info.get("date", ""),
                "message": message,
                "diff": diff,
                "match_reasons": reasons,
                "html_url": raw_commit.get("html_url", ""),
            }

            print(json.dumps(record, ensure_ascii=False), file=fout, flush=True)
            written += 1
            logger.info(
                f"[{repo_name}] 发现 LLVM 升级提交 #{written}: {sha[:8]} "
                f"({reasons}) - {message.splitlines()[0][:80]}"
            )

    logger.info(
        f"[{repo_name}] 扫描完成：共检查 {scanned} 条提交，"
        f"写入 {written} 条疑似 LLVM 升级提交 → {output}"
    )
    return written


# ──────────────────────────────────────────────────────────────────────────────
# 本地 Git 模式
# ──────────────────────────────────────────────────────────────────────────────


def collect_local(
    repo_path: str,
    output: str,
    branch: str = "HEAD",
    since: Optional[str] = None,
    until: Optional[str] = None,
    max_commits: Optional[int] = None,
) -> int:
    """
    扫描本地 git 仓库，将疑似 LLVM 升级的提交写入 output 文件。

    Args:
        repo_path: 本地仓库路径
        output: 输出 .jsonl 文件路径
        branch: 从哪个分支/SHA 开始遍历
        since: 时间过滤（git --after 格式，如 "2022-01-01"）
        until: 时间过滤（git --before 格式）
        max_commits: 最多扫描多少条提交
    Returns:
        写入的记录数量
    """
    repo_name = local_get_repo_name(repo_path)

    seen_shas: set[str] = set()
    if os.path.exists(output):
        with open(output) as f:
            for line in f:
                obj = json.loads(line)
                seen_shas.add(obj.get("sha", ""))
        logger.info(f"断点续传：跳过已记录的 {len(seen_shas)} 条提交")

    written = 0
    scanned = 0
    write_mode = "a" if os.path.exists(output) else "w"

    with open(output, write_mode) as fout:
        for commit in local_get_all_commits(
            repo_path,
            branch=branch,
            since=since,
            until=until,
            max_commits=max_commits,
        ):
            sha = commit["sha"]
            scanned += 1

            if sha in seen_shas:
                continue

            message = commit["message"]

            # 获取 diff
            try:
                diff = local_get_diff(repo_path, sha, commit["parent_sha"])
            except RuntimeError as e:
                logger.warning(f"获取 diff 失败 {sha[:8]}: {e}")
                diff = ""

            is_upgrade, reasons = detect_llvm_upgrade(message, diff)
            if not is_upgrade:
                continue

            record = {
                "sha": sha,
                "parent_sha": commit["parent_sha"],
                "repo": repo_name,
                "author_name": commit["author_name"],
                "author_email": commit["author_email"],
                "created_at": commit["created_at"],
                "message": message,
                "diff": diff,
                "match_reasons": reasons,
                "html_url": "",
            }

            print(json.dumps(record, ensure_ascii=False), file=fout, flush=True)
            written += 1
            logger.info(
                f"[{repo_name}] 发现 LLVM 升级提交 #{written}: {sha[:8]} "
                f"({reasons}) - {message.splitlines()[0][:80]}"
            )

    logger.info(
        f"[{repo_name}] 扫描完成：共检查 {scanned} 条提交，"
        f"写入 {written} 条疑似 LLVM 升级提交 → {output}"
    )
    return written


# ──────────────────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────────────────


def main(
    mode: str,
    output: str,
    repo: Optional[str] = None,
    repo_path: Optional[str] = None,
    token: Optional[str] = None,
    branch: str = "HEAD",
    since: Optional[str] = None,
    until: Optional[str] = None,
    max_commits: Optional[int] = None,
    diff_filter: bool = True,
):
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)

    if mode == "github":
        if not repo:
            raise ValueError("--mode github 需要 --repo owner/name")
        token = token or os.environ.get("GITHUB_TOKEN")
        collect_github(
            repo_name=repo,
            output=output,
            token=token,
            branch=branch,
            since=since,
            until=until,
            max_commits=max_commits,
            diff_filter=diff_filter,
        )
    elif mode == "local":
        if not repo_path:
            raise ValueError("--mode local 需要 --repo-path /path/to/repo")
        collect_local(
            repo_path=repo_path,
            output=output,
            branch=branch,
            since=since,
            until=until,
            max_commits=max_commits,
        )
    else:
        raise ValueError(f"未知模式：{mode}，请选择 github 或 local")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=["github", "local"],
        required=True,
        help="收集模式：github（API）或 local（本地 git）",
    )
    parser.add_argument(
        "--repo",
        type=str,
        default=None,
        help="GitHub 仓库名，格式 owner/repo（--mode github 时使用）",
    )
    parser.add_argument(
        "--repo-path",
        dest="repo_path",
        type=str,
        default=None,
        help="本地 git 仓库路径（--mode local 时使用）",
    )
    parser.add_argument("--output", type=str, required=True, help="输出 .jsonl 文件路径")
    parser.add_argument("--token", type=str, default=None, help="GitHub token")
    parser.add_argument(
        "--branch", type=str, default="HEAD", help="起始分支或 SHA（默认 HEAD）"
    )
    parser.add_argument(
        "--since",
        type=str,
        default=None,
        help="仅收集此时间之后的提交（ISO 8601 或 YYYY-MM-DD）",
    )
    parser.add_argument(
        "--until",
        type=str,
        default=None,
        help="仅收集此时间之前的提交（ISO 8601 或 YYYY-MM-DD）",
    )
    parser.add_argument(
        "--max-commits",
        dest="max_commits",
        type=int,
        default=None,
        help="最多扫描多少条提交（调试用）",
    )
    parser.add_argument(
        "--no-diff-filter",
        dest="diff_filter",
        action="store_false",
        help="已弃用；始终检查 LLVM 依赖变更和其他文件修改",
    )
    args = parser.parse_args()
    main(**vars(args))
