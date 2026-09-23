#!/usr/bin/env python3
"""Build and query a deterministic LLVM compatibility evolution ledger.

The ledger is intentionally evidence first: it records exact commit, path, and
diff-hunk provenance and does not ask an LLM to summarize every upstream
commit. The first implementation focuses on public headers, TableGen/ODS, and
CMake modules because these are high-value compatibility surfaces for LLVM and
MLIR downstream projects.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import re
import sqlite3
import subprocess
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path
from typing import Iterator, Optional, Sequence


logger = logging.getLogger(__name__)

RECORD_SEPARATOR = "\x1e"
FIELD_SEPARATOR = "\x1f"
PATCH_SEPARATOR = "\x1d"

DEFAULT_SURFACES = (
    "llvm/include",
    "mlir/include",
    "clang/include",
    "flang/include",
    "lld/include",
    "llvm/cmake/modules",
    "mlir/cmake/modules",
    "clang/cmake/modules",
    "cmake",
)

HEADER_SUFFIXES = {".h", ".hh", ".hpp", ".hxx", ".inc", ".def"}
MIGRATION_HINT_RE = re.compile(
    r"\b(?:replace(?:d)?|instead|migrat(?:e|ed|ion)|rename(?:d)?\s+\S+(?:\s+\S+){0,4}\s+to|"
    r"use\s+\S+\s+instead|deprecat(?:e|ed|ion)|remove(?:d)?\s+in\s+favor)\b",
    re.IGNORECASE,
)
BREAKING_HINT_RE = re.compile(
    r"\b(?:break(?:ing)?|remove[sd]?|rename[sd]?|deprecat(?:e|ed|ion)|"
    r"signature|API|incompatible|drop(?:ped)?)\b",
    re.IGNORECASE,
)
PR_NUMBER_RE = re.compile(r"\(#(\d+)\)\s*$")
LIFECYCLE_RE = re.compile(
    r"\b(?:introduce[sd]?|add(?:ed|s)?|replace[sd]?|migrat(?:e|ed|ion)|"
    r"rename[sd]?|deprecat(?:e|ed|ion)|remove[sd]?|delete[sd]?|cleanup)\b",
    re.IGNORECASE,
)

CPP_DECL_RE = re.compile(
    r"(?:^|\s)(?:class|struct|enum(?:\s+class)?|using|typedef|concept)\s+"
    r"([A-Za-z_][A-Za-z0-9_]*)"
)
CPP_FUNCTION_RE = re.compile(
    r"(?:^|[\s:*&<>])([A-Za-z_~][A-Za-z0-9_:~]*)\s*\([^;{}]*\)"
    r"\s*(?:const\b|noexcept\b|override\b|final\b|->[^;{]+|[&]{1,2}\s*)*"
    r"(?:;|=\s*(?:0|delete|default)\s*;)"
)
CPP_MACRO_RE = re.compile(r"^\s*#\s*define\s+([A-Za-z_][A-Za-z0-9_]*)")
INCLUDE_RE = re.compile(r"^\s*#\s*include\s*[<\"]([^>\"]+)[>\"]")
TABLEGEN_RECORD_RE = re.compile(
    r"^\s*(?:def|defm|class|multiclass|defvar)\s+"
    r"([A-Za-z_][A-Za-z0-9_]*)"
)
TABLEGEN_FIELD_RE = re.compile(
    r"^\s*let\s+(arguments|results|assemblyFormat|traits|interfaces|"
    r"builders|hasVerifier|hasCanonicalizer|hasFolder|extraClassDeclaration)\b"
)
CMAKE_CALL_RE = re.compile(
    r"^\s*(add_(?:llvm|clang|mlir|flang|lld)_[A-Za-z0-9_]+|"
    r"target_(?:link_libraries|include_directories|compile_definitions)|"
    r"set|list)\s*\(\s*([^\s)#]+)?",
    re.IGNORECASE,
)

IGNORED_SYMBOLS = {
    "const",
    "return",
    "public",
    "private",
    "protected",
    "unsigned",
    "template",
    "typename",
    "arguments",
    "results",
    "traits",
    "interfaces",
    "set",
    "list",
    "assert",
}


@dataclass
class FilePatch:
    path: str
    old_path: str = ""
    status: str = "M"
    hunks: list[tuple[str, list[str], list[str]]] = field(default_factory=list)


@dataclass
class Delta:
    path: str
    category: str
    component: str
    change_kind: str
    old_text: str
    new_text: str
    hunk_header: str
    symbols: list[str]
    confidence: float
    risk_score: float


@dataclass
class CommitEvidence:
    sha: str
    parent_sha: str
    committed_at: str
    author_name: str
    author_email: str
    subject: str
    body: str
    pr_number: Optional[int]
    files: list[FilePatch]
    deltas: list[Delta]
    documentation_level: int
    migration_hint: bool
    breaking_hint: bool
    risk_score: float

    @property
    def symbols(self) -> set[str]:
        return {symbol for delta in self.deltas for symbol in delta.symbols}

    @property
    def components(self) -> set[str]:
        return {delta.component for delta in self.deltas}


class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, value: int) -> int:
        while self.parent[value] != value:
            self.parent[value] = self.parent[self.parent[value]]
            value = self.parent[value]
        return value

    def union(self, left: int, right: int) -> bool:
        left_root = self.find(left)
        right_root = self.find(right)
        if left_root == right_root:
            return False
        if self.rank[left_root] < self.rank[right_root]:
            left_root, right_root = right_root, left_root
        self.parent[right_root] = left_root
        if self.rank[left_root] == self.rank[right_root]:
            self.rank[left_root] += 1
        return True


def run_git(repo: Path, args: Sequence[str]) -> str:
    process = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if process.returncode:
        raise RuntimeError(
            f"git {' '.join(args)} failed ({process.returncode}): "
            f"{process.stderr.strip()}"
        )
    return process.stdout


def validate_repo(repo: Path, revision: str) -> tuple[str, datetime]:
    if not repo.is_dir():
        raise ValueError(f"repository does not exist: {repo}")
    run_git(repo, ["rev-parse", "--git-dir"])
    resolved = run_git(repo, ["rev-parse", f"{revision}^{{commit}}"]).strip()
    timestamp = run_git(repo, ["show", "-s", "--format=%cI", resolved]).strip()
    return resolved, datetime.fromisoformat(timestamp)


def one_calendar_year_before(value: datetime) -> datetime:
    try:
        return value.replace(year=value.year - 1)
    except ValueError:
        return value.replace(year=value.year - 1, day=28)


def classify_path(path: str) -> str:
    normalized = path.replace("\\", "/")
    suffix = Path(normalized).suffix.lower()
    if suffix == ".td":
        return "tablegen"
    if "/cmake/" in f"/{normalized}" or Path(normalized).name == "CMakeLists.txt":
        return "cmake"
    if "/include/" in f"/{normalized}" and suffix in HEADER_SUFFIXES:
        return "public_header"
    return "public_surface"


def infer_component(path: str) -> str:
    parts = path.replace("\\", "/").split("/")
    if not parts:
        return "unknown"
    project = (
        parts[0].upper()
        if parts[0] in {"llvm", "mlir", "clang", "flang", "lld"}
        else parts[0]
    )
    if parts[:3] == ["mlir", "include", "mlir"] and len(parts) > 4:
        if parts[3] == "Dialect":
            return f"MLIR/Dialect/{parts[4]}"
        return f"MLIR/{parts[3]}"
    if len(parts) > 3 and parts[1:3] == ["include", parts[0]]:
        return f"{project}/{parts[3]}"
    if "cmake" in parts:
        return f"{project}/CMake"
    return project


def normalize_contract_text(text: str) -> str:
    text = re.sub(r"//.*$", "", text).strip()
    return re.sub(r"\s+", " ", text)


def extract_symbols(text: str, category: str, hunk_header: str = "") -> list[str]:
    symbols: list[str] = []
    include_match = INCLUDE_RE.search(text)
    if include_match:
        return [f"include:{include_match.group(1)}"]

    macro_match = CPP_MACRO_RE.search(text)
    if macro_match:
        symbols.append(macro_match.group(1))

    if category == "tablegen":
        record_match = TABLEGEN_RECORD_RE.search(text)
        if record_match:
            symbols.append(record_match.group(1))
        field_match = TABLEGEN_FIELD_RE.search(text)
        if field_match:
            context_match = TABLEGEN_RECORD_RE.search(hunk_header)
            prefix = context_match.group(1) if context_match else "TableGen"
            symbols.append(f"{prefix}.{field_match.group(1)}")
    elif category == "cmake":
        call_match = CMAKE_CALL_RE.search(text)
        if call_match:
            symbols.append(call_match.group(2) or call_match.group(1))
    else:
        decl_match = CPP_DECL_RE.search(text)
        if decl_match:
            symbols.append(decl_match.group(1))
        function_match = CPP_FUNCTION_RE.search(text)
        if function_match:
            name = function_match.group(1).split("::")[-1]
            if name not in IGNORED_SYMBOLS:
                symbols.append(function_match.group(1))

    unique: list[str] = []
    for symbol in symbols:
        if symbol not in unique and symbol.lower() not in IGNORED_SYMBOLS:
            unique.append(symbol)
    return unique


def is_contract_line(text: str, category: str, hunk_header: str = "") -> bool:
    normalized = normalize_contract_text(text)
    if not normalized or normalized.startswith(("//", "/*", "*")):
        return False
    if INCLUDE_RE.search(normalized) or CPP_MACRO_RE.search(normalized):
        return True
    if category == "tablegen":
        return bool(
            TABLEGEN_RECORD_RE.search(normalized)
            or TABLEGEN_FIELD_RE.search(normalized)
            or any(
                marker in normalized
                for marker in (
                    "let mnemonic",
                    "let summary",
                    "let description",
                    "let cppNamespace",
                )
            )
        )
    if category == "cmake":
        return bool(CMAKE_CALL_RE.search(normalized))
    if CPP_DECL_RE.search(normalized) or CPP_FUNCTION_RE.search(normalized):
        return True
    return bool(
        re.match(
            r"^(?:inline\s+)?(?:static\s+)?(?:constexpr|extern)\b[^;]+;?$",
            normalized,
        )
    )


def parse_file_patches(patch: str) -> list[FilePatch]:
    files: list[FilePatch] = []
    current: Optional[FilePatch] = None
    hunk_header = ""
    removed: list[str] = []
    added: list[str] = []

    def flush_hunk() -> None:
        nonlocal removed, added, hunk_header
        if current is not None and (removed or added):
            current.hunks.append((hunk_header, removed, added))
        removed = []
        added = []
        hunk_header = ""

    def flush_file() -> None:
        nonlocal current
        flush_hunk()
        if current is not None:
            files.append(current)
        current = None

    for line in patch.splitlines():
        if line.startswith("diff --git "):
            flush_file()
            match = re.match(r"diff --git a/(.+?) b/(.+)$", line)
            old_path = match.group(1) if match else ""
            new_path = match.group(2) if match else old_path
            current = FilePatch(path=new_path, old_path=old_path)
        elif current is None:
            continue
        elif line.startswith("new file mode"):
            current.status = "A"
        elif line.startswith("deleted file mode"):
            current.status = "D"
        elif line.startswith("rename from "):
            current.old_path = line[len("rename from ") :]
            current.status = "R"
        elif line.startswith("rename to "):
            current.path = line[len("rename to ") :]
            current.status = "R"
        elif line.startswith("@@"):
            flush_hunk()
            hunk_header = line
        elif line.startswith("+") and not line.startswith("+++"):
            added.append(line[1:])
        elif line.startswith("-") and not line.startswith("---"):
            removed.append(line[1:])
    flush_file()
    return files


def _line_similarity(left: str, right: str) -> float:
    left_normalized = re.sub(r"\s+", "", normalize_contract_text(left))
    right_normalized = re.sub(r"\s+", "", normalize_contract_text(right))
    if not left_normalized or not right_normalized:
        return 0.0
    return SequenceMatcher(None, left_normalized, right_normalized).ratio()


def _delta_kind(
    category: str,
    old_text: str,
    new_text: str,
    old_symbols: set[str],
    new_symbols: set[str],
) -> str:
    if not old_text:
        return "added_contract"
    if not new_text:
        return "removed_contract"
    if category == "tablegen":
        return "tablegen_contract_change"
    if category == "cmake":
        return "cmake_contract_change"
    if old_symbols and new_symbols and old_symbols != new_symbols:
        return "rename_or_replacement"
    if any(symbol.startswith("include:") for symbol in old_symbols | new_symbols):
        return "header_reference_change"
    return "signature_or_contract_change"


def _risk_score(category: str, kind: str, message: str) -> float:
    score = {
        "public_header": 2.0,
        "tablegen": 2.5,
        "cmake": 1.5,
        "public_surface": 1.0,
    }.get(category, 1.0)
    score += {
        "removed_contract": 3.0,
        "rename_or_replacement": 2.5,
        "signature_or_contract_change": 2.5,
        "header_reference_change": 2.0,
        "tablegen_contract_change": 2.5,
        "cmake_contract_change": 1.5,
        "header_move": 2.5,
        "added_contract": 0.5,
    }.get(kind, 1.0)
    if BREAKING_HINT_RE.search(message):
        score += 1.0
    if MIGRATION_HINT_RE.search(message):
        score += 0.5
    return min(score, 10.0)


def extract_deltas(
    files: Sequence[FilePatch], message: str, max_deltas_per_file: int = 250
) -> list[Delta]:
    deltas: list[Delta] = []
    for file_patch in files:
        category = classify_path(file_patch.path)
        component = infer_component(file_patch.path)
        file_deltas: list[Delta] = []

        if file_patch.status == "R" and file_patch.old_path != file_patch.path:
            kind = "header_move"
            file_deltas.append(
                Delta(
                    path=file_patch.path,
                    category=category,
                    component=component,
                    change_kind=kind,
                    old_text=file_patch.old_path,
                    new_text=file_patch.path,
                    hunk_header="rename",
                    symbols=[
                        f"include:{file_patch.old_path}",
                        f"include:{file_patch.path}",
                    ],
                    confidence=0.98,
                    risk_score=_risk_score(category, kind, message),
                )
            )

        for hunk_header, raw_removed, raw_added in file_patch.hunks:
            removed = [
                line
                for line in raw_removed
                if is_contract_line(line, category, hunk_header)
            ]
            added = [
                line
                for line in raw_added
                if is_contract_line(line, category, hunk_header)
            ]
            used_added: set[int] = set()

            for old_line in removed:
                old_symbols = set(extract_symbols(old_line, category, hunk_header))
                best_index: Optional[int] = None
                best_score = 0.0
                for index, new_line in enumerate(added):
                    if index in used_added:
                        continue
                    new_symbols = set(
                        extract_symbols(new_line, category, hunk_header)
                    )
                    shared_symbol = bool(old_symbols & new_symbols)
                    similarity = _line_similarity(old_line, new_line)
                    score = max(similarity, 0.92 if shared_symbol else 0.0)
                    if score > best_score:
                        best_index = index
                        best_score = score

                new_line = ""
                new_symbols: set[str] = set()
                if best_index is not None and best_score >= 0.42:
                    used_added.add(best_index)
                    new_line = added[best_index]
                    new_symbols = set(
                        extract_symbols(new_line, category, hunk_header)
                    )
                kind = _delta_kind(
                    category, old_line, new_line, old_symbols, new_symbols
                )
                confidence = (
                    0.95 if old_symbols & new_symbols else max(0.68, best_score)
                )
                file_deltas.append(
                    Delta(
                        path=file_patch.path,
                        category=category,
                        component=component,
                        change_kind=kind,
                        old_text=normalize_contract_text(old_line),
                        new_text=normalize_contract_text(new_line),
                        hunk_header=hunk_header,
                        symbols=sorted(old_symbols | new_symbols),
                        confidence=round(min(confidence, 0.99), 3),
                        risk_score=_risk_score(category, kind, message),
                    )
                )

            for index, new_line in enumerate(added):
                if index in used_added:
                    continue
                symbols = extract_symbols(new_line, category, hunk_header)
                kind = "added_contract"
                file_deltas.append(
                    Delta(
                        path=file_patch.path,
                        category=category,
                        component=component,
                        change_kind=kind,
                        old_text="",
                        new_text=normalize_contract_text(new_line),
                        hunk_header=hunk_header,
                        symbols=symbols,
                        confidence=0.72,
                        risk_score=_risk_score(category, kind, message),
                    )
                )

        deltas.extend(file_deltas[:max_deltas_per_file])
    return deltas


def documentation_level(message: str, deltas: Sequence[Delta]) -> int:
    if not message.strip():
        return 0
    symbols = {
        symbol
        for delta in deltas
        for symbol in delta.symbols
        if not symbol.startswith("include:") and len(symbol) >= 4
    }
    mentions_symbol = any(symbol.lower() in message.lower() for symbol in symbols)
    has_migration = bool(MIGRATION_HINT_RE.search(message))
    has_breaking = bool(BREAKING_HINT_RE.search(message))
    if has_migration and mentions_symbol:
        return 4
    if has_migration:
        return 3
    if mentions_symbol or has_breaking:
        return 2
    return 1


def iter_git_patch_records(
    repo: Path,
    revision: str,
    since: Optional[datetime],
    until: Optional[datetime],
    surfaces: Sequence[str],
) -> Iterator[tuple[list[str], str]]:
    pretty = (
        f"{RECORD_SEPARATOR}%H{FIELD_SEPARATOR}%P{FIELD_SEPARATOR}%cI"
        f"{FIELD_SEPARATOR}%an{FIELD_SEPARATOR}%ae{FIELD_SEPARATOR}%s"
        f"{FIELD_SEPARATOR}%b{PATCH_SEPARATOR}"
    )
    command = [
        "git",
        "-C",
        str(repo),
        "log",
        revision,
        "--reverse",
        "--no-merges",
        *([f"--since={since.isoformat()}"] if since is not None else []),
        *([f"--until={until.isoformat()}"] if until is not None else []),
        f"--format={pretty}",
        "--find-renames=80%",
        "--unified=1",
        "--no-ext-diff",
        "--no-color",
        "--",
        *surfaces,
    ]
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert process.stdout is not None
    buffer = ""
    while True:
        chunk = process.stdout.read(1024 * 1024)
        if not chunk:
            break
        buffer += chunk
        records = buffer.split(RECORD_SEPARATOR)
        buffer = records.pop()
        for record in records:
            parsed = _parse_git_record(record)
            if parsed is not None:
                yield parsed
    parsed = _parse_git_record(buffer)
    if parsed is not None:
        yield parsed
    stderr = process.stderr.read() if process.stderr is not None else ""
    process.stdout.close()
    if process.stderr is not None:
        process.stderr.close()
    return_code = process.wait()
    if return_code:
        raise RuntimeError(f"git log failed ({return_code}): {stderr.strip()}")


def _parse_git_record(record: str) -> Optional[tuple[list[str], str]]:
    if not record.strip() or PATCH_SEPARATOR not in record:
        return None
    metadata, patch = record.split(PATCH_SEPARATOR, 1)
    fields = metadata.strip("\n").split(FIELD_SEPARATOR, 6)
    if len(fields) != 7:
        logger.warning("skipping malformed git record with %d fields", len(fields))
        return None
    return fields, patch.lstrip("\n")


SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE metadata (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE TABLE commits (
  sha TEXT PRIMARY KEY,
  parent_sha TEXT NOT NULL,
  committed_at TEXT NOT NULL,
  author_name TEXT NOT NULL,
  author_email TEXT NOT NULL,
  subject TEXT NOT NULL,
  body TEXT NOT NULL,
  pr_number INTEGER,
  file_count INTEGER NOT NULL,
  delta_count INTEGER NOT NULL,
  documentation_level INTEGER NOT NULL,
  migration_hint INTEGER NOT NULL,
  breaking_hint INTEGER NOT NULL,
  risk_score REAL NOT NULL
);
CREATE TABLE files (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  commit_sha TEXT NOT NULL REFERENCES commits(sha) ON DELETE CASCADE,
  path TEXT NOT NULL,
  old_path TEXT NOT NULL,
  status TEXT NOT NULL,
  category TEXT NOT NULL,
  component TEXT NOT NULL
);
CREATE TABLE deltas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  commit_sha TEXT NOT NULL REFERENCES commits(sha) ON DELETE CASCADE,
  path TEXT NOT NULL,
  category TEXT NOT NULL,
  component TEXT NOT NULL,
  change_kind TEXT NOT NULL,
  old_text TEXT NOT NULL,
  new_text TEXT NOT NULL,
  hunk_header TEXT NOT NULL,
  confidence REAL NOT NULL,
  risk_score REAL NOT NULL
);
CREATE TABLE delta_symbols (
  delta_id INTEGER NOT NULL REFERENCES deltas(id) ON DELETE CASCADE,
  symbol TEXT NOT NULL,
  PRIMARY KEY (delta_id, symbol)
);
CREATE TABLE episodes (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  start_at TEXT NOT NULL,
  end_at TEXT NOT NULL,
  commit_count INTEGER NOT NULL,
  delta_count INTEGER NOT NULL,
  component TEXT NOT NULL,
  documentation_level INTEGER NOT NULL,
  risk_score REAL NOT NULL
);
CREATE TABLE episode_commits (
  episode_id TEXT NOT NULL REFERENCES episodes(id) ON DELETE CASCADE,
  commit_sha TEXT NOT NULL REFERENCES commits(sha) ON DELETE CASCADE,
  PRIMARY KEY (episode_id, commit_sha)
);
CREATE TABLE commit_links (
  left_sha TEXT NOT NULL REFERENCES commits(sha) ON DELETE CASCADE,
  right_sha TEXT NOT NULL REFERENCES commits(sha) ON DELETE CASCADE,
  reason TEXT NOT NULL,
  weight REAL NOT NULL,
  PRIMARY KEY (left_sha, right_sha, reason)
);
CREATE INDEX idx_commits_time ON commits(committed_at);
CREATE INDEX idx_commits_risk ON commits(risk_score DESC);
CREATE INDEX idx_files_path ON files(path);
CREATE INDEX idx_deltas_commit ON deltas(commit_sha);
CREATE INDEX idx_deltas_kind ON deltas(change_kind);
CREATE INDEX idx_deltas_component ON deltas(component);
CREATE INDEX idx_delta_symbols_symbol ON delta_symbols(symbol);
CREATE INDEX idx_episode_commits_commit ON episode_commits(commit_sha);
"""


def initialize_database(path: Path, force: bool = False) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if not force:
            raise FileExistsError(f"database already exists: {path}; use --force")
        path.unlink()
    connection = sqlite3.connect(str(path))
    connection.executescript(SCHEMA)
    return connection


def insert_commit(connection: sqlite3.Connection, commit: CommitEvidence) -> None:
    connection.execute(
        """INSERT INTO commits VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            commit.sha,
            commit.parent_sha,
            commit.committed_at,
            commit.author_name,
            commit.author_email,
            commit.subject,
            commit.body,
            commit.pr_number,
            len(commit.files),
            len(commit.deltas),
            commit.documentation_level,
            int(commit.migration_hint),
            int(commit.breaking_hint),
            commit.risk_score,
        ),
    )
    for file_patch in commit.files:
        connection.execute(
            """INSERT INTO files
               (commit_sha, path, old_path, status, category, component)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                commit.sha,
                file_patch.path,
                file_patch.old_path,
                file_patch.status,
                classify_path(file_patch.path),
                infer_component(file_patch.path),
            ),
        )
    for delta in commit.deltas:
        cursor = connection.execute(
            """INSERT INTO deltas
               (commit_sha, path, category, component, change_kind, old_text,
                new_text, hunk_header, confidence, risk_score)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                commit.sha,
                delta.path,
                delta.category,
                delta.component,
                delta.change_kind,
                delta.old_text,
                delta.new_text,
                delta.hunk_header,
                delta.confidence,
                delta.risk_score,
            ),
        )
        delta_id = int(cursor.lastrowid)
        for symbol in delta.symbols:
            connection.execute(
                "INSERT OR IGNORE INTO delta_symbols VALUES (?, ?)",
                (delta_id, symbol),
            )


def build_episodes(
    connection: sqlite3.Connection,
    commits: Sequence[CommitEvidence],
    episode_days: int,
) -> int:
    eligible = [commit for commit in commits if commit.deltas]
    union_find = UnionFind(len(eligible))
    link_rows: list[tuple[str, str, str, float]] = []

    by_pr: dict[int, int] = {}
    for index, commit in enumerate(eligible):
        if commit.pr_number is None:
            continue
        previous = by_pr.get(commit.pr_number)
        if previous is not None and union_find.union(previous, index):
            link_rows.append(
                (
                    eligible[previous].sha,
                    commit.sha,
                    f"shared_pr:{commit.pr_number}",
                    1.0,
                )
            )
        by_pr[commit.pr_number] = index

    dates = [datetime.fromisoformat(commit.committed_at) for commit in eligible]
    group_members: dict[int, set[int]] = defaultdict(set)
    for index in range(len(eligible)):
        group_members[union_find.find(index)].add(index)

    def bounded_union(left: int, right: int) -> bool:
        left_root = union_find.find(left)
        right_root = union_find.find(right)
        if left_root == right_root:
            return False
        combined = group_members[left_root] | group_members[right_root]
        if len(combined) > 8:
            return False
        group_dates = [dates[item] for item in combined]
        span_seconds = (max(group_dates) - min(group_dates)).total_seconds()
        if span_seconds > episode_days * 86400:
            return False
        union_find.union(left_root, right_root)
        new_root = union_find.find(left_root)
        group_members.pop(left_root, None)
        group_members.pop(right_root, None)
        group_members[new_root] = combined
        return True

    symbol_frequency: Counter[tuple[str, str]] = Counter()
    commit_symbol_keys: list[set[tuple[str, str]]] = []
    for commit in eligible:
        keys = {
            (delta.path, symbol)
            for delta in commit.deltas
            for symbol in delta.symbols
            if len(symbol) >= 5
            and symbol.lower() not in IGNORED_SYMBOLS
            and not symbol.startswith(("include:", "TableGen."))
            and not symbol.isupper()
        }
        commit_symbol_keys.append(keys)
        symbol_frequency.update(keys)

    subject_stop_words = {
        "add",
        "added",
        "change",
        "clang",
        "delete",
        "llvm",
        "mlir",
        "more",
        "remove",
        "rename",
        "support",
        "update",
    }
    subject_terms = [
        {
            term.lower()
            for term in re.findall(r"[A-Za-z_][A-Za-z0-9_]{3,}", commit.subject)
            if term.lower() not in subject_stop_words
        }
        for commit in eligible
    ]

    recent_by_symbol: dict[tuple[str, str], int] = {}
    for index, commit in enumerate(eligible):
        if not LIFECYCLE_RE.search(commit.subject):
            continue
        for key in commit_symbol_keys[index]:
            if symbol_frequency[key] > 8:
                continue
            previous = recent_by_symbol.get(key)
            if previous is not None:
                elapsed = abs((dates[index] - dates[previous]).total_seconds())
                shares_subject_term = bool(
                    subject_terms[index] & subject_terms[previous]
                )
                if elapsed <= episode_days * 86400 and shares_subject_term:
                    if bounded_union(previous, index):
                        path, symbol = key
                        link_rows.append(
                            (
                                eligible[previous].sha,
                                commit.sha,
                                f"shared_symbol_and_path:{path}:{symbol}",
                                0.85,
                            )
                        )
            recent_by_symbol[key] = index

    groups: dict[int, list[int]] = defaultdict(list)
    for index in range(len(eligible)):
        groups[union_find.find(index)].append(index)

    for indices in groups.values():
        members = [eligible[index] for index in indices]
        members.sort(key=lambda item: item.committed_at)
        digest = hashlib.sha1(
            "\n".join(sorted(member.sha for member in members)).encode("ascii")
        ).hexdigest()[:12]
        episode_id = f"ep-{digest}"
        representative = max(members, key=lambda item: item.risk_score)
        component_counts = Counter(
            component for member in members for component in member.components
        )
        component = (
            component_counts.most_common(1)[0][0] if component_counts else "unknown"
        )
        risk = max(member.risk_score for member in members)
        if len(members) > 1:
            risk = min(10.0, risk + min(1.5, 0.25 * (len(members) - 1)))
        connection.execute(
            """INSERT INTO episodes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                episode_id,
                representative.subject,
                members[0].committed_at,
                members[-1].committed_at,
                len(members),
                sum(len(member.deltas) for member in members),
                component,
                max(member.documentation_level for member in members),
                risk,
            ),
        )
        for member in members:
            connection.execute(
                "INSERT INTO episode_commits VALUES (?, ?)",
                (episode_id, member.sha),
            )

    connection.executemany(
        "INSERT OR IGNORE INTO commit_links VALUES (?, ?, ?, ?)", link_rows
    )
    return len(groups)


def _count_commits(
    repo: Path, revision: str, since: datetime, until: datetime
) -> int:
    output = run_git(
        repo,
        [
            "rev-list",
            "--count",
            "--no-merges",
            f"--since={since.isoformat()}",
            f"--until={until.isoformat()}",
            revision,
        ],
    )
    return int(output.strip())


def build_ledger(
    repo: Path,
    revision: str,
    database: Path,
    since: Optional[datetime] = None,
    until: Optional[datetime] = None,
    years: int = 1,
    surfaces: Sequence[str] = DEFAULT_SURFACES,
    episode_days: int = 21,
    max_deltas_per_file: int = 250,
    force: bool = False,
) -> dict[str, object]:
    resolved_revision, revision_time = validate_repo(repo, revision)
    until = until or revision_time
    if since is None:
        since = (
            one_calendar_year_before(until)
            if years == 1
            else until.replace(year=until.year - years)
        )
    if since >= until:
        raise ValueError("--since must be earlier than --until")

    total_commits = _count_commits(repo, resolved_revision, since, until)
    connection = initialize_database(database, force=force)
    commits: list[CommitEvidence] = []
    try:
        metadata = {
            "schema_version": "1",
            "repo_path": str(repo.resolve()),
            "revision": revision,
            "resolved_revision": resolved_revision,
            "since": since.isoformat(),
            "until": until.isoformat(),
            "surface_paths": json.dumps(list(surfaces)),
            "total_upstream_commits": str(total_commits),
            "construction": "deterministic-no-llm",
        }
        connection.executemany(
            "INSERT INTO metadata VALUES (?, ?)", metadata.items()
        )

        for index, (fields, patch) in enumerate(
            iter_git_patch_records(
                repo, resolved_revision, since, until, surfaces
            ),
            start=1,
        ):
            sha, parents, committed_at, author_name, author_email, subject, body = (
                fields
            )
            parent_sha = parents.split()[0] if parents else ""
            files = parse_file_patches(patch)
            message = f"{subject}\n{body}".strip()
            deltas = extract_deltas(
                files, message, max_deltas_per_file=max_deltas_per_file
            )
            pr_match = PR_NUMBER_RE.search(subject)
            evidence = CommitEvidence(
                sha=sha,
                parent_sha=parent_sha,
                committed_at=committed_at,
                author_name=author_name,
                author_email=author_email,
                subject=subject,
                body=body,
                pr_number=int(pr_match.group(1)) if pr_match else None,
                files=files,
                deltas=deltas,
                documentation_level=documentation_level(message, deltas),
                migration_hint=bool(MIGRATION_HINT_RE.search(message)),
                breaking_hint=bool(BREAKING_HINT_RE.search(message)),
                risk_score=max(
                    (delta.risk_score for delta in deltas), default=0.0
                ),
            )
            insert_commit(connection, evidence)
            commits.append(evidence)
            if index % 250 == 0:
                connection.commit()
                logger.info(
                    "processed %d candidate commits (%d with contract deltas)",
                    index,
                    sum(bool(item.deltas) for item in commits),
                )

        episode_count = build_episodes(connection, commits, episode_days)
        connection.execute(
            "INSERT INTO metadata VALUES (?, ?)",
            ("candidate_commits", str(len(commits))),
        )
        connection.execute(
            "INSERT INTO metadata VALUES (?, ?)",
            (
                "commits_with_deltas",
                str(sum(bool(item.deltas) for item in commits)),
            ),
        )
        connection.execute(
            "INSERT INTO metadata VALUES (?, ?)",
            ("episode_count", str(episode_count)),
        )
        connection.commit()
        connection.execute("ANALYZE")
        connection.execute("PRAGMA optimize")
        connection.commit()
        return ledger_stats(connection)
    finally:
        connection.close()


def ledger_stats(connection: sqlite3.Connection) -> dict[str, object]:
    metadata = dict(connection.execute("SELECT key, value FROM metadata"))

    def grouped(query: str) -> dict[str, int]:
        return {
            str(key): int(value) for key, value in connection.execute(query)
        }

    counts = connection.execute(
        """SELECT
             (SELECT COUNT(*) FROM commits),
             (SELECT COUNT(*) FROM commits WHERE delta_count > 0),
             (SELECT COUNT(*) FROM files),
             (SELECT COUNT(*) FROM deltas),
             (SELECT COUNT(*) FROM delta_symbols),
             (SELECT COUNT(*) FROM episodes),
             (SELECT COUNT(*) FROM episodes WHERE commit_count > 1)
        """
    ).fetchone()
    assert counts is not None
    top_episodes = [
        {
            "id": row[0],
            "title": row[1],
            "component": row[2],
            "commit_count": row[3],
            "delta_count": row[4],
            "risk_score": row[5],
        }
        for row in connection.execute(
            """SELECT id, title, component, commit_count, delta_count, risk_score
               FROM episodes
               ORDER BY risk_score DESC, delta_count DESC
               LIMIT 20"""
        )
    ]
    return {
        "schema_version": metadata.get("schema_version", ""),
        "repo_path": metadata.get("repo_path", ""),
        "revision": metadata.get("resolved_revision", ""),
        "since": metadata.get("since", ""),
        "until": metadata.get("until", ""),
        "total_upstream_commits": int(
            metadata.get("total_upstream_commits", "0")
        ),
        "candidate_commits": counts[0],
        "commits_with_deltas": counts[1],
        "files": counts[2],
        "deltas": counts[3],
        "symbol_links": counts[4],
        "episodes": counts[5],
        "multi_commit_episodes": counts[6],
        "deltas_by_category": grouped(
            "SELECT category, COUNT(*) FROM deltas "
            "GROUP BY category ORDER BY COUNT(*) DESC"
        ),
        "deltas_by_kind": grouped(
            "SELECT change_kind, COUNT(*) FROM deltas "
            "GROUP BY change_kind ORDER BY COUNT(*) DESC"
        ),
        "commits_by_documentation_level": grouped(
            "SELECT documentation_level, COUNT(*) FROM commits "
            "WHERE delta_count > 0 GROUP BY documentation_level "
            "ORDER BY documentation_level"
        ),
        "top_components": grouped(
            "SELECT component, COUNT(*) FROM deltas "
            "GROUP BY component ORDER BY COUNT(*) DESC LIMIT 20"
        ),
        "top_risk_episodes": top_episodes,
    }


def render_markdown_report(stats: dict[str, object], database: Path) -> str:
    lines = [
        "# LLVM Compatibility Ledger — One-Year Build Report",
        "",
        f"- Database: `{database}`",
        f"- Revision: `{stats['revision']}`",
        f"- Window: `{stats['since']}` to `{stats['until']}`",
        f"- Total upstream commits: {stats['total_upstream_commits']:,}",
        f"- Candidate commits touching tracked surfaces: {stats['candidate_commits']:,}",
        f"- Commits with extracted contract deltas: {stats['commits_with_deltas']:,}",
        f"- Files recorded: {stats['files']:,}",
        f"- Contract deltas: {stats['deltas']:,}",
        f"- Symbol links: {stats['symbol_links']:,}",
        f"- Change episodes: {stats['episodes']:,}",
        f"- Multi-commit episodes: {stats['multi_commit_episodes']:,}",
        "",
        "## Delta categories",
        "",
        "| Category | Count |",
        "|---|---:|",
    ]
    for key, value in dict(stats["deltas_by_category"]).items():
        lines.append(f"| {key} | {value:,} |")
    lines.extend(
        [
            "",
            "## Delta kinds",
            "",
            "| Kind | Count |",
            "|---|---:|",
        ]
    )
    for key, value in dict(stats["deltas_by_kind"]).items():
        lines.append(f"| {key} | {value:,} |")
    lines.extend(
        [
            "",
            "## Documentation proxy",
            "",
            "Levels are deterministic message-based proxies, not manually validated labels.",
            "",
            "| Level | Commits | Interpretation |",
            "|---:|---:|---|",
        ]
    )
    interpretations = {
        "0": "No commit message",
        "1": "Message present; no explicit compatibility signal",
        "2": "Changed symbol or breaking-change language mentioned",
        "3": "Migration language present",
        "4": "Migration language and changed symbol both present",
    }
    for key, value in dict(stats["commits_by_documentation_level"]).items():
        lines.append(
            f"| {key} | {value:,} | {interpretations.get(key, '')} |"
        )
    lines.extend(
        [
            "",
            "## Highest-risk episodes",
            "",
            "| Episode | Risk | Commits | Deltas | Component | Title |",
            "|---|---:|---:|---:|---|---|",
        ]
    )
    for episode in list(stats["top_risk_episodes"]):
        title = str(episode["title"]).replace("|", "\\|")
        lines.append(
            f"| {episode['id']} | {episode['risk_score']:.2f} | "
            f"{episode['commit_count']} | {episode['delta_count']} | "
            f"{episode['component']} | {title} |"
        )
    lines.extend(
        [
            "",
            "## Scope and limitations",
            "",
            "- Extraction is deterministic and uses zero LLM tokens.",
            "- The first prototype covers public include trees, TableGen/ODS files, and CMake modules.",
            "- Contract deltas are line-oriented heuristics and retain exact commit/path/hunk evidence.",
            "- Episode clustering uses PR identity and shared distinctive symbols within a bounded time window.",
            "- Documentation levels are proxy labels that require manual validation before publication claims.",
            "- Downstream usage, diagnostics, repair patches, and build verification are not yet linked in schema v1.",
            "",
        ]
    )
    return "\n".join(lines)


def query_ledger(
    database: Path,
    text: str,
    limit: int = 10,
    min_risk: float = 0.0,
    component: Optional[str] = None,
) -> list[dict[str, object]]:
    connection = sqlite3.connect(str(database))
    try:
        like = f"%{text}%"
        component_like = f"%{component}%" if component else "%"
        rows = connection.execute(
            """SELECT DISTINCT
                 e.id, e.title, e.component, e.start_at, e.end_at,
                 e.commit_count, e.delta_count, e.risk_score
               FROM episodes e
               JOIN episode_commits ec ON ec.episode_id = e.id
               JOIN commits c ON c.sha = ec.commit_sha
               LEFT JOIN deltas d ON d.commit_sha = c.sha
               LEFT JOIN delta_symbols ds ON ds.delta_id = d.id
               WHERE e.risk_score >= ?
                 AND e.component LIKE ?
                 AND (
                   e.title LIKE ? OR c.subject LIKE ? OR c.body LIKE ? OR
                   d.path LIKE ? OR d.old_text LIKE ? OR d.new_text LIKE ? OR
                   ds.symbol LIKE ?
                 )
               ORDER BY e.risk_score DESC, e.delta_count DESC
               LIMIT ?""",
            (
                min_risk,
                component_like,
                like,
                like,
                like,
                like,
                like,
                like,
                like,
                limit,
            ),
        ).fetchall()
        results: list[dict[str, object]] = []
        for row in rows:
            episode_id = row[0]
            commits = connection.execute(
                """SELECT c.sha, c.committed_at, c.subject
                   FROM commits c
                   JOIN episode_commits ec ON ec.commit_sha = c.sha
                   WHERE ec.episode_id = ? ORDER BY c.committed_at""",
                (episode_id,),
            ).fetchall()
            deltas = connection.execute(
                """SELECT d.path, d.change_kind, d.old_text, d.new_text,
                          d.confidence, d.risk_score,
                          GROUP_CONCAT(ds.symbol, ', ')
                   FROM deltas d
                   JOIN episode_commits ec ON ec.commit_sha = d.commit_sha
                   LEFT JOIN delta_symbols ds ON ds.delta_id = d.id
                   WHERE ec.episode_id = ? AND (
                     d.path LIKE ? OR d.old_text LIKE ? OR d.new_text LIKE ? OR
                     ds.symbol LIKE ?
                   )
                   GROUP BY d.id
                   ORDER BY d.risk_score DESC, d.confidence DESC
                   LIMIT 12""",
                (episode_id, like, like, like, like),
            ).fetchall()
            results.append(
                {
                    "episode_id": episode_id,
                    "title": row[1],
                    "component": row[2],
                    "start_at": row[3],
                    "end_at": row[4],
                    "commit_count": row[5],
                    "delta_count": row[6],
                    "risk_score": row[7],
                    "commits": [
                        {
                            "sha": item[0],
                            "committed_at": item[1],
                            "subject": item[2],
                        }
                        for item in commits
                    ],
                    "matching_deltas": [
                        {
                            "path": item[0],
                            "change_kind": item[1],
                            "old_text": item[2],
                            "new_text": item[3],
                            "confidence": item[4],
                            "risk_score": item[5],
                            "symbols": item[6] or "",
                        }
                        for item in deltas
                    ],
                }
            )
        return results
    finally:
        connection.close()


def parse_datetime(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise argparse.ArgumentTypeError(
            "timestamps must include an explicit timezone, for example "
            "2025-08-09T00:00:00+00:00"
        )
    return parsed


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser = subparsers.add_parser("build", help="build a SQLite ledger")
    build_parser.add_argument("--repo-path", type=Path, required=True)
    build_parser.add_argument("--revision", default="HEAD")
    build_parser.add_argument("--database", type=Path, required=True)
    build_parser.add_argument("--report", type=Path)
    build_parser.add_argument("--stats-json", type=Path)
    build_parser.add_argument("--since", type=parse_datetime)
    build_parser.add_argument("--until", type=parse_datetime)
    build_parser.add_argument("--years", type=int, default=1)
    build_parser.add_argument("--surface", action="append", dest="surfaces")
    build_parser.add_argument("--episode-days", type=int, default=21)
    build_parser.add_argument("--max-deltas-per-file", type=int, default=250)
    build_parser.add_argument("--force", action="store_true")

    query_parser = subparsers.add_parser("query", help="query change episodes")
    query_parser.add_argument("--database", type=Path, required=True)
    query_parser.add_argument("--text", required=True)
    query_parser.add_argument("--component")
    query_parser.add_argument("--min-risk", type=float, default=0.0)
    query_parser.add_argument("--limit", type=int, default=10)

    stats_parser = subparsers.add_parser("stats", help="print ledger statistics")
    stats_parser.add_argument("--database", type=Path, required=True)

    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    if args.command == "build":
        stats = build_ledger(
            repo=args.repo_path,
            revision=args.revision,
            database=args.database,
            since=args.since,
            until=args.until,
            years=args.years,
            surfaces=args.surfaces or DEFAULT_SURFACES,
            episode_days=args.episode_days,
            max_deltas_per_file=args.max_deltas_per_file,
            force=args.force,
        )
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(
                render_markdown_report(stats, args.database), encoding="utf-8"
            )
        if args.stats_json:
            args.stats_json.parent.mkdir(parents=True, exist_ok=True)
            args.stats_json.write_text(
                json.dumps(stats, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        print(json.dumps(stats, ensure_ascii=False, indent=2))
    elif args.command == "query":
        print(
            json.dumps(
                query_ledger(
                    args.database,
                    args.text,
                    limit=args.limit,
                    min_risk=args.min_risk,
                    component=args.component,
                ),
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        connection = sqlite3.connect(str(args.database))
        try:
            print(
                json.dumps(
                    ledger_stats(connection), ensure_ascii=False, indent=2
                )
            )
        finally:
            connection.close()


if __name__ == "__main__":
    main()
