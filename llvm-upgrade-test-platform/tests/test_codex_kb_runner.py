import os
import json
import sys
import tempfile
import tomllib
import unittest
from unittest import mock
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from codex_kb_runner import (  # noqa: E402
    build_codex_command,
    compact_migration_context,
    expose_skill_to_repository,
    render_upgrade_prompt,
    validate_upgrade_skill,
    disabled_upgrade_skill_paths,
    validate_result_profile,
)


class SkillIntegrationTest(unittest.TestCase):
    def test_minimal_prompt_retains_task_commands_and_limits_without_expert_strategy(self):
        prompt = render_upgrade_prompt(
            repo_name="llvm/circt", repo_path="/repo", llvm_dep_type="submodule",
            llvm_dep_path="llvm", llvm_before="old-revision", llvm_after="target-revision",
            test_category="category2", prompt_profile="minimal-no-skill-v1",
            build_commands=["cmake -B build", "cmake --build build"],
            test_commands=["ctest --test-dir build"], max_builds=3, max_validations=4,
        )
        for required in ["old-revision", "target-revision", "cmake -B build",
                         "cmake --build build", "ctest --test-dir build",
                         "3 complete builds", "4 complete", "weaken assertions",
                         "Compiler and test diagnostics", "one independent complete"]:
            self.assertIn(required, prompt)
        for removed in ["$upgrade-llvm-dependencies", "root cause", "equivalent wrappers",
                        "KB_REPAIR_EVIDENCE", "TEST_CONTRACT_EVIDENCE",
                        "override Skill command discovery", "smallest semantic"]:
            self.assertNotIn(removed, prompt)

    def test_minimal_prompt_rejects_other_categories_and_missing_commands(self):
        for category in ("category1", "syncbots"):
            with self.subTest(category=category), self.assertRaisesRegex(ValueError, "only supported for category2"):
                render_upgrade_prompt(
                    repo_name="llvm/circt", repo_path="/repo", llvm_dep_type="submodule",
                    llvm_dep_path="llvm", llvm_before="old", llvm_after="new",
                    test_category=category, prompt_profile="minimal-no-skill-v1",
                )
        with self.assertRaisesRegex(ValueError, "concrete build and test"):
            render_upgrade_prompt(
                repo_name="llvm/circt", repo_path="/repo", llvm_dep_type="submodule",
                llvm_dep_path="llvm", llvm_before="old", llvm_after="new",
                test_category="category2", prompt_profile="minimal-no-skill-v1",
            )

    def test_disables_skill_source_and_repository_link_without_modifying_either(self):
        with tempfile.TemporaryDirectory() as temp, mock.patch.dict(os.environ, {"HOME": temp, "CODEX_HOME": temp}):
            root = Path(temp)
            source = self._write_skill(root)
            repo = root / "repo"
            target = repo / ".agents/skills/upgrade-llvm-dependencies"
            target.parent.mkdir(parents=True)
            target.symlink_to(source.parent, target_is_directory=True)
            before = source.read_bytes()
            paths = disabled_upgrade_skill_paths(str(repo), str(source))
            self.assertIn(str(source), paths)
            self.assertIn(str(target / "SKILL.md"), paths)
            self.assertTrue(target.is_symlink())
            self.assertEqual(source.read_bytes(), before)
            command = build_codex_command(str(repo), "prompt", disabled_skills=paths)
            config = next(arg for arg in command if arg.startswith("skills.config="))
            parsed = tomllib.loads(config)["skills"]["config"]
            self.assertEqual({item["path"] for item in parsed}, set(paths))
            self.assertTrue(all(item["enabled"] is False for item in parsed))
            self.assertNotIn("mcp_servers", "\n".join(command))

    def test_result_profiles_cannot_share_output_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            record = {"instance_id": "synthetic", "test_category": "category2",
                      "evaluation_protocol": "three-way-mcp-v3"}
            Path(temp, "results.jsonl").write_text(json.dumps(record) + "\n")
            validate_result_profile(temp, "category2", "standard")
            with self.assertRaisesRegex(ValueError, "separate results directory"):
                validate_result_profile(temp, "category2", "minimal-no-skill-v1")

    def _write_skill(self, root: Path) -> Path:
        skill_dir = root / "source-skill"
        skill_dir.mkdir()
        skill_file = skill_dir / "SKILL.md"
        skill_file.write_text(
            "---\nname: upgrade-llvm-dependencies\n"
            "description: test\n---\nInstructions\n",
            encoding="utf-8",
        )
        return skill_file

    def test_validates_and_temporarily_exposes_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill_file = self._write_skill(root)
            repo = root / "repo"
            (repo / ".git").mkdir(parents=True)

            self.assertEqual(validate_upgrade_skill(skill_file), skill_file.resolve())
            with expose_skill_to_repository(skill_file, repo) as exposed:
                self.assertTrue(exposed.is_symlink())
                self.assertEqual(
                    (exposed / "SKILL.md").resolve(), skill_file.resolve(),
                )
            self.assertFalse((repo / ".agents").exists())

    def test_preserves_existing_repository_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = self._write_skill(root)
            repo = root / "repo"
            (repo / ".git").mkdir(parents=True)
            existing = repo / ".agents" / "skills" / "upgrade-llvm-dependencies"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text(
                source.read_text(encoding="utf-8"), encoding="utf-8",
            )

            with expose_skill_to_repository(source, repo) as exposed:
                self.assertEqual(exposed, existing)
            self.assertTrue((existing / "SKILL.md").is_file())

    def test_command_uses_outer_harness_instead_of_bubblewrap(self):
        command = build_codex_command("/repos/project", "prompt")

        self.assertEqual(command[:2], ["codex", "exec"])
        self.assertEqual(command.count("exec"), 1)
        self.assertIn("--ephemeral", command)
        self.assertIn("--strict-config", command)
        self.assertIn("--json", command)
        self.assertIn("danger-full-access", command)
        self.assertIn('approval_policy="never"', command)
        self.assertNotIn("workspace-write", command)
        self.assertNotIn("--model", command)
        self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", command)

    def test_command_registers_required_read_only_context_mcp(self):
        command = build_codex_command(
            "/repos/project",
            "prompt",
            migration_context_path="/results/context.json",
            mcp_audit_path="/results/mcp-audit.jsonl",
        )
        rendered = "\n".join(command)

        self.assertIn("mcp_servers.llvm_migration_knowledge.command", rendered)
        self.assertIn("mcp_servers.llvm_migration_knowledge.required=true", rendered)
        self.assertIn('enabled_tools=["get_migration_context"]', rendered)
        self.assertIn("mcp_server.py", rendered)
        self.assertIn("/results/context.json", rendered)

    def test_command_without_knowledge_does_not_register_mcp(self):
        command = build_codex_command("/repos/project", "prompt")

        self.assertNotIn("mcp_servers", "\n".join(command))

    def test_explicit_connection_pins_model_and_api_without_secret(self):
        command = build_codex_command("/repos/project", "prompt", connection={
            "model": "gpt-5.6-sol", "base_url": "https://example.test/v1",
            "env_key": "TEST_API_KEY", "reasoning_effort": "high",
        })
        self.assertIn('model="gpt-5.6-sol"', command)
        self.assertFalse(any(item.startswith("service_tier=") for item in command))
        self.assertIn("--ignore-user-config", command)
        self.assertIn('model_provider="experiment_api"', command)
        self.assertIn('model_providers.experiment_api.env_key="TEST_API_KEY"', command)
        self.assertIn('model_providers.experiment_api.requires_openai_auth=false', command)
        self.assertIn('features.multi_agent=false', command)

    def test_cli_transport_prompt_avoids_native_discovery(self):
        prompt = render_upgrade_prompt(
            repo_name="llvm/circt", repo_path="/repo", llvm_dep_type="submodule",
            llvm_dep_path="llvm", llvm_before="a", llvm_after="b", test_category="syncbots",
            build_commands=["cmake --build build"], test_commands=["ctest"],
            knowledge_client_command="python /client.py --context /context.json --audit /audit.jsonl",
        )
        self.assertIn("do not attempt native MCP tool discovery", prompt)
        self.assertIn("python /client.py", prompt)
        self.assertIn("exact diagnostic", prompt)
        self.assertIn("target LLVM revision", prompt)
        self.assertIn("target declaration", prompt)
        self.assertIn("do not make a first repair", prompt)
        self.assertNotIn("configured for this session", prompt)

    def test_repair_policy_is_syncbots_only(self):
        for category in ("category1", "category2", "syncbots"):
            with self.subTest(category=category):
                prompt = render_upgrade_prompt(
                    repo_name="example/project", repo_path="/repo",
                    llvm_dep_type="submodule", llvm_dep_path="llvm",
                    llvm_before="a", llvm_after="b", test_category=category,
                    build_commands=[] if category == "category1" else ["cmake --build build"],
                    test_commands=[] if category == "category1" else ["ctest"],
                )
                if category == "syncbots":
                    self.assertIn("policy 1-3-4-v1", prompt)
                    self.assertIn("KB_REPAIR_EVIDENCE", prompt)
                    self.assertIn("TEST_CONTRACT_EVIDENCE", prompt)
                    self.assertIn("no reliable card", prompt)
                    self.assertIn("must precede the edit", prompt)
                    self.assertIn("Validate the corrected fixture's IR", prompt)
                else:
                    self.assertNotIn("Knowledge-guided repair gate", prompt)
                    self.assertNotIn("KB_REPAIR_EVIDENCE", prompt)
                    self.assertNotIn("TEST_CONTRACT_EVIDENCE", prompt)
                if category != "category1":
                    self.assertIn("Complete builds: at most 3; complete validations: at most 4", prompt)

    def test_connection_preserves_requested_fast_high_settings(self):
        command = build_codex_command("/repos/project", "prompt", connection={
            "model": "gpt-5.6-sol", "base_url": "https://example.test/v1",
            "env_key": "TEST_API_KEY", "reasoning_effort": "high",
            "service_tier": "fast",
        })
        self.assertIn('model="gpt-5.6-sol"', command)
        self.assertIn('model_reasoning_effort="high"', command)
        self.assertIn('service_tier="fast"', command)

    def test_requested_model_casing_and_no_service_tier(self):
        for tier in (None, ""):
            connection = {
                "model": "GPT-5.6-Sol", "base_url": "https://example.test/v1",
                "env_key": "TEST_API_KEY", "reasoning_effort": "high",
            }
            if tier is not None:
                connection["service_tier"] = tier
            command = build_codex_command("/repos/project", "prompt", connection=connection)
            self.assertIn('model="GPT-5.6-Sol"', command)
            self.assertIn('model_reasoning_effort="high"', command)
            self.assertIn("--ignore-user-config", command)
            self.assertFalse(any("service_tier" in item for item in command))

    def test_compacts_context_for_codex_without_commit_provenance(self):
        context = {
            "retrieval": {"selected_cards": 1},
            "cards": [{
                "card_id": "card-1",
                "evidence_commits": ["a" * 40],
                "refinement_method": "model-review",
                "ai_relevance": "actionable",
                "ai_confidence": 0.9,
                "examples": [
                    {"old_text": str(i), "evidence_commits": ["b" * 40]}
                    for i in range(5)
                ],
            }],
        }

        compact = compact_migration_context(context, max_examples_per_card=3)

        self.assertEqual(len(compact["cards"][0]["examples"]), 3)
        self.assertNotIn("evidence_commits", compact["cards"][0])
        self.assertNotIn("refinement_method", compact["cards"][0])
        self.assertNotIn("ai_relevance", compact["cards"][0])
        self.assertNotIn("ai_confidence", compact["cards"][0])
        self.assertTrue(all(
            "evidence_commits" not in example
            for example in compact["cards"][0]["examples"]
        ))
        self.assertFalse(compact["delivery"]["provenance_commit_hashes_included"])
        self.assertIn("evidence_commits", context["cards"][0])

    def test_prompt_does_not_require_validation_of_every_card(self):
        prompt = render_upgrade_prompt(
            repo_name="openxla/stablehlo", repo_path="/repo", llvm_dep_type="hash_file",
            llvm_dep_path="version.txt", llvm_before="a", llvm_after="b", test_category="syncbots",
            build_commands=["cmake --build build"], test_commands=["ctest"],
        )
        self.assertIn("Do not validate every returned card", prompt)
        self.assertIn("At most two unverified cards", prompt)
        self.assertIn("not proof of target API correctness", prompt)
        self.assertIn("Use focused tests between steps", prompt)
        self.assertIn("unchanged complete scoring commands", prompt)

    def test_category1_prompt_explicitly_invokes_skill_without_dataset_path(self):
        prompt = render_upgrade_prompt(
            repo_name="llvm/circt",
            repo_path="/repos/circt",
            llvm_dep_type="submodule",
            llvm_dep_path="llvm",
            llvm_before="1" * 40,
            llvm_after="2" * 40,
            test_category="category1",
        )

        self.assertTrue(prompt.startswith("$upgrade-llvm-dependencies\n"))
        self.assertIn("llvm_migration_knowledge", prompt)
        self.assertIn("get_migration_context", prompt)
        self.assertNotIn("/results/context.json", prompt)
        self.assertNotIn("out-v2", prompt)
        self.assertNotIn("qualified-dataset", prompt)
        self.assertIn("This is the only Codex session", prompt)
        self.assertIn("No compilation driver", prompt)


if __name__ == "__main__":
    unittest.main()
