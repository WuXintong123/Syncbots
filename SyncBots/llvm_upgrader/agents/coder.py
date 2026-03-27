"""CoderAgent: applies code modifications to upgrade LLVM in downstream repos."""

from __future__ import annotations

import logging
import os


def _content_to_str(content) -> str:
    """Normalize LLM response content to a plain string.

    ChatAnthropic may return a list of blocks like [{"type":"text","text":"..."}].
    """
    if isinstance(content, list):
        return "\n".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    if not isinstance(content, str):
        return str(content) if content else ""
    return content
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from ..prompts.coder import CODER_SYSTEM_PROMPT
from ..state import RepoInfo, UpgradeState
from ..tools.file_tools import (
    list_directory,
    read_file,
    read_hash_file,
    replace_in_file,
    run_command,
    search_in_files,
    update_hash_file,
    write_file,
)
from ..tools.git_tools import (
    git_get_submodule_hash,
    git_status,
    git_submodule_update,
)

logger = logging.getLogger(__name__)


def _trim_old_tool_results(messages: list, keep_recent: int = 18) -> None:
    """Replace old ToolMessage content with short summaries to limit context growth.

    Keeps the first 2 messages (system + task) and the last `keep_recent` messages
    intact. Everything in between gets its ToolMessage content truncated.
    """
    from langchain_core.messages import ToolMessage

    if len(messages) <= keep_recent + 2:
        return

    cutoff = len(messages) - keep_recent
    for i in range(2, cutoff):
        msg = messages[i]
        if isinstance(msg, ToolMessage) and len(msg.content) > 200:
            # Keep first 150 chars as summary
            tool_name = getattr(msg, "name", "tool")
            original_len = len(msg.content)
            msg.content = (
                f"[{tool_name} result, {original_len} chars, trimmed]\n"
                f"{msg.content[:150]}..."
            )


CODER_TOOLS = [
    read_file,
    write_file,
    replace_in_file,
    search_in_files,
    list_directory,
    read_hash_file,
    update_hash_file,
    run_command,
    git_get_submodule_hash,
    git_submodule_update,
    git_status,
]


def apply_upgrade(state: UpgradeState, llm, output_dir: str = "") -> dict[str, Any]:
    """Apply LLVM upgrade to the current repository.

    Dispatches to either the LLM tool-calling loop or claudecode CLI
    based on the coder backend config.
    """
    # Check if claudecode backend is configured
    from ..llm_factory import get_agent_config
    coder_cfg = get_agent_config("coder")
    if coder_cfg.backend == "claudecode":
        return _apply_upgrade_claudecode(state, output_dir=output_dir)
    return _apply_upgrade_llm(state, llm)


def _apply_upgrade_claudecode(state: UpgradeState, output_dir: str = "") -> dict[str, Any]:
    """Apply upgrade using claude CLI (claudecode) with enhanced prompt."""
    import subprocess

    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    idx = state["current_repo_idx"]
    repo = repos[idx]
    changelog = state.get("changelog", {})
    error_log = state.get("error_log", "")
    iteration = state.get("iteration", 0)

    repo.status = "upgrading"

    kb_context = state.get("knowledge_context", {})
    coder_kb = kb_context.get("coder", {}).get(repo.repo_name, "")
    error_type = state.get("error_type", "unknown")
    fix_history = state.get("fix_history", [])

    # Build the task description (same as LLM path — includes prescan etc.)
    task_description = _build_task_description(
        repo, changelog, error_log, iteration, coder_kb, error_type, fix_history,
    )

    no_build_rule = (
        "## IMPORTANT CONSTRAINTS\n"
        "- Do NOT run build commands (cmake, ninja, make, bazel). Building is handled separately.\n"
        "- Do NOT run test commands (llvm-lit, ctest, etc.). Testing is handled separately.\n"
        "- ONLY modify downstream source code to adapt to the new LLVM/MLIR API.\n"
        "- For FileCheck test failures, run the test's RUN command (e.g. stablehlo-opt) "
        "to get actual output, then update CHECK lines.\n"
    )

    if iteration == 0:
        # First attempt: full prompt with system context
        prompt = f"{CODER_SYSTEM_PROMPT}\n\n{no_build_rule}\n{task_description}"
        cmd = [
            "claude", "-p", prompt,
            "--allowedTools", "Bash,Edit,Write,Read",
            "--dangerously-skip-permissions",
        ]
    else:
        # Fix iteration: continue previous conversation with error info
        prompt = (
            f"The build/test failed. Fix the errors below.\n\n"
            f"{no_build_rule}\n{task_description}"
        )
        cmd = [
            "claude", "-p", prompt,
            "--continue",
            "--allowedTools", "Bash,Edit,Write,Read",
            "--dangerously-skip-permissions",
        ]

    logger.info(f"  [Coder claudecode] Invoking claude CLI for {repo.repo_name} (iteration {iteration})")
    logger.info(f"  [Coder claudecode] Prompt length: {len(prompt)} chars, continue={iteration > 0}")

    # Save prompt and output to file for debugging
    if output_dir:
        log_dir = os.path.join(output_dir, "coder_logs", repo.repo_name.replace("/", "__"))
    else:
        log_dir = os.path.join(repo.local_path, ".upgrade_logs")
    os.makedirs(log_dir, exist_ok=True)

    prompt_file = os.path.join(log_dir, f"iter{iteration}_prompt.txt")
    with open(prompt_file, "w", encoding="utf-8") as f:
        f.write(prompt)
    logger.info(f"  [Coder claudecode] Prompt saved to {prompt_file}")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=600,
            cwd=repo.local_path,
            encoding="utf-8",
            errors="replace",
        )
        stdout = result.stdout or ""
        stderr = result.stderr or ""
        rc = result.returncode

        # Save stdout and stderr
        out_file = os.path.join(log_dir, f"iter{iteration}_stdout.txt")
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(stdout)
        err_file = os.path.join(log_dir, f"iter{iteration}_stderr.txt")
        with open(err_file, "w", encoding="utf-8") as f:
            f.write(stderr)

        logger.info(f"  [Coder claudecode] Exit code: {rc}")
        logger.info(f"  [Coder claudecode] Output saved to {out_file} ({len(stdout)} chars)")
        if stdout:
            logger.info(f"  [Coder claudecode] Output preview:\n{stdout[:2000]}")
        if stderr:
            logger.info(f"  [Coder claudecode] Stderr preview:\n{stderr[:500]}")

        final_content = stdout
        changes_summary = f"claudecode exit={rc}, output={len(stdout)} chars"

    except subprocess.TimeoutExpired:
        logger.warning("  [Coder claudecode] Timed out after 600s")
        final_content = "claudecode timed out"
        changes_summary = "claudecode timed out"
    except FileNotFoundError:
        logger.error("  [Coder claudecode] 'claude' CLI not found. Install with: npm install -g @anthropic-ai/claude-code")
        final_content = "ERROR: claude CLI not found"
        changes_summary = "claude CLI not found"
    except Exception as e:
        logger.error(f"  [Coder claudecode] Error: {e}")
        final_content = f"ERROR: {e}"
        changes_summary = f"Error: {e}"

    repos[idx] = repo
    existing_changes = state.get("code_changes", {})
    existing_changes[repo.repo_name] = changes_summary

    return {
        "repos": [r.to_dict() for r in repos],
        "code_changes": existing_changes,
        "messages": [AIMessage(content=final_content[:3000])],
        "coder_messages": [],  # no conversation to reuse with claudecode
    }


def _apply_upgrade_llm(state: UpgradeState, llm) -> dict[str, Any]:
    """Apply LLVM upgrade using the LLM tool-calling loop."""
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    idx = state["current_repo_idx"]
    repo = repos[idx]
    changelog = state.get("changelog", {})
    error_log = state.get("error_log", "")
    iteration = state.get("iteration", 0)

    repo.status = "upgrading"

    # Get repo-specific knowledge context
    kb_context = state.get("knowledge_context", {})
    coder_kb = kb_context.get("coder", {}).get(repo.repo_name, "")

    error_type = state.get("error_type", "unknown")
    fix_history = state.get("fix_history", [])

    llm_with_tools = llm.bind_tools(CODER_TOOLS)

    # ── Build or resume conversation ──
    prior_coder_messages = state.get("coder_messages", [])

    if iteration == 0 or not prior_coder_messages:
        # First iteration: build full prompt from scratch
        task_description = _build_task_description(
            repo, changelog, error_log, iteration, coder_kb, error_type, fix_history,
        )
        messages = [
            SystemMessage(content=CODER_SYSTEM_PROMPT),
            HumanMessage(content=task_description),
        ]
    else:
        # Fix iteration: restore prior conversation and append error context
        from langchain_core.messages import messages_from_dict
        messages = messages_from_dict(prior_coder_messages)

        # Trim old tool results in restored messages to keep context lean
        _trim_old_tool_results(messages, keep_recent=12)

        # Build a concise fix prompt (no need to repeat repo info, changelog, KB)
        fix_parts = [
            f"## Build/Test Failed (iteration {iteration})",
            f"**Error type:** `{error_type}`",
        ]

        # Include only the latest fix attempt's diff if available
        if fix_history:
            last = fix_history[-1]
            last_diff = last.get("diff", "")
            if last_diff and last_diff != "(no changes)":
                fix_parts.append(f"\n**Your last changes:**\n```diff\n{last_diff[:2000]}\n```")

        fix_parts.append(f"\n**Error log:**\n```\n{error_log[:4000]}\n```")

        strategy = _ERROR_TYPE_STRATEGIES.get(error_type, _ERROR_TYPE_STRATEGIES["unknown"])
        fix_parts.append(f"\n**Fix strategy ({error_type}):** {strategy}")
        fix_parts.append("\nDo NOT repeat the same fix. Try a different approach if the error persists.")

        messages.append(HumanMessage(content="\n".join(fix_parts)))

    code_changes_log: list[str] = []
    max_tool_rounds = 25
    max_retries = 5
    response = None
    # Window size: keep only the last N tool-call rounds in full detail;
    # older rounds get their ToolMessage content replaced with a short summary.
    _KEEP_RECENT_ROUNDS = 6

    for round_num in range(max_tool_rounds):
        # ── Trim old tool results to control context growth ──
        if round_num >= _KEEP_RECENT_ROUNDS and len(messages) > 10:
            _trim_old_tool_results(messages, keep_recent=_KEEP_RECENT_ROUNDS * 3)

        for attempt in range(max_retries):
            try:
                response = llm_with_tools.invoke(messages)
                break
            except Exception as e:
                err_str = str(e)
                is_rate_limit = "429" in err_str or "rate" in err_str.lower()
                wait_time = (2 ** attempt) * (5 if is_rate_limit else 1)
                logger.warning(
                    f"  LLM call failed (attempt {attempt + 1}/{max_retries}): {e}"
                    f" — retrying in {wait_time}s"
                )
                if attempt < max_retries - 1:
                    import time
                    time.sleep(wait_time)
                else:
                    logger.error(f"  LLM call failed after {max_retries} attempts, stopping.")
                    response = None

        if response is None:
            break

        messages.append(response)

        # ── Log LLM response for debugging ──
        if response.content:
            logger.info(f"  [Coder LLM round {round_num}] Response:\n{response.content[:1000]}")
        if response.tool_calls:
            for tc in response.tool_calls:
                args_summary = {k: (str(v)[:120] + "..." if len(str(v)) > 120 else v) for k, v in tc["args"].items()}
                logger.info(f"  [Coder LLM round {round_num}] Tool call: {tc['name']}({args_summary})")
        else:
            logger.info(f"  [Coder LLM round {round_num}] No tool calls — finishing.")

        if not response.tool_calls:
            break

        from langchain_core.messages import ToolMessage

        for tool_call in response.tool_calls:
            tool_fn = _get_tool_fn(tool_call["name"])
            if tool_fn is None:
                tool_result = f"ERROR: unknown tool '{tool_call['name']}'"
            else:
                try:
                    tool_result = tool_fn.invoke(tool_call["args"])
                except Exception as e:
                    tool_result = f"ERROR: {e}"

            logger.info(f"  [Coder tool] {tool_call['name']} → {str(tool_result)[:300]}")

            messages.append(
                ToolMessage(content=str(tool_result), tool_call_id=tool_call["id"])
            )

            if tool_call["name"] in ("replace_in_file", "write_file", "update_hash_file", "git_submodule_update"):
                code_changes_log.append(
                    f"[{tool_call['name']}] {tool_call['args'].get('file_path', tool_call['args'].get('repo_path', ''))}: {str(tool_result)[:200]}"
                )

    final_content = _content_to_str(response.content if response else "")
    changes_summary = "\n".join(code_changes_log) if code_changes_log else "No code changes made."

    # Serialize conversation for reuse in next iteration
    from langchain_core.messages import messages_to_dict
    serialized_messages = messages_to_dict(messages)

    repos[idx] = repo
    existing_changes = state.get("code_changes", {})
    existing_changes[repo.repo_name] = changes_summary

    return {
        "repos": [r.to_dict() for r in repos],
        "code_changes": existing_changes,
        "coder_messages": serialized_messages,
        "messages": [
            AIMessage(
                content=f"[CoderAgent] Iteration {iteration} for {repo.repo_name}.\n\n"
                f"## Changes Applied\n{changes_summary}\n\n"
                f"## Agent Summary\n{final_content[:2000]}"
            )
        ],
    }



# ── Error-type-specific fix strategies ────────────────────────────────────────

_ERROR_TYPE_STRATEGIES: dict[str, str] = {
    "compile_error": (
        "1. Focus on the FIRST compiler error — later errors are usually cascading.\n"
        "2. Read the failing source file to understand the full context before editing.\n"
        "3. Check if the error is a renamed type/function — search the LLVM headers for the new name.\n"
        "4. If the error mentions a missing member, the class API may have changed — "
        "look for the new method signature."
    ),
    "linker_error": (
        "1. Linker errors mean a symbol is declared but not defined (or vice versa).\n"
        "2. Check if a header file was moved — update the #include path.\n"
        "3. Check if a library target was renamed in CMake — update target_link_libraries.\n"
        "4. If 'undefined reference' to an MLIR function, the function may have moved to a different library."
    ),
    "test_failure": (
        "1. Test failures often mean the expected output changed, not a code bug.\n"
        "2. Read the failing test file to understand what it checks.\n"
        "3. If CHECK lines fail, update the expected patterns to match the new output.\n"
        "4. If a test is in xfail_sets.py, consider adding/removing entries.\n"
        "5. Do NOT blindly delete failing tests — update them to match new behavior."
    ),
    "tablegen_error": (
        "1. NEVER edit auto-generated files (*.inc, *.cpp.inc, *.h.inc).\n"
        "2. Errors in .inc files originate from .td (TableGen) source files.\n"
        "3. Find the corresponding .td file and fix the TableGen definition there.\n"
        "4. Common causes: Op interface method signature changes, new required fields in Op definitions.\n"
        "5. If the .td file is in a third-party submodule, that submodule may need updating."
    ),
    "cmake_error": (
        "1. Check CMakeLists.txt for renamed CMake modules or variables.\n"
        "2. Common: MLIR CMake function renames (e.g. add_mlir_dialect_library).\n"
        "3. Check if new required dependencies were added upstream.\n"
        "4. Look for find_package() calls that may need updating."
    ),
    "unknown": (
        "1. Focus on the FIRST error — later errors may be cascading.\n"
        "2. If errors come from auto-generated files (*.inc), trace back to the .td source.\n"
        "3. If errors come from a third-party submodule, it may need updating.\n"
        "4. Read the failing source file before editing to understand the full context."
    ),
}


def _build_task_description(
    repo: RepoInfo,
    changelog: dict,
    error_log: str,
    iteration: int,
    knowledge_context: str = "",
    error_type: str = "unknown",
    fix_history: list[dict] | None = None,
) -> str:
    """Build the task prompt for the CoderAgent."""
    parts = [
        f"# LLVM Upgrade Task for {repo.repo_name}",
        f"",
        f"**Repository path:** {repo.local_path}",
        f"**LLVM dependency type:** {repo.llvm_dep_type}",
        f"**LLVM dependency path:** {repo.llvm_dep_path}",
        f"**Current LLVM hash:** {repo.current_llvm_hash}",
        f"**Target LLVM hash:** {repo.target_llvm_hash}",
        f"**Upgrade type:** {repo.upgrade_type}",
        f"**Iteration:** {iteration}",
    ]

    if iteration == 0:
        parts.append("\n## Phase 1: Update Version Anchor")
        if repo.llvm_dep_type == "submodule":
            parts.append(
                f"The LLVM submodule has ALREADY been set to the target version by the test platform. "
                f"Do NOT call git_submodule_update. Skip to Phase 2."
            )
        else:
            parts.append(
                f"Update the hash file at `{repo.llvm_dep_path}` to contain "
                f"the new hash `{repo.target_llvm_hash}` using the update_hash_file tool. "
                f"This is a single tool call — do it immediately, then move to Phase 2."
            )

        # ── Use pre-computed prescan from Analyzer ──
        prescan_data = changelog.get("prescan", {}).get(repo.repo_name, {})
        prescan_report = prescan_data.get("report", "")
        verified_entries = prescan_data.get("verified_entries", [])
        logger.info(f"  [Coder] Using prescan from Analyzer: {len(verified_entries)} verified entries, report={len(prescan_report)} chars")

        if prescan_report:
            parts.append("\n## Phase 2: Apply Code Adaptations")
            parts.append(
                "The following API changes were CONFIRMED present in this repository by grep. "
                "Fix ONLY these. Do NOT search for other APIs — they are not used here.\n"
            )
            parts.append(prescan_report)

            # Show only verified entries' details
            if verified_entries:
                parts.append("\n### Verified Changes to Address:")
                for entry in verified_entries:
                    cat = entry.get("category", "").upper()
                    parts.append(f"- [{cat}] {entry.get('summary', '')}")
                    if entry.get("old_api"):
                        parts.append(f"  Old: {entry['old_api']}")
                    if entry.get("new_api"):
                        parts.append(f"  New: {entry['new_api']}")
        else:
            parts.append("\n## Phase 2: Apply Code Adaptations")
            parts.append(
                "Pre-scan found NO matching old APIs in this repository. "
                "The LLVM upgrade may not require source code changes. "
                "Proceed to build and let the BuilderAgent verify."
            )
    else:
        # ── Fix iteration: only provide error context, not full changelog ──
        # The Coder already has the changelog from iteration 0 in coder_messages.
        # Just provide the fix history and current error.

        # ── Fix history: what was tried before and what happened ──
        if fix_history:
            parts.append("\n## Previous Fix Attempts (DO NOT repeat failed approaches)")
            for h in fix_history:
                h_iter = h.get("iteration", "?")
                h_phase = h.get("phase", "?")
                h_etype = h.get("error_type", "?")
                parts.append(f"\n### Iteration {h_iter} — {h_phase} failed ({h_etype})")
                h_diff = h.get("diff", "")
                if h_diff and h_diff != "(no changes)":
                    # Truncate diff to keep prompt manageable
                    parts.append("**Changes applied:**\n```diff")
                    parts.append(h_diff[:2000])
                    parts.append("```")
                h_err = h.get("error_log", "")
                if h_err:
                    parts.append("**Resulting error:**\n```")
                    parts.append(h_err[:2000])
                    parts.append("```")

        # ── Current error to fix ──
        parts.append(f"\n## Current Error to Fix (iteration {iteration})")
        parts.append(f"**Error type:** `{error_type}`")
        parts.append("The previous build/test attempt failed. Fix the errors below.\n")
        parts.append("### Error Log\n```")
        parts.append(error_log[:4000])
        parts.append("```")

        # Error-type-specific fix strategy
        strategy = _ERROR_TYPE_STRATEGIES.get(error_type, _ERROR_TYPE_STRATEGIES["unknown"])
        parts.append(f"\n## Fix Strategy ({error_type})\n{strategy}")

        parts.append("\n## IMPORTANT: Avoid Repeating Failed Fixes")
        parts.append("Review the previous fix attempts above carefully. "
                     "If a previous approach did not resolve the error, try a DIFFERENT strategy. "
                     "Focus on the root cause of the error, not just the symptoms.")

    # Inject knowledge base context (repo-specific patterns, hot files, API migrations)
    if knowledge_context:
        parts.append(f"\n{knowledge_context}")
        parts.append(
            "\n> **NOTE:** The predicted files above are based on historical statistics. "
            "Use them as secondary guidance. The pre-scanned API usages (if provided above) "
            "are grep-verified and should be your primary work list."
        )

    return "\n".join(parts)


def _get_tool_fn(name: str):
    """Look up a tool function by name."""
    tool_map = {t.name: t for t in CODER_TOOLS}
    return tool_map.get(name)
