#!/usr/bin/env python3
"""Use Codex offline to classify and summarize evidence-grounded migration cards."""

from __future__ import annotations

import argparse
import json
import sqlite3
import subprocess
import tempfile
from pathlib import Path


OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "cards": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "card_id": {"type": "string"},
                    "relevance": {
                        "type": "string",
                        "enum": ["actionable", "noise", "ambiguous"],
                    },
                    "summary": {"type": "string"},
                    "migration_action": {"type": "string"},
                    "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                },
                "required": [
                    "card_id", "relevance", "summary", "migration_action", "confidence",
                ],
                "additionalProperties": False,
            },
        }
    },
    "required": ["cards"],
    "additionalProperties": False,
}


def _card_payload(row: sqlite3.Row) -> dict:
    return {
        "card_id": row["id"],
        "title": row["title"],
        "component": row["component"],
        "change_kind": row["change_kind"],
        "start_at": row["start_at"],
        "end_at": row["end_at"],
        "risk_score": row["risk_score"],
        "documentation_level": row["documentation_level"],
        "migration_hint": bool(row["migration_hint"]),
        "breaking_hint": bool(row["breaking_hint"]),
        "symbols": json.loads(row["symbols_json"]),
        "examples": json.loads(row["examples_json"]),
        "evidence_commits": json.loads(row["commits_json"]),
    }


def refine_batch(
    cards: list[dict],
    workdir: Path,
    timeout: int,
) -> list[dict]:
    prompt = (
        "You are curating public LLVM upstream compatibility evidence into migration cards.\n"
        "For every input card, classify it as actionable for downstream source/build "
        "migration, noise/internal-only, or ambiguous. Rewrite a concise summary and "
        "migration_action. Every claim must be directly supported by old_text/new_text, "
        "symbols, title, and commits in that card. Do not infer downstream examples and "
        "do not invent replacement APIs. If no supported action exists, use relevance "
        "noise or ambiguous and state that no grounded replacement is known. Return one "
        "result for every card_id.\n\nINPUT CARDS:\n"
        + json.dumps(cards, ensure_ascii=False)
    )
    with tempfile.TemporaryDirectory(prefix="llvm-card-refine-") as temp:
        schema_path = Path(temp) / "schema.json"
        result_path = Path(temp) / "result.json"
        schema_path.write_text(json.dumps(OUTPUT_SCHEMA), encoding="utf-8")
        command = [
            "codex", "exec", "--ephemeral", "--sandbox", "read-only",
            "--skip-git-repo-check", "--output-schema", str(schema_path),
            "--output-last-message", str(result_path), "-C", str(workdir),
        ]
        command.append(prompt)
        process = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout,
        )
        if process.returncode:
            raise RuntimeError(
                f"Codex refinement failed ({process.returncode}): "
                f"{process.stderr[-2000:]}"
            )
        result = json.loads(result_path.read_text(encoding="utf-8"))
    expected = {card["card_id"] for card in cards}
    actual = {card["card_id"] for card in result["cards"]}
    if actual != expected:
        raise RuntimeError(
            f"Codex returned mismatched card ids: missing={expected-actual}, extra={actual-expected}"
        )
    return result["cards"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=Path, required=True)
    parser.add_argument("--max-cards", type=int, default=100)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--workdir", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if args.max_cards <= 0 or args.batch_size <= 0:
        parser.error("--max-cards and --batch-size must be positive")

    connection = sqlite3.connect(str(args.index))
    connection.row_factory = sqlite3.Row
    try:
        rows = connection.execute(
            """SELECT * FROM cards
               WHERE ai_relevance = 'unreviewed'
                 AND (migration_hint = 1 OR documentation_level >= 3 OR breaking_hint = 1)
               ORDER BY migration_hint DESC, documentation_level DESC,
                        risk_score DESC, source_delta_count DESC, id
               LIMIT ?""",
            (args.max_cards,),
        ).fetchall()
        completed = 0
        for offset in range(0, len(rows), args.batch_size):
            batch_rows = rows[offset:offset + args.batch_size]
            payload = [_card_payload(row) for row in batch_rows]
            refined = refine_batch(payload, args.workdir, args.timeout)
            for item in refined:
                connection.execute(
                    """UPDATE cards
                       SET ai_relevance = ?, ai_confidence = ?, summary = ?,
                           migration_action = ?, refinement_method = ?
                       WHERE id = ?""",
                    (
                        item["relevance"], item["confidence"], item["summary"],
                        item["migration_action"], "codex-ai-evidence-review",
                        item["card_id"],
                    ),
                )
            connection.commit()
            completed += len(refined)
            print(f"refined {completed}/{len(rows)}", flush=True)
        print(json.dumps({"selected": len(rows), "refined": completed}, indent=2))
    finally:
        connection.close()


if __name__ == "__main__":
    main()
