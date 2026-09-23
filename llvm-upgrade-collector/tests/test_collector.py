import json
import os
import tempfile
import unittest
from unittest import mock

from llvm_upgrade_collector.build_dataset import (
    build_instance,
    is_valid_instance,
    main as build_dataset,
)
from llvm_upgrade_collector.utils import detect_llvm_upgrade
from llvm_upgrade_collector.validate_cases import validate_candidates


SUBMODULE_DIFF = """diff --git a/third_party/llvm-project b/third_party/llvm-project
index 1111111..2222222 160000
--- a/third_party/llvm-project
+++ b/third_party/llvm-project
@@ -1 +1 @@
-Subproject commit 1111111111111111111111111111111111111111
+Subproject commit 2222222222222222222222222222222222222222
diff --git a/compiler/fix.cc b/compiler/fix.cc
index aaaaaaa..bbbbbbb 100644
--- a/compiler/fix.cc
+++ b/compiler/fix.cc
@@ -1 +1 @@
-oldApi();
+newApi();
"""


class FakeGitHubRepo:
    def get_pr_for_commit(self, sha):
        return {
            "number": 42,
            "title": "Integrate LLVM at 2222222",
            "body": "Compatibility fixes",
            "html_url": "https://github.com/acme/demo/pull/42",
            "merged_at": "2026-01-02T03:04:05Z",
        }


class BuildInstanceTest(unittest.TestCase):
    def test_required_fields_and_dependency_change(self):
        raw = {
            "sha": "a" * 40,
            "parent_sha": "b" * 40,
            "repo": "iree-org/iree",
            "message": "Integrate LLVM at 2222222",
            "diff": SUBMODULE_DIFF,
            "html_url": "https://github.com/iree-org/iree/commit/" + "a" * 40,
        }
        instance = build_instance(raw, gh_repo=FakeGitHubRepo(), fetch_pr=True)

        self.assertEqual(instance["project_name"], "IREE")
        self.assertEqual(instance["pr_number"], 42)
        self.assertEqual(instance["merged_date"], "2026-01-02T03:04:05Z")
        self.assertEqual(instance["before_commit"], "b" * 40)
        self.assertEqual(instance["old_llvm_commit_or_version"], "1" * 40)
        self.assertEqual(instance["new_llvm_commit_or_version"], "2" * 40)
        self.assertEqual(instance["dependency_update_file"], "third_party/llvm-project")
        self.assertNotIn("compiler/fix.cc", instance["dependency_patch"])
        self.assertTrue(is_valid_instance(instance))

    def test_rejects_unchanged_dependency(self):
        raw = {
            "sha": "a" * 40,
            "parent_sha": "b" * 40,
            "repo": "iree-org/iree",
            "message": "Integrate LLVM",
            "diff": SUBMODULE_DIFF.replace("2" * 40, "1" * 40),
        }
        self.assertFalse(is_valid_instance(build_instance(raw, fetch_pr=False)))

    def test_dependency_only_record_is_excluded(self):
        dependency_only_diff = SUBMODULE_DIFF.split(
            "diff --git a/compiler/fix.cc", 1
        )[0]
        raw = {
            "sha": "c" * 40,
            "parent_sha": "d" * 40,
            "repo": "iree-org/iree",
            "message": "Routine dependency maintenance",
            "diff": dependency_only_diff,
        }
        with tempfile.TemporaryDirectory() as temp:
            raw_path = os.path.join(temp, "raw.jsonl")
            output_path = os.path.join(temp, "candidates.jsonl")
            with open(raw_path, "w", encoding="utf-8") as output:
                output.write(json.dumps(raw) + "\n")
            build_dataset(raw_path, output_path, fetch_pr=False)
            with open(output_path, encoding="utf-8") as source:
                records = [json.loads(line) for line in source]
        self.assertEqual(records, [])


class DiffSelectionTest(unittest.TestCase):
    def test_dependency_diff_matches_without_llvm_in_commit_name(self):
        matched, reasons = detect_llvm_upgrade(
            "Routine compatibility fixes", SUBMODULE_DIFF
        )
        self.assertTrue(matched)
        self.assertEqual(
            reasons,
            ["diff_dependency_change", "diff_non_dependency_change"],
        )

    def test_dependency_only_diff_does_not_match(self):
        dependency_only_diff = SUBMODULE_DIFF.split(
            "diff --git a/compiler/fix.cc", 1
        )[0]
        matched, reasons = detect_llvm_upgrade(
            "Routine dependency maintenance", dependency_only_diff
        )
        self.assertFalse(matched)
        self.assertEqual(reasons, [])

    def test_commit_name_does_not_match_without_dependency_diff(self):
        source_only_diff = """diff --git a/compiler/fix.cc b/compiler/fix.cc
--- a/compiler/fix.cc
+++ b/compiler/fix.cc
@@ -1 +1 @@
-oldApi();
+newApi();
"""
        matched, reasons = detect_llvm_upgrade(
            "Integrate LLVM at 2222222", source_only_diff
        )
        self.assertFalse(matched)
        self.assertEqual(reasons, [])


class ValidateCandidatesTest(unittest.TestCase):
    def test_only_qualified_cases_reach_verified_output(self):
        with tempfile.TemporaryDirectory() as temp:
            candidates = os.path.join(temp, "candidates.jsonl")
            verified = os.path.join(temp, "verified.jsonl")
            results = os.path.join(temp, "results")
            rows = [
                {"instance_id": "acme__one-1", "repo": "acme/one"},
                {"instance_id": "acme__two-2", "repo": "acme/two"},
            ]
            with open(candidates, "w", encoding="utf-8") as output:
                for row in rows:
                    output.write(json.dumps(row) + "\n")

            def fake_validation(**kwargs):
                iid = kwargs["instance"]["instance_id"]
                qualified = iid.endswith("-1")
                return {
                    "instance_id": iid,
                    "qualified": qualified,
                    "validation_status": "qualified" if qualified else "before_failed",
                    "failure_type": "MLIR API error" if qualified else "",
                }

            with mock.patch(
                "llvm_upgrade_collector.validate_cases.run_platform_validation",
                side_effect=fake_validation,
            ):
                stats = validate_candidates(
                    input_file=candidates,
                    output=verified,
                    platform_dir=temp,
                    results_dir=results,
                )

            self.assertEqual(stats["qualified"], 1)
            with open(verified, encoding="utf-8") as source:
                record = json.loads(source.readline())
            self.assertTrue(record["qualified"])
            self.assertEqual(record["failure_type"], "MLIR API error")
            with open(verified + ".rejected", encoding="utf-8") as source:
                rejected = json.loads(source.readline())
            self.assertFalse(rejected["qualified"])


if __name__ == "__main__":
    unittest.main()
