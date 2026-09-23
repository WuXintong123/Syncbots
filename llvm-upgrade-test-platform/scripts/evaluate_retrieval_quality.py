#!/usr/bin/env python3
"""Report aggregate retrieval-quality metrics from saved contexts.

The evaluator intentionally emits counts and rates only. It never prints card
text, source paths, or evaluation instances, which keeps benchmark inputs out
of paper logs and user-facing reports.
"""

from __future__ import annotations

import argparse
import json
import math
import sqlite3
from pathlib import Path


def evaluate(paths: list[Path]) -> dict[str, object]:
    contexts = []
    for path in paths:
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(value, dict) and isinstance(value.get("cards"), list):
            contexts.append(value)
    cards = [card for context in contexts for card in context["cards"]
             if isinstance(card, dict)]
    confirmed = sum(bool(card.get("downstream_uses")) for card in cards)
    qualities = [float(card["match_reasons"]["evidence_quality"])
                 for card in cards
                 if isinstance(card.get("match_reasons"), dict)
                 and "evidence_quality" in card["match_reasons"]]
    retrieval = [context.get("retrieval", {}) for context in contexts]
    return {
        "contexts": len(contexts),
        "initial_cards": len(cards),
        "confirmed_cards": confirmed,
        "confirmed_use_rate": round(confirmed / len(cards), 4) if cards else 0.0,
        "mean_evidence_quality": round(sum(qualities) / len(qualities), 4)
        if qualities else 0.0,
        "candidate_cards": sum(int(item.get("candidate_cards", 0)) for item in retrieval),
        "generic_symbol_filtered": sum(
            int(item.get("generic_symbol_filtered", 0)) for item in retrieval
        ),
        "low_evidence_filtered": sum(
            int(item.get("low_evidence_filtered", 0)) for item in retrieval
        ),
        "method_versions": sorted({str(item.get("method", "legacy")) for item in retrieval}),
    }


def audit_index(path: Path) -> dict[str, object]:
    """Compute paper-facing card quality metrics without returning card text."""
    connection = sqlite3.connect(str(path))
    connection.row_factory = sqlite3.Row
    try:
        metadata = dict(connection.execute("SELECT key, value FROM metadata"))
        rows = connection.execute("SELECT * FROM cards").fetchall()
        symbol_rows = connection.execute(
            "SELECT card_id, symbol FROM card_symbols"
        ).fetchall()
    finally:
        connection.close()
    symbols_by_card: dict[str, list[str]] = {}
    for row in symbol_rows:
        symbols_by_card.setdefault(row["card_id"], []).append(row["symbol"])
    quality_values = []
    complete = 0
    actionable = 0
    ratios = []
    strong = 0
    symbol_total = 0
    for row in rows:
        examples = json.loads(row["examples_json"] or "[]")
        concrete = sum(bool(
            isinstance(item, dict) and item.get("old_text") and item.get("new_text")
            and item.get("old_text") != item.get("new_text")
        ) for item in examples)
        symbols = symbols_by_card.get(row["id"], [])
        symbol_total += len(symbols)
        strong += sum(
            symbol.startswith("include:") or "::" in symbol or "_" in symbol
            or any(char.isupper() for char in symbol[1:])
            for symbol in symbols if len(symbol) >= 6
        )
        if concrete and symbols and row["commits_json"]:
            complete += 1
        actionable += row["ai_relevance"] == "actionable"
        if row["source_delta_count"]:
            ratios.append(row["normalized_change_count"] / row["source_delta_count"])
        quality = min(0.35, 0.05 * sum(
            symbol.startswith("include:") or "::" in symbol or "_" in symbol
            or any(char.isupper() for char in symbol[1:])
            for symbol in symbols if len(symbol) >= 6
        ))
        quality += min(0.35, 0.08 * concrete)
        quality += 0.12 if row["migration_hint"] else 0.0
        quality += 0.08 if row["breaking_hint"] else 0.0
        quality += min(0.10, 0.025 * int(row["documentation_level"]))
        if row["change_kind"] in {
            "header_move", "header_reference_change",
            "rename_or_replacement", "signature_or_contract_change",
        }:
            quality += 0.08
        quality_values.append(min(1.0, round(quality, 4)))
    inverse_pairs = connection_inverse_pairs(path)
    card_count = len(rows)
    return {
        "cards": card_count,
        "source_deltas": int(metadata.get("source_breaking_deltas", 0)),
        "compression_ratio": round(card_count / int(metadata["source_breaking_deltas"]), 6)
        if int(metadata.get("source_breaking_deltas", 0)) else 0.0,
        "evidence_complete_rate": round(complete / card_count, 4) if card_count else 0.0,
        "actionable_review_rate": round(actionable / card_count, 4) if card_count else 0.0,
        "mean_normalization_ratio": round(sum(ratios) / len(ratios), 4) if ratios else 0.0,
        "strong_symbol_rate": round(strong / symbol_total, 4) if symbol_total else 0.0,
        "mean_evidence_quality": round(sum(quality_values) / len(quality_values), 4)
        if quality_values else 0.0,
        "quality_p50": percentile(quality_values, 0.50),
        "quality_p90": percentile(quality_values, 0.90),
        "inverse_contract_pairs": inverse_pairs,
        "forbidden_metadata_keys": sorted(
            key for key in metadata if key.lower() in {
                "dataset", "dataset_path", "source_dataset", "instance_id",
            }
        ),
    }


def percentile(values: list[float], fraction: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, math.ceil(fraction * len(ordered)) - 1))
    return round(ordered[index], 4)


def connection_inverse_pairs(path: Path) -> int:
    """Count complete inverse cards using only normalized contract hashes."""
    connection = sqlite3.connect(str(path))
    rows = connection.execute(
        "SELECT component, examples_json FROM cards ORDER BY id"
    ).fetchall()
    connection.close()
    signatures = {}
    for component, examples_json in rows:
        examples = json.loads(examples_json or "[]")
        pairs = tuple(sorted(
            (str(item.get("old_text", "")).strip(), str(item.get("new_text", "")).strip())
            for item in examples if isinstance(item, dict)
        ))
        if pairs:
            signatures[(component, pairs)] = True
    count = 0
    for component, pairs in list(signatures):
        inverse = tuple(sorted((new, old) for old, new in pairs))
        if (component, inverse) in signatures and pairs != inverse:
            count += 1
    return count // 2


def audit_ablation(results_root: Path) -> dict[str, object]:
    """Aggregate category summaries while omitting repository and instance IDs."""
    groups: dict[str, list[dict]] = {}
    for path in sorted(results_root.rglob("summary_codex_*.json")):
        try:
            summary = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        category = str(summary.get("test_category", ""))
        if category not in {"category1", "category2", "syncbots"}:
            continue
        groups.setdefault(category, []).append(summary)
    aggregate = {}
    for category, values in sorted(groups.items()):
        total = sum(int(item.get("total", 0)) for item in values)
        aggregate[category] = {
            "runs": len(values),
            "instances": total,
            "pass_rate": round(sum(int(item.get("passed", 0)) for item in values) / total, 4)
            if total else 0.0,
            "build_success_rate": round(sum(int(item.get("build_success", 0)) for item in values) / total, 4)
            if total else 0.0,
            "test_pass_rate": round(sum(int(item.get("test_success", 0)) for item in values) / total, 4)
            if total else 0.0,
            "knowledge_delivery_rate": round(
                sum(int(item.get("knowledge_delivery_success", 0)) for item in values)
                / sum(int(item.get("knowledge_runs", 0)) for item in values), 4
            ) if sum(int(item.get("knowledge_runs", 0)) for item in values) else 0.0,
        }
    comparison = {}
    if "category2" in aggregate and "syncbots" in aggregate:
        comparison = {
            "syncbots_minus_category2_pass_rate": round(
                aggregate["syncbots"]["pass_rate"] - aggregate["category2"]["pass_rate"], 4
            ),
            "syncbots_minus_category2_test_pass_rate": round(
                aggregate["syncbots"]["test_pass_rate"] - aggregate["category2"]["test_pass_rate"], 4
            ),
        }
    return {"categories": aggregate, "comparison": comparison}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contexts", nargs="+", type=Path,
                        help="Saved context JSON files (or directories).")
    parser.add_argument("--index", type=Path,
                        help="Also emit structural quality metrics for a card index.")
    parser.add_argument("--results-root", type=Path,
                        help="Also emit aggregate category ablation metrics.")
    args = parser.parse_args()
    paths = []
    for item in args.contexts:
        if item.is_dir():
            paths.extend(sorted(item.rglob("llvm_migration_context.json")))
            paths.extend(sorted(item.rglob("initial_context.json")))
        elif item.is_file():
            paths.append(item)
    result = evaluate(paths)
    if args.index:
        result["index_quality"] = audit_index(args.index)
    if args.results_root:
        result["ablation"] = audit_ablation(args.results_root)
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
