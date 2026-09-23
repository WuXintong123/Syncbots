"""共享工具：GitHub API 封装、本地 Git 操作、LLVM 升级检测逻辑。"""

from __future__ import annotations

import logging
import re
import subprocess
import time
import requests

from typing import Iterator, Optional, Callable

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# ──────────────────────────────────────────────────────────────────────────────
# LLVM 升级检测规则
# ──────────────────────────────────────────────────────────────────────────────

# 版本号提取（X、X.Y、X.Y.Z）
VERSION_RE = re.compile(r"\bv?(\d+(?:\.\d+){0,2})\b")

# Diff 内容中的 LLVM 版本声明模式（文件名 → 正则列表）
LLVM_VERSION_PATTERNS: list[tuple[re.Pattern, re.Pattern]] = [
    # CMakeLists.txt / *.cmake
    (re.compile(r"CMakeLists\.txt|\.cmake$", re.IGNORECASE), re.compile(
        r"(?:set\s*\(\s*)?(?:LLVM|CLANG|MLIR)_(?:REQUIRED_)?VERSION[_\s]*[=\s(\"']*"
        r"(\d+(?:\.\d+){0,2})",
        re.IGNORECASE,
    )),
    (re.compile(r"CMakeLists\.txt|\.cmake$", re.IGNORECASE), re.compile(
        r"find_package\s*\(\s*(?:LLVM|Clang|MLIR)\s+(\d+(?:\.\d+){0,2})",
        re.IGNORECASE,
    )),
    # setup.py / pyproject.toml / requirements*.txt
    (re.compile(r"setup\.py|pyproject\.toml|requirements.*\.txt$", re.IGNORECASE), re.compile(
        r"llvm(?:-config)?[=><~!]+(\d+(?:\.\d+){0,2})",
        re.IGNORECASE,
    )),
    # GitHub Actions / CI YAML
    (re.compile(r"\.ya?ml$", re.IGNORECASE), re.compile(
        r"(?:llvm[_-]version|LLVM_VERSION|clang[_-]version|CLANG_VERSION)"
        r"\s*[=:]\s*[\"']?(\d+(?:\.\d+){0,2})",
        re.IGNORECASE,
    )),
    # Dockerfile
    (re.compile(r"Dockerfile", re.IGNORECASE), re.compile(
        r"(?:LLVM_VERSION|llvm-|clang-)(\d+(?:\.\d+){0,2})",
        re.IGNORECASE,
    )),
    # Bazel / WORKSPACE / BUILD
    (re.compile(r"WORKSPACE|BUILD(?:\.bazel)?$|\.bzl$", re.IGNORECASE), re.compile(
        r"llvm[_\-]version\s*=\s*[\"']?(\d+(?:\.\d+){0,2})",
        re.IGNORECASE,
    )),
    # 通用文件：任何含 LLVM_VERSION= 之类赋值
    (re.compile(r".*"), re.compile(
        r"LLVM_VERSION\s*[:=]\s*[\"']?(\d+(?:\.\d+){0,2})",
    )),
]


def extract_versions_from_diff(diff: str) -> tuple[list[str], list[str]]:
    """
    从 unified diff 中提取 LLVM 版本变更：返回 (删除的版本列表, 新增的版本列表)。
    遍历每个 hunk，对每种文件类型匹配对应的版本号正则。
    """
    removed_versions: list[str] = []
    added_versions: list[str] = []

    current_file = ""
    for line in diff.splitlines():
        # 识别文件名
        if line.startswith("+++ b/") or line.startswith("+++ /"):
            current_file = line[6:]
        elif line.startswith("--- b/") or line.startswith("--- /"):
            if not current_file:
                current_file = line[6:]

        if not line.startswith(("-", "+")):
            continue

        sign = line[0]
        content = line[1:]

        for file_pat, ver_pat in LLVM_VERSION_PATTERNS:
            if file_pat.search(current_file):
                for m in ver_pat.finditer(content):
                    ver = m.group(1)
                    if sign == "-":
                        removed_versions.append(ver)
                    else:
                        added_versions.append(ver)
                break  # 每文件只用第一个匹配的规则

    return removed_versions, added_versions


# ──────────────────────────────────────────────────────────────────────────────
# LLVM commit hash 提取（从 diff 和提交消息中提取 LLVM 仓库的 commit hash）
# ──────────────────────────────────────────────────────────────────────────────

# 匹配 7~40 位十六进制 commit hash
_HEX_HASH_RE = re.compile(r"\b([0-9a-f]{7,40})\b")

# 文件名模式：可能包含 LLVM commit hash 引用的文件
_LLVM_HASH_FILE_PATTERNS: list[tuple[re.Pattern, re.Pattern]] = [
    # llvm-hash.txt, llvm_version.txt 等纯文本文件（内容即 hash）
    (re.compile(r"(?:llvm[_-](?:hash|version|commit|rev|sha)|llvm-project)\.txt$", re.IGNORECASE),
     _HEX_HASH_RE),
    # Bazel WORKSPACE / BUILD: LLVM_COMMIT = "..."
    (re.compile(r"WORKSPACE|BUILD(?:\.bazel)?$|\.bzl$", re.IGNORECASE),
     re.compile(r'LLVM_COMMIT\s*=\s*["\']([0-9a-f]{7,40})["\']', re.IGNORECASE)),
    # CMake / 通用脚本：LLVM_COMMIT, LLVM_SHA, LLVM_HASH 变量
    (re.compile(r".*"),
     re.compile(
         r"(?:LLVM|CLANG|MLIR)[_-](?:COMMIT|SHA|HASH|REV(?:ISION)?)\s*[:=]\s*[\"']?([0-9a-f]{7,40})\b",
         re.IGNORECASE)),
]

# git submodule 变更行：Subproject commit <hash>
_SUBPROJECT_RE = re.compile(r"^Subproject commit ([0-9a-f]{40})$")

# llvm 相关子模块的路径关键词
_LLVM_SUBMODULE_PATHS = re.compile(
    r"(?:^|/)(?:llvm(?:-project)?|externals/llvm|third_party/llvm)(?:$|/)",
    re.IGNORECASE,
)


def extract_llvm_hashes_from_diff(diff: str) -> tuple[list[str], list[str]]:
    """
    从 unified diff 中提取 LLVM commit hash 变更。

    检测来源：
      - git submodule 变更（Subproject commit ...）
      - LLVM_COMMIT / LLVM_HASH 等变量赋值
      - llvm-hash.txt / llvm_version.txt 等纯文本文件

    Returns:
        (removed_hashes, added_hashes)：删除和新增的 LLVM commit hash 列表
    """
    removed: list[str] = []
    added: list[str] = []
    current_file = ""
    is_llvm_submodule = False

    for line in diff.splitlines():
        if line.startswith("diff --git"):
            m = re.search(r" b/(.+)$", line.rstrip())
            current_file = m.group(1) if m else ""
            is_llvm_submodule = bool(_LLVM_SUBMODULE_PATHS.search(current_file))
            continue

        if line.startswith("+++ b/") or line.startswith("+++ /"):
            current_file = line[6:]
            is_llvm_submodule = bool(_LLVM_SUBMODULE_PATHS.search(current_file))
            continue
        if line.startswith("--- "):
            continue

        if not line.startswith(("-", "+")):
            continue

        sign = line[0]
        content = line[1:].strip()

        # 检查 git submodule 变更
        if is_llvm_submodule:
            sm = _SUBPROJECT_RE.match(content)
            if sm:
                (removed if sign == "-" else added).append(sm.group(1))
                continue

        # 检查文件特定模式
        for file_pat, hash_pat in _LLVM_HASH_FILE_PATTERNS:
            if file_pat.search(current_file):
                for m in hash_pat.finditer(content):
                    h = m.group(1)
                    if len(h) >= 7:
                        (removed if sign == "-" else added).append(h)
                break

    return removed, added


def extract_llvm_hash_from_message(message: str) -> list[str]:
    """
    从提交消息中提取 LLVM commit hash 引用。

    匹配模式：
      - "Integrate LLVM at <hash>"
      - "Bump to <hash>"
      - "llvm/llvm-project@<hash>"
    """
    hashes: list[str] = []
    # llvm/llvm-project@<hash> 或 llvm-project@<hash>
    for m in re.finditer(r"llvm(?:/llvm)?-project@([0-9a-f]{7,40})\b", message, re.IGNORECASE):
        hashes.append(m.group(1))
    # "Integrate LLVM at <hash>" / "Bump LLVM to <hash>" / "Bump to <hash>"
    for m in re.finditer(
        r"(?:integrate|bump|update|upgrade|sync)\s+(?:llvm\s+)?(?:at|to)\s+([0-9a-f]{7,40})\b",
        message, re.IGNORECASE,
    ):
        if m.group(1) not in hashes:
            hashes.append(m.group(1))
    return hashes


def _diff_file_chunks(diff: str) -> list[tuple[str, str]]:
    """将 unified diff 拆分成 ``(文件路径, 文件 diff)``。"""
    chunks: list[tuple[str, str]] = []
    current_path = ""
    current_lines: list[str] = []
    for line in diff.splitlines(keepends=True):
        if line.startswith("diff --git "):
            if current_lines:
                chunks.append((current_path, "".join(current_lines)))
            match = re.match(r"diff --git a/(.+?) b/(.+)$", line.rstrip("\n"))
            current_path = match.group(2) if match else ""
            current_lines = [line]
        else:
            current_lines.append(line)
    if current_lines:
        chunks.append((current_path, "".join(current_lines)))
    return chunks


def _contains_dependency_value_change(diff: str) -> bool:
    """判断一个 diff（通常是单文件）中是否同时存在依赖旧值和新值。"""
    removed_versions, added_versions = extract_versions_from_diff(diff)
    removed_hashes, added_hashes = extract_llvm_hashes_from_diff(diff)
    return bool(
        (removed_versions and added_versions)
        or (removed_hashes and added_hashes)
    )


def llvm_dependency_update_files(diff: str) -> list[str]:
    """返回 diff 中实际改变 LLVM/MLIR 依赖值的文件。"""
    return [
        path
        for path, chunk in _diff_file_chunks(diff)
        if path and _contains_dependency_value_change(chunk)
    ]


def is_llvm_upgrade_diff(diff: str) -> bool:
    """判断 diff 是否同时包含 LLVM 依赖升级和其他文件修改。"""
    chunks = _diff_file_chunks(diff)
    dependency_files = set(llvm_dependency_update_files(diff))
    changed_files = {path for path, _ in chunks if path}
    return bool(dependency_files and (changed_files - dependency_files))


def detect_llvm_upgrade(message: str, diff: str) -> tuple[bool, list[str]]:
    """仅按 diff 筛选“LLVM/MLIR 依赖变更 + 其他文件修改”的提交。

    ``message`` 参数仅为兼容现有调用保留，不参与筛选。
    """
    del message
    if is_llvm_upgrade_diff(diff):
        return True, ["diff_dependency_change", "diff_non_dependency_change"]
    return False, []


# ──────────────────────────────────────────────────────────────────────────────
# GitHub API 封装
# ──────────────────────────────────────────────────────────────────────────────

GITHUB_API = "https://api.github.com"


class GitHubRepo:
    """封装 GitHub REST API，支持速率限制自动等待与分页。"""

    def __init__(self, owner: str, name: str, token: Optional[str] = None):
        self.owner = owner
        self.name = name
        self.token = token
        self.session = requests.Session()
        if token:
            self.session.headers["Authorization"] = f"token {token}"
        self.session.headers["Accept"] = "application/vnd.github.v3+json"
        self.session.headers["X-GitHub-Api-Version"] = "2022-11-28"

    def _url(self, path: str) -> str:
        return f"{GITHUB_API}/repos/{self.owner}/{self.name}/{path}"

    def _request(
        self, method: str, url: str, **kwargs
    ) -> Optional[requests.Response]:
        """发送 HTTP 请求，自动处理速率限制（等待并重试）。"""
        while True:
            resp = self.session.request(method, url, **kwargs)
            if resp.status_code == 200:
                return resp
            elif resp.status_code == 404:
                logger.warning(f"404 Not Found: {url}")
                return None
            elif resp.status_code in (403, 429):
                reset_ts = int(resp.headers.get("X-RateLimit-Reset", time.time() + 300))
                wait = max(reset_ts - int(time.time()), 60)
                logger.info(
                    f"Rate limit hit ({resp.status_code}), "
                    f"waiting {wait}s before retry... URL={url}"
                )
                time.sleep(wait)
            else:
                logger.error(
                    f"Unexpected status {resp.status_code} for {url}: {resp.text[:200]}"
                )
                return None

    def get_json(self, path: str, params: Optional[dict] = None) -> Optional[dict | list]:
        resp = self._request("GET", self._url(path), params=params)
        return resp.json() if resp else None

    def get_commit_diff(self, sha: str) -> str:
        """获取某 commit 的 unified diff 文本。"""
        url = self._url(f"commits/{sha}")
        resp = self._request(
            "GET",
            url,
            headers={"Accept": "application/vnd.github.diff"},
        )
        return resp.text if resp else ""

    def get_all_commits(
        self,
        branch: str = "HEAD",
        since: Optional[str] = None,
        until: Optional[str] = None,
        max_commits: Optional[int] = None,
        quiet: bool = False,
    ) -> Iterator[dict]:
        """
        分页遍历仓库所有 commit（从最新到最旧）。

        Args:
            branch: 分支/SHA（默认 HEAD）
            since: ISO 8601 起始时间（含）
            until: ISO 8601 截止时间（含）
            max_commits: 最多获取多少条
            quiet: 不打印分页进度
        """
        page = 1
        total = 0
        while True:
            params: dict = {"sha": branch, "per_page": 100, "page": page}
            if since:
                params["since"] = since
            if until:
                params["until"] = until
            resp = self._request("GET", self._url("commits"), params=params)
            if resp is None:
                break
            commits = resp.json()
            if not commits:
                break
            for c in commits:
                yield c
                total += 1
                if max_commits is not None and total >= max_commits:
                    return
            if not quiet:
                remaining = resp.headers.get("X-RateLimit-Remaining", "?")
                logger.info(
                    f"[{self.owner}/{self.name}] Fetched page {page} "
                    f"({len(commits)} commits, total={total}), "
                    f"API remaining={remaining}"
                )
            if len(commits) < 100:
                break
            page += 1

    def get_commit_detail(self, sha: str) -> Optional[dict]:
        """获取单个 commit 的详细信息（含 files/stats）。"""
        return self.get_json(f"commits/{sha}")

    def get_pr_for_commit(self, sha: str) -> Optional[dict]:
        """通过 commit SHA 查找关联的 PR（取第一个）。"""
        prs = self.get_json(
            f"commits/{sha}/pulls",
        )
        if prs and isinstance(prs, list) and len(prs) > 0:
            return prs[0]
        return None


# ──────────────────────────────────────────────────────────────────────────────
# 本地 Git 操作（适用于本地克隆的仓库）
# ──────────────────────────────────────────────────────────────────────────────


def _git(args: list[str], cwd: str) -> str:
    """在 cwd 下运行 git 命令，返回 stdout 字符串。"""
    result = subprocess.run(
        ["git"] + args,
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(args)} failed:\n{result.stderr[:500]}"
        )
    return result.stdout


def local_get_all_commits(
    repo_path: str,
    branch: str = "HEAD",
    since: Optional[str] = None,
    until: Optional[str] = None,
    max_commits: Optional[int] = None,
) -> Iterator[dict]:
    """
    用 git log 遍历本地仓库所有提交，返回基础元数据字典（不含 diff）。

    每条记录格式:
        {sha, parent_sha, author_name, author_email, created_at, subject, body}
    """
    fmt = "%H\x1f%P\x1f%an\x1f%ae\x1f%aI\x1f%s\x1f%b\x1e"
    cmd = ["log", f"--format={fmt}", branch]
    if since:
        cmd += [f"--after={since}"]
    if until:
        cmd += [f"--before={until}"]
    if max_commits:
        cmd += [f"-n{max_commits}"]

    output = _git(cmd, repo_path)
    records = output.split("\x1e")
    for record in records:
        record = record.strip()
        if not record:
            continue
        parts = record.split("\x1f", 6)
        if len(parts) < 6:
            continue
        sha, parents, author_name, author_email, created_at, subject = parts[:6]
        body = parts[6].strip() if len(parts) > 6 else ""
        parent_sha = parents.strip().split()[0] if parents.strip() else ""
        yield {
            "sha": sha.strip(),
            "parent_sha": parent_sha,
            "author_name": author_name,
            "author_email": author_email,
            "created_at": created_at.strip(),
            "message": f"{subject}\n{body}".strip(),
        }


def local_get_diff(repo_path: str, sha: str, parent_sha: str) -> str:
    """获取本地仓库某 commit 的 diff（与其第一父提交之间）。"""
    if not parent_sha:
        # 初始 commit：与空树比较
        empty_tree = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
        return _git(["diff", empty_tree, sha], repo_path)
    return _git(["diff", parent_sha, sha], repo_path)


def local_get_repo_name(repo_path: str) -> str:
    """从本地 git remote 推断 owner/repo 名。"""
    try:
        url = _git(["remote", "get-url", "origin"], repo_path).strip()
        # 解析 git@github.com:owner/repo.git 或 https://github.com/owner/repo.git
        m = re.search(r"[:/]([^/:]+/[^/]+?)(?:\.git)?$", url)
        if m:
            return m.group(1)
    except Exception:
        pass
    # 退回：用目录名
    from pathlib import Path
    return f"local/{Path(repo_path).name}"
