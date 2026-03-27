"""ReporterAgent: generates upgrade reports and PR descriptions."""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from ..prompts.reporter import REPORTER_SYSTEM_PROMPT
from ..state import RepoInfo, RepoReport, UpgradeState
from ..tools.git_tools import run_cmd

logger = logging.getLogger(__name__)


def _collect_modified_files(repo: RepoInfo) -> list[str]:
    """Get the list of files modified in the repo's working tree via git."""
    rc, out, _ = run_cmd(
        "git diff --name-only HEAD", repo.local_path, timeout=30
    )
    tracked = [f.strip() for f in out.splitlines() if f.strip()] if rc == 0 else []

    rc2, out2, _ = run_cmd(
        "git diff --cached --name-only", repo.local_path, timeout=30
    )
    staged = [f.strip() for f in out2.splitlines() if f.strip()] if rc2 == 0 else []

    rc3, out3, _ = run_cmd(
        "git ls-files --others --exclude-standard", repo.local_path, timeout=30
    )
    untracked = [f.strip() for f in out3.splitlines() if f.strip()] if rc3 == 0 else []

    all_files = list(dict.fromkeys(tracked + staged + untracked))
    return all_files


def generate_report(state: UpgradeState, llm, output_dir: str = "./upgrade_results") -> dict[str, Any]:
    """Generate final reports for all repositories.

    Produces:
    1. A human-readable summary
    2. Per-repo PR descriptions for successful upgrades
    3. JSONL output compatible with llvm-upgrade-eval
    """
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    changelog = state.get("changelog", {})
    code_changes = state.get("code_changes", {})
    build_results = state.get("build_results", {})
    test_results = state.get("test_results", {})
    repo_reports = state.get("repo_reports", {})

    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    all_reports: list[RepoReport] = []

    for repo in repos:
        modified = _collect_modified_files(repo) if repo.status != "skipped" else []
        report = RepoReport(
            repo_name=repo.repo_name,
            status=repo.status,
            code_changes_summary=code_changes.get(repo.repo_name, ""),
            modified_files=modified,
        )

        if repo.repo_name in build_results:
            from ..state import BuildResult
            bd = build_results[repo.repo_name]
            report.build_result = BuildResult(**bd) if isinstance(bd, dict) else bd

        if repo.repo_name in test_results:
            from ..state import BuildResult
            td = test_results[repo.repo_name]
            report.test_result = BuildResult(**td) if isinstance(td, dict) else td

        if repo.status == "pass":
            report.pr_description = _generate_pr_description(
                repo, changelog, code_changes.get(repo.repo_name, ""),
                modified, llm,
            )

        all_reports.append(report)
        repo_reports[repo.repo_name] = report.to_dict()

    full_summary = _build_full_summary(repos, all_reports, state, changelog)
    _write_jsonl(repos, all_reports, state, out_path)
    _write_summary_file(full_summary, out_path)
    _write_analysis_file(changelog, out_path)

    for report in all_reports:
        if report.pr_description:
            pr_path = out_path / f"{report.repo_name.replace('/', '_')}_pr.md"
            pr_path.write_text(report.pr_description, encoding="utf-8")
            logger.info(f"PR description saved to {pr_path}")

    return {
        "repo_reports": repo_reports,
        "messages": [AIMessage(content=f"[ReporterAgent] Report generated.\n\n{full_summary}")],
    }


def _generate_pr_description(
    repo: RepoInfo,
    changelog: dict,
    code_changes: str,
    modified_files: list[str],
    llm,
) -> str:
    """Use LLM to generate a PR description for a successful upgrade."""
    files_section = "\n".join(f"- `{f}`" for f in modified_files) if modified_files else "N/A"
    messages = [
        SystemMessage(content=REPORTER_SYSTEM_PROMPT),
        HumanMessage(
            content=f"Generate a PR description for the following LLVM upgrade:\n\n"
            f"**Repository:** {repo.repo_name}\n"
            f"**LLVM from:** {repo.current_llvm_hash[:12]}\n"
            f"**LLVM to:** {repo.target_llvm_hash[:12]}\n"
            f"**Upgrade type:** {repo.upgrade_type}\n\n"
            f"## Modified Files\n{files_section}\n\n"
            f"## Code Changes Made\n{code_changes[:3000]}\n\n"
            f"## Changelog Summary\n{changelog.get('raw_summary', 'N/A')[:2000]}"
        ),
    ]
    try:
        response = llm.invoke(messages)
        content = response.content
        if isinstance(content, list):
            content = "\n".join(
                block.get("text", "") if isinstance(block, dict) else str(block)
                for block in content
            )
        return content
    except Exception as e:
        logger.warning(f"LLM PR generation failed: {e}")
        return _fallback_pr_description(repo, code_changes, modified_files)


def _fallback_pr_description(
    repo: RepoInfo, code_changes: str, modified_files: list[str],
) -> str:
    """Generate a basic PR description without LLM."""
    files_section = "\n".join(f"- `{f}`" for f in modified_files) if modified_files else "N/A"
    return (
        f"## Upgrade LLVM dependency\n\n"
        f"Update LLVM from `{repo.current_llvm_hash[:12]}` "
        f"to `{repo.target_llvm_hash[:12]}`.\n\n"
        f"### Modified Files\n{files_section}\n\n"
        f"### Changes\n{code_changes[:2000]}\n\n"
        f"### Test Results\n- Build: PASS\n- Tests: PASS\n"
    )


def _build_full_summary(
    repos: list[RepoInfo],
    reports: list[RepoReport],
    state: UpgradeState,
    changelog: dict | None = None,
) -> str:
    """Build the full human-readable summary."""
    target = state.get("target_llvm_hash", "?")[:12]
    target_ver = state.get("target_llvm_version", "N/A")

    lines = [
        "# LLVM Upgrade Report",
        f"**Date:** {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        f"**Target LLVM:** {target_ver} ({target})",
        "",
        "## Results",
        "",
        "| Repo | Status | Build | Test | Iterations |",
        "|------|--------|-------|------|------------|",
    ]

    for repo, report in zip(repos, reports):
        build_str = "PASS" if (report.build_result and report.build_result.success) else ("FAIL" if report.build_result else "N/A")
        test_str = "PASS" if (report.test_result and report.test_result.success) else ("FAIL" if report.test_result else "N/A")
        lines.append(
            f"| {repo.repo_name} | {report.status} | {build_str} | {test_str} | {report.iterations_used} |"
        )

    passed = sum(1 for r in reports if r.status == "pass")
    total = sum(1 for r in repos if r.status != "skipped")
    lines.append(f"\n**Overall: {passed}/{total} repos upgraded successfully.**")

    for repo, report in zip(repos, reports):
        if not report.modified_files:
            continue
        lines.append("")
        lines.append(f"## Modified Files: {repo.repo_name}")
        lines.append("")
        for f in report.modified_files:
            lines.append(f"- `{f}`")
        lines.append(f"\n*{len(report.modified_files)} file(s) changed*")

    if changelog:
        entries = changelog.get("entries", [])
        breaking = [e for e in entries if e.get("category") == "breaking"]
        if breaking:
            lines.append("")
            lines.append("## Key Breaking Changes Detected")
            lines.append("")
            for e in breaking:
                lines.append(f"- **[{e.get('component', '?')}]** {e.get('summary', '')}")
            lines.append("")
            lines.append("*Full analysis: see `analysis.md`*")

    return "\n".join(lines)


def _write_jsonl(
    repos: list[RepoInfo],
    reports: list[RepoReport],
    state: UpgradeState,
    out_path: Path,
) -> None:
    """Write eval-compatible JSONL output."""
    jsonl_path = out_path / "upgrade_results.jsonl"
    with open(jsonl_path, "w") as f:
        for repo, report in zip(repos, reports):
            entry = {
                "instance_id": f"{repo.repo_name}__{repo.current_llvm_hash[:12]}__{repo.target_llvm_hash[:12]}",
                "repo": repo.repo_name,
                "llvm_version_before": repo.current_llvm_hash,
                "llvm_version_after": repo.target_llvm_hash,
                "status": report.status,
                "build_ok": report.build_result.success if report.build_result else None,
                "test_ok": report.test_result.success if report.test_result else None,
                "modified_files": report.modified_files,
                "modified_files_count": len(report.modified_files),
                "tool_name": "llvm-upgrader",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
            print(json.dumps(entry, ensure_ascii=False), file=f)

    logger.info(f"JSONL results saved to {jsonl_path}")


def _write_summary_file(summary: str, out_path: Path) -> None:
    """Write the summary markdown file."""
    summary_path = out_path / "upgrade_report.md"
    summary_path.write_text(summary, encoding="utf-8")
    logger.info(f"Summary saved to {summary_path}")


def _write_analysis_file(changelog: dict, out_path: Path) -> None:
    """Write the LLVM changelog analysis to a standalone markdown file."""
    from_hash = changelog.get("from_hash", "?")[:12]
    to_hash = changelog.get("to_hash", "?")[:12]
    raw_summary = changelog.get("raw_summary", "")
    entries = changelog.get("entries", [])

    lines = [
        "# LLVM Changelog Analysis",
        f"**From:** {from_hash}",
        f"**To:** {to_hash}",
        "",
    ]

    if entries:
        breaking = [e for e in entries if e.get("category") == "breaking"]
        deprecations = [e for e in entries if e.get("category") == "deprecation"]
        others = [e for e in entries if e.get("category") not in ("breaking", "deprecation")]

        if breaking:
            lines.append("## Breaking Changes")
            lines.append("")
            for e in breaking:
                lines.append(f"- **[{e.get('component', '?')}]** {e.get('summary', '')}")
                if e.get("old_api"):
                    lines.append(f"  - Old: `{e['old_api']}`")
                if e.get("new_api"):
                    lines.append(f"  - New: `{e['new_api']}`")
                if e.get("affected_patterns"):
                    lines.append(f"  - Grep patterns: {', '.join(e['affected_patterns'])}")
            lines.append("")

        if deprecations:
            lines.append("## Deprecations")
            lines.append("")
            for e in deprecations:
                lines.append(f"- **[{e.get('component', '?')}]** {e.get('summary', '')}")
                if e.get("old_api"):
                    lines.append(f"  - Old: `{e['old_api']}`")
                if e.get("new_api"):
                    lines.append(f"  - New: `{e['new_api']}`")
            lines.append("")

        if others:
            lines.append("## Other Changes")
            lines.append("")
            for e in others:
                lines.append(f"- **[{e.get('component', '?')}]** {e.get('summary', '')}")
            lines.append("")

    if raw_summary:
        lines.append("## Raw LLM Analysis")
        lines.append("")
        lines.append(raw_summary)

    analysis_path = out_path / "analysis.md"
    analysis_path.write_text("\n".join(lines), encoding="utf-8")
    logger.info(f"Analysis saved to {analysis_path}")
