#!/usr/bin/env python3
"""Export a dataset-independent LLVM breaking-change JSONL from a ledger."""

from __future__ import annotations

import argparse
import json
import os
import sqlite3
from pathlib import Path


def export_knowledge(database: Path, output: Path) -> dict[str, object]:
    connection = sqlite3.connect(str(database))
    connection.row_factory = sqlite3.Row
    try:
        metadata = dict(connection.execute("SELECT key, value FROM metadata"))
        delta_count = connection.execute(
            "SELECT COUNT(*) FROM deltas WHERE change_kind != 'added_contract'"
        ).fetchone()[0]
        kind_counts = dict(
            connection.execute(
                """SELECT change_kind, COUNT(*)
                   FROM deltas
                   WHERE change_kind != 'added_contract'
                   GROUP BY change_kind
                   ORDER BY change_kind"""
            )
        )

        header = {
            "record_type": "metadata",
            "schema_version": 1,
            "description": (
                "Public LLVM upstream breaking-change knowledge for one fixed "
                "time interval."
            ),
            "since": metadata["since"],
            "until": metadata["until"],
            "llvm_revision": metadata["resolved_revision"],
            "construction": metadata.get("construction", "deterministic-no-llm"),
            "excluded_change_kinds": ["added_contract"],
            "breaking_change_records": delta_count,
            "records_by_kind": kind_counts,
        }

        output.parent.mkdir(parents=True, exist_ok=True)
        temporary = output.with_name(f".{output.name}.tmp")
        with temporary.open("w", encoding="utf-8") as destination:
            destination.write(json.dumps(header, ensure_ascii=False) + "\n")
            rows = connection.execute(
                """SELECT
                     d.id, d.change_kind, d.category, d.component, d.path,
                     d.old_text, d.new_text, d.hunk_header,
                     d.confidence, d.risk_score,
                     c.sha, c.committed_at, c.subject, c.pr_number,
                     c.documentation_level, c.migration_hint, c.breaking_hint,
                     e.id AS episode_id, e.title AS episode_title,
                     (SELECT json_group_array(symbol)
                        FROM delta_symbols ds WHERE ds.delta_id = d.id) AS symbols
                   FROM deltas d
                   JOIN commits c ON c.sha = d.commit_sha
                   LEFT JOIN episode_commits ec ON ec.commit_sha = c.sha
                   LEFT JOIN episodes e ON e.id = ec.episode_id
                   WHERE d.change_kind != 'added_contract'
                   ORDER BY c.committed_at, c.sha, d.id"""
            )
            written = 0
            for row in rows:
                record = {
                    "record_type": "breaking_change",
                    "change_kind": row["change_kind"],
                    "category": row["category"],
                    "component": row["component"],
                    "path": row["path"],
                    "old_text": row["old_text"],
                    "new_text": row["new_text"],
                    "hunk_header": row["hunk_header"],
                    "symbols": json.loads(row["symbols"] or "[]"),
                    "confidence": row["confidence"],
                    "risk_score": row["risk_score"],
                    "llvm_commit": row["sha"],
                    "committed_at": row["committed_at"],
                    "title": row["subject"],
                    "pr_number": row["pr_number"],
                    "documentation_level": row["documentation_level"],
                    "migration_hint": bool(row["migration_hint"]),
                    "breaking_hint": bool(row["breaking_hint"]),
                    "episode_id": row["episode_id"],
                    "episode_title": row["episode_title"],
                }
                destination.write(json.dumps(record, ensure_ascii=False) + "\n")
                written += 1
        if written != delta_count:
            temporary.unlink(missing_ok=True)
            raise RuntimeError(f"Expected {delta_count} records, exported {written}")
        os.replace(temporary, output)
        return header
    finally:
        connection.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = export_knowledge(args.database, args.output)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
