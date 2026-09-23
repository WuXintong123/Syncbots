import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, SCRIPTS_DIR)

import run_instance as runner
import validate_instance as validator


def phase(build_ok, test_ok, phase="", error=""):
    return {
        "build_ok": build_ok,
        "test_ok": test_ok,
        "failure_phase": phase,
        "error_message": error,
    }


class CondaEnvironmentTest(unittest.TestCase):
    def test_unconfigured_repo_preserves_existing_environment(self):
        original = {"CUSTOM": "value"}
        self.assertEqual(runner.configure_repo_environment(original, {}), original)

    @mock.patch.object(runner, "resolve_conda_prefix")
    def test_repo_environment_uses_isolated_conda_python(self, resolve_prefix):
        with tempfile.TemporaryDirectory() as prefix:
            os.makedirs(os.path.join(prefix, "bin"))
            python_path = os.path.join(prefix, "bin", "python")
            with open(python_path, "w", encoding="utf-8") as output:
                output.write("")
            resolve_prefix.return_value = prefix
            configured = runner.configure_repo_environment(
                {"PYTHONPATH": "/contaminated", "CUSTOM": "value"},
                {"conda_env": "llvm-upgrade-iree"},
            )
        self.assertEqual(configured["CONDA_DEFAULT_ENV"], "llvm-upgrade-iree")
        self.assertEqual(configured["CONDA_PREFIX"], prefix)
        self.assertEqual(configured["PYTHONPATH"], "")
        self.assertEqual(configured["PYTHONNOUSERSITE"], "1")
        self.assertTrue(configured["PATH"].startswith(os.path.join(prefix, "bin")))
        self.assertEqual(configured["CUSTOM"], "value")

    @mock.patch.object(runner, "resolve_conda_prefix")
    def test_repo_environment_applies_repo_specific_toolchain(self, resolve_prefix):
        with tempfile.TemporaryDirectory() as prefix:
            os.makedirs(os.path.join(prefix, "bin"))
            python_path = os.path.join(prefix, "bin", "python")
            with open(python_path, "w", encoding="utf-8") as output:
                output.write("")
            resolve_prefix.return_value = prefix
            configured = runner.configure_repo_environment(
                {"CC": "/usr/bin/gcc", "CXX": "/usr/bin/g++"},
                {
                    "conda_env": "llvm-upgrade-stablehlo",
                    "env": {
                        "CC": "/usr/bin/clang-19",
                        "CXX": "/usr/bin/clang++-19",
                    },
                },
            )
        self.assertEqual(configured["CC"], "/usr/bin/clang-19")
        self.assertEqual(configured["CXX"], "/usr/bin/clang++-19")


class FindInstanceTest(unittest.TestCase):
    def test_schema_v2_candidate_precedes_legacy_dataset(self):
        instance_id = "acme__demo-abc123"
        with tempfile.TemporaryDirectory() as temp:
            legacy = {"instance_id": instance_id, "schema_version": 1, "source": "legacy"}
            current = {"instance_id": instance_id, "schema_version": 2, "source": "candidate"}
            with open(os.path.join(temp, "demo-dataset.jsonl"), "w", encoding="utf-8") as output:
                output.write(json.dumps(legacy) + "\n")
            with open(
                os.path.join(temp, "acme__demo-candidates.jsonl"), "w", encoding="utf-8"
            ) as output:
                output.write(json.dumps(current) + "\n")

            found = validator.find_instance(temp, instance_id)
            self.assertEqual(found["source"], "candidate")


class ValidateInstanceTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.instance = {
            "instance_id": "acme__demo-abc",
            "repo": "acme/demo",
            "commit_hash": "a" * 40,
            "before_commit": "b" * 40,
            "old_llvm_commit_or_version": "1" * 40,
            "new_llvm_commit_or_version": "2" * 40,
        }
        self.repo_conf = {
            "local_path": self.temp.name,
            "llvm_dep_type": "hash_file",
            "llvm_dep_path": "llvm_version.txt",
        }

    @mock.patch.object(validator, "run_phase")
    def test_qualifies_build_failure_after_healthy_before(self, run_phase):
        run_phase.side_effect = [
            phase(True, True),
            phase(False, None, "build", "foo.cc:9:2: error: no member named getType"),
        ]
        result = validator.validate_instance(self.instance, self.repo_conf)
        self.assertTrue(result["qualified"])
        self.assertEqual(result["validation_status"], "qualified")
        self.assertEqual(result["failure_type"], "C++ compile error")

    @mock.patch.object(validator, "run_phase")
    def test_qualifies_test_failure_after_healthy_before(self, run_phase):
        run_phase.side_effect = [
            phase(True, True),
            phase(True, False, "test", "FileCheck error: CHECK-NEXT failed"),
        ]
        result = validator.validate_instance(self.instance, self.repo_conf)
        self.assertTrue(result["qualified"])
        self.assertEqual(result["failure_type"], "lit/FileCheck test failure")

    @mock.patch.object(validator, "run_phase")
    def test_rejects_unhealthy_before(self, run_phase):
        run_phase.return_value = phase(False, None, "build", "baseline failed")
        result = validator.validate_instance(self.instance, self.repo_conf)
        self.assertFalse(result["qualified"])
        self.assertEqual(result["validation_status"], "before_failed")
        run_phase.assert_called_once()

    @mock.patch.object(validator, "run_phase")
    def test_rejects_dependency_update_that_still_passes(self, run_phase):
        run_phase.side_effect = [phase(True, True), phase(True, True)]
        result = validator.validate_instance(self.instance, self.repo_conf)
        self.assertFalse(result["qualified"])
        self.assertEqual(result["validation_status"], "dependency_update_passed")

    def test_dependency_file_must_match(self):
        with tempfile.TemporaryDirectory() as temp:
            path = os.path.join(temp, "llvm_version.txt")
            with open(path, "w", encoding="utf-8") as output:
                output.write("old\n")
            with self.assertRaisesRegex(RuntimeError, "dependency mismatch"):
                validator.verify_dependency_state(
                    temp, "hash_file", "llvm_version.txt", "new"
                )

    @mock.patch.object(validator, "run_phase")
    def test_rejects_dependency_preparation_failure(self, run_phase):
        run_phase.side_effect = [
            phase(True, True),
            phase(None, None, "prepare", "LLVM submodule mismatch"),
        ]
        result = validator.validate_instance(self.instance, self.repo_conf)
        self.assertFalse(result["qualified"])
        self.assertEqual(result["validation_status"], "dependency_prepare_failed")

    def test_applies_text_dependency_patch(self):
        patch = """diff --git a/llvm_version.cmake b/llvm_version.cmake
--- a/llvm_version.cmake
+++ b/llvm_version.cmake
@@ -1 +1 @@
-set(LLVM_VERSION 18)
+set(LLVM_VERSION 19)
"""
        with tempfile.TemporaryDirectory() as temp:
            subprocess.run(["git", "init", "-q"], cwd=temp, check=True)
            path = os.path.join(temp, "llvm_version.cmake")
            with open(path, "w", encoding="utf-8") as output:
                output.write("set(LLVM_VERSION 18)\n")
            subprocess.run(["git", "add", "llvm_version.cmake"], cwd=temp, check=True)
            validator.apply_dependency_patch(temp, patch)
            with open(path, encoding="utf-8") as source:
                self.assertEqual(source.read(), "set(LLVM_VERSION 19)\n")

    @mock.patch.object(validator, "run_phase")
    def test_infers_patch_mode_for_cmake_dependency(self, run_phase):
        instance = dict(self.instance)
        instance.update({
            "dependency_update_file": "cmake/llvm_version.cmake",
            "dependency_patch": "diff --git a/cmake/llvm_version.cmake b/cmake/llvm_version.cmake\n",
        })
        run_phase.side_effect = [
            phase(True, True),
            phase(False, None, "build", "CMake Error: incompatible LLVM"),
        ]
        result = validator.validate_instance(
            instance, {"local_path": self.temp.name}
        )
        self.assertTrue(result["qualified"])
        self.assertEqual(run_phase.call_args_list[0].kwargs["llvm_dep_type"], "patch")
        self.assertTrue(run_phase.call_args_list[1].kwargs["apply_patch_only"])


class FailureClassificationTest(unittest.TestCase):
    def test_mlir_and_tablegen_categories(self):
        self.assertEqual(
            validator.classify_failure("mlir::Operation has no member named foo", "build"),
            "MLIR API error",
        )
        self.assertEqual(
            validator.classify_failure("mlir-tblgen failed", "build"),
            "TableGen error",
        )


if __name__ == "__main__":
    unittest.main()
