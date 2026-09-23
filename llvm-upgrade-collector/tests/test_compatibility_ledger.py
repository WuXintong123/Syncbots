import sqlite3
import unittest

from llvm_upgrade_collector.compatibility_ledger import (
    SCHEMA,
    CommitEvidence,
    Delta,
    build_episodes,
    documentation_level,
    extract_deltas,
    insert_commit,
    parse_file_patches,
)


HEADER_PATCH = """diff --git a/mlir/include/mlir/IR/OperationSupport.h b/mlir/include/mlir/IR/OperationSupport.h
index 1111111..2222222 100644
--- a/mlir/include/mlir/IR/OperationSupport.h
+++ b/mlir/include/mlir/IR/OperationSupport.h
@@ -42,3 +42,3 @@ class OperationName {
-  StringRef getStringRef() const;
+  StringRef getString() const;
 };
"""


class CompatibilityLedgerTest(unittest.TestCase):
    def test_extracts_header_contract_delta_with_evidence(self):
        files = parse_file_patches(HEADER_PATCH)
        deltas = extract_deltas(files, "Rename getStringRef to getString")

        self.assertEqual(len(files), 1)
        self.assertEqual(len(deltas), 1)
        self.assertEqual(deltas[0].category, "public_header")
        self.assertEqual(deltas[0].change_kind, "rename_or_replacement")
        self.assertEqual(
            set(deltas[0].symbols), {"getStringRef", "getString"}
        )
        self.assertGreaterEqual(deltas[0].confidence, 0.68)

    def test_documentation_proxy_distinguishes_migration_hint(self):
        files = parse_file_patches(HEADER_PATCH)
        deltas = extract_deltas(files, "Rename getStringRef to getString")
        self.assertEqual(
            documentation_level("Rename getStringRef to getString", deltas), 4
        )
        self.assertEqual(
            documentation_level("Refactor operation support", deltas), 1
        )

    def test_episode_clustering_uses_shared_symbol(self):
        delta = Delta(
            path="mlir/include/mlir/IR/OperationSupport.h",
            category="public_header",
            component="MLIR/IR",
            change_kind="signature_or_contract_change",
            old_text="StringRef getStringRef() const;",
            new_text="StringRef getString() const;",
            hunk_header="@@",
            symbols=["OperationName"],
            confidence=0.9,
            risk_score=5.0,
        )

        def make_commit(sha, date, subject):
            return CommitEvidence(
                sha=sha,
                parent_sha="p" * 40,
                committed_at=date,
                author_name="Developer",
                author_email="dev@example.com",
                subject=subject,
                body="",
                pr_number=None,
                files=[],
                deltas=[delta],
                documentation_level=2,
                migration_hint=False,
                breaking_hint=True,
                risk_score=5.0,
            )

        commits = [
            make_commit(
                "a" * 40,
                "2026-01-01T00:00:00+00:00",
                "Introduce new OperationName API",
            ),
            make_commit(
                "b" * 40,
                "2026-01-08T00:00:00+00:00",
                "Remove old OperationName API",
            ),
        ]
        connection = sqlite3.connect(":memory:")
        connection.executescript(SCHEMA)
        for commit in commits:
            insert_commit(connection, commit)
        count = build_episodes(connection, commits, episode_days=21)
        episode = connection.execute(
            "SELECT commit_count FROM episodes"
        ).fetchone()
        self.assertEqual(count, 1)
        self.assertEqual(episode[0], 2)
        connection.close()


if __name__ == "__main__":
    unittest.main()
