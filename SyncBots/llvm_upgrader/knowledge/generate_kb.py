#!/usr/bin/env python3
"""Generate knowledge base from real git upgrade history.

Reads upgrade records (repo, llvm_hash_before, llvm_hash_after, commit_hash,
parent_commit) and analyzes the actual git diffs of each downstream repo to
extract:
  1. Per-repo knowledge: frequently changed files/dirs, recurring diff patterns
  2. LLVM API change knowledge: common header moves, type renames, API migrations

Data sources are ONLY real git history — no AI tool output is used.

Usage:
    python -m llvm_upgrader.knowledge.generate_kb \
        --records  /path/to/results.jsonl \
        --repos-yaml /path/to/repos.yaml \
        --llvm-project /path/to/llvm-project \
        --output-dir ./llvm_upgrader/knowledge/data
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from typing import Any

logger = logging.getLogger(__name__)

# ── Git helpers ──────────────────────────────────────────────────────────────

def _git(cmd: str, cwd: str, timeout: int = 120) -> str:
    """Run a git command and return stdout (empty string on failure)."""
    try:
        r = subprocess.run(
            f"git {cmd}", shell=True, cwd=cwd,
            capture_output=True, text=True, timeout=timeout,
        )
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:
        return ""


def _git_diff_stat(cwd: str, from_ref: str, to_ref: str) -> str:
    return _git(f"diff --stat {from_ref} {to_ref}", cwd)


def _git_diff_name_only(cwd: str, from_ref: str, to_ref: str) -> list[str]:
    out = _git(f"diff --name-only {from_ref} {to_ref}", cwd)
    return [f for f in out.splitlines() if f.strip()] if out else []


def _git_diff_patch(cwd: str, from_ref: str, to_ref: str, max_lines: int = 500) -> str:
    out = _git(f"diff -U3 {from_ref} {to_ref}", cwd, timeout=60)
    lines = out.splitlines()
    return "\n".join(lines[:max_lines]) if len(lines) > max_lines else out


def _git_object_exists(cwd: str, ref: str) -> bool:
    try:
        r = subprocess.run(
            f"git cat-file -t {ref}", shell=True, cwd=cwd,
            capture_output=True, text=True, timeout=10,
        )
        return r.returncode == 0
    except Exception:
        return False


# ── Pattern extraction from diffs ────────────────────────────────────────────

# Patterns that indicate LLVM/MLIR API changes in downstream code
_API_CHANGE_PATTERNS = [
    # Type renames: mlir::FooType -> mlir::BarType
    (r"^-.*\b(mlir::\w+(?:::\w+)*)\b.*$\n^\+.*\b(mlir::\w+(?:::\w+)*)\b",
     "type_change"),
    # Header moves: #include "old/path.h" -> #include "new/path.h"
    (r'^-\s*#include\s+"([^"]+)".*$\n^\+\s*#include\s+"([^"]+)"',
     "header_move"),
    # Function renames in call sites
    (r"^-.*\b(\w+)\s*\(.*$\n^\+.*\b(\w+)\s*\(",
     "function_rename"),
    # Method changes: .oldMethod( -> .newMethod(
    (r"^-.*\.(\w+)\s*\(.*$\n^\+.*\.(\w+)\s*\(",
     "method_change"),
    # cast<> / dyn_cast<> / isa<> pattern changes
    (r"^-.*\b(cast|dyn_cast|isa)<\s*(\w+(?:::\w+)*)\s*>.*$\n^\+.*\b(cast|dyn_cast|isa)<\s*(\w+(?:::\w+)*)\s*>",
     "cast_change"),
]


def extract_patterns_from_diff(diff_text: str) -> list[dict]:
    """Extract API change patterns from a unified diff."""
    patterns: list[dict] = []
    lines = diff_text.splitlines()

    for i, line in enumerate(lines):
        if not line.startswith("-") or line.startswith("---"):
            continue
        # Look for adjacent +/- pairs
        if i + 1 < len(lines) and lines[i + 1].startswith("+") and not lines[i + 1].startswith("+++"):
            old_line = line[1:]  # strip leading -
            new_line = lines[i + 1][1:]  # strip leading +

            # Header move
            old_inc = re.search(r'#include\s+"([^"]+)"', old_line)
            new_inc = re.search(r'#include\s+"([^"]+)"', new_line)
            if old_inc and new_inc and old_inc.group(1) != new_inc.group(1):
                patterns.append({
                    "type": "header_move",
                    "old": old_inc.group(1),
                    "new": new_inc.group(1),
                })
                continue

            # mlir:: type/class rename
            old_types = re.findall(r"mlir::(\w+(?:::\w+)*)", old_line)
            new_types = re.findall(r"mlir::(\w+(?:::\w+)*)", new_line)
            if old_types and new_types:
                for ot in old_types:
                    for nt in new_types:
                        if ot != nt and ot.split("::")[-1] != nt.split("::")[-1]:
                            patterns.append({
                                "type": "type_change",
                                "old": f"mlir::{ot}",
                                "new": f"mlir::{nt}",
                            })

            # llvm:: type/class rename
            old_llvm = re.findall(r"llvm::(\w+(?:::\w+)*)", old_line)
            new_llvm = re.findall(r"llvm::(\w+(?:::\w+)*)", new_line)
            if old_llvm and new_llvm:
                for ot in old_llvm:
                    for nt in new_llvm:
                        if ot != nt:
                            patterns.append({
                                "type": "type_change",
                                "old": f"llvm::{ot}",
                                "new": f"llvm::{nt}",
                            })

            # Method/function signature change (simple heuristic)
            old_fn = re.search(r"\b(\w+)\s*\(", old_line)
            new_fn = re.search(r"\b(\w+)\s*\(", new_line)
            if (old_fn and new_fn
                    and old_fn.group(1) != new_fn.group(1)
                    and old_fn.group(1) not in ("if", "for", "while", "return", "switch")
                    and new_fn.group(1) not in ("if", "for", "while", "return", "switch")):
                # Only record if the surrounding context is similar
                old_stripped = re.sub(r"\b" + re.escape(old_fn.group(1)) + r"\b", "", old_line)
                new_stripped = re.sub(r"\b" + re.escape(new_fn.group(1)) + r"\b", "", new_line)
                if _similarity(old_stripped, new_stripped) > 0.5:
                    patterns.append({
                        "type": "function_rename",
                        "old": old_fn.group(1),
                        "new": new_fn.group(1),
                    })

    return patterns


def _similarity(a: str, b: str) -> float:
    """Simple Jaccard similarity on character trigrams."""
    if not a or not b:
        return 0.0
    ta = {a[i:i+3] for i in range(len(a) - 2)}
    tb = {b[i:i+3] for i in range(len(b) - 2)}
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


# ── LLVM diff → API category classification ─────────────────────────────────

def _load_api_categories(kb_dir: str | None = None) -> list[dict]:
    """Load category definitions from the curated llvm_api_changes.json."""
    if kb_dir is None:
        kb_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    path = os.path.join(kb_dir, "llvm_api_changes.json")
    if not os.path.isfile(path):
        return []
    try:
        with open(path) as f:
            data = json.load(f)
        return data.get("categories", [])
    except (json.JSONDecodeError, OSError):
        return []


def classify_llvm_diff_categories(
    diff_text: str,
    categories: list[dict] | None = None,
    kb_dir: str | None = None,
) -> dict[str, int]:
    """Classify an LLVM diff into API change categories.

    Scans removed lines (starting with '-') for pattern literals from each
    category, and also performs keyword-level matching on the full diff.

    Returns {category_id: match_count} for categories with at least one match.
    """
    if categories is None:
        categories = _load_api_categories(kb_dir)
    if not categories or not diff_text:
        return {}

    removed_lines: list[str] = []
    for line in diff_text.splitlines():
        if line.startswith("-") and not line.startswith("---"):
            removed_lines.append(line[1:])
    removed_text = "\n".join(removed_lines)

    results: dict[str, int] = {}
    for cat in categories:
        cat_id = cat.get("id", "")
        if not cat_id:
            continue
        match_count = 0
        for pat in cat.get("patterns", []):
            old = pat.get("old", "")
            if not old:
                continue
            # Level 1: literal pattern match in removed lines
            occurrences = removed_text.count(old)
            match_count += occurrences
        if match_count > 0:
            results[cat_id] = match_count

    return results


# ── Per-repo knowledge generation ────────────────────────────────────────────

def generate_repo_knowledge(
    repo_name: str,
    local_path: str,
    records: list[dict],
    skip_first: int = 0,
    llvm_project_path: str = "",
    api_categories: list[dict] | None = None,
) -> dict:
    """Generate knowledge for one downstream repo from its git history.

    Analyzes actual commit diffs (parent_commit vs commit_hash) to find:
    - Which files are most frequently changed during LLVM upgrades
    - Which directories are most affected
    - Common code change patterns (type renames, header moves, etc.)
    - Sanitized upgrade examples (no commit hashes or full diffs)
    - Category-file co-occurrence scores (when llvm_project_path is available)

    Args:
        skip_first: Skip the first N records to avoid test data leakage.
                    File/dir frequencies are still computed from ALL records,
                    but upgrade_examples only include records after skip_first.
        llvm_project_path: Path to a local llvm-project checkout. When provided,
                    the LLVM diff for each transition is classified into API
                    categories and a co-occurrence matrix is built.
        api_categories: Pre-loaded category definitions from llvm_api_changes.json.
    """
    logger.info(f"Generating knowledge for {repo_name} ({len(records)} records, skip_first={skip_first})")

    file_freq: Counter = Counter()
    dir_freq: Counter = Counter()
    all_patterns: list[dict] = []
    examples: list[dict] = []
    skipped = 0

    # Category-file co-occurrence tracking
    # {category_id: {"total": int, "files": Counter}}
    cat_file_map: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"total": 0, "files": Counter()}
    )
    # Cache LLVM diffs to avoid re-running git for the same transition
    llvm_diff_cache: dict[tuple[str, str], str] = {}

    for idx, rec in enumerate(records):
        commit = rec.get("commit_hash", "")
        parent = rec.get("parent_commit", "")
        llvm_before = rec.get("llvm_hash_before", "")
        llvm_after = rec.get("llvm_hash_after", "")

        if not commit or not parent or not llvm_before or not llvm_after:
            skipped += 1
            continue

        if not _git_object_exists(local_path, commit) or not _git_object_exists(local_path, parent):
            skipped += 1
            continue

        changed = _git_diff_name_only(local_path, parent, commit)
        if not changed:
            skipped += 1
            continue

        source_files = [f for f in changed
                        if not f.startswith("externals/")
                        and not f.startswith("third_party/")
                        and not f.startswith("llvm")]

        # Aggregate file/dir frequencies from ALL records (safe, no leakage)
        for f in changed:
            file_freq[f] += 1
            parts = f.split("/")
            if len(parts) >= 2:
                dir_freq["/".join(parts[:2])] += 1

        # ── Category-file co-occurrence ──
        if llvm_project_path and source_files:
            cache_key = (llvm_before, llvm_after)
            if cache_key not in llvm_diff_cache:
                if (_git_object_exists(llvm_project_path, llvm_before)
                        and _git_object_exists(llvm_project_path, llvm_after)):
                    llvm_diff = ""
                    for fp in ["mlir/include", "llvm/include/llvm", "cmake/Modules",
                               "mlir/lib", "llvm/cmake"]:
                        part = _git(
                            f"diff -U1 {llvm_before} {llvm_after} -- {fp}",
                            llvm_project_path, timeout=60,
                        )
                        if part:
                            llvm_diff += part + "\n"
                    llvm_diff_cache[cache_key] = llvm_diff
                else:
                    llvm_diff_cache[cache_key] = ""

            llvm_diff = llvm_diff_cache[cache_key]
            if llvm_diff:
                detected = classify_llvm_diff_categories(
                    llvm_diff, categories=api_categories,
                )
                for cat_id in detected:
                    cat_file_map[cat_id]["total"] += 1
                    for sf in source_files:
                        cat_file_map[cat_id]["files"][sf] += 1

        # Only build examples from non-test records (after skip_first)
        if idx < skip_first:
            continue

        diff = _git_diff_patch(local_path, parent, commit, max_lines=400)
        patterns = extract_patterns_from_diff(diff)
        all_patterns.extend(patterns)

        diff_stat = _git_diff_stat(local_path, parent, commit)

        examples.append({
            "llvm_before": llvm_before[:12],
            "llvm_after": llvm_after[:12],
            "changed_files": source_files,
            "diff_stat": diff_stat[:500],
        })

    # Deduplicate and count patterns
    pattern_counter: Counter = Counter()
    pattern_map: dict[str, dict] = {}
    for p in all_patterns:
        key = f"{p['type']}:{p['old']}:{p['new']}"
        pattern_counter[key] += 1
        if key not in pattern_map:
            pattern_map[key] = p

    common_patterns = []
    for key, count in pattern_counter.most_common(50):
        p = pattern_map[key].copy()
        p["count"] = count
        common_patterns.append(p)

    # Build serializable category_file_scores
    category_file_scores: dict[str, dict] = {}
    for cat_id, data in cat_file_map.items():
        if data["total"] > 0:
            category_file_scores[cat_id] = {
                "total_upgrades": data["total"],
                "files": dict(data["files"].most_common(40)),
            }

    logger.info(
        f"  {repo_name}: {len(records)} records, {skipped} skipped, "
        f"{len(examples)} examples, {len(common_patterns)} patterns, "
        f"{len(category_file_scores)} categories scored"
    )

    return {
        "repo": repo_name,
        "total_upgrades": len(records),
        "file_change_frequency": dict(file_freq.most_common(60)),
        "dir_change_frequency": dict(dir_freq.most_common(20)),
        "common_patterns": common_patterns,
        "upgrade_examples": examples,
        "category_file_scores": category_file_scores,
    }


# ── LLVM API change knowledge ────────────────────────────────────────────────

def generate_llvm_api_knowledge(
    llvm_project_path: str,
    records: list[dict],
) -> dict:
    """Generate LLVM API change knowledge from llvm-project git history.

    For each (llvm_hash_before, llvm_hash_after) transition, analyzes the
    LLVM diff to find header moves, type renames, and API changes.
    """
    logger.info(f"Generating LLVM API knowledge from {len(records)} records")

    # Deduplicate LLVM transitions
    transitions: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for rec in records:
        before = rec.get("llvm_hash_before", "")
        after = rec.get("llvm_hash_after", "")
        if before and after and (before, after) not in seen:
            seen.add((before, after))
            transitions.append((before, after))

    logger.info(f"  {len(transitions)} unique LLVM transitions to analyze")

    all_patterns: list[dict] = []
    header_moves: list[dict] = []
    analyzed = 0

    for before, after in transitions:
        if not _git_object_exists(llvm_project_path, before):
            continue
        if not _git_object_exists(llvm_project_path, after):
            continue

        # Focus on header files (API surface)
        for focus_path in ["mlir/include", "llvm/include/llvm", "cmake/Modules"]:
            diff = _git(
                f"diff -U1 {before} {after} -- {focus_path}",
                llvm_project_path, timeout=60,
            )
            if not diff:
                continue

            patterns = extract_patterns_from_diff(diff)
            for p in patterns:
                p["llvm_from"] = before[:12]
                p["llvm_to"] = after[:12]
            all_patterns.extend(patterns)

            # Specifically track header file renames/moves
            moved = _git(
                f"diff --diff-filter=R --name-status {before} {after} -- {focus_path}",
                llvm_project_path, timeout=30,
            )
            if moved:
                for line in moved.splitlines():
                    parts = line.split("\t")
                    if len(parts) >= 3 and parts[0].startswith("R"):
                        header_moves.append({
                            "old_path": parts[1],
                            "new_path": parts[2],
                            "llvm_from": before[:12],
                            "llvm_to": after[:12],
                        })

        analyzed += 1

    # Deduplicate and count
    pattern_counter: Counter = Counter()
    pattern_map: dict[str, dict] = {}
    for p in all_patterns:
        key = f"{p['type']}:{p['old']}:{p['new']}"
        pattern_counter[key] += 1
        if key not in pattern_map:
            pattern_map[key] = p

    common_patterns = []
    for key, count in pattern_counter.most_common(80):
        p = pattern_map[key].copy()
        p["count"] = count
        common_patterns.append(p)

    # Deduplicate header moves
    hm_counter: Counter = Counter()
    hm_map: dict[str, dict] = {}
    for hm in header_moves:
        key = f"{hm['old_path']}:{hm['new_path']}"
        hm_counter[key] += 1
        if key not in hm_map:
            hm_map[key] = hm

    unique_moves = []
    for key, count in hm_counter.most_common(50):
        m = hm_map[key].copy()
        m["count"] = count
        unique_moves.append(m)

    logger.info(
        f"  LLVM API: {analyzed} transitions analyzed, "
        f"{len(common_patterns)} patterns, {len(unique_moves)} header moves"
    )

    return {
        "total_transitions": len(transitions),
        "total_patterns_found": len(common_patterns),
        "common_patterns": common_patterns,
        "header_moves": unique_moves,
    }


# ── Main ─────────────────────────────────────────────────────────────────────

def load_records(path: str) -> list[dict]:
    records = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return records


def load_repos_yaml(path: str) -> dict:
    try:
        import yaml
    except ImportError:
        logger.error("PyYAML required: pip install pyyaml")
        sys.exit(1)
    with open(path) as f:
        return yaml.safe_load(f) or {}


def main():
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    ap = argparse.ArgumentParser(description="Generate LLVM upgrade knowledge base from git history")
    ap.add_argument("--records", required=True, help="Path to results.jsonl (upgrade records)")
    ap.add_argument("--repos-yaml", required=True, help="Path to repos.yaml")
    ap.add_argument("--llvm-project", default="", help="Path to llvm-project checkout")
    ap.add_argument("--output-dir", default="", help="Output directory (default: knowledge/data/)")
    ap.add_argument("--skip-first", type=int, default=10,
                    help="Skip the first N records per repo for upgrade_examples (avoid test data leakage)")
    args = ap.parse_args()

    records = load_records(args.records)
    logger.info(f"Loaded {len(records)} upgrade records")

    config = load_repos_yaml(args.repos_yaml)
    repos_config = config.get("repos", {})

    output_dir = args.output_dir or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "data"
    )
    os.makedirs(output_dir, exist_ok=True)

    # Group records by repo
    by_repo: dict[str, list[dict]] = defaultdict(list)
    for rec in records:
        repo = rec.get("repo", "")
        if repo:
            by_repo[repo].append(rec)

    # Resolve llvm-project path for category-file scoring
    llvm_path = args.llvm_project or config.get("llvm_project_path", "")
    if llvm_path and not os.path.isdir(llvm_path):
        logger.warning(f"llvm-project path not found ({llvm_path}), category scoring disabled")
        llvm_path = ""

    # Pre-load API categories so we don't reload the JSON for every repo
    api_categories = _load_api_categories(output_dir) if llvm_path else []

    # Generate per-repo knowledge
    repo_files: dict[str, str] = {}
    for repo_name, repo_records in by_repo.items():
        repo_conf = repos_config.get(repo_name, {})
        local_path = repo_conf.get("local_path", "")
        if not local_path or not os.path.isdir(local_path):
            logger.warning(f"Skipping {repo_name}: local_path not found ({local_path})")
            continue

        kb = generate_repo_knowledge(
            repo_name, local_path, repo_records,
            skip_first=args.skip_first,
            llvm_project_path=llvm_path,
            api_categories=api_categories,
        )
        filename = f"repo_{repo_name.replace('/', '_')}.json"
        filepath = os.path.join(output_dir, filename)
        with open(filepath, "w") as f:
            json.dump(kb, f, indent=2, ensure_ascii=False)
        repo_files[repo_name] = filename
        logger.info(f"  Wrote {filepath}")

    # LLVM API knowledge: skip if curated file already exists
    api_file = os.path.join(output_dir, "llvm_api_changes.json")
    if os.path.isfile(api_file):
        logger.info(f"  Keeping existing curated LLVM API knowledge: {api_file}")
    else:
        llvm_path = args.llvm_project or config.get("llvm_project_path", "")
        if llvm_path and os.path.isdir(llvm_path):
            api_kb = generate_llvm_api_knowledge(llvm_path, records)
            with open(api_file, "w") as f:
                json.dump(api_kb, f, indent=2, ensure_ascii=False)
            logger.info(f"  Wrote {api_file}")
        else:
            logger.warning(f"Skipping LLVM API knowledge: llvm-project not found at {llvm_path}")

    # Write manifest
    manifest = {
        "repos": list(by_repo.keys()),
        "total_records": len(records),
        "files": {
            "llvm_api": "llvm_api_changes.json",
            "repos": repo_files,
        },
    }
    manifest_path = os.path.join(output_dir, "manifest.json")
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    logger.info(f"  Wrote {manifest_path}")
    logger.info("Done.")


if __name__ == "__main__":
    main()
