"""Build and test execution tools.

Used by the BuilderAgent to run build/test commands and parse error logs.
"""

from __future__ import annotations

import logging
import os
import re
import time

from langchain_core.tools import tool

from .git_tools import run_cmd

logger = logging.getLogger(__name__)

MAX_ERROR_LOG_CHARS = 8000


def _truncate_log(log: str, max_chars: int = MAX_ERROR_LOG_CHARS) -> str:
    """Keep the tail of a log (errors are usually at the end)."""
    if len(log) <= max_chars:
        return log
    return f"... (truncated, showing last {max_chars} chars) ...\n" + log[-max_chars:]


def _strip_filecheck_dump(log: str) -> str:
    """Remove FileCheck -dump-input blocks (<<<<<<...>>>>>>) which can be thousands
    of lines of raw IR that are useless for the LLM.  Keep only the concise error
    lines that appear *before* each dump block."""
    # Fast path — no dump blocks at all
    if "<<<<<<" not in log:
        return log

    out_lines: list[str] = []
    in_dump = False
    for line in log.splitlines():
        stripped = line.strip().lstrip("| ").strip()
        # Detect dump-input start (may have leading whitespace / logger prefix)
        if re.search(r"<<<<<<\s*$", stripped):
            in_dump = True
            continue
        if in_dump:
            if re.search(r">>>>>>\s*$", stripped):
                in_dump = False
            # Also detect the "check:NNNN'N" annotation lines that appear
            # inside the dump — they are noise.
            continue
        # Outside dump: also skip the "check:NNNN'N" annotation lines that
        # sometimes appear before the dump block starts
        if re.match(r"\s*check:\d+'\d+", stripped):
            continue
        out_lines.append(line)
    return "\n".join(out_lines)


def _summarize_filecheck_errors(log: str) -> str:
    """Build a concise summary header for FileCheck errors.

    Extracts every 'error: CHECK: expected string not found' occurrence,
    groups them by CHECK pattern, and produces a short overview like:

        ## FileCheck Error Summary (7 errors in 1 test file)
        1. chlo_legalize_to_stablehlo.mlir:2416 — CHECK: SUBTRACT_7 = stablehlo.subtract ...
        2. chlo_legalize_to_stablehlo.mlir:4636 — CHECK: SQRT_0 = stablehlo.sqrt ...
        ...
        Unique patterns: 3 | Fix ALL of them in one pass.

    Returns empty string if no FileCheck errors found.
    """
    # Find all "path:line:col: error: CHECK: expected string not found" lines
    error_pattern = re.compile(
        r"([^\s:]+):(\d+):\d+:\s*error:\s*CHECK[^:]*:\s*expected string not found"
    )
    # Find the CHECK pattern lines (immediately after the error line)
    check_pattern = re.compile(r"//\s*CHECK[^:]*:\s*(.*)")

    errors: list[dict] = []
    lines = log.splitlines()
    for i, line in enumerate(lines):
        m = error_pattern.search(line)
        if m:
            filename = m.group(1).rsplit("/", 1)[-1]  # basename only
            lineno = m.group(2)
            # Look at next few lines for the CHECK pattern
            check_text = ""
            for j in range(i + 1, min(i + 3, len(lines))):
                cm = check_pattern.search(lines[j])
                if cm:
                    check_text = cm.group(1).strip()[:80]
                    break
            errors.append({
                "file": filename,
                "line": lineno,
                "check": check_text,
            })

    if not errors:
        return ""

    # Group by unique CHECK pattern to show how many are duplicates
    unique_patterns: set[str] = set()
    for e in errors:
        # Normalize: strip variable names like %[[FOO:.*]] to just the op
        normalized = re.sub(r"%\[\[[A-Z_0-9]+:\.\*\]\]", "%[[...]]", e["check"])
        unique_patterns.add(normalized)

    files = set(e["file"] for e in errors)
    header_parts = [
        f"## FileCheck Error Summary ({len(errors)} errors in {len(files)} test file(s))",
        f"   Unique patterns: {len(unique_patterns)} — fix ALL errors in one pass!\n",
    ]
    for idx, e in enumerate(errors, 1):
        header_parts.append(f"  {idx}. {e['file']}:{e['line']} — {e['check']}")

    header_parts.append("")  # blank line separator
    return "\n".join(header_parts)


def _extract_error_lines(log: str, max_chars: int = MAX_ERROR_LOG_CHARS) -> str:
    """Extract structured error information from build/test output.

    Uses a priority-based approach (inspired by run_instance.py):
      1. C/C++ compiler errors (file:line:col: error: ...) — most valuable
      2. FAILED lines (ninja/cmake failure targets)
      3. Linker errors (undefined reference)
      4. Test failures (CHECK-LABEL, FAIL:, etc.)
      5. General error lines as fallback
    Each error is extracted with surrounding context for the LLM to understand.
    Deduplicates overlapping ranges and always appends the output tail.
    """
    # ── Pre-filter: strip massive FileCheck dump-input blocks ──
    log = _strip_filecheck_dump(log)

    # ── Build FileCheck error summary (before any truncation) ──
    filecheck_summary = _summarize_filecheck_errors(log)

    if len(log) <= max_chars:
        if filecheck_summary:
            return filecheck_summary + "\n" + log
        return log

    lines = log.splitlines()

    # ── Priority 1: C/C++ compiler errors (file:line:col: error/fatal error) ──
    compiler_error_indices = [
        i for i, L in enumerate(lines)
        if re.search(r":\d+:\d+: (?:error|fatal error):", L)
    ]

    # ── Priority 2: FAILED targets (ninja/cmake) ──
    failed_indices = [
        i for i, L in enumerate(lines)
        if re.search(r"^FAILED:", L)
    ]

    # ── Priority 3: Linker errors ──
    linker_indices = [
        i for i, L in enumerate(lines)
        if re.search(r"undefined reference to|multiple definition of|ld returned", L)
    ]

    # ── Priority 4: Test failures ──
    # Match both single-line and split-line formats:
    #   - "error: CHECK: expected string not found in input"
    #   - "error: CHECK-LABEL: expected string not found"
    #   - Lines that just start with "error:" after a path:line:col on the prev line
    #   - "FAIL:" summary lines from llvm-lit
    test_fail_indices = [
        i for i, L in enumerate(lines)
        if re.search(
            r"expected string not found|"
            r"CHECK-LABEL:.*not found|"
            r"FAIL:|UNEXPECTED FAILURE|"
            r"FileCheck error:|"
            r"error:\s*CHECK.*not found|"
            r"note: scanning from here|"
            r"note: possible intended match|"
            r"Failed Tests \(\d+\):",
            L, re.IGNORECASE,
        )
    ]

    # ── Priority 5: General error lines (fallback) ──
    general_error_indices = [
        i for i, L in enumerate(lines)
        if re.search(
            r"error:|Error |FAILED|fatal error|undefined reference|"
            r"no member named|was not declared|cannot convert|"
            r"no matching function|has no member|incomplete type|"
            r"redefinition of",
            L, re.IGNORECASE,
        )
    ]

    snippets: list[str] = []
    seen_ranges: set[int] = set()

    def _add_snippet(
        indices: list[int],
        context_before: int = 2,
        context_after: int = 4,
        max_per_group: int = 15,
    ):
        """Add error snippets with context, deduplicating overlapping ranges."""
        added = 0
        for idx in indices:
            if added >= max_per_group:
                break
            start = max(0, idx - context_before)
            end = min(len(lines), idx + context_after + 1)
            new_lines = [j for j in range(start, end) if j not in seen_ranges]
            if not new_lines:
                continue
            for j in range(start, end):
                seen_ranges.add(j)
            snippets.append("\n".join(lines[start:end]))
            added += 1

    # Add in priority order — compiler errors first (most valuable for fixing)
    _add_snippet(compiler_error_indices, context_before=2, context_after=4, max_per_group=15)
    _add_snippet(failed_indices, context_before=1, context_after=2, max_per_group=5)
    _add_snippet(linker_indices, context_before=1, context_after=2, max_per_group=5)
    _add_snippet(test_fail_indices, context_before=3, context_after=5, max_per_group=10)

    # Fallback: if nothing found yet, use general error lines
    if not snippets:
        _add_snippet(general_error_indices, context_before=3, context_after=8, max_per_group=15)

    # Always append the tail (cmake/ninja final summary)
    tail = "\n".join(lines[-25:])

    if snippets:
        combined = "\n...\n".join(snippets)
        body = combined + "\n\n--- Build output tail ---\n" + tail
        if filecheck_summary:
            result = filecheck_summary + "\n" + body
        else:
            result = body
        return result[:max_chars] if len(result) > max_chars else result

    # Last resort: return the tail of the log
    fallback = log[-max_chars:]
    if filecheck_summary:
        # Reserve space for summary
        avail = max_chars - len(filecheck_summary) - 2
        return filecheck_summary + "\n" + log[-avail:] if avail > 500 else fallback
    return fallback


@tool
def run_clean(
    repo_path: str,
    clean_commands: list[str],
    env: dict[str, str] | None = None,
    timeout: int = 300,
) -> str:
    """Execute clean commands to remove stale build artifacts before building."""
    effective_env = env or {}

    for cmd in clean_commands:
        cmd = cmd.replace("{repo_path}", repo_path)
        logger.info(f"  Clean: {cmd}")
        rc, stdout, stderr = run_cmd(cmd, repo_path, timeout=timeout, env=effective_env)
        if rc != 0:
            logger.warning(f"  Clean command returned {rc} (ignored): {stderr[:200]}")

    return "CLEAN_OK"


@tool
def run_build(
    repo_path: str,
    build_commands: list[str],
    env: dict[str, str] | None = None,
    timeout: int = 7200,
) -> str:
    """Execute build commands sequentially and return the result.

    Returns a structured string: 'BUILD_OK' or 'BUILD_FAIL: <error summary>'.
    """
    all_logs: list[str] = []
    effective_env = env or {}

    for cmd in build_commands:
        cmd = cmd.replace("{repo_path}", repo_path)
        logger.info(f"  Build: {cmd[:100]}...")
        start = time.time()
        rc, stdout, stderr = run_cmd(cmd, repo_path, timeout=timeout, env=effective_env, stream=True)
        elapsed = time.time() - start
        log = f"$ {cmd}\n{stdout}\n{stderr}\n--- exit {rc} ({elapsed:.1f}s) ---\n"
        all_logs.append(log)

        if rc != 0:
            full_log = "\n".join(all_logs)
            errors = _extract_error_lines(full_log)
            return f"BUILD_FAIL\n\n## Error Summary\n{errors}"

    return "BUILD_OK"


@tool
def run_tests(
    repo_path: str,
    test_commands: list[str],
    env: dict[str, str] | None = None,
    timeout: int = 3600,
) -> str:
    """Execute test commands sequentially and return the result.

    Returns a structured string: 'TEST_OK' or 'TEST_FAIL: <error summary>'.
    """
    all_logs: list[str] = []
    effective_env = env or {}

    for cmd in test_commands:
        cmd = cmd.replace("{repo_path}", repo_path)
        logger.info(f"  Test: {cmd[:100]}...")
        start = time.time()
        # Suppress FileCheck's -dump-input to avoid thousands of lines of raw IR
        test_env = {**effective_env, "FILECHECK_OPTS": "-dump-input=never"}
        rc, stdout, stderr = run_cmd(cmd, repo_path, timeout=timeout, env=test_env, stream=True)
        elapsed = time.time() - start
        log = f"$ {cmd}\n{stdout}\n{stderr}\n--- exit {rc} ({elapsed:.1f}s) ---\n"
        all_logs.append(log)

        if rc != 0:
            full_log = "\n".join(all_logs)
            errors = _extract_error_lines(full_log)
            return f"TEST_FAIL\n\n## Error Summary\n{errors}"

    return "TEST_OK"


def parse_build_result(raw: str) -> tuple[bool, str, str]:
    """Parse a build/test result string into (success, error_summary, full_log).

    Returns:
        (True, "", full_log) on success
        (False, error_summary, full_log) on failure
    """
    if raw.startswith("BUILD_OK") or raw.startswith("TEST_OK"):
        return True, "", raw

    parts = raw.split("## Error Summary\n", 1)
    if len(parts) == 2:
        summary = parts[1].strip()
        return False, summary, raw

    return False, raw[:4000], raw


# ── Error classification ─────────────────────────────────────────────────────

def classify_error(error_summary: str) -> str:
    """Classify a build/test error into a category for routing to Coder.

    Returns one of:
        compile_error   — C/C++ compilation errors (most common)
        linker_error    — undefined reference, multiple definition
        test_failure    — lit/ctest/FileCheck failures
        tablegen_error  — errors in .inc generated files or .td processing
        cmake_error     — CMake configuration or module errors
        unknown         — cannot classify
    """
    if not error_summary:
        return "unknown"

    # TableGen errors (check first — they often look like compile errors but
    # the root cause is in .td files or generated .inc files)
    if re.search(
        r"\.cpp\.inc:\d+:\d+: (?:error|fatal error):|"
        r"\.h\.inc:\d+:\d+: (?:error|fatal error):|"
        r"error:.*TableGen|"
        r"include/.*\.inc.*error:",
        error_summary,
    ):
        return "tablegen_error"

    # CMake errors
    if re.search(
        r"CMake Error|"
        r"Could not find.*module|"
        r"Unknown CMake command|"
        r"cmake.*error|"
        r"No rule to make target",
        error_summary, re.IGNORECASE,
    ):
        return "cmake_error"

    # Linker errors
    if re.search(
        r"undefined reference to|"
        r"multiple definition of|"
        r"ld returned \d+ exit|"
        r"cannot find -l|"
        r"undefined symbol",
        error_summary,
    ):
        return "linker_error"

    # Test failures
    if re.search(
        r"FAIL:|"
        r"UNEXPECTED FAILURE|"
        r"FileCheck error:|"
        r"CHECK-LABEL:.*not found|"
        r"error:.*expected string not found|"
        r"TEST.*FAILED|"
        r"tests? failed",
        error_summary, re.IGNORECASE,
    ):
        return "test_failure"

    # C/C++ compile errors (broadest — check last)
    if re.search(
        r":\d+:\d+: (?:error|fatal error):|"
        r"no member named|"
        r"no matching function|"
        r"was not declared|"
        r"cannot convert|"
        r"incomplete type|"
        r"undeclared identifier|"
        r"has no member",
        error_summary,
    ):
        return "compile_error"

    return "unknown"
