"""Bounded read-only symbol search at the exact target LLVM revision."""

from __future__ import annotations

import re
import subprocess


SOURCE_ROOTS = (
    "mlir/include", "mlir/lib", "mlir/unittests", "mlir/test",
    "llvm/include/llvm", "llvm/lib", "llvm/unittests",
)


def extract_version_diff(repository: str, before: str, after: str) -> dict:
    """Raw upstream hunks only; no downstream history or benchmark patches."""
    import hashlib
    for revision in (before, after):
        if not re.fullmatch(r"[0-9a-fA-F]{40}", revision):
            raise ValueError("Upstream revisions must be full commit IDs")
        subprocess.run(["git", "-C", repository, "cat-file", "-e", revision + "^{commit}"],
                       check=True, capture_output=True, timeout=30)
    raw = subprocess.check_output([
        "git", "-C", repository, "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
        "--unified=3", before, after, "--", "mlir", "llvm/include", "llvm/lib", "cmake",
    ], timeout=120).decode("utf-8", errors="replace")
    hunks = []
    for block in re.split(r"(?=^diff --git )", raw, flags=re.M):
        match = re.search(r"^diff --git a/(.+) b/(.+)$", block, re.M)
        if not match:
            continue
        path = match.group(2)
        if not (path.endswith((".h", ".hpp", ".inc", ".td", ".cpp", ".cc", ".cmake"))
                or path.endswith("CMakeLists.txt")):
            continue
        chunks = re.split(r"(?=^@@ )", block, flags=re.M)
        for chunk in chunks[1:]:
            hunks.append({"file": path, "text": chunks[0] + chunk})
    return {"before": before, "after": after, "raw_sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "hunks": hunks}


def select_version_hunks(diff: dict, diagnostic: str, code: str = "", *,
                         max_chars: int = 24000, max_hunks: int = 24) -> dict:
    """Deterministic lexical retrieval shared by both literature adaptations."""
    terms = set(re.findall(r"[A-Za-z_]\w{3,}", diagnostic + " " + code))
    terms -= {"error", "warning", "include", "const", "return", "void", "auto", "char",
              "unsigned", "static", "string", "public", "private", "namespace", "llvm", "mlir"}
    ranked = []
    for index, hunk in enumerate(diff["hunks"]):
        tokens = set(re.findall(r"[A-Za-z_]\w{3,}", hunk["text"]))
        score = len(terms & tokens)
        if score:
            ranked.append((-score, hunk["file"], index, hunk))
    selected, size = [], 0
    for _, _, _, hunk in sorted(ranked):
        if len(selected) == max_hunks:
            break
        if size + len(hunk["text"]) > max_chars:
            continue  # Never silently cut a hunk into a misleading partial change.
        selected.append(hunk)
        size += len(hunk["text"])
    return {"before": diff["before"], "after": diff["after"], "hunks": selected,
            "matched_hunks": len(ranked), "selected_chars": size,
            "truncated": len(selected) < len(ranked)}


def search_target_source(backend: dict, arguments: dict) -> dict:
    revision = str(backend.get("llvm_after", ""))
    repository = str(backend.get("llvm_repo", ""))
    result = {"status": "unavailable", "revision": revision, "hits": []}
    if not repository or not re.fullmatch(r"[0-9a-fA-F]{40}", revision):
        return result
    symbols = arguments.get("symbols") or []
    if not symbols:
        symbols = re.findall(
            r"\b[A-Z][A-Za-z0-9_]*(?:::[A-Za-z_][A-Za-z0-9_]*)*\b",
            str(arguments.get("query", "")) + " " + str(arguments.get("diagnostic", "")),
        )
    needles = []
    for symbol in symbols:
        if not isinstance(symbol, str) or not re.fullmatch(r"[A-Za-z_]\w*(?:::\w+)*", symbol):
            continue
        for component in (symbol, symbol.rsplit("::", 1)[-1]):
            if len(component) >= 4 and component not in needles:
                needles.append(component)
        if len(needles) >= 8:
            break
    needles = needles[:8]
    if not needles:
        result["status"] = "need_exact_symbols"
        return result
    try:
        resolved = subprocess.run(
            ["git", "-C", repository, "rev-parse", "--verify", revision + "^{commit}"],
            capture_output=True, text=True, timeout=10,
        )
        if resolved.returncode or resolved.stdout.strip().lower() != revision.lower():
            return result
        command = ["git", "-C", repository, "grep", "-n", "-I", "-F", "-m", "3"]
        for needle in needles:
            command.extend(["-e", needle])
        command.extend([revision, "--", *SOURCE_ROOTS])
        completed = subprocess.run(command, capture_output=True, text=True, timeout=30)
        if completed.returncode not in (0, 1):
            return result
    except (OSError, subprocess.TimeoutExpired):
        return result
    hits = []
    for line in completed.stdout.splitlines():
        parts = line.split(":", 3)
        if len(parts) == 4 and parts[0].lower() == revision.lower():
            parts = parts[1:]
        if len(parts) != 3 or not parts[1].isdigit():
            continue
        path, number, text = parts
        if not any(path.startswith(prefix + "/") for prefix in SOURCE_ROOTS):
            continue
        hits.append({"file": path, "line": int(number), "excerpt": text.strip()[:300]})
    def source_rank(path: str) -> int:
        if path.startswith("mlir/include/"):
            return 0
        if path.startswith("mlir/lib/"):
            return 1
        if path.startswith("llvm/include/"):
            return 2
        if path.startswith("llvm/lib/"):
            return 3
        return 4

    hits.sort(key=lambda hit: (
        source_rank(hit["file"]),
        -sum(needle in hit["file"] for needle in needles),
        -sum(needle in hit["excerpt"] for needle in needles),
        hit["file"], hit["line"],
    ))
    result.update(status="found" if hits else "no_match", hits=hits[:24])
    result["instruction"] = (
        "These are target-source search hits, not migration cards or verified repairs. "
        "Read surrounding declarations and call sites at this exact revision, resolve "
        "overloads and preconditions, then validate a focused repair. If no evidence is "
        "found, broaden exact-symbol searches locally or consult official upstream source "
        "pinned to this revision; do not guess or consult benchmark patches/results."
    )
    return result
