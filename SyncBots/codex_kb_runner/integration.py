"""Deterministic bridge between the test platform, Codex, a Skill, and KB context."""

from __future__ import annotations

import copy
import json
import os
import re
import sys
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from migration_knowledge import annotate_card_priority

DEFAULT_SKILL_NAME = "upgrade-llvm-dependencies"
MCP_SERVER_CONFIG_NAME = "llvm_migration_knowledge"
MCP_SERVER_NAME = "llvm-migration-knowledge"
MCP_TOOL_NAME = "get_migration_context"
EVALUATION_PROTOCOL = "three-way-mcp-v3"
PROMPT_PROFILES = ("standard", "minimal-no-skill-v1")
CODEX_SANDBOX = "danger-full-access"
CATEGORY_PROFILES = {
    "category1": {
        "label": "knowledge_no_compile_driver",
        "knowledge_enabled": True,
        "compile_driver_enabled": False,
    },
    "category2": {
        "label": "no_knowledge_compile_driver",
        "knowledge_enabled": False,
        "compile_driver_enabled": True,
    },
    "syncbots": {
        "label": "knowledge_compile_driver",
        "knowledge_enabled": True,
        "compile_driver_enabled": True,
    },
}
_TEMPLATE_PATH = Path(__file__).with_name("prompt_template.md")
_MCP_SERVER_PATH = Path(__file__).with_name("mcp_server.py").resolve()
_MINIMAL_TEMPLATE_PATH = Path(__file__).with_name("minimal_prompt_template.md")
_FRONTMATTER_NAME = re.compile(r"(?m)^name:\s*[\"']?([^\s\"']+)")


def get_category_profile(test_category: str) -> dict[str, object]:
    """Return a copy of the three-way ablation profile."""
    try:
        return dict(CATEGORY_PROFILES[test_category])
    except KeyError as error:
        raise ValueError(f"Unknown test category: {test_category}") from error


def validate_prompt_profile(test_category: str, prompt_profile: str) -> None:
    get_category_profile(test_category)
    if prompt_profile not in PROMPT_PROFILES:
        raise ValueError(f"Unknown prompt profile: {prompt_profile}")
    if prompt_profile != "standard" and test_category != "category2":
        raise ValueError("minimal-no-skill-v1 is only supported for category2")


def validate_result_profile(results_dir: str, test_category: str, prompt_profile: str) -> None:
    validate_prompt_profile(test_category, prompt_profile)
    path = Path(results_dir) / "results.jsonl"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if (row.get("test_category", "category1") == test_category
                and row.get("evaluation_protocol") == EVALUATION_PROTOCOL
                and row.get("prompt_profile", "standard") != prompt_profile):
            raise ValueError("Use a separate results directory for each prompt profile")


def disabled_upgrade_skill_paths(
    repo_path: str, skill_path: str, skill_name: str = DEFAULT_SKILL_NAME,
) -> tuple[str, ...]:
    repo = Path(repo_path).resolve()
    candidates = {Path(skill_path).expanduser()} if skill_path else set()
    for parent in (repo, *repo.parents, Path.home()):
        for folder in (".agents", ".codex"):
            candidates.add(parent / folder / "skills" / skill_name / "SKILL.md")
    candidates.add(Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex")))
                   / "skills" / skill_name / "SKILL.md")
    candidates.add(Path("/etc/codex/skills") / skill_name / "SKILL.md")
    paths = set()
    for candidate in candidates:
        if candidate.is_file():
            paths.add(str(candidate.absolute()))
            paths.add(str(candidate.resolve()))
    return tuple(sorted(paths))


def validate_upgrade_skill(
    skill_path: str | os.PathLike[str],
    expected_name: str = DEFAULT_SKILL_NAME,
) -> Path:
    """Require the configured Skill and verify its frontmatter name."""
    path = Path(skill_path).expanduser().resolve()
    if not path.is_file():
        raise RuntimeError(f"Codex upgrade Skill not found: {path}")
    text = path.read_text(encoding="utf-8")
    match = _FRONTMATTER_NAME.search(text)
    actual_name = match.group(1) if match else ""
    if actual_name != expected_name:
        raise RuntimeError(
            f"Codex upgrade Skill name mismatch: expected {expected_name}, "
            f"found {actual_name or '<missing>'} in {path}"
        )
    return path


@contextmanager
def expose_skill_to_repository(
    skill_path: str | os.PathLike[str],
    repo_path: str | os.PathLike[str],
    skill_name: str = DEFAULT_SKILL_NAME,
) -> Iterator[Path]:
    """Make a configured Skill discoverable at the official repository scope.

    A pre-existing repository Skill is validated and preserved. Otherwise a
    temporary symlink is created and removed after the Codex invocation.
    """
    source_file = validate_upgrade_skill(skill_path, skill_name)
    source_dir = source_file.parent
    repo = Path(repo_path).resolve()
    if not (repo / ".git").exists():
        raise RuntimeError(f"Codex working tree is not a Git repository: {repo}")

    agents_dir = repo / ".agents"
    skills_dir = agents_dir / "skills"
    target = skills_dir / skill_name
    created_link = False
    created_skills_dir = False
    created_agents_dir = False

    if target.exists() or target.is_symlink():
        validate_upgrade_skill(target / "SKILL.md", skill_name)
        yield target
        return

    try:
        if not agents_dir.exists():
            agents_dir.mkdir()
            created_agents_dir = True
        if not skills_dir.exists():
            skills_dir.mkdir()
            created_skills_dir = True
        target.symlink_to(source_dir, target_is_directory=True)
        created_link = True
        yield target
    finally:
        if created_link and target.is_symlink():
            target.unlink()
        if created_skills_dir:
            try:
                skills_dir.rmdir()
            except OSError:
                pass
        if created_agents_dir:
            try:
                agents_dir.rmdir()
            except OSError:
                pass


def _source_block(test_category: str, knowledge_client_command: str = "") -> str:
    profile = get_category_profile(test_category)
    if profile["knowledge_enabled"]:
        access = (
            "Use this read-only stdio MCP client through the shell tool to call "
            f"`{MCP_TOOL_NAME}`; do not attempt native MCP tool discovery:\n\n"
            f"```bash\n{knowledge_client_command}\n```\n\n"
            "Run it once without query arguments before editing. After each independent "
            "compiler/linker/test failure run it again, appending `--query 'diagnostic'` "
            "and optionally `--file path --symbols SymbolName`. Do not inspect or modify "
            "the client, context file, service implementation or audit files.\n\n"
        ) if knowledge_client_command else (
            f"A required read-only MCP server `{MCP_SERVER_CONFIG_NAME}` is "
            "configured for this session. Call its "
            f"`{MCP_TOOL_NAME}` tool before making edits. Make an additional focused "
            "call after each independent compiler/linker/test failure, passing the "
            "diagnostic, failing file, and symbols as arguments.\n\n"
        )
        return (
            "## Supplied LLVM migration knowledge\n\n"
            + access +
            "It contains repository-matched migration cards retrieved from the "
            "interval-wide LLVM knowledge base. Treat cards as hypotheses, comparing "
            "their proposed repair to downstream uses and the current diagnostic. "
            "Do not make broad or "
            "speculative edits based on a title, shared generic symbol, or card count. "
            "Delivery priority 0 means a downstream contract-token match, 1 means "
            "a downstream symbol match, and 2 is an unverified exploratory lead. "
            "These are relevance signals, not proof of target API correctness. "
            "At most two unverified cards are supplied per call; when space permits, "
            "one slot is reserved for them even if higher-priority cards fill the limit. "
            "Do not validate every returned card. Unverified cards may guide a focused "
            "inspection or candidate repair, but check the intended change with local "
            "contracts, diagnostics or a focused probe; a card alone is not proof. "
            "The knowledge base is supplementary and may be incomplete or inapplicable. "
            "No matching card does not imply that no repair is needed. Diagnose and repair "
            "using the downstream repository, exact target source and generated headers, "
            "and compiler/test output even when retrieval returns nothing. Target-version "
            "contracts and reproducible diagnostics take precedence over cards. Fix the "
            "first independent failure with the smallest change set, then rebuild/test "
            "before addressing another failure. Avoid editing LLVM submodules or "
            "unrelated components unless the diagnostic proves it is required. "
            "Do not inspect LLVM Git history, generate "
            "an API diff, or search for the source dataset or full knowledge database."
        )
    return (
        "## Knowledge ablation\n\n"
        "No API diff, migration cards, breaking-change knowledge base, or upstream "
        "Git history is provided in this category. Diagnose compatibility failures "
        "from the downstream repository, exact target headers, and compiler/test "
        "output only. Do not search for the source dataset or knowledge database."
    )


def _driver_block(
    test_category: str,
    build_commands: list[str],
    test_commands: list[str],
    repeated_failure_limit: int,
    max_builds: int = 3,
    max_validations: int = 4,
) -> str:
    profile = get_category_profile(test_category)
    if not profile["compile_driver_enabled"]:
        if build_commands or test_commands:
            raise ValueError(
                f"{test_category} must not receive build or test commands"
            )
        return (
            "## No compilation driver\n\n"
            "- Do not run CMake, Ninja, Make, build scripts, tests, or LLVM "
            "dependency setup during this Codex session.\n"
            "- Finish after the compatibility edits. The harness will run a separate "
            "one-shot final validation that will not be returned to Codex."
        )
    if not build_commands or not test_commands:
        raise ValueError("Compilation driver requires concrete build and test commands")
    return (
        "## Compilation driver\n\n"
        "Use the following harness-resolved commands from the working tree. "
        "These are also the final scoring commands and override Skill command discovery. "
        "Use the inherited environment. Do not select another build directory, compiler, "
        "LLVM installation, or a reduced test suite. An existing cache is not evidence "
        "that it matches the target. Run the configure/setup commands first, then build "
        "and test; after repairs use the same configured tree incrementally. "
        "Do not stop at compilation success: test diagnostics are repair inputs too.\n\n"
        "Build/setup commands (in order):\n\n```bash\n"
        + "\n".join(build_commands)
        + "\n```\n\nTest commands (in order):\n\n```bash\n"
        + "\n".join(test_commands)
        + "\n```\n\nThe harness controls the validation budget externally. "
        + f"Complete builds: at most {max_builds}; complete validations: at most {max_validations}."
    )


def compact_migration_context(
    context: dict[str, object],
    *,
    max_examples_per_card: int = 3,
) -> dict[str, object]:
    """Remove provenance noise while retaining evidence needed for code edits.

    Commit hashes are useful for auditing the index but not for an automated
    downstream repair. They are deliberately omitted from Codex input.
    """
    if max_examples_per_card < 1:
        raise ValueError("max_examples_per_card must be positive")
    compact = copy.deepcopy(context)
    cards = compact.get("cards", [])
    if not isinstance(cards, list):
        raise ValueError("migration context cards must be a list")
    def compact_card(card: object) -> None:
        if not isinstance(card, dict):
            return
        card.pop("evidence_commits", None)
        card.pop("refinement_method", None)
        card.pop("ai_relevance", None)
        card.pop("ai_confidence", None)
        examples = card.get("examples", [])
        if not isinstance(examples, list):
            card["examples"] = []
        else:
            card["examples"] = examples[:max_examples_per_card]
            for example in card["examples"]:
                if isinstance(example, dict):
                    example.pop("evidence_commits", None)
        evidence = card.get("contract_evidence", [])
        if isinstance(evidence, list):
            card["contract_evidence"] = evidence[:max_examples_per_card]
        else:
            card["contract_evidence"] = []
        card.update(annotate_card_priority(card))

    for card in cards:
        compact_card(card)
    pool = compact.get("card_pool", [])
    if isinstance(pool, list):
        for card in pool:
            compact_card(card)
    else:
        compact.pop("card_pool", None)
    retrieval = compact.setdefault("retrieval", {})
    if isinstance(retrieval, dict):
        retrieval["delivered_cards"] = len(cards)
        retrieval["max_examples_per_card"] = max_examples_per_card
    compact["delivery"] = {
        "consumer": "codex",
        "provenance_commit_hashes_included": False,
        "dataset_reference_included": False,
    }
    return compact


def render_upgrade_prompt(
    *,
    repo_name: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_before: str,
    llvm_after: str,
    test_category: str,
    build_commands: list[str] | None = None,
    test_commands: list[str] | None = None,
    repeated_failure_limit: int = 2,
    max_builds: int = 3,
    max_validations: int = 4,
    skill_name: str = DEFAULT_SKILL_NAME,
    knowledge_client_command: str = "",
    repair_policy: str = "",
    prompt_profile: str = "standard",
) -> str:
    """Render the selected one-shot benchmark prompt."""
    validate_prompt_profile(test_category, prompt_profile)
    if prompt_profile == "minimal-no-skill-v1":
        if not build_commands or not test_commands:
            raise ValueError("Compilation driver requires concrete build and test commands")
        if knowledge_client_command or repair_policy:
            raise ValueError("Minimal prompts must not receive KB or expert repair policies")
        return _MINIMAL_TEMPLATE_PATH.read_text(encoding="utf-8").format(
            repo_name=repo_name, repo_path=Path(repo_path).resolve(),
            llvm_dep_type=llvm_dep_type, llvm_dep_path=llvm_dep_path,
            llvm_before=llvm_before, llvm_after=llvm_after,
            build_commands="\n".join(build_commands),
            test_commands="\n".join(test_commands),
            max_builds=max_builds, max_validations=max_validations,
        ).rstrip() + "\n"
    template = _TEMPLATE_PATH.read_text(encoding="utf-8")
    prompt = template.format(
        skill_name=skill_name,
        repo_name=repo_name,
        repo_path=Path(repo_path).resolve(),
        llvm_dep_type=llvm_dep_type,
        llvm_dep_path=llvm_dep_path,
        llvm_before=llvm_before,
        llvm_after=llvm_after,
        category_label=get_category_profile(test_category)["label"],
        source_block=_source_block(test_category, knowledge_client_command),
        driver_block=_driver_block(
            test_category, build_commands or [], test_commands or [],
            repeated_failure_limit, max_builds, max_validations,
        ),
    ).rstrip() + "\n"
    if test_category == "syncbots":
        prompt += (
            "\n## Knowledge-guided repair gate (syncbots, policy 1-3-4-v1)\n\n"
            "1. Diagnostic-driven retrieval: use the initial bounded KB result only as "
            "background, not as an edit list. After every independent compiler, linker, "
            "verifier, or test failure, call the supplied read-only MCP tool before repair. "
            "Use query, file, and symbols arguments (CLI: --query, --file, --symbols). The "
            "query must contain the exact diagnostic's relevant technical fragment, error "
            "category, target LLVM revision from this task, component path, and old/new "
            "signature types when known. Do not invent a new signature or include whole "
            "logs/test inputs. Group cascading diagnostics by root cause. If no returned "
            "card matches the exact symbol and failure contract, report 'no reliable card' "
            "and diagnose locally; never force a generic card onto the failure.\n\n"
            "3. Target-contract gate: assess only the card-guided repair you intend to make, "
            "not every returned card. Prefer reading the target declaration in the actual "
            "LLVM/MLIR checkout or generated headers, not another installed version. If "
            "the full card cannot be verified, keep it as an exploratory lead rather than "
            "discarding it solely for missing evidence. Use implementations, downstream "
            "uses, reproducible diagnostics or a focused probe to test a minimal candidate "
            "repair. Check relevant types, overloads, construction and semantic preconditions. "
            "Search all downstream call sites and equivalent wrappers, "
            "excluding vendored/build files. In a brief visible progress message beginning "
            "KB_REPAIR_EVIDENCE, record the candidate card IDs, priority, use-as-lead/accept/reject "
            "decision, known evidence locations, unresolved assumptions, affected downstream locations, "
            "and planned focused validation. This record must precede the edit, not exist "
            "only in private reasoning. Reject cards contradicted by target evidence and "
            "continue with local diagnosis. Do not reproduce card bodies or test inputs.\n\n"
            "4. Test-contract gate: do not make a first repair that changes both a test fixture "
            "and its CHECK expectations, or combines source, fixture and CHECK changes. Never "
            "alter input semantics, remove coverage, weaken assertions or skip failing tests "
            "merely to satisfy FileCheck. For verifier/invalid-type errors, fix the source/type "
            "contract first; changing CHECK cannot fix invalid IR. If target evidence proves "
            "the old fixture is illegal, emit TEST_CONTRACT_EVIDENCE before editing: failing "
            "file, target contract location, reason for invalidity, semantic equivalence and "
            "focused validation command. Validate the corrected fixture's IR before updating "
            "CHECK in a separate repair step. For a CHECK-only change, record why the target "
            "contract changes the expected output; a mismatch alone is not justification. "
            "Use focused tests between steps, then the unchanged complete scoring commands. "
            "These gates do not grant extra complete-build or validation attempts.\n"
        )
    if repair_policy == "stablehlo-evidence-v2" and test_category == "syncbots" and repo_name == "openxla/stablehlo":
        prompt += (
            "\n## StableHLO evidence-v2 execution policy\n\n"
            "This refines the repair gate without changing scoring or validation limits. "
            "Run each setup/build/test command separately in the supplied order. A long "
            "command returning a session ID without an exit code is still running: poll that "
            "same session until it exits. Never start another build, configure the downstream "
            "tree, or declare failure while its LLVM dependency build is active. After a "
            "provider disconnect, inspect the original process/session and saved output, and "
            "consult validation_status from the MCP response; a missing completion event is "
            "not evidence that the command failed. Do not replay successful dependency builds "
            "after downstream-only changes. Use the inherited compiler/environment; inspect "
            "the build script's prerequisites before starting it.\n\n"
            "Budget planning: dependency build and downstream build each consume one full "
            "build attempt, and full tests share the validation counter. Reserve one complete "
            "test attempt. With the default 3-build/4-validation budget, aim for one dependency "
            "build, one downstream build, at most one repaired downstream rebuild and one "
            "full test. Before that repaired rebuild, batch all confirmed call sites for the "
            "same API contract; use targeted object builds from the existing Ninja graph and "
            "single-file lit tests to resolve remaining errors. Targeted successes are not "
            "a substitute for the final complete commands. Never request an over-budget "
            "full build hoping to obtain another diagnostic.\n\n"
            "No reliable card means SEARCH, not guess and not stop: on every focused query "
            "the MCP also searches exact-target LLVM source, including when returned cards "
            "are irrelevant. Inspect target_source_evidence and read surrounding declarations via "
            "git show TARGET_REVISION:path or the verified target checkout. That is reading "
            "a pinned source file, not searching Git history. Search declarations, overload "
            "constraints, implementations and target-version upstream uses with git grep/rg. "
            "Then enumerate downstream wrappers/constructors/template instantiations. If "
            "local evidence remains insufficient, search official LLVM/MLIR upstream source "
            "or documentation using public API symbols only and revalidate any finding "
            "against the exact target revision; latest documentation is not authoritative "
            "for this checkout. Never search benchmark data, expected patches, previous run "
            "artifacts, or downstream upgrade commits. Do not submit private diagnostics or "
            "test inputs to public search. Record SOURCE_SEARCH_EVIDENCE with source locations, "
            "the actual contract and affected sites before a local-evidence repair. If still "
            "unresolved, report the missing evidence rather than inventing a replacement.\n\n"
            "After API compilation succeeds, test failures remain repair work. Determine "
            "whether the failure is verifier legality, transformation semantics or textual "
            "ordering before changing tests. Correct illegal IR or source semantics first; "
            "validate the focused IR and only then separately update expectations when the "
            "target contract justifies it. Preserve the tested feature, quantization/type "
            "invariants, assertions and test coverage. Do not modify lit configuration, "
            "test selection, exclusions, scoring commands or expected pass/fail status.\n"
        )
    return prompt


def build_codex_command(
    repo_path: str,
    prompt: str,
    *,
    migration_context_path: str = "",
    mcp_audit_path: str = "",
    connection: dict[str, str] | None = None,
    disabled_skills: tuple[str, ...] = (),
) -> list[str]:
    """Build one non-interactive Codex invocation suitable for the harness.

    The benchmark repositories are already isolated by the outer harness. Using
    Codex's filesystem sandbox here would start bubblewrap inside that environment,
    which fails on hosts with unprivileged user namespaces disabled. Keep approvals
    disabled and rely on the harness repository boundary and runtime guardrails.
    """
    command = [
        "codex",
        "exec",
        "--ephemeral",
        "--strict-config",
        "--json",
        "--sandbox",
        CODEX_SANDBOX,
        "--config",
        'approval_policy="never"',
        "-C",
        str(Path(repo_path).resolve()),
    ]
    if connection:
        # Explicit per-experiment routing; secrets remain in the named environment variable.
        required = {"model", "base_url", "env_key"}
        if not required.issubset(connection) or not all(connection[k] for k in required):
            raise ValueError("Connection requires model, base_url, and env_key")
        settings = {
            "model": connection["model"],
            "model_reasoning_effort": connection.get("reasoning_effort", "high"),
            "model_provider": "experiment_api",
            "model_providers.experiment_api.name": "Experiment API",
            "model_providers.experiment_api.base_url": connection["base_url"],
            "model_providers.experiment_api.env_key": connection["env_key"],
            "model_providers.experiment_api.wire_api": "responses",
            "model_providers.experiment_api.requires_openai_auth": False,
            "model_providers.experiment_api.supports_websockets": False,
            # Keep each experimental repair in one agent (no child-agent variance).
            "features.multi_agent": False,
        }
        if connection.get("service_tier"):
            settings["service_tier"] = connection["service_tier"]
        else:
            command.insert(2, "--ignore-user-config")
        for key, value in settings.items():
            command.extend(["--config", f"{key}={json.dumps(value)}"])
    if bool(migration_context_path) != bool(mcp_audit_path):
        raise ValueError(
            "migration_context_path and mcp_audit_path must be provided together"
        )
    if migration_context_path:
        context_path = str(Path(migration_context_path).resolve())
        audit_path = str(Path(mcp_audit_path).resolve())
        server_args = [
            str(_MCP_SERVER_PATH),
            "--context",
            context_path,
            "--audit",
            audit_path,
        ]
        overrides = {
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.command": sys.executable,
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.args": server_args,
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.required": True,
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.enabled": True,
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.enabled_tools": [MCP_TOOL_NAME],
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.startup_timeout_sec": 10,
            f"mcp_servers.{MCP_SERVER_CONFIG_NAME}.tool_timeout_sec": 60,
        }
        for key, value in overrides.items():
            encoded = json.dumps(value, ensure_ascii=False)
            command.extend(["--config", f"{key}={encoded}"])
    if disabled_skills:
        entries = ", ".join(
            "{path = " + json.dumps(path) + ", enabled = false}"
            for path in sorted(set(disabled_skills))
        )
        command.extend(["--config", "skills.config=[" + entries + "]"])
    command.append(prompt)
    return command
