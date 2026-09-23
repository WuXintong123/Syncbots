import json
import os
import sqlite3
import sys
import tempfile
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import migration_knowledge as knowledge


INDEX_PATH = ROOT / "knowledge" / "llvm-migration-cards.sqlite"


class MigrationCardIndexTest(unittest.TestCase):
    def test_delivery_priority_keeps_verified_cards_first_and_caps_unverified(self):
        cards = [
            {"card_id": "unverified-1", "applicability": "possible"},
            {"card_id": "symbol", "applicability": "confirmed_symbol_use"},
            {"card_id": "unverified-2", "applicability": "possible"},
            {"card_id": "exact", "applicability": "confirmed_exact_contract_use"},
            {"card_id": "unverified-3", "applicability": "possible"},
        ]
        selected = knowledge.select_cards_for_delivery(cards, 5)
        self.assertEqual(
            [card["card_id"] for card in selected],
            ["exact", "symbol", "unverified-1", "unverified-2"],
        )

    def test_delivery_priority_respects_small_limit(self):
        cards = [
            {"card_id": "unverified-1", "applicability": "possible"},
            {"card_id": "unverified-2", "applicability": "possible"},
            {"card_id": "unverified-3", "applicability": "possible"},
        ]
        self.assertEqual(
            [card["card_id"] for card in knowledge.select_cards_for_delivery(cards, 2)],
            ["unverified-1", "unverified-2"],
        )

    def test_delivery_priority_uses_explicit_verification_metadata(self):
        card = {
            "card_id": "verified",
            "verification": {"is_verifiable": True, "delivery_priority": 0},
        }
        self.assertEqual(knowledge.card_delivery_priority(card), 0)

    def test_exploration_slot_survives_a_full_high_priority_result(self):
        cards = [
            {"card_id": f"exact-{index}", "applicability": "confirmed_exact_contract_use"}
            for index in range(8)
        ] + [{"card_id": "lead", "applicability": "possible"}]
        selected = knowledge.select_cards_for_delivery(cards, 5)
        self.assertEqual(len(selected), 5)
        self.assertEqual(selected[-1]["card_id"], "lead")
        self.assertEqual(knowledge.card_priority_counts(selected), {
            "exact_contract_use": 4, "symbol_use": 0, "unverified": 1,
        })
        self.assertEqual(len(knowledge.select_cards_for_delivery(cards, 5, unverified_cap=0)), 5)
        self.assertEqual(knowledge.select_cards_for_delivery(cards, 1)[0]["card_id"], "exact-0")
        self.assertEqual(knowledge.select_cards_for_delivery(cards, 0), [])

    def test_delivery_deduplicates_without_mutating_or_claiming_target_verification(self):
        card = {"card_id": "source-use", "downstream_uses": [{"file": "use.cpp", "line": 1}]}
        selected = knowledge.select_cards_for_delivery([card, card], 5)
        self.assertEqual(len(selected), 1)
        self.assertEqual(selected[0]["delivery_priority"], 1)
        self.assertFalse(selected[0]["verification"]["target_contract_verified"])
        self.assertNotIn("verification", card)

    def test_low_evidence_related_cards_remain_in_initial_retrieval(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = root / "repo"
            repo.mkdir()
            (repo / "use.cpp").write_text("void use() { RareLookup(); }\n")
            index = root / "index.sqlite"
            with sqlite3.connect(index) as connection:
                connection.executescript(knowledge.CARD_SCHEMA)
                connection.executemany("INSERT INTO metadata VALUES (?, ?)", [
                    ("cards", "3"),
                    ("since", "2020-01-01T00:00:00+00:00"),
                    ("until", "2030-01-01T00:00:00+00:00"),
                ])
                for number in range(3):
                    card_id = f"lead-{number}"
                    row = {
                        "id": card_id, "episode_id": card_id, "title": "RareLookup migration",
                        "component": "MLIR/IR", "change_kind": "other",
                        "start_at": "2025-01-01T00:00:00+00:00", "end_at": "2025-01-02T00:00:00+00:00",
                        "risk_score": 0.0, "documentation_level": 0, "migration_hint": 0,
                        "breaking_hint": 0, "source_delta_count": 1, "normalized_change_count": 1,
                        "symbols_json": '["RareLookup"]', "commits_json": "[]", "examples_json": "[]",
                        "summary": "", "migration_action": "", "refinement_method": "",
                        "ai_relevance": "", "ai_confidence": None, "evidence_quality": 0.05,
                        "quality_tier": "low",
                    }
                    connection.execute(
                        f"INSERT INTO cards ({','.join(row)}) VALUES ({','.join('?' for _ in row)})",
                        tuple(row.values()),
                    )
                    connection.execute("INSERT INTO card_symbols VALUES (?, ?)", (card_id, "RareLookup"))
                connection.execute("INSERT INTO symbol_frequency VALUES (?, ?)", ("RareLookup", 3))
            context = knowledge.retrieve_context(index, repo, limit=5)
            focused = knowledge.retrieve_context(index, repo, limit=5, query="RareLookup")
        for result in (context, focused):
            self.assertEqual(result["retrieval"]["candidate_cards"], 3)
            self.assertEqual(result["retrieval"]["low_evidence_filtered"], 0)
            self.assertEqual(result["retrieval"]["low_evidence_candidates"], 3)
            self.assertEqual(len(result["cards"]), 2)
            self.assertTrue(all(card["delivery_priority"] == 2 for card in result["cards"]))

    def test_index_is_compact_and_dataset_independent(self):
        connection = sqlite3.connect(str(INDEX_PATH))
        try:
            metadata = dict(connection.execute("SELECT key, value FROM metadata"))
            card_count = connection.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
            noise_count = connection.execute(
                "SELECT COUNT(*) FROM cards WHERE ai_relevance = 'noise'"
            ).fetchone()[0]
        finally:
            connection.close()

        self.assertEqual(card_count, int(metadata["cards"]))
        self.assertEqual(metadata["schema_version"], "2")
        self.assertLess(card_count, int(metadata["source_breaking_deltas"]))
        self.assertGreater(int(metadata["abi_only_records_filtered"]), 0)
        self.assertGreater(int(metadata["non_actionable_records_filtered"]), 0)
        self.assertGreaterEqual(noise_count, 0)
        self.assertNotIn("dataset", metadata)

    def test_retrieval_matches_repo_symbol_and_writes_small_context(self):
        connection = sqlite3.connect(str(INDEX_PATH))
        try:
            symbol, expected_card = connection.execute(
                """SELECT sf.symbol, cs.card_id
                   FROM symbol_frequency sf
                   JOIN card_symbols cs ON cs.symbol = sf.symbol
                   WHERE sf.card_count = 1
                     AND sf.symbol NOT LIKE 'include:%'
                     AND sf.symbol NOT LIKE 'TableGen.%'
                     AND length(sf.symbol) >= 12
                     AND sf.symbol NOT GLOB '*[^A-Za-z0-9_]*'
                   ORDER BY length(sf.symbol) DESC LIMIT 1"""
            ).fetchone()
        finally:
            connection.close()

        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "repo"
            repo.mkdir()
            (repo / "usage.cpp").write_text(
                f"void use() {{ {symbol}(); }}\n", encoding="utf-8"
            )
            context = knowledge.retrieve_context(INDEX_PATH, repo, limit=20)
            output = knowledge.write_context(
                context, Path(temp) / "llvm_migration_context.json",
            )
            serialized = output.read_text(encoding="utf-8")

        self.assertIn(expected_card, {card["card_id"] for card in context["card_pool"]})
        self.assertLessEqual(len(context["cards"]), 20)
        self.assertIn("low_evidence_filtered", context["retrieval"])
        selected = next(card for card in context["card_pool"]
                        if card["card_id"] == expected_card)
        self.assertIn("evidence_quality", selected["match_reasons"])
        self.assertIn("strong_symbol_matches", selected["match_reasons"])
        self.assertNotIn("instance_id", serialized)
        self.assertNotIn("source_dataset", serialized)
        self.assertIn(selected["match_reasons"]["quality_tier"], {"low", "medium", "high"})

    def test_scan_includes_tracked_ir_and_excludes_generated_or_untracked_files(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)
            subprocess.run(["git", "init", "-q", temp], check=True)
            (repo / "test.mlir").write_text("bufferization.to_tensor %arg : memref<2xi32>\n")
            (repo / "untracked.cpp").write_text("PollutionSymbol();\n")
            (repo / "build-upgrade").mkdir()
            (repo / "build-upgrade" / "generated.inc").write_text("GeneratedPollution();\n")
            subprocess.run(["git", "-C", temp, "add", "test.mlir", "build-upgrade"], check=True)
            usage = knowledge.scan_repo_symbols(repo)
            self.assertIn("to_tensor", usage)
            self.assertNotIn("PollutionSymbol", usage)
            self.assertNotIn("GeneratedPollution", usage)
            self.assertEqual(usage.locations["to_tensor"][0]["path"], "test.mlir")


if __name__ == "__main__":
    unittest.main()
