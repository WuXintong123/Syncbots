"""File operations for reading, searching, and editing source code.

Provides LangChain-compatible tools used primarily by the CoderAgent.
"""

from __future__ import annotations

import os
import re

from langchain_core.tools import tool


@tool
def read_file(file_path: str, start_line: int = 1, end_line: int = -1) -> str:
    """Read a file and return its contents with line numbers.

    Args:
        file_path: Absolute path to the file.
        start_line: First line to include (1-indexed). Default 1.
        end_line: Last line to include (1-indexed). -1 means end of file.
    """
    if not os.path.isfile(file_path):
        return f"ERROR: file not found: {file_path}"
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except Exception as e:
        return f"ERROR: {e}"

    total = len(lines)
    s = max(0, start_line - 1)
    e = total if end_line < 0 else min(end_line, total)
    selected = lines[s:e]

    numbered = []
    for i, line in enumerate(selected, start=s + 1):
        numbered.append(f"{i:6d}| {line.rstrip()}")

    header = f"# {file_path}  ({total} lines total, showing {s+1}-{e})"
    return header + "\n" + "\n".join(numbered)


@tool
def write_file(file_path: str, content: str) -> str:
    """Write content to a file, creating parent directories if needed."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"OK: wrote {len(content)} bytes to {file_path}"
    except Exception as e:
        return f"ERROR: {e}"


@tool
def replace_in_file(file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> str:
    """Replace a string in a file.

    Args:
        file_path: Absolute path to the file.
        old_string: The exact text to find and replace.
        new_string: The replacement text.
        replace_all: If True, replace all occurrences. Otherwise replace only the first.
    """
    if not os.path.isfile(file_path):
        return f"ERROR: file not found: {file_path}"
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except Exception as e:
        return f"ERROR reading: {e}"

    if old_string not in content:
        return f"ERROR: old_string not found in {file_path}"

    if replace_all:
        count = content.count(old_string)
        new_content = content.replace(old_string, new_string)
    else:
        count = 1
        new_content = content.replace(old_string, new_string, 1)

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        return f"OK: replaced {count} occurrence(s) in {file_path}"
    except Exception as e:
        return f"ERROR writing: {e}"


@tool
def search_in_files(directory: str, pattern: str, file_glob: str = "*.cpp,*.h,*.td,*.py,*.cmake,*.txt") -> str:
    """Search for a regex pattern across files in a directory using ripgrep.

    Args:
        directory: Directory to search in.
        pattern: Regex pattern to search for.
        file_glob: Comma-separated file globs to include.
    """
    if not os.path.isdir(directory):
        return f"ERROR: directory not found: {directory}"

    import subprocess

    globs = file_glob.split(",")
    glob_args = []
    for g in globs:
        glob_args.extend(["--glob", g.strip()])

    try:
        result = subprocess.run(
            ["rg", "--no-heading", "-n", "--max-count", "50", *glob_args, pattern, directory],
            capture_output=True,
            text=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
        out = result.stdout
        if not out:
            return f"No matches found for '{pattern}' in {directory}"
        lines = out.splitlines()
        if len(lines) > 100:
            return "\n".join(lines[:100]) + f"\n... ({len(lines)} matches total, truncated)"
        return out
    except FileNotFoundError:
        return _fallback_grep(directory, pattern, file_glob)
    except Exception as e:
        return f"ERROR: {e}"


def _fallback_grep(directory: str, pattern: str, file_glob: str) -> str:
    """Fallback search using Python when rg is not available."""
    import fnmatch
    import pathlib

    globs = [g.strip() for g in file_glob.split(",")]
    matches = []
    try:
        compiled = re.compile(pattern)
    except re.error as e:
        return f"ERROR: invalid regex: {e}"

    for root, _, files in os.walk(directory):
        for fname in files:
            if not any(fnmatch.fnmatch(fname, g) for g in globs):
                continue
            fpath = os.path.join(root, fname)
            try:
                with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                    for i, line in enumerate(f, 1):
                        if compiled.search(line):
                            matches.append(f"{fpath}:{i}: {line.rstrip()}")
                            if len(matches) >= 100:
                                return "\n".join(matches) + "\n... (truncated at 100)"
            except Exception:
                continue

    if not matches:
        return f"No matches found for '{pattern}' in {directory}"
    return "\n".join(matches)


@tool
def list_directory(dir_path: str, max_depth: int = 2) -> str:
    """List files and directories up to a given depth."""
    if not os.path.isdir(dir_path):
        return f"ERROR: not a directory: {dir_path}"

    entries: list[str] = []

    def _walk(path: str, depth: int, prefix: str):
        if depth > max_depth:
            return
        try:
            items = sorted(os.listdir(path))
        except PermissionError:
            return
        dirs = [i for i in items if os.path.isdir(os.path.join(path, i)) and not i.startswith(".")]
        files = [i for i in items if os.path.isfile(os.path.join(path, i))]

        for d in dirs:
            entries.append(f"{prefix}{d}/")
            _walk(os.path.join(path, d), depth + 1, prefix + "  ")
        for f in files:
            entries.append(f"{prefix}{f}")

    _walk(dir_path, 1, "")
    if len(entries) > 200:
        return "\n".join(entries[:200]) + f"\n... ({len(entries)} total, truncated)"
    return "\n".join(entries) if entries else "(empty directory)"


@tool
def read_hash_file(file_path: str) -> str:
    """Read an LLVM hash file (e.g., cmake/llvm-hash.txt or build_tools/llvm_version.txt)
    and extract the commit hash."""
    if not os.path.isfile(file_path):
        return f"ERROR: file not found: {file_path}"
    try:
        with open(file_path, "r") as f:
            content = f.read().strip()
        m = re.search(r"\b[0-9a-f]{40}\b", content)
        if m:
            return m.group(0)
        m = re.search(r"\b[0-9a-f]{12,39}\b", content)
        if m:
            return m.group(0)
        return content.strip().splitlines()[0] if content else "ERROR: empty file"
    except Exception as e:
        return f"ERROR: {e}"


@tool
def update_hash_file(file_path: str, new_hash: str) -> str:
    """Update an LLVM hash file by replacing the existing hash with a new one."""
    if not os.path.isfile(file_path):
        return f"ERROR: file not found: {file_path}"
    try:
        with open(file_path, "r") as f:
            content = f.read()

        m = re.search(r"\b[0-9a-f]{40}\b", content)
        if m:
            new_content = content[:m.start()] + new_hash + content[m.end():]
        else:
            m = re.search(r"\b[0-9a-f]{12,39}\b", content)
            if m:
                new_content = content[:m.start()] + new_hash + content[m.end():]
            else:
                new_content = new_hash + "\n"

        with open(file_path, "w") as f:
            f.write(new_content)
        return f"OK: updated hash in {file_path} to {new_hash[:12]}..."
    except Exception as e:
        return f"ERROR: {e}"


@tool
def run_command(command: str, cwd: str, timeout: int = 120) -> str:
    """Execute a shell command and return its output.

    Use this to run compiler tools (e.g. stablehlo-opt, mlir-opt),
    test scripts, or other commands needed to inspect actual output.

    Args:
        command: The shell command to execute.
        cwd: Working directory for the command.
        timeout: Max seconds to wait (default 120).
    """
    import subprocess

    if not os.path.isdir(cwd):
        return f"ERROR: directory not found: {cwd}"

    try:
        result = subprocess.run(
            command,
            shell=True,
            executable="/bin/bash",
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        out = result.stdout
        err = result.stderr
        rc = result.returncode

        # Combine and truncate to avoid huge outputs
        combined = ""
        if out:
            combined += out
        if err:
            combined += f"\n--- stderr ---\n{err}"

        max_chars = 8000
        if len(combined) > max_chars:
            combined = combined[:max_chars] + f"\n... (truncated, {len(combined)} chars total)"

        return f"exit code: {rc}\n{combined}"
    except subprocess.TimeoutExpired:
        return f"ERROR: command timed out after {timeout}s"
    except Exception as e:
        return f"ERROR: {e}"
