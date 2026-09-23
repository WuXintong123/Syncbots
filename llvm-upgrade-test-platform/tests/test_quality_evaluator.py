import json
import tempfile
import unittest
from pathlib import Path

from scripts.evaluate_retrieval_quality import audit_ablation, audit_index


ROOT = Path(__file__).resolve().parents[1]


class QualityEvaluatorTest(unittest.TestCase):
    def test_index_audit_is_aggregate_only(self):
        result = audit_index(ROOT / "knowledge" / "llvm-migration-cards.sqlite")
        self.assertGreater(result["cards"], 0)
        self.assertIn("mean_evidence_quality", result)
        self.assertEqual(result["forbidden_metadata_keys"], [])
        serialized = json.dumps(result)
        self.assertNotIn("old_text", serialized)
        self.assertNotIn("new_text", serialized)

    def test_ablation_audit_omits_repository_names(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "summary_codex_category2_x.json").write_text(json.dumps({
                "test_category": "category2", "total": 2, "passed": 1,
                "build_success": 2, "test_success": 1,
                "knowledge_runs": 0, "knowledge_delivery_success": 0,
            }), encoding="utf-8")
            (root / "summary_codex_syncbots_x.json").write_text(json.dumps({
                "test_category": "syncbots", "total": 2, "passed": 2,
                "build_success": 2, "test_success": 2,
                "knowledge_runs": 2, "knowledge_delivery_success": 2,
                "repo": "private-repository", "instance_id": "private-instance",
            }), encoding="utf-8")
            result = audit_ablation(root)
        self.assertEqual(result["comparison"]["syncbots_minus_category2_pass_rate"], 0.5)
        self.assertNotIn("private-repository", json.dumps(result))
        self.assertNotIn("private-instance", json.dumps(result))


if __name__ == "__main__":
    unittest.main()
