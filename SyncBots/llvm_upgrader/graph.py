"""LangGraph workflow definition for the LLVM upgrade pipeline.

Orchestrates the full upgrade flow:
  scan_repos -> analyze_changelog -> [per-repo: coder -> builder -> (fix loop)] -> report

Each LLM-backed agent (analyzer, coder, reporter) can use a different model/provider
configured via llm_config.yaml.
"""

from __future__ import annotations

import logging
from functools import partial
from typing import Any, Literal, Optional

from langchain_core.language_models import BaseChatModel
from langgraph.graph import END, StateGraph

from .agents.analyzer import analyze_changelog
from .agents.builder import run_build_and_test
from .agents.coder import apply_upgrade
from .agents.reporter import generate_report
from .agents.scanner import scan_repos
from .knowledge import build_analyzer_context, build_coder_context, detect_categories
from .llm_factory import (
    LLMConfigSet,
    apply_github_token,
    create_llm_for_role,
    load_llm_config,
)
from .state import RepoInfo, UpgradeState

logger = logging.getLogger(__name__)

DEFAULT_MAX_ITERATIONS = 5


def _node_scan(state: UpgradeState) -> dict[str, Any]:
    """Node: scan repositories."""
    return scan_repos(state)


def _node_analyze(state: UpgradeState, llm: BaseChatModel) -> dict[str, Any]:
    """Node: analyze LLVM changelog."""
    return analyze_changelog(state, llm)


def _node_enrich_knowledge(state: UpgradeState) -> dict[str, Any]:
    """Node: load knowledge base and build context for downstream agents.

    Deterministic (no LLM). Reads pre-generated KB data and builds
    formatted context strings for the analyzer and coder agents.
    Also detects which LLVM API change categories are present in the
    current upgrade diff and uses them to predict affected files.
    """
    from .tools.git_tools import git_cmd

    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    pending = [r for r in repos if r.status == "pending"]
    target_hash = state.get("target_llvm_hash", "")

    # Build analyzer context (global LLVM API patterns)
    analyzer_ctx = build_analyzer_context()

    # ── Detect LLVM API categories from the upgrade diff ──
    detected_cats: dict[str, float] = {}
    if pending and target_hash:
        from_hash = pending[0].current_llvm_hash
        llvm_repo = _find_llvm_repo_for_kb(repos)
        if llvm_repo and from_hash:
            llvm_diff = ""
            for fp in ["mlir/include", "llvm/include/llvm", "cmake/Modules",
                        "mlir/lib", "llvm/cmake"]:
                rc, part, _ = git_cmd(
                    f"diff -U1 {from_hash} {target_hash} -- {fp}",
                    llvm_repo, timeout=60,
                )
                if rc == 0 and part:
                    llvm_diff += part + "\n"
            if llvm_diff:
                detected_cats = detect_categories(llvm_diff)
                logger.info(
                    f"KnowledgeEnrichment: detected {len(detected_cats)} categories "
                    f"from LLVM diff: {list(detected_cats.keys())}"
                )

    # Build per-repo coder context — skip repo-specific KB, only use LLVM API knowledge
    coder_ctx: dict[str, str] = {}

    knowledge: dict[str, Any] = {
        "analyzer": analyzer_ctx,
        "coder": coder_ctx,
    }
    if detected_cats:
        knowledge["detected_categories"] = detected_cats

    logger.info(
        f"KnowledgeEnrichment: analyzer context={len(analyzer_ctx)} chars, "
        f"coder context for {len(coder_ctx)} repos"
    )

    return {"knowledge_context": knowledge}


def _find_llvm_repo_for_kb(repos: list[RepoInfo]) -> str | None:
    """Find a local llvm-project checkout for category detection."""
    import os

    candidates: list[str] = []
    for repo in repos:
        if repo.llvm_dep_type == "submodule":
            candidates.append(os.path.join(repo.local_path, repo.llvm_dep_path))
    candidates.append(os.path.expanduser("~/llvm-project"))

    for path in candidates:
        path = os.path.realpath(path)
        if os.path.isdir(path) and (
            os.path.isdir(os.path.join(path, ".git"))
            or os.path.isdir(os.path.join(path, "mlir"))
        ):
            return path
    return None


def _node_select_repo(state: UpgradeState) -> dict[str, Any]:
    """Node: select the next pending repo to upgrade.

    Sets current_repo_idx and resets iteration counter.
    """
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    current_idx = state.get("current_repo_idx", -1)

    for i in range(current_idx + 1, len(repos)):
        if repos[i].status == "pending":
            logger.info(f"Selected repo for upgrade: {repos[i].repo_name} (index {i})")
            return {
                "current_repo_idx": i,
                "iteration": 0,
                "error_log": "",
                "error_type": "",
                "fix_history": [],
                "coder_messages": [],
            }

    return {"current_repo_idx": -1}


def _node_coder(state: UpgradeState, llm: BaseChatModel, output_dir: str = "") -> dict[str, Any]:
    """Node: apply code changes."""
    return apply_upgrade(state, llm, output_dir=output_dir)


def _node_builder(state: UpgradeState) -> dict[str, Any]:
    """Node: run build and tests."""
    return run_build_and_test(state)


def _node_increment_iteration(state: UpgradeState) -> dict[str, Any]:
    """Node: increment the iteration counter after a failed build.

    When a bonus iteration is granted (test_fail at last normal iteration),
    also bumps max_iterations and marks the bonus in fix_history so it's one-shot.
    """
    iteration = state.get("iteration", 0)
    max_iter = state.get("max_iterations", DEFAULT_MAX_ITERATIONS)
    updates: dict[str, Any] = {"iteration": iteration + 1}
    # If we're at the last normal iteration, this is a bonus — bump the cap and mark it
    if iteration == max_iter - 1:
        updates["max_iterations"] = max_iter + 1
        fix_history = list(state.get("fix_history", []))
        fix_history.append({
            "iteration": iteration,
            "error_type": "test_failure",
            "bonus": True,
        })
        updates["fix_history"] = fix_history
    return updates


def _node_report(state: UpgradeState, llm: BaseChatModel, output_dir: str) -> dict[str, Any]:
    """Node: generate final report."""
    return generate_report(state, llm, output_dir=output_dir)


def _should_select_or_report(state: UpgradeState) -> Literal["select_repo", "report"]:
    """Edge: after scan/analyze, decide whether to start processing repos or skip to report."""
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    has_pending = any(r.status == "pending" for r in repos)
    if has_pending:
        return "select_repo"
    return "report"


def _should_upgrade_or_report(state: UpgradeState) -> Literal["coder", "report"]:
    """Edge: after selecting a repo, decide whether to upgrade or go to report."""
    idx = state.get("current_repo_idx", -1)
    if idx < 0:
        return "report"
    return "coder"


def _should_fix_or_next(state: UpgradeState) -> Literal["increment_iteration", "select_repo", "report"]:
    """Edge: after builder, decide whether to retry, move to next repo, or finish."""
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    idx = state.get("current_repo_idx", 0)
    repo = repos[idx]
    iteration = state.get("iteration", 0)
    max_iter = state.get("max_iterations", DEFAULT_MAX_ITERATIONS)

    if repo.status == "pass":
        has_more = any(r.status == "pending" for r in repos[idx + 1:])
        return "select_repo" if has_more else "report"

    if repo.status in ("build_fail", "test_fail") and iteration < max_iter - 1:
        return "increment_iteration"

    # Bonus iteration: build passed but tests failed at the last normal iteration.
    # Only grant if this is the FIRST successful build (all prior iterations were
    # build failures), meaning the coder just got the build working and deserves
    # one extra shot at fixing tests.
    if repo.status == "test_fail" and iteration == max_iter - 1:
        build_results = state.get("build_results", {})
        build_ok = build_results.get(repo.repo_name, {}).get("success", False)
        fix_history = state.get("fix_history", [])
        already_had_bonus = any(
            h.get("bonus", False) for h in fix_history
        )
        # Check that all prior iterations were build failures (first build OK)
        prior_all_build_fail = all(
            h.get("error_type") in ("compile_error", "linker_error", "cmake_error", "tablegen_error")
            for h in fix_history
            if h.get("iteration", -1) < iteration and not h.get("bonus")
        )
        if build_ok and not already_had_bonus and prior_all_build_fail:
            logger.info(
                f"  [Graph] First build OK at iteration {iteration} but test_fail — "
                f"granting 1 bonus iteration for test fix"
            )
            return "increment_iteration"

    has_more = any(r.status == "pending" for r in repos[idx + 1:])
    return "select_repo" if has_more else "report"


def build_graph(
    output_dir: str = "./upgrade_results",
    analyze: bool = True,
    llm_config: Optional[LLMConfigSet] = None,
    llm_config_path: Optional[str] = None,
    override_model: Optional[str] = None,
    # Legacy: single LLM for all agents (overridden by llm_config)
    llm: Optional[BaseChatModel] = None,
) -> StateGraph:
    """Build the LangGraph StateGraph for the upgrade pipeline.

    Each LLM-backed agent gets its own LLM instance based on config.
    Scanner and Builder are deterministic (no LLM).

    Args:
        output_dir: Directory for output reports.
        analyze: Whether to include the AnalyzerAgent step.
        llm_config: Pre-loaded LLM config set.
        llm_config_path: Path to llm_config.yaml.
        override_model: CLI model override applied to all agents.
        llm: Legacy single LLM for all agents (lowest priority).
    """
    analyzer_llm, coder_llm, reporter_llm = _resolve_llms(
        llm_config=llm_config,
        llm_config_path=llm_config_path,
        override_model=override_model,
        fallback_llm=llm,
    )

    graph = StateGraph(UpgradeState)

    graph.add_node("scan", _node_scan)
    graph.add_node("enrich_knowledge", _node_enrich_knowledge)
    graph.add_node("analyze", partial(_node_analyze, llm=analyzer_llm))
    graph.add_node("select_repo", _node_select_repo)
    graph.add_node("coder", partial(_node_coder, llm=coder_llm, output_dir=output_dir))
    graph.add_node("builder", _node_builder)
    graph.add_node("increment_iteration", _node_increment_iteration)
    graph.add_node("report", partial(_node_report, llm=reporter_llm, output_dir=output_dir))

    graph.set_entry_point("scan")

    if analyze:
        graph.add_edge("scan", "enrich_knowledge")
        graph.add_edge("enrich_knowledge", "analyze")
        graph.add_conditional_edges("analyze", _should_select_or_report)
    else:
        graph.add_edge("scan", "enrich_knowledge")
        graph.add_conditional_edges("enrich_knowledge", _should_select_or_report)

    graph.add_conditional_edges("select_repo", _should_upgrade_or_report)
    graph.add_edge("coder", "builder")
    graph.add_conditional_edges("builder", _should_fix_or_next)
    graph.add_edge("increment_iteration", "coder")
    graph.add_edge("report", END)

    return graph


def build_analyze_only_graph(
    llm_config: Optional[LLMConfigSet] = None,
    llm_config_path: Optional[str] = None,
    override_model: Optional[str] = None,
    llm: Optional[BaseChatModel] = None,
) -> StateGraph:
    """Build a graph that only scans and analyzes (no code modification)."""
    analyzer_llm, _, _ = _resolve_llms(
        llm_config=llm_config,
        llm_config_path=llm_config_path,
        override_model=override_model,
        fallback_llm=llm,
    )

    graph = StateGraph(UpgradeState)

    graph.add_node("scan", _node_scan)
    graph.add_node("analyze", partial(_node_analyze, llm=analyzer_llm))

    graph.set_entry_point("scan")
    graph.add_edge("scan", "analyze")
    graph.add_edge("analyze", END)

    return graph


def _resolve_llms(
    llm_config: Optional[LLMConfigSet],
    llm_config_path: Optional[str],
    override_model: Optional[str],
    fallback_llm: Optional[BaseChatModel],
) -> tuple[BaseChatModel, BaseChatModel, BaseChatModel]:
    """Resolve per-agent LLMs from config, returning (analyzer, coder, reporter).

    Priority:
      1. llm_config (pre-loaded config set with per-agent settings)
      2. llm_config_path -> load from file
      3. fallback_llm (legacy single LLM for all agents)
      4. Default Anthropic via env key
    """
    if llm_config is None:
        try:
            llm_config = load_llm_config(llm_config_path)
        except FileNotFoundError:
            llm_config = None

    if llm_config is not None:
        apply_github_token(llm_config)

        # Cache config so get_agent_config() can find it later
        from .llm_factory import set_loaded_config
        set_loaded_config(llm_config)

        analyzer_llm = create_llm_for_role("analyzer", llm_config, override_model)
        coder_llm = create_llm_for_role("coder", llm_config, override_model)
        reporter_llm = create_llm_for_role("reporter", llm_config, override_model)

        return analyzer_llm, coder_llm, reporter_llm

    if fallback_llm is not None:
        return fallback_llm, fallback_llm, fallback_llm

    from langchain_anthropic import ChatAnthropic

    default_llm = ChatAnthropic(
        model=override_model or "claude-sonnet-4-20250514",
        temperature=0.0,
        max_tokens=8192,
    )
    return default_llm, default_llm, default_llm


def _log_llm_config(config: LLMConfigSet, override: Optional[str]) -> None:
    """Log the resolved LLM configuration for each agent."""
    for role in ("analyzer", "coder", "reporter"):
        cfg = config.get(role)
        model = override or cfg.model
        source = "override" if override else ("config" if getattr(config, role) else "default")
        logger.info(f"  {role:10s} -> {cfg.provider}:{model} (source: {source})")


def create_initial_state(
    repos: list[RepoInfo],
    target_llvm_hash: str = "",
    target_llvm_version: str = "",
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> UpgradeState:
    """Create the initial state for the upgrade pipeline."""
    return UpgradeState(
        repos=[r.to_dict() for r in repos],
        target_llvm_hash=target_llvm_hash,
        target_llvm_version=target_llvm_version,
        changelog={},
        knowledge_context={},
        current_repo_idx=-1,
        code_changes={},
        build_results={},
        test_results={},
        error_log="",
        error_type="",
        iteration=0,
        max_iterations=max_iterations,
        repo_reports={},
        fix_history=[],
        coder_messages=[],
        messages=[],
    )
