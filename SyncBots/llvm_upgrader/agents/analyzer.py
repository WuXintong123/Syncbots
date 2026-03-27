"""AnalyzerAgent: analyzes LLVM changes between versions to identify breaking changes."""

from __future__ import annotations

import logging
import os
import re
import subprocess
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from ..prompts.analyzer import ANALYZER_SYSTEM_PROMPT
from ..state import ChangelogEntry, ChangelogInfo, RepoInfo, UpgradeState
from ..tools.git_tools import git_cmd, git_diff_content, git_diff_files, git_log_oneline

logger = logging.getLogger(__name__)


def _ensure_commits_available(llvm_repo: str, from_hash: str, to_hash: str) -> None:
    """Fetch the target commit and checkout to it so diff analysis can proceed."""
    rc, _, _ = git_cmd(f"cat-file -t {to_hash}", llvm_repo, timeout=10)
    if rc != 0:
        logger.info(f"  Fetching {to_hash[:12]} into llvm-project...")
        rc2, _, _ = git_cmd(f"fetch origin {to_hash}", llvm_repo, timeout=600)
        if rc2 != 0:
            logger.warning(f"  fetch {to_hash[:12]} failed, trying full fetch...")
            git_cmd("fetch origin", llvm_repo, timeout=600)

    logger.info(f"  Checking out llvm-project to target: {to_hash[:12]}")
    git_cmd(f"checkout {to_hash}", llvm_repo)


def analyze_changelog(state: UpgradeState, llm) -> dict[str, Any]:
    """Analyze LLVM changes between from_hash and to_hash.

    Uses the LLM to interpret diffs and extract structured breaking changes.
    """
    repos = [RepoInfo.from_dict(r) for r in state["repos"]]
    target_hash = state["target_llvm_hash"]

    pending_repos = [r for r in repos if r.status == "pending"]
    if not pending_repos:
        return {
            "changelog": ChangelogInfo().to_dict(),
            "messages": [AIMessage(content="[AnalyzerAgent] No repos to analyze.")],
        }

    from_hash = pending_repos[0].current_llvm_hash
    llvm_repo = _find_llvm_repo(repos)

    if not llvm_repo:
        return {
            "changelog": ChangelogInfo(
                from_hash=from_hash,
                to_hash=target_hash,
                raw_summary="No local llvm-project repo found. Skipping detailed diff analysis.",
            ).to_dict(),
            "messages": [
                AIMessage(
                    content="[AnalyzerAgent] No local llvm-project repo available for diff analysis. "
                    "The CoderAgent will rely on build errors for adaptation."
                )
            ],
        }

    _ensure_commits_available(llvm_repo, from_hash, target_hash)
    diff_context = _gather_diff_context(llvm_repo, from_hash, target_hash)

    # Inject knowledge base context (known API migration patterns)
    kb_context = state.get("knowledge_context", {}).get("analyzer", "")

    human_content = (
        f"Analyze the LLVM changes from {from_hash[:12]} to {target_hash[:12]}.\n\n"
        f"The downstream repositories that need upgrading are:\n"
        + "\n".join(f"- {r.repo_name}" for r in pending_repos)
        + f"\n\n## LLVM Diff Context\n\n{diff_context}"
    )
    if kb_context:
        human_content += f"\n\n{kb_context}"

    # Reinforce format at the end (LLMs pay most attention to the last instruction)
    human_content += (
        "\n\n## REMINDER: Output Format\n"
        "You MUST respond with ONLY structured entries in this exact format. "
        "No markdown, no explanations, no headers, no commentary.\n\n"
        "---\n"
        "CATEGORY: breaking\n"
        "COMPONENT: mlir\n"
        "SUMMARY: one-line description\n"
        "OLD_API: old::api::name\n"
        "NEW_API: new::api::name\n"
        "GREP_PATTERNS: old_api_name, other_pattern\n"
        "---\n\n"
        "Start your response with --- now."
    )

    messages = [
        SystemMessage(content=ANALYZER_SYSTEM_PROMPT),
        HumanMessage(content=human_content),
    ]

    response = None
    max_retries = 5
    for attempt in range(max_retries):
        try:
            response = llm.invoke(messages)
            break
        except Exception as e:
            err_str = str(e)
            is_rate_limit = "429" in err_str or "rate" in err_str.lower()
            wait_time = (2 ** attempt) * (5 if is_rate_limit else 1)
            logger.warning(
                f"  Analyzer LLM call failed (attempt {attempt + 1}/{max_retries}): {e}"
                f" — retrying in {wait_time}s"
            )
            if attempt < max_retries - 1:
                import time
                time.sleep(wait_time)
            else:
                logger.error(f"  Analyzer LLM call failed after {max_retries} attempts.")
                return {
                    "changelog": ChangelogInfo(
                        from_hash=from_hash,
                        to_hash=target_hash,
                        raw_summary=f"LLM analysis failed after {max_retries} attempts: {e}",
                    ).to_dict(),
                    "messages": [
                        AIMessage(content=f"[AnalyzerAgent] LLM call failed: {e}")
                    ],
                }

    raw_analysis = response.content
    # ChatAnthropic may return content as a list of blocks
    if isinstance(raw_analysis, list):
        raw_analysis = "\n".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in raw_analysis
        )
    if not isinstance(raw_analysis, str):
        raw_analysis = str(raw_analysis)

    logger.info(f"  [Analyzer] Raw LLM output ({len(raw_analysis)} chars):\n{raw_analysis[:2000]}")

    changelog = ChangelogInfo(
        from_hash=from_hash,
        to_hash=target_hash,
        raw_summary=raw_analysis,
    )

    entries = _parse_changelog_entries(raw_analysis)
    entries = _postprocess_entries(entries)
    changelog.entries = entries

    breaking_count = sum(1 for e in entries if e.category == "breaking")
    logger.info(
        f"  [Analyzer] Parsed {len(entries)} entries ({breaking_count} breaking)"
    )
    for e in entries:
        logger.info(f"  [Analyzer] Entry: [{e.category}] {e.summary} | old={e.old_api} | new={e.new_api} | patterns={e.affected_patterns}")

    for entry in entries:
        tag = entry.category.upper()
        logger.info(f"  [{tag}] {entry.component}: {entry.summary}")
        if entry.old_api:
            logger.info(f"    Old: {entry.old_api}")
        if entry.new_api:
            logger.info(f"    New: {entry.new_api}")

    # --- Prescan: verify which entries are actually used in each pending repo ---
    changelog_dict = changelog.to_dict()
    prescan_results: dict[str, dict] = {}
    for repo in pending_repos:
        report, verified = prescan_affected_files(repo, changelog_dict)
        prescan_results[repo.repo_name] = {
            "report": report,
            "verified_entries": verified,
        }
        logger.info(
            f"  [Analyzer] Prescan for {repo.repo_name}: "
            f"{len(verified)} verified entries, report={len(report)} chars"
        )
    changelog_dict["prescan"] = prescan_results

    return {
        "changelog": changelog_dict,
        "messages": [AIMessage(content=f"[AnalyzerAgent] Analysis complete.\n\n{raw_analysis}")],
    }


def _find_llvm_repo(repos: list[RepoInfo]) -> str | None:
    """Find a local llvm-project checkout.

    Search order (first match wins):
    1. Submodule paths from repos (e.g. circt/llvm) -- preferred
    2. Sibling directory of each repo's local_path (e.g. workspace/llvm-project)
    3. Current working directory's llvm-project
    4. Home directory llvm-project
    """
    candidates: list[str] = []

    for repo in repos:
        if repo.llvm_dep_type == "submodule":
            candidates.append(os.path.join(repo.local_path, repo.llvm_dep_path))

    for repo in repos:
        parent = os.path.dirname(os.path.abspath(repo.local_path))
        candidates.append(os.path.join(parent, "llvm-project"))

    cwd_candidate = os.path.join(os.getcwd(), "llvm-project")
    if cwd_candidate not in candidates:
        candidates.append(cwd_candidate)

    candidates.append(os.path.expanduser("~/llvm-project"))

    for path in candidates:
        path = os.path.realpath(path)
        if os.path.isdir(path) and (
            os.path.isdir(os.path.join(path, ".git"))
            or os.path.isdir(os.path.join(path, "mlir"))
        ):
            logger.info(f"  Found llvm-project at: {path}")
            return path

    logger.warning("  No local llvm-project repo found")
    return None


def _gather_diff_context(llvm_repo: str, from_hash: str, to_hash: str) -> str:
    """Gather relevant diff context from the LLVM repo for analysis.

    Uses deterministic API signature extraction so that even very large diffs
    (10K+ lines) produce a compact, complete summary of all changed public APIs.
    Falls back to fine-grained per-path diffs for non-header files.
    """
    sections: list[str] = []

    changed_files = git_diff_files.invoke({
        "repo_path": llvm_repo,
        "from_ref": from_hash,
        "to_ref": to_hash,
    })
    sections.append(f"### Changed Files (overview)\n{changed_files[:3000]}")

    # --- Phase 1: Extract structured API changes from header files ---
    api_summary = _extract_api_changes_from_diff(llvm_repo, from_hash, to_hash)
    if api_summary:
        sections.append(f"### API Signature Changes (extracted from headers)\n{api_summary}")

    # --- Phase 2: Fine-grained diffs for non-header paths (cmake, tablegen) ---
    supplementary_paths = [
        "cmake/Modules",
        "llvm/cmake",
        "mlir/cmake",
        "mlir/include/mlir/Dialect",  # .td files not caught by header extraction
    ]
    for path in supplementary_paths:
        header_diff = git_diff_content.invoke({
            "repo_path": llvm_repo,
            "from_ref": from_hash,
            "to_ref": to_hash,
            "path_filter": path,
            "max_lines": 300,
        })
        if header_diff and not header_diff.startswith("ERROR"):
            sections.append(f"### Diff in {path}\n{header_diff[:2000]}")

    # --- Phase 3: Commit log for high-level understanding ---
    log = git_log_oneline.invoke({
        "repo_path": llvm_repo,
        "from_ref": from_hash,
        "to_ref": to_hash,
        "max_count": 30,
        "path_filter": "mlir/",
    })
    if log and not log.startswith("ERROR"):
        sections.append(f"### Recent MLIR Commits\n{log[:2000]}")

    return "\n\n".join(sections)


# -- Regex patterns for identifying API declarations in C++/MLIR headers --

_RE_FUNC_DECL = re.compile(
    r"^\s*"
    r"(?:(?:static|inline|virtual|explicit|constexpr|friend|extern|LLVM_\w+|MLIR_\w+)\s+)*"
    r"(?:[\w:*&<>, ]+\s+)?"  # return type (optional for ctors/dtors)
    r"(~?\w[\w:]*)"           # function/method name
    r"\s*\([^;]*$",           # opening paren (declaration continues)
)

_RE_CLASS_STRUCT_ENUM = re.compile(
    r"^\s*(?:template\s*<[^>]*>\s*)?"
    r"(?:class|struct|enum(?:\s+class)?|using|typedef)\s+"
    r"(\w[\w:]*)",
)

_RE_METHOD_DECL = re.compile(
    r"^\s*"
    r"(?:(?:static|inline|virtual|explicit|constexpr|override|final|const)\s+)*"
    r"(?:[\w:*&<>, ]+\s+)?"
    r"(\w[\w:]*)"
    r"\s*\(",
)

_RE_NAMESPACE = re.compile(r"^\s*namespace\s+([\w:]+)")

_API_LINE_PATTERN = re.compile(
    r"(?:class |struct |enum |using |typedef |"
    r"virtual |static |inline |explicit |constexpr |"
    r"bool |void |int |unsigned |auto |"
    r"Value |Type |Operation |Block |Region |Module |"
    r"Optional|Expected|Error|StringRef|ArrayRef|"
    r"LogicalResult|FailureOr|InFlightDiagnostic|"
    r"Pass |OpPassManager |MLIRContext |"
    r"SmallVector|DenseMap|SetVector)"
)

_STMT_KEYWORDS = frozenset({
    "return", "if", "else", "for", "while", "switch", "case", "break",
    "continue", "throw", "delete", "new", "do", "try", "catch", "assert",
    "sizeof", "alignof", "co_await", "co_return", "co_yield",
})

_RE_DECL_LIKE = re.compile(r"^(\w[\w:]*)\s+(\w[\w:]*)\s*\(")


def _is_api_relevant_line(line: str) -> bool:
    """Return True if a diff line likely contains an API declaration."""
    stripped = line.lstrip("+-").strip()
    if not stripped or stripped.startswith("//") or stripped.startswith("/*"):
        return False
    if stripped.startswith("#"):
        if stripped.startswith("#include") or stripped.startswith("#define"):
            return True
        return False
    before_paren = stripped.split("(")[0].split()
    first_token = before_paren[0] if before_paren else ""
    if first_token in _STMT_KEYWORDS:
        return False
    if _API_LINE_PATTERN.search(stripped):
        return True
    if _RE_CLASS_STRUCT_ENUM.match(stripped):
        return True
    if _RE_NAMESPACE.match(stripped):
        return True
    m = _RE_FUNC_DECL.match(stripped)
    if m and m.group(1) not in _STMT_KEYWORDS:
        return True
    m = _RE_DECL_LIKE.match(stripped)
    if m and m.group(1) not in _STMT_KEYWORDS:
        return True
    return False


def _extract_api_changes_from_diff(
    llvm_repo: str, from_hash: str, to_hash: str,
) -> str:
    """Extract API signature changes from header diffs without truncation.

    Instead of sending the full diff (which can be 12K+ lines), this parses
    the unified diff output and keeps only lines that contain API declarations
    (function signatures, class/struct/enum definitions, using/typedef, etc.).
    The result is a compact summary that captures all breaking changes.
    """
    from ..tools.git_tools import git_cmd

    header_paths = [
        "mlir/include/mlir/IR",
        "mlir/include/mlir/Dialect",
        "mlir/include/mlir/Pass",
        "mlir/include/mlir/Interfaces",
        "mlir/include/mlir/Transforms",
        "mlir/include/mlir/Rewrite",
        "mlir/include/mlir/Support",
        "mlir/include/mlir/Analysis",
        "mlir/include/mlir/Conversion",
        "mlir/include/mlir/Tools",
        "llvm/include/llvm/IR",
        "llvm/include/llvm/ADT",
        "llvm/include/llvm/Support",
        "llvm/include/llvm/Pass",
    ]

    all_changes: dict[str, list[str]] = {}  # file -> list of change descriptions
    total_api_lines = 0
    max_total_lines = 2000

    for hpath in header_paths:
        if total_api_lines >= max_total_lines:
            break

        rc, raw_diff, _ = git_cmd(
            f"diff -U1 {from_hash}..{to_hash} -- {hpath}", llvm_repo, timeout=120,
        )
        if rc != 0 or not raw_diff:
            continue

        current_file = ""
        hunk_removed: list[str] = []
        hunk_added: list[str] = []

        def _flush_hunk():
            nonlocal total_api_lines
            if total_api_lines >= max_total_lines:
                return
            removed_apis = [l for l in hunk_removed if _is_api_relevant_line(l)]
            added_apis = [l for l in hunk_added if _is_api_relevant_line(l)]
            if not removed_apis and not added_apis:
                return
            if current_file not in all_changes:
                all_changes[current_file] = []
            for line in removed_apis:
                all_changes[current_file].append(f"  - {line.lstrip('-').strip()}")
                total_api_lines += 1
            for line in added_apis:
                all_changes[current_file].append(f"  + {line.lstrip('+').strip()}")
                total_api_lines += 1

        for raw_line in raw_diff.splitlines():
            if raw_line.startswith("diff --git"):
                _flush_hunk()
                hunk_removed, hunk_added = [], []
                match = re.search(r" b/(.+)$", raw_line)
                current_file = match.group(1) if match else ""
            elif raw_line.startswith("@@"):
                _flush_hunk()
                hunk_removed, hunk_added = [], []
            elif raw_line.startswith("-") and not raw_line.startswith("---"):
                hunk_removed.append(raw_line)
            elif raw_line.startswith("+") and not raw_line.startswith("+++"):
                hunk_added.append(raw_line)

        _flush_hunk()

    if not all_changes:
        return ""

    lines: list[str] = []
    for filepath, changes in sorted(all_changes.items()):
        lines.append(f"File: {filepath}")
        lines.extend(changes)
        lines.append("")

    result = "\n".join(lines)
    logger.info(
        f"  [Analyzer] Extracted {total_api_lines} API-relevant lines "
        f"from {len(all_changes)} files (smart diff)"
    )
    return result


_NEW_ADDITION_INDICATORS = re.compile(
    r"(?:^|\W)(?:added|introduced|new |no prior|did not exist|newly)",
    re.IGNORECASE,
)


def _postprocess_entries(entries: list[ChangelogEntry]) -> list[ChangelogEntry]:
    """Reclassify and filter entries after parsing.

    1. Entries with empty old_api or "no prior" in old_api are new additions,
       not breaking changes — downgrade them to new_feature.
    2. Remove entries with only generic/short grep patterns that cause false hits.
    3. Drop pure new_feature entries entirely (downstream doesn't need to act).
    """
    result: list[ChangelogEntry] = []
    reclassified = 0

    for entry in entries:
        old = entry.old_api.strip()
        is_addition = (
            not old
            or old.startswith("(no ")
            or old.startswith("(none")
            or old.startswith("N/A")
            or "without " in old.lower()
            or "possibly missing" in old.lower()
            or "not present" in old.lower()
            or "not supported" in old.lower()
            or "not available" in old.lower()
        )
        if not is_addition and entry.summary:
            is_addition = bool(
                _NEW_ADDITION_INDICATORS.search(entry.summary)
                and "renamed" not in entry.summary.lower()
                and "changed" not in entry.summary.lower()
                and "replaced" not in entry.summary.lower()
                and "removed" not in entry.summary.lower()
            )

        if is_addition and entry.category == "breaking":
            entry = ChangelogEntry(
                category="new_feature",
                component=entry.component,
                summary=entry.summary,
                old_api=entry.old_api,
                new_api=entry.new_api,
                affected_patterns=entry.affected_patterns,
            )
            reclassified += 1

        if entry.category == "new_feature":
            continue

        entry = ChangelogEntry(
            category=entry.category,
            component=entry.component,
            summary=entry.summary,
            old_api=entry.old_api,
            new_api=entry.new_api,
            affected_patterns=_filter_grep_patterns(entry.affected_patterns),
        )

        result.append(entry)

    if reclassified:
        logger.info(
            f"  [Analyzer] Postprocess: reclassified {reclassified} "
            f"new-addition entries from breaking→new_feature, "
            f"kept {len(result)} actionable entries"
        )
    return result


_GENERIC_PATTERNS = frozenset({
    "alignment", "mask", "allocator", "chipset", "fastmath", "offset",
    "offsets", "result", "results", "value", "values", "type", "types",
    "module", "block", "region", "pass", "context", "op", "attr",
    "index", "init", "clone", "class", "uint32_t", "uint64_t",
    "int32_t", "int64_t", "bool", "void", "auto", "const", "static",
    "inline", "virtual", "error", "collapse", "tile_sizes", "graph",
    "deprecated", "loops", "isSigned",
    # Common identifiers that cause false positives in downstream repos
    "initial_value", "arg_attrs", "res_attrs", "chunk_size", "execute_region",
    "StructType", "FuncOp", "ModuleOp", "ReturnOp", "CallOp", "BranchOp",
    "operand", "operands", "successor", "successors", "attribute", "attributes",
    "builder", "rewriter", "location", "state", "status", "config",
    "prefix", "suffix", "target", "source", "input", "output",
    "name", "size", "count", "data", "info", "kind", "mode",
    "enable", "disable", "create", "destroy", "update", "remove",
    "width", "height", "depth", "length", "capacity", "priority",
})

MIN_PATTERN_LENGTH = 6


def _filter_grep_patterns(patterns: list[str]) -> list[str]:
    """Remove overly generic patterns that cause false matches."""
    filtered = []
    for pat in patterns:
        pat = pat.strip()
        if not pat:
            continue
        if len(pat) < MIN_PATTERN_LENGTH:
            continue
        if pat.lower() in _GENERIC_PATTERNS:
            continue
        filtered.append(pat)
    return filtered


def _parse_changelog_entries(raw: str) -> list[ChangelogEntry]:
    """Best-effort parse of LLM-generated changelog into structured entries.

    Tries structured format first (CATEGORY:/COMPONENT:/SUMMARY: lines).
    Falls back to extracting API changes from free-form Markdown.
    """
    entries = _parse_structured_entries(raw)
    if entries:
        return entries

    # ── Fallback: extract from free-form Markdown ──
    return _parse_freeform_entries(raw)


def _parse_structured_entries(raw: str) -> list[ChangelogEntry]:
    """Parse strictly structured CATEGORY:/COMPONENT:/SUMMARY: format.

    Supports both `---` delimited blocks and consecutive CATEGORY: lines.
    """
    entries: list[ChangelogEntry] = []
    current: dict[str, Any] = {}

    for line in raw.splitlines():
        line_stripped = line.strip()

        # `---` acts as entry boundary
        if line_stripped == "---":
            if current.get("category"):
                entries.append(_make_entry(current))
                current = {}
            continue

        # Strip leading/trailing bold markdown
        cleaned = re.sub(r"^\*{1,2}\s*", "", line_stripped)
        cleaned = re.sub(r"\s*\*{1,2}$", "", cleaned)
        upper = cleaned.upper()

        if upper.startswith("CATEGORY:"):
            if current.get("category"):
                entries.append(_make_entry(current))
            current = {"category": cleaned.split(":", 1)[1].strip().lower()}
        elif upper.startswith("COMPONENT:"):
            current["component"] = cleaned.split(":", 1)[1].strip().lower()
        elif upper.startswith("SUMMARY:"):
            current["summary"] = cleaned.split(":", 1)[1].strip()
        elif upper.startswith("OLD_API:"):
            current["old_api"] = cleaned.split(":", 1)[1].strip()
        elif upper.startswith("NEW_API:"):
            current["new_api"] = cleaned.split(":", 1)[1].strip()
        elif upper.startswith("GREP_PATTERNS:"):
            patterns_str = cleaned.split(":", 1)[1].strip()
            current["affected_patterns"] = [
                p.strip() for p in patterns_str.split(",") if p.strip()
            ]

    if current.get("category"):
        entries.append(_make_entry(current))

    return entries


def _parse_freeform_entries(raw: str) -> list[ChangelogEntry]:
    """Extract API changes from free-form Markdown when structured parsing fails.

    Looks for patterns like:
      - `old_api` → `new_api`  or  old_api -> new_api
      - `old_api` // Old  ...  `new_api` // New
      - Migration from `X` to `Y`
      - deprecated / replaced / renamed mentions
    """
    entries: list[ChangelogEntry] = []
    seen_apis: set[str] = set()

    # Pattern 1: explicit old → new in code blocks or inline
    #   llvm::make_scope_exit(...) // Old
    #   llvm::scope_exit cleanup(...) // New
    arrow_patterns = re.findall(
        r"`([^`]+)`\s*(?:→|->|=>|to)\s*`([^`]+)`",
        raw,
    )
    for old, new in arrow_patterns:
        old, new = old.strip(), new.strip()
        if old and new and old not in seen_apis:
            seen_apis.add(old)
            entries.append(ChangelogEntry(
                category="breaking",
                component="unknown",
                summary=f"{old} → {new}",
                old_api=old,
                new_api=new,
                affected_patterns=[old],
            ))

    # Pattern 2: "Migration from `X` to `Y`" or "replaced `X` with `Y`"
    migration_patterns = re.findall(
        r"(?:migrat\w+|replac\w+|renam\w+|chang\w+)\s+(?:from\s+)?`([^`]+)`\s+(?:to|with|by)\s+`([^`]+)`",
        raw, re.IGNORECASE,
    )
    for old, new in migration_patterns:
        old, new = old.strip(), new.strip()
        if old and new and old not in seen_apis:
            seen_apis.add(old)
            entries.append(ChangelogEntry(
                category="breaking",
                component="unknown",
                summary=f"{old} → {new}",
                old_api=old,
                new_api=new,
                affected_patterns=[old],
            ))

    # Pattern 3: code block with "// Old/Before" and "// New/After" on separate lines
    # Matches multi-line code blocks between the markers.
    # Captures ALL lines between // Before and // After, takes the first line as old_api.
    old_new_blocks = re.findall(
        r"//\s*(?:[Oo]ld|[Bb]efore)[^\n]*\n((?:[^\n]+\n)+?)(?:\s*\n)*//\s*(?:[Nn]ew|[Aa]fter)[^\n]*\n((?:[^\n]+\n?)+)",
        raw,
    )
    for old_block, new_block in old_new_blocks:
        # Take first non-empty line from each block
        old_lines = [l.strip().rstrip(";").strip() for l in old_block.strip().splitlines() if l.strip()]
        new_lines = [l.strip().rstrip(";").strip() for l in new_block.strip().splitlines() if l.strip()]
        if not old_lines:
            continue
        old_api = old_lines[0]
        new_api = new_lines[0] if new_lines else ""
        if old_api and new_api and old_api not in seen_apis:
            # Try to extract a qualified name (namespace::func)
            func_match = re.search(r"([\w:]+(?:::\w+)+)", old_api)
            # Or a dotted name (emitc.variable)
            dot_match = re.search(r"([\w]+\.[\w]+)", old_api)
            # Or just the first significant token
            token_match = re.search(r"([\w:]{4,})", old_api)

            if func_match:
                old_name = func_match.group(1)
            elif dot_match:
                old_name = dot_match.group(1)
            elif token_match:
                old_name = token_match.group(1)
            else:
                continue

            # Same for new
            new_func = re.search(r"([\w:]+(?:::\w+)+)", new_api)
            new_dot = re.search(r"([\w]+\.[\w]+)", new_api)
            new_token = re.search(r"([\w:]{4,})", new_api)
            new_name = (new_func or new_dot or new_token)
            new_name = new_name.group(1) if new_name else new_api

            if old_name not in seen_apis:
                seen_apis.add(old_name)
                entries.append(ChangelogEntry(
                    category="breaking",
                    component="unknown",
                    summary=f"{old_name} → {new_name}",
                    old_api=old_name,
                    new_api=new_name,
                    affected_patterns=[old_name],
                ))

    # Pattern 3b: "// Old/Before" and "// New/After" as inline comments
    inline_old_new = re.findall(
        r"([^\n]+?)//\s*(?:[Oo]ld|[Bb]efore)\b[^\n]*\n([^\n]+?)//\s*(?:[Nn]ew|[Aa]fter)\b",
        raw,
    )
    for old_line, new_line in inline_old_new:
        old_api = old_line.strip().rstrip(";").strip()
        new_api = new_line.strip().rstrip(";").strip()
        if old_api and new_api:
            old_func = re.search(r"([\w:]+(?:::\w+)+)\s*[\(<]", old_api)
            new_func = re.search(r"([\w:]+(?:::\w+)+)\s*[\(<]", new_api)
            if old_func:
                old_name = old_func.group(1)
                new_name = new_func.group(1) if new_func else new_api
                if old_name not in seen_apis:
                    seen_apis.add(old_name)
                    entries.append(ChangelogEntry(
                        category="deprecation",
                        component="unknown",
                        summary=f"{old_name} → {new_name}",
                        old_api=old_name,
                        new_api=new_name,
                        affected_patterns=[old_name],
                    ))

    # Pattern 4: backtick-quoted identifiers near "deprecated" / "removed" / "renamed"
    deprecated_patterns = re.findall(
        r"`([\w:]+(?:::\w+)*)`[^`]*?(?:deprecated|removed|replaced|renamed)",
        raw, re.IGNORECASE,
    )
    for api in deprecated_patterns:
        api = api.strip()
        if api and api not in seen_apis and "::" in api:
            seen_apis.add(api)
            entries.append(ChangelogEntry(
                category="deprecation",
                component="unknown",
                summary=f"{api} deprecated/removed",
                old_api=api,
                new_api="",
                affected_patterns=[api],
            ))

    return entries


def _make_entry(d: dict) -> ChangelogEntry:
    return ChangelogEntry(
        category=d.get("category", "unknown"),
        component=d.get("component", "unknown"),
        summary=d.get("summary", ""),
        old_api=d.get("old_api", ""),
        new_api=d.get("new_api", ""),
        affected_patterns=d.get("affected_patterns", []),
    )


# ── Prescan: verify changelog entries against downstream repos via grep ──────


def _is_specific_pattern(pattern: str) -> bool:
    """Return True if the pattern is specific enough for grep."""
    pattern = pattern.strip()
    if len(pattern) < MIN_PATTERN_LENGTH:
        return False
    if pattern.lower() in _GENERIC_PATTERNS:
        return False
    return True


def _prescan_exclude_globs(repo: RepoInfo) -> list[str]:
    """Return path globs that should be excluded from downstream prescan.

    We exclude LLVM submodules, vendored third-party trees, and build outputs so
    the CoderAgent only sees genuinely downstream-owned files.
    """
    globs = [
        "!build/**",
        "!_build/**",
        "!.git/**",
        "!**/.git/**",
        "!third_party/**",
        "!externals/**",
    ]

    llvm_dep_path = (repo.llvm_dep_path or "").strip().strip("/")
    if llvm_dep_path:
        globs.append(f"!{llvm_dep_path}/**")

    # Exclude common in-repo LLVM checkouts used by different repositories.
    for candidate in ("llvm", "llvm-project", ".llvm-project"):
        if os.path.isdir(os.path.join(repo.local_path, candidate)):
            globs.append(f"!{candidate}/**")

    # Deduplicate while preserving order.
    seen: set[str] = set()
    result: list[str] = []
    for glob in globs:
        if glob not in seen:
            seen.add(glob)
            result.append(glob)
    return result



def prescan_affected_files(
    repo: RepoInfo,
    changelog: dict,
) -> tuple[str, list[dict]]:
    """Scan the repo for old APIs mentioned in the changelog.

    Runs rg (ripgrep) before any LLM is invoked so that only genuinely
    relevant entries are passed downstream to the CoderAgent.

    Returns:
        (formatted_report, verified_entries) where verified_entries is the
        subset of changelog entries that actually have grep hits in the repo.
    """
    repo_path = repo.local_path
    entries = changelog.get("entries", [])
    if not entries:
        return "", []

    search_terms: list[tuple[str, str, str, dict]] = []
    for entry in entries:
        cat = entry.get("category", "").lower()
        if cat == "new_feature":
            continue
        old_api = entry.get("old_api", "").strip()
        new_api = entry.get("new_api", "").strip()
        summary = entry.get("summary", "")
        if old_api and _is_specific_pattern(old_api):
            search_terms.append((old_api, new_api, summary, entry))
        for pat in entry.get("affected_patterns", []):
            pat = pat.strip()
            if pat and pat != old_api and _is_specific_pattern(pat):
                search_terms.append((pat, new_api, summary, entry))

    if not search_terms:
        return "", []

    seen_terms: set[str] = set()
    sections: list[str] = []
    total_hits = 0
    verified_entry_ids: set[int] = set()
    exclude_globs = _prescan_exclude_globs(repo)
    exclude_prefixes = tuple(g[1:-3] for g in exclude_globs if g.startswith("!") and g.endswith("/**"))

    for old, new, summary, entry in search_terms:
        if old in seen_terms:
            continue
        seen_terms.add(old)

        try:
            cmd = [
                "rg", "--no-heading", "-n", "--max-count", "30",
                "--glob", "*.cpp", "--glob", "*.h", "--glob", "*.td",
                "--glob", "*.cmake", "--glob", "CMakeLists.txt",
            ]
            for glob in exclude_globs:
                cmd.extend(["--glob", glob])
            cmd.extend(["-F", old, repo_path])

            result = subprocess.run(
                cmd,
                capture_output=True, text=True, timeout=15,
                encoding="utf-8", errors="replace",
            )
            hits = result.stdout.strip()
        except Exception:
            continue

        if not hits:
            continue

        # Filter out hits from excluded directories as a safety net.
        filtered_lines = []
        for line in hits.splitlines():
            rel = line.replace(repo_path + "/", "").replace(repo_path, "")
            if any(rel.startswith(prefix) for prefix in exclude_prefixes):
                continue
            filtered_lines.append(line)

        if not filtered_lines:
            continue

        verified_entry_ids.add(id(entry))

        unique_locations: list[str] = []
        seen_locations: set[str] = set()
        for line in filtered_lines:
            rel = line.replace(repo_path + "/", "").replace(repo_path, "")
            location = rel.rsplit(":", 1)[0] if ":" in rel else rel
            if location not in seen_locations:
                seen_locations.add(location)
                unique_locations.append(location)

        if not unique_locations:
            continue

        total_hits += len(unique_locations)
        arrow = f" → `{new}`" if new else ""
        header = f"**`{old}`**{arrow}"
        if summary:
            header += f"  ({summary[:80]})"
        sections.append(header)
        for location in unique_locations[:15]:
            sections.append(f"  {location}")
        if len(unique_locations) > 15:
            sections.append(f"  ... and {len(unique_locations) - 15} more file locations")
        sections.append("")

    verified_entries: list[dict] = []
    seen_entry_ids: set[int] = set()
    for _, _, _, entry in search_terms:
        eid = id(entry)
        if eid in verified_entry_ids and eid not in seen_entry_ids:
            seen_entry_ids.add(eid)
            verified_entries.append(entry)

    if not sections:
        return "", []

    header_line = (
        f"## Verified API Changes ({total_hits} file locations, {len(verified_entries)} relevant changes)\n"
        "The following old APIs were confirmed present in this repository by prescan. "
        "Each item below records only file paths and line numbers, without matched code text, "
        "so you can jump directly to the affected downstream locations.\n"
        "All other changelog entries had 0 hits and can be ignored.\n"
    )
    return header_line + "\n".join(sections), verified_entries
