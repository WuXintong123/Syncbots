import collections
import json
import os
import unittest


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
KNOWLEDGE_PATH = os.path.join(
    ROOT, "knowledge", "llvm-upstream-2024-08-07-to-2026-08-07.jsonl",
)


class IntervalKnowledgeArtifactTest(unittest.TestCase):
    def test_metadata_and_records_are_dataset_independent(self):
        forbidden_keys = {
            "dataset",
            "dataset_path",
            "source_dataset",
            "source_dataset_sha256",
            "instance_id",
            "llvm_hash_before",
            "llvm_hash_after",
            "downstream_commit",
        }
        counts = collections.Counter()
        with open(KNOWLEDGE_PATH, encoding="utf-8") as source:
            metadata = json.loads(next(source))
            for line in source:
                record = json.loads(line)
                self.assertEqual(record["record_type"], "breaking_change")
                self.assertNotEqual(record["change_kind"], "added_contract")
                self.assertTrue(forbidden_keys.isdisjoint(record))
                counts[record["change_kind"]] += 1

        self.assertEqual(metadata["since"], "2024-08-07T18:21:27+00:00")
        self.assertEqual(metadata["until"], "2026-08-07T10:13:15+00:00")
        self.assertTrue(forbidden_keys.isdisjoint(metadata))
        self.assertEqual(sum(counts.values()), metadata["breaking_change_records"])
        self.assertEqual(dict(sorted(counts.items())), metadata["records_by_kind"])


if __name__ == "__main__":
    unittest.main()
