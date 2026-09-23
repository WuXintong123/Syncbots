#!/usr/bin/env python3
"""
Step 2：从 Step 1 输出的原始提交 .jsonl 中，
        提取更丰富的字段，构建最终数据集（也是 .jsonl 格式）。

增强字段（在原始字段基础上新增）：
  instance_id          : "{owner}__{repo}-{sha[:12]}"（对齐 SWE-bench 命名规范）
  llvm_version_before  : 升级前版本（从 diff 删除行中提取）
  llvm_version_after   : 升级后版本（从 diff 新增行中提取）
  llvm_hash_before     : 升级前 LLVM 仓库 commit hash（从 submodule/变量/文本文件中提取）
  llvm_hash_after      : 升级后 LLVM 仓库 commit hash（从 submodule/变量/文本文件中提取）
  changed_files        : 本次提交涉及的文件列表
  llvm_related_files   : 其中与 LLVM 版本声明相关的文件
  patch                : 非测试文件的 diff（对齐 SWE-bench）
  test_patch           : 测试文件的 diff（对齐 SWE-bench）
  pr_number            : 关联 PR 编号（GitHub 模式且有 token 时填充）
  pr_title             : 关联 PR 标题
  pr_body              : 关联 PR 描述
  related_issues       : 关联 issue 编号列表
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
from typing import Optional

from llvm_upgrade_collector.utils import (
    GitHubRepo,
    VERSION_RE,
    LLVM_VERSION_PATTERNS,
    extract_versions_from_diff,
    extract_llvm_hashes_from_diff,
    extract_llvm_hash_from_message,
    _LLVM_SUBMODULE_PATHS,
)

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# 测试文件路径特征（与 SWE-bench 保持一致）
TEST_PATH_KEYWORDS = {"test", "tests", "e2e", "testing", "spec", "specs"}

# 关联 issue 的正则（参考 SWE-bench）
ISSUE_REF_RE = re.compile(
    r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+#(\d+)",
    re.IGNORECASE,
)


# ──────────────────────────────────────────────────────────────────────────────
# 工具函数
# ──────────────────────────────────────────────────────────────────────────────


def split_patch(diff: str) -> tuple[str, str]:
    """
    将 unified diff 按文件路径拆分为：
      patch      → 非测试文件的改动
      test_patch → 测试文件的改动
    """
    patch_fix = []
    patch_test = []
    current_hunk: list[str] = []
    current_file = ""

    for line in diff.splitlines(keepends=True):
        if line.startswith("diff --git"):
            # 提交上一段
            if current_hunk:
                _append_hunk(current_file, current_hunk, patch_fix, patch_test)
            current_hunk = [line]
            # 从 diff 头部提取文件名
            m = re.search(r" b/(.+)$", line.rstrip())
            current_file = m.group(1) if m else ""
        else:
            current_hunk.append(line)

    # 最后一段
    if current_hunk:
        _append_hunk(current_file, current_hunk, patch_fix, patch_test)

    return "".join(patch_fix), "".join(patch_test)


def _append_hunk(
    filepath: str,
    hunk: list[str],
    patch_fix: list[str],
    patch_test: list[str],
) -> None:
    parts = filepath.replace("\\", "/").split("/")
    if any(kw in p.lower() for p in parts for kw in TEST_PATH_KEYWORDS):
        patch_test.extend(hunk)
    else:
        patch_fix.extend(hunk)


def extract_changed_files(diff: str) -> list[str]:
    """从 unified diff 中提取所有变更文件路径。"""
    files = []
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            files.append(line[6:])
    return files


def _diff_file_chunks(diff: str) -> list[tuple[str, str]]:
    """Split a git diff into complete per-file chunks."""
    chunks: list[tuple[str, str]] = []
    current_file = ""
    current_lines: list[str] = []
    for line in diff.splitlines(keepends=True):
        if line.startswith("diff --git "):
            if current_lines:
                chunks.append((current_file, "".join(current_lines)))
            match = re.match(r"diff --git a/(.+?) b/(.+)$", line.rstrip("\n"))
            current_file = match.group(2) if match else ""
            current_lines = [line]
        else:
            current_lines.append(line)
    if current_lines:
        chunks.append((current_file, "".join(current_lines)))
    return chunks


def extract_llvm_related_files(changed_files: list[str], diff: str) -> list[str]:
    """返回 changed_files 中实际包含 LLVM 版本变更的文件。"""
    related = []
    current_file = ""
    file_has_version = False

    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            if current_file and file_has_version:
                related.append(current_file)
            current_file = line[6:]
            file_has_version = False
        elif line.startswith(("+", "-")):
            content = line[1:]
            for file_pat, ver_pat in LLVM_VERSION_PATTERNS:
                if file_pat.search(current_file) and ver_pat.search(content):
                    file_has_version = True
                    break

    if current_file and file_has_version:
        related.append(current_file)

    return related


def extract_dependency_update_files(
    changed_files: list[str], llvm_related_files: list[str], diff: str
) -> list[str]:
    """Find files that carry the LLVM/MLIR dependency revision itself."""
    related = set(llvm_related_files)
    for path, chunk in _diff_file_chunks(diff):
        if not path:
            continue
        if _LLVM_SUBMODULE_PATHS.search(path) or _LLVM_HASH_FILE_RE.search(path):
            related.add(path)
            continue
        if re.search(
            r"^[+-].*(?:LLVM|MLIR|CLANG)[_-](?:VERSION|COMMIT|HASH|SHA|REV)",
            chunk,
            re.IGNORECASE | re.MULTILINE,
        ):
            related.add(path)
    return [path for path in changed_files if path in related]


def extract_dependency_patch(diff: str, dependency_files: list[str]) -> str:
    """Return only the diff chunks that update LLVM/MLIR dependency anchors."""
    wanted = set(dependency_files)
    return "".join(chunk for path, chunk in _diff_file_chunks(diff) if path in wanted)


_PROJECT_DISPLAY_NAMES = {
    "iree-org/iree": "IREE",
    "llvm/torch-mlir": "torch-mlir",
    "onnx/onnx-mlir": "ONNX-MLIR",
    "llvm/circt": "CIRCT",
    "openxla/stablehlo": "StableHLO",
    "triton-lang/triton": "Triton",
}


def project_display_name(repo: str) -> str:
    return _PROJECT_DISPLAY_NAMES.get(repo, repo.rsplit("/", 1)[-1] if repo else "")


def extract_related_issues(message: str) -> list[str]:
    """从提交消息中提取关联 issue 编号。"""
    return ISSUE_REF_RE.findall(message)


def make_instance_id(repo: str, sha: str) -> str:
    """生成对齐 SWE-bench 规范的 instance_id。"""
    repo_part = repo.replace("/", "__")
    return f"{repo_part}-{sha[:12]}"


# ──────────────────────────────────────────────────────────────────────────────
# 核心：从原始记录构建单个数据集条目
# ──────────────────────────────────────────────────────────────────────────────


def build_instance(
    raw: dict,
    gh_repo: Optional[GitHubRepo] = None,
    fetch_pr: bool = True,
) -> dict:
    """
    从 Step 1 的原始记录构建一个完整的数据集条目。

    Args:
        raw: Step 1 中的原始 JSON 对象
        gh_repo: GitHubRepo 实例（用于查询 PR 信息）；本地模式传 None
        fetch_pr: 是否尝试查询关联 PR（需要 GitHub API）
    """
    sha = raw["sha"]
    diff = raw.get("diff", "")
    message = raw.get("message", "")
    repo = raw.get("repo", "")

    # 版本提取
    removed_versions, added_versions = extract_versions_from_diff(diff)
    llvm_version_before = removed_versions[0] if removed_versions else ""
    llvm_version_after = added_versions[0] if added_versions else ""

    # 如果 diff 里提取不到，尝试从提交消息提取
    if not llvm_version_before or not llvm_version_after:
        versions_in_msg = VERSION_RE.findall(message)
        if len(versions_in_msg) >= 2 and not llvm_version_before:
            llvm_version_before = versions_in_msg[0]
            llvm_version_after = versions_in_msg[1]
        elif len(versions_in_msg) == 1 and not llvm_version_after:
            llvm_version_after = versions_in_msg[0]

    # LLVM commit hash 提取
    removed_hashes, added_hashes = extract_llvm_hashes_from_diff(diff)
    llvm_hash_before = removed_hashes[0] if removed_hashes else ""
    llvm_hash_after = added_hashes[0] if added_hashes else ""

    # diff 提取不到时尝试从提交消息提取
    if not llvm_hash_after:
        msg_hashes = extract_llvm_hash_from_message(message)
        if msg_hashes:
            llvm_hash_after = msg_hashes[0]
            if len(msg_hashes) >= 2 and not llvm_hash_before:
                llvm_hash_before = msg_hashes[-2]

    # 拆分 diff
    patch, test_patch = split_patch(diff)

    # 文件列表
    changed_files = extract_changed_files(diff)
    llvm_related_files = extract_llvm_related_files(changed_files, diff)
    dependency_update_files = extract_dependency_update_files(
        changed_files, llvm_related_files, diff
    )
    dependency_patch = extract_dependency_patch(diff, dependency_update_files)
    old_llvm = llvm_hash_before or llvm_version_before
    new_llvm = llvm_hash_after or llvm_version_after

    # 关联 issue
    related_issues = extract_related_issues(message)

    # PR 信息
    pr_number = None
    pr_title = ""
    pr_body = ""
    pr_url = ""
    merged_date = ""
    if fetch_pr and gh_repo is not None:
        pr = gh_repo.get_pr_for_commit(sha)
        if pr:
            pr_number = pr.get("number")
            pr_title = pr.get("title", "")
            pr_body = pr.get("body", "") or ""
            pr_url = pr.get("html_url", "") or ""
            merged_date = pr.get("merged_at", "") or ""

    instance = {
        # 核心标识
        "schema_version": 2,
        "instance_id": make_instance_id(repo, sha),
        "repo": repo,
        "commit_hash": sha,
        "parent_commit": raw.get("parent_sha", ""),
        # 规范化案例字段
        "project_name": project_display_name(repo),
        "github_repo": (
            f"https://github.com/{repo}" if "/" in repo and not repo.startswith("local/") else ""
        ),
        "pr_or_commit_url": pr_url or raw.get("html_url", "")
        or (f"https://github.com/{repo}/commit/{sha}" if "/" in repo and not repo.startswith("local/") else ""),
        "pr_title": pr_title or (message.splitlines()[0] if message else ""),
        "pr_number": pr_number,
        "merged_date": merged_date,
        "old_llvm_commit_or_version": old_llvm,
        "new_llvm_commit_or_version": new_llvm,
        "dependency_update_file": dependency_update_files[0] if dependency_update_files else "",
        "before_commit": raw.get("parent_sha", ""),
        # 元数据
        "author_name": raw.get("author_name", ""),
        "author_email": raw.get("author_email", ""),
        "created_at": raw.get("created_at", ""),
        "commit_message": message,
        "html_url": raw.get("html_url", ""),
        # LLVM 版本信息
        "llvm_version_before": llvm_version_before,
        "llvm_version_after": llvm_version_after,
        # LLVM commit hash（升级前后在 llvm-project 仓库中的 commit hash）
        "llvm_hash_before": llvm_hash_before,
        "llvm_hash_after": llvm_hash_after,
        # Patch（对齐 SWE-bench 字段命名）
        "patch": patch,
        "test_patch": test_patch,
        # 文件信息
        "changed_files": changed_files,
        "llvm_related_files": llvm_related_files,
        "dependency_update_files": dependency_update_files,
        "dependency_patch": dependency_patch,
        # 关联信息
        "related_issues": related_issues,
        "pr_number": pr_number,
        "pr_title": pr_title or (message.splitlines()[0] if message else ""),
        "pr_body": pr_body,
        "merged_date": merged_date,
        # 动态验证字段由 validate_cases 填充
        "failure_type": "",
        "failure_log_available": False,
        "validation_status": "unverified",
        # 检测元信息
        "match_reasons": raw.get("match_reasons", []),
    }
    return instance


_LLVM_HASH_FILE_RE = re.compile(
    r"(?:llvm[_-](?:hash|version|commit|rev|sha)|llvm-project)\.txt$",
    re.IGNORECASE,
)


def has_non_dependency_changes(instance: dict) -> bool:
    """要求至少修改一个不承载 LLVM/MLIR 依赖版本的文件。"""
    dependency_files = set(instance.get("dependency_update_files", []))
    changed_files = set(instance.get("changed_files", []))
    return bool(dependency_files and (changed_files - dependency_files))


def is_valid_instance(instance: dict) -> bool:
    """Require a concrete, changed LLVM dependency before validation."""
    if not instance["patch"] and not instance["commit_message"]:
        return False
    old = instance.get("old_llvm_commit_or_version", "")
    new = instance.get("new_llvm_commit_or_version", "")
    if not old or not new or old == new:
        return False
    if not instance.get("dependency_update_files"):
        return False
    if not instance.get("before_commit"):
        return False
    return True


def has_version_info(instance: dict) -> bool:
    """是否成功提取到 LLVM 版本号（前后版本至少有一个）。"""
    return bool(instance["llvm_version_before"] or instance["llvm_version_after"])


# ──────────────────────────────────────────────────────────────────────────────
# 主函数
# ──────────────────────────────────────────────────────────────────────────────


def main(
    input_file: str,
    output: str,
    token: Optional[str] = None,
    fetch_pr: bool = True,
):
    """
    读取 Step 1 输出的 .jsonl，构建增强数据集。

    Args:
        input_file: Step 1 输出的原始提交 .jsonl 路径
        output: 输出数据集 .jsonl 路径
        token: GitHub token（用于查询 PR）
        fetch_pr: 是否查询关联 PR 信息
    """
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)

    # 断点续传（仅基于主输出文件）
    seen_ids: set[str] = set()
    incompatible_schema = False
    if os.path.exists(output):
        with open(output, encoding="utf-8") as f:
            for line in f:
                obj = json.loads(line)
                if obj.get("schema_version") != 2:
                    incompatible_schema = True
                    break
                seen_ids.add(obj.get("instance_id", ""))
        if incompatible_schema:
            raise ValueError(
                f"Output uses the legacy dataset schema: {output}. "
                "Choose a new output path; the existing file was not modified."
            )
        logger.info(f"断点续传：跳过已处理的 {len(seen_ids)} 条记录")

    # 缓存 GitHubRepo 实例（避免重复创建）
    gh_repos: dict[str, Optional[GitHubRepo]] = {}

    def get_gh_repo(repo_name: str) -> Optional[GitHubRepo]:
        if repo_name not in gh_repos:
            if "/" in repo_name and not repo_name.startswith("local/"):
                owner, name = repo_name.split("/", 1)
                gh_repos[repo_name] = GitHubRepo(owner, name, token=token)
            else:
                gh_repos[repo_name] = None
        return gh_repos[repo_name]

    total = 0
    valid = 0
    skipped_dependency_only = 0
    write_mode = "a" if os.path.exists(output) else "w"

    with (
        open(input_file, encoding="utf-8") as source,
        open(output, write_mode, encoding="utf-8") as fout,
    ):
        for ix, line in enumerate(source):
            raw = json.loads(line)
            total += 1
            repo_name = raw.get("repo", "")
            instance_id = make_instance_id(repo_name, raw.get("sha", ""))

            if instance_id in seen_ids:
                continue

            gh_repo = get_gh_repo(repo_name) if fetch_pr else None

            instance = build_instance(raw, gh_repo=gh_repo, fetch_pr=fetch_pr)

            if ix % 50 == 0:
                logger.info(
                    f"处理进度：{ix}/输入={total}，已写入有效={valid}，"
                    f"跳过仅依赖变更={skipped_dependency_only}"
                )

            if not is_valid_instance(instance):
                continue
            if not has_non_dependency_changes(instance):
                skipped_dependency_only += 1
                continue

            valid += 1
            print(json.dumps(instance, ensure_ascii=False), file=fout, flush=True)

    logger.info(
        f"构建完成：共处理 {total} 条，写入 {valid} 条，"
        f"跳过仅 LLVM 依赖变更 {skipped_dependency_only} 条 → {output}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", type=str, help="Step 1 输出的原始提交 .jsonl 路径")
    parser.add_argument("output", type=str, help="输出数据集 .jsonl 路径")
    parser.add_argument("--token", type=str, default=None, help="GitHub token（用于查询 PR）")
    parser.add_argument(
        "--no-pr",
        dest="fetch_pr",
        action="store_false",
        help="不查询关联 PR 信息（更快）",
    )
    args = parser.parse_args()
    main(**vars(args))
