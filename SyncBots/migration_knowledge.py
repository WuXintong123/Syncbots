#!/usr/bin/env python3
"""Build and query compact migration cards from an LLVM compatibility ledger."""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import os
import re
import sqlite3
import subprocess
from datetime import datetime
from pathlib import Path


CARD_SCHEMA = """
PRAGMA journal_mode = WAL;
CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE cards (
  id TEXT PRIMARY KEY,
  episode_id TEXT NOT NULL,
  title TEXT NOT NULL,
  component TEXT NOT NULL,
  change_kind TEXT NOT NULL,
  start_at TEXT NOT NULL,
  end_at TEXT NOT NULL,
  risk_score REAL NOT NULL,
  documentation_level INTEGER NOT NULL,
  migration_hint INTEGER NOT NULL,
  breaking_hint INTEGER NOT NULL,
  source_delta_count INTEGER NOT NULL,
  normalized_change_count INTEGER NOT NULL,
  symbols_json TEXT NOT NULL,
  commits_json TEXT NOT NULL,
  examples_json TEXT NOT NULL,
  summary TEXT NOT NULL,
  migration_action TEXT NOT NULL,
  refinement_method TEXT NOT NULL,
  ai_relevance TEXT NOT NULL,
  ai_confidence REAL,
  evidence_quality REAL NOT NULL,
  quality_tier TEXT NOT NULL
);
CREATE TABLE card_symbols (
  card_id TEXT NOT NULL REFERENCES cards(id) ON DELETE CASCADE,
  symbol TEXT NOT NULL,
  PRIMARY KEY (card_id, symbol)
);
CREATE INDEX idx_card_symbols_symbol ON card_symbols(symbol);
CREATE TABLE symbol_frequency (
  symbol TEXT PRIMARY KEY,
  card_count INTEGER NOT NULL
);
CREATE INDEX idx_cards_time ON cards(start_at, end_at);
CREATE INDEX idx_cards_component ON cards(component);
CREATE INDEX idx_cards_risk ON cards(risk_score DESC);
CREATE VIRTUAL TABLE cards_fts USING fts5(
  card_id UNINDEXED, title, component, symbols, contracts,
  tokenize = 'unicode61 remove_diacritics 2 tokenchars ''_:./'''
);
"""

ABI_MARKER_RE = re.compile(
    r"\b(?:LLVM|MLIR|CLANG|FLANG|LLD)_ABI(?:_[A-Z0-9_]+)?\b|"
    r"\bLLVM_EXTERNAL_VISIBILITY\b"
)
WHITESPACE_RE = re.compile(r"\s+")
IDENTIFIER_RE = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]{3,}\b")
QUALIFIED_RE = re.compile(
    r"\b(?:llvm|mlir|clang|flang)::[A-Za-z_][A-Za-z0-9_:]*"
)
INCLUDE_RE = re.compile(
    r"^\s*#\s*include\s*[<\"]((?:llvm|mlir|clang|flang)/[^>\"]+)[>\"]",
    re.MULTILINE,
)
CMAKE_COMMAND_RE = re.compile(
    r"(?im)^\s*([A-Za-z_][A-Za-z0-9_]{4,})\s*\("
)
TABLEGEN_SYMBOL_RE = re.compile(
    r"(?m)^\s*(?:def|class|defm|multiclass)\s+([A-Za-z_][A-Za-z0-9_]*)"
)
GENERIC_SYMBOLS = {
    "getsecond", "llvm_target_definitions", "llvm_link_components", "append",
    "dialectregistry", "range",
    "arrayref", "begin", "build", "class", "const_iterator", "contains",
    "create", "data", "densemap", "dump", "empty", "erase", "error",
    "failure", "getcontext", "getid", "getname", "insert", "iterator",
    "location", "namespace", "parse", "pass", "print", "result", "return",
    "run", "setname", "size", "smallvector", "string", "stringref",
    "success", "type", "value", "values", "verify",
}
# Identifiers that occur in many unrelated LLVM APIs.  They are useful for
# discovery, but are weak evidence that a particular migration card applies.
LOW_SIGNAL_SYMBOLS = GENERIC_SYMBOLS | {
    "Operation", "OperationState", "Value", "Type", "Attribute", "Location",
    "LogicalResult", "MLIRContext", "OpBuilder", "PatternRewriter",
    "StringRef", "ArrayRef", "SmallVector", "DenseMap", "StringMap",
    "PassManager", "Dialect", "Region", "Block", "Builder", "Parser",
}


def _is_strong_symbol(symbol: str) -> bool:
    """Identify symbols with enough lexical specificity for retrieval evidence."""
    bare = symbol.removeprefix("include:")
    if bare.lower() in LOW_SIGNAL_SYMBOLS or len(bare) < 6:
        return False
    return (
        symbol.startswith("include:")
        or "::" in symbol
        or "_" in bare
        or any(char.isupper() for char in bare[1:])
    )


def _card_evidence_quality(row: sqlite3.Row, examples: list[dict]) -> float:
    """Score evidence quality independently from downstream relevance.

    The score is intentionally deterministic and auditable: it measures whether
    a card contains concrete contracts, migration intent, and documented risk.
    It must not make an otherwise unrelated card relevant to a repository.
    """
    symbol_field = "symbols_json" if "symbols_json" in row.keys() else "symbols"
    symbols = [symbol for symbol in json.loads(row[symbol_field] or "[]")
               if _is_strong_symbol(symbol)]
    concrete = 0
    for example in examples:
        if not isinstance(example, dict):
            continue
        old = _compact(example.get("old_text", ""))
        new = _compact(example.get("new_text", ""))
        if old and new and old != new:
            concrete += 1
    score = min(0.35, 0.05 * len(symbols))
    score += min(0.35, 0.08 * concrete)
    score += 0.12 if row["migration_hint"] else 0.0
    score += 0.08 if row["breaking_hint"] else 0.0
    score += min(0.10, 0.025 * int(row["documentation_level"]))
    if row["change_kind"] in {"header_move", "header_reference_change",
                               "rename_or_replacement", "signature_or_contract_change"}:
        score += 0.08
    return min(1.0, round(score, 4))


UNVERIFIED_CARD_CAP = 2
CARD_DELIVERY_POLICY = "priority-with-exploration-v1"


def card_delivery_priority(card: dict[str, object]) -> int:
    """Return the delivery priority derived from downstream applicability."""
    verification = card.get("verification")
    if isinstance(verification, dict):
        value = verification.get("delivery_priority")
        if type(value) is int and value in {0, 1, 2}:
            return value
        if verification.get("is_verifiable"):
            return 1
    applicability = str(card.get("applicability", ""))
    if applicability == "confirmed_exact_contract_use":
        return 0
    if applicability == "confirmed_symbol_use" or card.get("downstream_uses"):
        return 1
    return 2


def annotate_card_priority(card: dict[str, object]) -> dict[str, object]:
    """Label retrieval evidence, without claiming target API verification."""
    priority = card_delivery_priority(card)
    basis = ("downstream_contract_token_match", "downstream_symbol_match", "retrieval_only")
    return {
        **card,
        "delivery_priority": priority,
        "verification": {
            "status": "verifiable" if priority < 2 else "unverified",
            "is_verifiable": priority < 2,
            "delivery_priority": priority,
            "basis": basis[priority],
            "target_contract_verified": False,
        },
    }


def card_priority_counts(cards: list[dict[str, object]]) -> dict[str, int]:
    labels = ("exact_contract_use", "symbol_use", "unverified")
    counts = dict.fromkeys(labels, 0)
    for card in cards:
        counts[labels[card_delivery_priority(card)]] += 1
    return counts


def select_cards_for_delivery(
    cards: list[dict[str, object]],
    limit: int,
    *,
    unverified_cap: int = UNVERIFIED_CARD_CAP,
) -> list[dict[str, object]]:
    """Prefer verifiable evidence, reserving one slot for relevant exploration."""
    if limit < 1:
        return []
    cap = max(0, min(unverified_cap, limit))
    unique = []
    seen_ids = set()
    for card in cards:
        card_id = card.get("card_id")
        if card_id is not None and card_id in seen_ids:
            continue
        if card_id is not None:
            seen_ids.add(card_id)
        unique.append(card)
    ranked = sorted(unique, key=card_delivery_priority)
    verifiable = [card for card in ranked if card_delivery_priority(card) < 2]
    exploratory = [card for card in ranked if card_delivery_priority(card) == 2]
    reserved = int(bool(cap and verifiable and exploratory and limit > 1))
    selected = verifiable[:limit - reserved]
    selected.extend(exploratory[:min(cap, limit - len(selected))])
    return [annotate_card_priority(card) for card in selected]


SOURCE_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx",
    ".inc", ".def", ".td", ".cmake", ".py", ".mlir", ".ll",
}
EXCLUDED_DIRS = {
    ".git", ".hg", ".svn", "build", "llvm-build", "node_modules",
    "third_party/llvm-project", "externals/llvm-project", ".llvm-project",
}


def _compact(text: str) -> str:
    return WHITESPACE_RE.sub(" ", text.strip())


def _is_abi_only(old_text: str, new_text: str) -> bool:
    if not ABI_MARKER_RE.search(old_text + " " + new_text):
        return False
    return _compact(ABI_MARKER_RE.sub("", old_text)) == _compact(
        ABI_MARKER_RE.sub("", new_text)
    )


def _looks_like_public_contract(text: str) -> bool:
    compact = text.strip()
    if not compact or compact.startswith("#include"):
        return False
    if compact.startswith(("#define", "class ", "struct ", "enum ", "using ", "typedef ")):
        return True
    if not compact.endswith(";"):
        return False
    if "(" in compact:
        prefix = compact.split("(", 1)[0].strip()
        return " " in prefix or prefix.startswith(("~", "operator"))
    return bool("=" in compact or re.search(r"\b[A-Za-z_]\w*\s*;", compact))


def _is_actionable_public_delta(row: sqlite3.Row) -> bool:
    if row["category"] != "public_header":
        return True
    kind = row["change_kind"]
    if kind in {"header_move", "header_reference_change"}:
        return True
    if kind == "removed_contract":
        return _looks_like_public_contract(row["old_text"])
    if kind == "signature_or_contract_change":
        return _looks_like_public_contract(row["old_text"]) or _looks_like_public_contract(row["new_text"])
    return True


def _symbol_specificity(symbol: str) -> int:
    if symbol.startswith("include:"):
        return 5
    if "::" in symbol:
        return 4
    if symbol.startswith("TableGen."):
        return 3
    if len(symbol) >= 14:
        return 3
    if len(symbol) >= 8:
        return 2
    return 1


def _query_identifiers(text: str) -> set[str]:
    """Extract meaningful identifiers from contract snippets for exact matching."""
    values = set(QUALIFIED_RE.findall(text or ""))
    values.update(IDENTIFIER_RE.findall(text or ""))
    return {
        value for value in values
        if value.lower() not in GENERIC_SYMBOLS and len(value) >= 6
    }


def _high_signal_usage_symbols(usage: collections.Counter) -> set[str]:
    """Return symbols strong enough to establish a downstream contract use."""
    return {
        symbol for symbol, count in usage.items()
        if not symbol.startswith("include:")
        and symbol.lower() not in LOW_SIGNAL_SYMBOLS
        and ("::" in symbol or "_" in symbol or any(c.isupper() for c in symbol[1:]))
        and (count >= 2 or "::" in symbol)
    }


def _action_for(kind: str, example: dict) -> str:
    old = example.get("old_text", "")
    new = example.get("new_text", "")
    if kind == "header_move":
        return f"Update includes from {old} to {new}."
    if kind == "header_reference_change":
        return f"Update the referenced header from {old} to {new}."
    if kind == "rename_or_replacement":
        return f"Replace downstream uses of `{old}` with `{new}` where applicable."
    if kind == "signature_or_contract_change":
        return f"Adapt downstream calls or overrides from `{old}` to `{new}`."
    if kind == "tablegen_contract_change":
        return f"Update affected TableGen/ODS definitions from `{old}` to `{new}`."
    if kind == "cmake_contract_change":
        return f"Update affected CMake calls from `{old}` to `{new}`."
    return f"Remove or replace downstream reliance on the removed contract `{old}`."


def build_card_index(ledger_path: Path, output_path: Path) -> dict[str, object]:
    source = sqlite3.connect(str(ledger_path))
    source.row_factory = sqlite3.Row
    source_meta = dict(source.execute("SELECT key, value FROM metadata"))
    if output_path.exists():
        output_path.unlink()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    destination = sqlite3.connect(str(output_path))
    destination.executescript(CARD_SCHEMA)

    query = """SELECT
          e.id AS episode_id, e.title, e.start_at, e.end_at,
          e.risk_score AS episode_risk, e.documentation_level,
          d.id AS delta_id, d.change_kind, d.category, d.component, d.path,
          d.old_text, d.new_text, d.hunk_header, d.confidence,
          d.risk_score AS delta_risk,
          c.sha, c.committed_at, c.migration_hint, c.breaking_hint,
          (SELECT json_group_array(symbol)
             FROM delta_symbols ds WHERE ds.delta_id = d.id) AS symbols
        FROM deltas d
        JOIN commits c ON c.sha = d.commit_sha
        JOIN episode_commits ec ON ec.commit_sha = c.sha
        JOIN episodes e ON e.id = ec.episode_id
        WHERE d.change_kind != 'added_contract'
        ORDER BY e.id, d.change_kind, d.component, d.id"""

    cards_written = 0
    abi_only_filtered = 0
    non_actionable_filtered = 0
    source_deltas = 0
    current_key = None
    group: list[sqlite3.Row] = []

    def flush(rows: list[sqlite3.Row]) -> None:
        nonlocal cards_written, abi_only_filtered, non_actionable_filtered, source_deltas
        if not rows:
            return
        source_deltas += len(rows)
        usable = []
        for row in rows:
            if _is_abi_only(row["old_text"], row["new_text"]):
                abi_only_filtered += 1
                continue
            if not _is_actionable_public_delta(row):
                non_actionable_filtered += 1
                continue
            usable.append(row)
        if not usable:
            return

        first = usable[0]
        key_text = "|".join(
            (first["episode_id"], first["change_kind"], first["component"])
        )
        card_id = "card-" + hashlib.sha1(key_text.encode("utf-8")).hexdigest()[:16]
        symbols: set[str] = set()
        commits: dict[str, str] = {}
        migration_hint = False
        breaking_hint = False
        normalized: dict[tuple[str, str, str], dict] = {}
        for row in usable:
            row_symbols = [
                item for item in json.loads(row["symbols"] or "[]") if item
            ]
            symbols.update(row_symbols)
            commits[row["sha"]] = row["committed_at"]
            migration_hint = migration_hint or bool(row["migration_hint"])
            breaking_hint = breaking_hint or bool(row["breaking_hint"])
            normalized_key = (
                _compact(row["old_text"]), _compact(row["new_text"]),
                row["hunk_header"],
            )
            item = normalized.setdefault(
                normalized_key,
                {
                    "old_text": row["old_text"],
                    "new_text": row["new_text"],
                    "hunk_header": row["hunk_header"],
                    "paths": [],
                    "symbols": [],
                    "confidence": 0.0,
                    "risk_score": 0.0,
                    "evidence_commits": [],
                    "occurrences": 0,
                },
            )
            if row["path"] not in item["paths"] and len(item["paths"]) < 12:
                item["paths"].append(row["path"])
            for symbol in row_symbols:
                if symbol not in item["symbols"] and len(item["symbols"]) < 24:
                    item["symbols"].append(symbol)
            if row["sha"] not in item["evidence_commits"]:
                item["evidence_commits"].append(row["sha"])
            item["confidence"] = max(item["confidence"], row["confidence"])
            item["risk_score"] = max(item["risk_score"], row["delta_risk"])
            item["occurrences"] += 1

        ranked = sorted(
            normalized.values(),
            key=lambda item: (
                -max((_symbol_specificity(s) for s in item["symbols"]), default=0),
                -item["risk_score"], -item["confidence"], -item["occurrences"],
                item["old_text"],
            ),
        )
        examples = ranked[:16]
        sorted_symbols = sorted(
            symbols, key=lambda item: (-_symbol_specificity(item), item)
        )[:128]
        sorted_commits = [
            sha for sha, _ in sorted(commits.items(), key=lambda item: item[1])
        ]
        summary = (
            f"{first['title']} ({first['component']}; "
            f"{first['change_kind']}; {len(normalized)} normalized changes)."
        )
        action = _action_for(first["change_kind"], examples[0])
        evidence_quality = _card_evidence_quality(first, examples)
        quality_tier = (
            "high" if evidence_quality >= 0.60 else
            "medium" if evidence_quality >= 0.30 else "low"
        )
        destination.execute(
            "INSERT INTO cards VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                card_id, first["episode_id"], first["title"], first["component"],
                first["change_kind"], first["start_at"], first["end_at"],
                max(row["episode_risk"] for row in usable),
                max(row["documentation_level"] for row in usable),
                int(migration_hint), int(breaking_hint), len(rows), len(normalized),
                json.dumps(sorted_symbols, ensure_ascii=False),
                json.dumps(sorted_commits, ensure_ascii=False),
                json.dumps(examples, ensure_ascii=False), summary, action,
                "deterministic-evidence-summary", "unreviewed", None,
                evidence_quality, quality_tier,
            ),
        )
        destination.executemany(
            "INSERT OR IGNORE INTO card_symbols VALUES (?, ?)",
            ((card_id, symbol) for symbol in symbols),
        )
        contracts = "\n".join(
            f"{item['old_text']} {item['new_text']} {' '.join(item['paths'])}"
            for item in ranked[:64]
        )
        destination.execute(
            "INSERT INTO cards_fts VALUES (?, ?, ?, ?, ?)",
            (
                card_id, first["title"], first["component"],
                " ".join(sorted_symbols), contracts,
            ),
        )
        cards_written += 1

    try:
        for row in source.execute(query):
            key = (row["episode_id"], row["change_kind"], row["component"])
            if current_key is not None and key != current_key:
                flush(group)
                group = []
            current_key = key
            group.append(row)
        flush(group)

        metadata = {
            "schema_version": "2",
            "description": "Compact LLVM upstream migration-card search index",
            "since": source_meta["since"],
            "until": source_meta["until"],
            "llvm_revision": source_meta["resolved_revision"],
            "construction": "deterministic-evidence-grounded",
            "cards": str(cards_written),
            "source_breaking_deltas": str(source_deltas),
            "abi_only_records_filtered": str(abi_only_filtered),
            "non_actionable_records_filtered": str(non_actionable_filtered),
        }
        destination.execute(
            """INSERT INTO symbol_frequency
               SELECT symbol, COUNT(*) FROM card_symbols GROUP BY symbol"""
        )
        destination.executemany(
            "INSERT INTO metadata VALUES (?, ?)", metadata.items()
        )
        destination.commit()
        destination.execute("ANALYZE")
        destination.execute("PRAGMA optimize")
        destination.commit()
        return {key: int(value) if value.isdigit() else value for key, value in metadata.items()}
    finally:
        source.close()
        destination.close()


def _is_excluded(relative: Path, extra_excluded: set[str] | None = None) -> bool:
    value = relative.as_posix()
    excluded = EXCLUDED_DIRS | (extra_excluded or set())
    return (any(value == item or value.startswith(item + "/") for item in excluded)
            or any(part.startswith(("build-", "cmake-build-", "llvm-build-"))
                   for part in relative.parts))


def scan_repo_symbols(
    repo_path: Path,
    max_bytes: int = 128 * 1024 * 1024,
    excluded_paths: tuple[str, ...] = (),
) -> collections.Counter:
    symbols: collections.Counter[str] = collections.Counter()
    # In a real checkout, only tracked downstream files are retrieval evidence.
    # Do not recurse into submodules or pick up generated .inc files in caches.
    tracked = subprocess.run(
        ["git", "-C", str(repo_path), "ls-files", "-z"],
        capture_output=True, timeout=30,
    )
    tracked_paths = (set(tracked.stdout.decode().split("\0"))
                     if tracked.returncode == 0 and (repo_path / ".git").exists() else None)
    tracked_dirs = ({parent.as_posix() for path in tracked_paths
                     for parent in Path(path).parents} if tracked_paths is not None else None)
    symbols.locations = {}  # type: ignore[attr-defined]
    extra_excluded = {Path(item).as_posix().strip("/") for item in excluded_paths if item}
    consumed = 0
    for root, directories, files in os.walk(repo_path):
        root_path = Path(root)
        relative_root = root_path.relative_to(repo_path)
        directories[:] = sorted(
            name for name in directories
            if not _is_excluded(relative_root / name, extra_excluded)
            and not name.startswith("cmake-build-")
            and (tracked_dirs is None or (relative_root / name).as_posix() in tracked_dirs)
        )
        for name in sorted(files):
            path = root_path / name
            relative = path.relative_to(repo_path).as_posix()
            if tracked_paths is not None and relative not in tracked_paths:
                continue
            if name != "CMakeLists.txt" and path.suffix.lower() not in SOURCE_SUFFIXES:
                continue
            try:
                size = path.stat().st_size
            except OSError:
                continue
            if size > 2 * 1024 * 1024 or consumed + size > max_bytes:
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            consumed += size
            for line_number, line in enumerate(text.splitlines(), 1):
                for identifier in set(IDENTIFIER_RE.findall(line)):
                    locations = symbols.locations.setdefault(identifier, [])
                    if len(locations) < 3:
                        locations.append({"path": relative, "line": line_number})
            for include in INCLUDE_RE.findall(text):
                symbols[f"include:{include}"] += 4
                symbols[Path(include).stem] += 2
            for qualified in QUALIFIED_RE.findall(text):
                symbols[qualified] += 4
                symbols[qualified.rsplit("::", 1)[-1]] += 2
            for identifier in IDENTIFIER_RE.findall(text):
                if identifier.lower() in GENERIC_SYMBOLS:
                    continue
                if len(identifier) >= 7 or any(char.isupper() for char in identifier[1:]):
                    symbols[identifier] += 1
            for command in CMAKE_COMMAND_RE.findall(text):
                symbols[command] += 3
            for symbol in TABLEGEN_SYMBOL_RE.findall(text):
                symbols[symbol] += 3
    return symbols


def _usage_components(usage: collections.Counter) -> set[str]:
    components: set[str] = set()
    for symbol in usage:
        if not symbol.startswith("include:"):
            continue
        parts = symbol.removeprefix("include:").split("/")
        if len(parts) < 2 or parts[0] not in {"llvm", "mlir", "clang", "flang", "lld"}:
            continue
        project = parts[0].upper()
        if parts[0] == "mlir" and len(parts) > 2 and parts[1] == "Dialect":
            components.add(f"MLIR/Dialect/{parts[2]}")
        else:
            components.add(f"{project}/{parts[1]}")
    return components


def _git_time(repo: Path | None, revision: str) -> str | None:
    if not repo or not revision or not repo.exists():
        return None
    process = subprocess.run(
        ["git", "-C", str(repo), "show", "-s", "--format=%cI", revision],
        capture_output=True, text=True, timeout=30,
    )
    return process.stdout.strip() if process.returncode == 0 else None


def _time_bounds(repo: Path | None, before: str, after: str) -> tuple[str | None, str | None]:
    values = [_git_time(repo, revision) for revision in (before, after)]
    if not all(values):
        return None, None
    parsed = sorted(datetime.fromisoformat(value) for value in values)
    return parsed[0].isoformat(), parsed[1].isoformat()


def retrieve_context(
    index_path: Path,
    repo_path: Path,
    llvm_repo: Path | None = None,
    llvm_before: str = "",
    llvm_after: str = "",
    limit: int = 80,
    excluded_paths: tuple[str, ...] = (),
    pool_limit: int | None = None,
    query: str = "",
    query_identifiers: tuple[str, ...] | None = None,
) -> dict[str, object]:
    connection = sqlite3.connect(index_path.resolve().as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        metadata = dict(connection.execute("SELECT key, value FROM metadata"))
        usage = scan_repo_symbols(repo_path, excluded_paths=excluded_paths)
        usage_components = _usage_components(usage)
        usage_projects = {item.split("/", 1)[0] for item in usage_components}
        match_weights: collections.defaultdict[str, dict[str, float]] = collections.defaultdict(dict)
        matched: collections.defaultdict[str, set[str]] = collections.defaultdict(set)
        search_usage = usage
        if query:
            search_usage = collections.Counter(
                token for token in (query_identifiers if query_identifiers is not None else IDENTIFIER_RE.findall(query))
                if token.lower() not in GENERIC_SYMBOLS
                and (query_identifiers is not None or "_" in token or any(c.isupper() for c in token[1:]))
            )
        terms = sorted(search_usage, key=lambda item: (-_symbol_specificity(item), -search_usage[item], item))
        for offset in range(0, len(terms), 800):
            batch = terms[offset:offset + 800]
            placeholders = ",".join("?" for _ in batch)
            for row in connection.execute(
                f"""SELECT cs.card_id, cs.symbol, sf.card_count
                    FROM card_symbols cs
                    JOIN symbol_frequency sf ON sf.symbol = cs.symbol
                    WHERE cs.symbol IN ({placeholders})""",
                batch,
            ):
                symbol = row["symbol"]
                idf = max(0.25, math.log((int(metadata["cards"]) + 1) / (row["card_count"] + 1)))
                weight = _symbol_specificity(symbol) * min(3, search_usage[symbol]) * idf
                match_weights[row["card_id"]][symbol] = max(
                    match_weights[row["card_id"]].get(symbol, 0.0), weight
                )
                matched[row["card_id"]].add(symbol)

        # FTS recovers old contract references that are not extracted as symbols.
        for term in terms[:80]:
            if len(term) < 6 or term.startswith("include:"):
                continue
            escaped = term.replace('"', '""')
            try:
                rows = connection.execute(
                    "SELECT card_id, bm25(cards_fts) rank FROM cards_fts "
                    "WHERE cards_fts MATCH ? ORDER BY rank LIMIT 12",
                    (f'"{escaped}"',),
                )
            except sqlite3.OperationalError:
                continue
            for row in rows:
                match_weights[row["card_id"]][f"fts:{term}"] = min(
                    2.0, max(0.2, -row["rank"])
                )

        lower_time, upper_time = _time_bounds(llvm_repo, llvm_before, llvm_after)
        revision_commits = None
        if lower_time and upper_time:
            revisions = subprocess.run(
                ["git", "-C", str(llvm_repo), "rev-list", llvm_after, "^" + llvm_before],
                capture_output=True, text=True, timeout=60,
            )
            if revisions.returncode == 0:
                revision_commits = set(revisions.stdout.splitlines())
        candidates: list[tuple[float, sqlite3.Row]] = []
        contract_matches_by_card: dict[str, list[str]] = {}
        low_evidence_candidates = 0
        generic_filtered = 0
        ids = list(match_weights)
        for offset in range(0, len(ids), 800):
            batch = ids[offset:offset + 800]
            placeholders = ",".join("?" for _ in batch)
            for row in connection.execute(
                f"SELECT * FROM cards WHERE id IN ({placeholders})", batch,
            ):
                if row["ai_relevance"] == "noise":
                    continue
                if revision_commits is not None and not revision_commits.intersection(
                    json.loads(row["commits_json"])
                ):
                    continue
                if "/Dialect/" in row["component"] and row["component"] not in usage_components:
                    dialect = row["component"].rsplit("/", 1)[-1].lower()
                    if not any(dialect in symbol.lower() for symbol in matched[row["id"]]):
                        continue
                if lower_time and upper_time:
                    card_start = datetime.fromisoformat(row["start_at"])
                    card_end = datetime.fromisoformat(row["end_at"])
                    if card_end < datetime.fromisoformat(lower_time) or card_start > datetime.fromisoformat(upper_time):
                        continue
                score = sum(sorted(match_weights[row["id"]].values(), reverse=True)[:8])
                matched_values = set(matched[row["id"]])
                # Prefer cards whose concrete old/new contract text actually
                # occurs in the downstream source. This suppresses cards that
                # merely share a common identifier such as ``TokenType``.
                contract_tokens: set[str] = set()
                for example in json.loads(row["examples_json"]):
                    if not isinstance(example, dict):
                        continue
                    for field in ("old_text", "new_text"):
                        contract_tokens.update(_query_identifiers(example.get(field, "")))
                exact_contract_matches = sorted(
                    token for token in contract_tokens
                    if token in usage and len(token) >= 6
                )
                strong_matches = sorted(
                    token for token in matched_values if _is_strong_symbol(token)
                )
                # Initial retrieval is a precision-oriented step. A card that
                # shares only generic identifiers is retained for explicit
                # diagnostic FTS queries, but cannot enter the initial pool.
                if not strong_matches and not exact_contract_matches and not query:
                    generic_filtered += 1
                    continue
                examples = json.loads(row["examples_json"])
                quality = _card_evidence_quality(row, examples)
                if quality < 0.16:
                    low_evidence_candidates += 1
                if exact_contract_matches:
                    score += min(10.0, 2.5 * len(exact_contract_matches))
                contract_matches_by_card[row["id"]] = exact_contract_matches
                score += min(4.0, 0.8 * len(strong_matches))
                # Quality is a tie-breaker with bounded influence; repository
                # evidence and exact contracts remain the dominant signals.
                score += quality * 2.0
                score += row["risk_score"] * 0.45
                score += row["documentation_level"] * 0.35
                score += row["migration_hint"] * 1.5 + row["breaking_hint"] * 0.75
                if row["change_kind"] in {
                    "header_move", "header_reference_change", "rename_or_replacement",
                }:
                    score += 1.25
                if row["component"] in usage_components:
                    score += 3.0
                elif row["component"].split("/", 1)[0] not in usage_projects:
                    score *= 0.12
                elif "/Dialect/" in row["component"]:
                    score *= 0.3
                else:
                    score *= 0.65
                if "[NFC]" in row["title"] or " NFC" in row["title"]:
                    score *= 0.7
                if row["ai_relevance"] == "actionable":
                    score += 2.0 + (row["ai_confidence"] or 0.0) * 2.0
                candidates.append((score, row))
        candidates.sort(key=lambda item: (-item[0], -item[1]["risk_score"], item[1]["id"]))
        # Drop exact change/revert pairs. Only identical full contract sets are
        # canceled; partial overlaps remain candidates for target verification.
        contracts = {}
        canceled = set()
        for _, row in sorted(candidates, key=lambda item: item[1]["start_at"]):
            evidence = json.loads(row["examples_json"])
            pairs = tuple(sorted(("|".join(item.get("paths", [])),
                                  _compact(item.get("old_text", "")),
                                  _compact(item.get("new_text", ""))) for item in evidence))
            inverse = tuple(sorted((path, new, old) for path, old, new in pairs))
            reverse = contracts.get((row["component"], inverse))
            if pairs and reverse and reverse not in canceled:
                canceled.update((row["id"], reverse))
            else:
                contracts[(row["component"], pairs)] = row["id"]
        candidates = [item for item in candidates if item[1]["id"] not in canceled]

        def serialize(score: float, row: sqlite3.Row) -> dict[str, object]:
            examples = json.loads(row["examples_json"])
            matched_symbols = sorted(matched[row["id"]])
            strong_matches = sorted(
                token for token in matched_symbols if _is_strong_symbol(token)
            )
            # Keep structured old/new contract evidence.  This is more useful to
            # an agent than a card title or an isolated symbol match.
            evidence = [
                {
                    "old_text": item.get("old_text", ""),
                    "new_text": item.get("new_text", ""),
                    "path": item.get("paths", [""])[0] if item.get("paths") else "",
                    "symbols": item.get("symbols", []),
                }
                for item in examples
                if isinstance(item, dict)
            ]
            old_tokens = set()
            for example in examples:
                old_tokens.update(IDENTIFIER_RE.findall(example.get("old_text", "")))
            evidence_symbols = [symbol for symbol in matched_symbols
                                if symbol in old_tokens and symbol.lower() not in GENERIC_SYMBOLS
                                and symbol not in {"APPEND", "Range", "Result", "DialectRegistry"}
                                and len(symbol) >= 6]
        # Exact contract tokens are stronger evidence than a shared symbol. Use
        # their tracked source locations too, while labeling them separately in
        # the applicability field so the agent can still verify the change.
            exact_symbols = [symbol for symbol in contract_matches_by_card.get(row["id"], [])
                             if symbol not in evidence_symbols]
            uses = [dict(location, symbol=symbol, evidence="symbol")
                    for symbol in evidence_symbols
                    for location in usage.locations.get(symbol, [])]
            uses.extend(
                dict(location, symbol=symbol, evidence="exact_contract")
                for symbol in exact_symbols
                for location in usage.locations.get(symbol, [])
            )
            uses = uses[:6]
            applicability = (
                "confirmed_exact_contract_use" if any(item["evidence"] == "exact_contract" for item in uses)
                else "confirmed_symbol_use" if uses else "possible"
            )
            return {
                    "card_id": row["id"],
                    "title": row["title"],
                    "component": row["component"],
                    "change_kind": row["change_kind"],
                    "valid_during": {"start": row["start_at"], "end": row["end_at"]},
                    "risk_score": row["risk_score"],
                    "documentation_level": row["documentation_level"],
                    "retrieval_score": round(score, 3),
                    "matched_symbols": matched_symbols[:16],
                    "match_reasons": {
                        "symbols": matched_symbols[:16],
                        "contract_tokens": contract_matches_by_card.get(row["id"], [])[:12],
                        "strong_symbol_matches": strong_matches[:12],
                        "evidence_quality": _card_evidence_quality(row, examples),
                        "quality_tier": row["quality_tier"],
                    },
                    "applicability": applicability,
                    "downstream_uses": uses,
                    "summary": row["summary"],
                    "migration_action": row["migration_action"],
                    "contract_evidence": evidence[:6],
                    "examples": examples[:6],
                    "evidence_commits": json.loads(row["commits_json"]),
                    "refinement_method": row["refinement_method"],
                    "ai_relevance": row["ai_relevance"],
                    "ai_confidence": row["ai_confidence"],
                }

        pool_size = max(limit, pool_limit or min(120, max(limit * 4, 40)))
        card_pool = select_cards_for_delivery(
            [serialize(score, row) for score, row in candidates],
            pool_size, unverified_cap=pool_size,
        )
        cards = select_cards_for_delivery(card_pool, limit)
        return {
            "schema_version": 1,
            "description": "Repository-relevant LLVM upstream migration context",
            "knowledge_interval": {
                "since": metadata["since"], "until": metadata["until"],
            },
            "revision_time_filter": {
                "start": lower_time, "end": upper_time,
                "applied": bool(lower_time and upper_time),
            },
            "revision_graph_filter": {"applied": revision_commits is not None,
                                      "canceled_cards": len(canceled)},
            "retrieval": {
                "method": "evidence-calibrated-v1",
                "repository_symbols": len(usage),
                "repository_components": sorted(usage_components),
                "candidate_cards": len(candidates),
                "generic_symbol_filtered": generic_filtered,
                "low_evidence_filtered": 0,
                "low_evidence_candidates": low_evidence_candidates,
                "selected_cards": len(cards),
                "delivery_policy": CARD_DELIVERY_POLICY,
                "delivery_priority_counts": card_priority_counts(cards),
                "unverified_card_cap": UNVERIFIED_CARD_CAP,
                "limit": limit,
                "pool_cards": len(card_pool),
            },
            "cards": cards,
            # The MCP server uses this bounded pool for diagnostic follow-up
            # queries without exposing the full knowledge database.
            "card_pool": card_pool,
        }
    finally:
        connection.close()


def write_context(context: dict[str, object], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_name(f".{output_path.name}.tmp")
    temporary.write_text(
        json.dumps(context, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    os.replace(temporary, output_path)
    return output_path.resolve()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    build = subparsers.add_parser("build")
    build.add_argument("--ledger", type=Path, required=True)
    build.add_argument("--output", type=Path, required=True)
    retrieve = subparsers.add_parser("retrieve")
    retrieve.add_argument("--index", type=Path, required=True)
    retrieve.add_argument("--repo", type=Path, required=True)
    retrieve.add_argument("--llvm-repo", type=Path)
    retrieve.add_argument("--llvm-before", default="")
    retrieve.add_argument("--llvm-after", default="")
    retrieve.add_argument("--limit", type=int, default=80)
    retrieve.add_argument("--exclude", action="append", default=[])
    retrieve.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "build":
        print(json.dumps(build_card_index(args.ledger, args.output), indent=2))
    else:
        context = retrieve_context(
            args.index, args.repo, args.llvm_repo,
            args.llvm_before, args.llvm_after, args.limit, tuple(args.exclude),
        )
        path = write_context(context, args.output)
        print(json.dumps({"output": str(path), **context["retrieval"]}, indent=2))


if __name__ == "__main__":
    main()
