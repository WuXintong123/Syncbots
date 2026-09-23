"""Runtime guardrails for machine-readable ``codex exec`` events."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Callable


_ANSI_ESCAPE = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
_COMPILER_ERROR = re.compile(r":\d+(?::\d+)?:\s*(?:fatal\s+)?error:", re.I)
_CMAKE_ERROR = re.compile(r"\bcmake error\b", re.I)
_LINK_ERROR = re.compile(r"undefined reference|unresolved external", re.I)
_GENERIC_ERROR = re.compile(r"\b(?:fatal\s+)?error:\s*\S", re.I)
_FAILED_TARGET = re.compile(r"^\s*FAILED:\s*", re.I)
_BUILD_STOP = re.compile(
    r"ninja: build stopped|(?:make|gmake)(?:\[\d+\])?: \*\*\*", re.I,
)
_LOCATION = re.compile(r":\d+(?::\d+)?(?=[:\s(])")
_ABSOLUTE_PATH = re.compile(r"(?<![\w.-])/(?:[^\s:]+/)*[^\s:]+")
_HEX_ADDRESS = re.compile(r"\b0x[0-9a-f]+\b", re.I)
_COMMIT_HASH = re.compile(r"\b[0-9a-f]{32,64}\b", re.I)
_WHITESPACE = re.compile(r"\s+")
_SERIAL_REPRODUCTION = re.compile(
    r"(?:^|\s)(?:-j\s*1|--jobs(?:=|\s+)1)(?=\s|['\"]|$)|"
    r"(?:^|\s)CMAKE_BUILD_PARALLEL_LEVEL=1(?=\s|['\"]|$)|"
    r"(?:^|\s)NINJAFLAGS=(?:['\"])?-j1(?:['\"])?(?=\s|['\"]|$)",
    re.I,
)


def is_serial_reproduction(command: str) -> bool:
    """Return whether a command is an explicit single-worker replay."""
    return bool(_SERIAL_REPRODUCTION.search(command or ""))


def normalize_failure(output: str) -> tuple[str, str] | None:
    """Return a stable fingerprint and normalized root diagnostic.

    One failed command counts as one occurrence even when Ninja repeats the
    same diagnostic internally. Location-only changes do not create a new
    fingerprint. Commands that fail without a recognizable build/test error
    are deliberately ignored, so ordinary probes such as ``rg`` cannot trip
    the guardrail.
    """
    clean = _ANSI_ESCAPE.sub("", output or "")
    lines = [line.strip() for line in clean.splitlines() if line.strip()]
    priorities = (
        _COMPILER_ERROR,
        _LINK_ERROR,
        _CMAKE_ERROR,
        _GENERIC_ERROR,
        _FAILED_TARGET,
        _BUILD_STOP,
    )
    selected = next(
        (line for pattern in priorities for line in lines if pattern.search(line)),
        None,
    )
    if selected is None:
        return None
    root_marker = re.search(
        r"(?:fatal\s+)?error:\s*.*|undefined reference.*|unresolved external.*",
        selected,
        re.I,
    )
    if root_marker:
        selected = root_marker.group(0)
    normalized = _LOCATION.sub(":<loc>", selected)
    normalized = _ABSOLUTE_PATH.sub("<path>", normalized)
    normalized = _HEX_ADDRESS.sub("<hex>", normalized)
    normalized = _COMMIT_HASH.sub("<hash>", normalized)
    normalized = _WHITESPACE.sub(" ", normalized).strip().lower()
    fingerprint = hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16]
    return fingerprint, normalized[:1000]


class RepeatedFailureGuard:
    """Stop only on consecutive, unchanged, non-serial root failures.

    ``source_snapshot`` is sampled only for recognized failures.  It should
    identify effective downstream source state (the caller owns filtering out
    dependency submodules and generated files).  A serial replay is recorded
    but cannot itself trigger termination.
    """

    def __init__(
        self,
        limit: int = 2,
        audit_path: str = "",
        source_snapshot: Callable[[], str] | None = None,
    ) -> None:
        if limit < 2:
            raise ValueError("repeated failure limit must be at least 2")
        self.limit = limit
        self.audit_path = Path(audit_path) if audit_path else None
        self.source_snapshot = source_snapshot
        self.counts: dict[str, int] = {}
        self.last_fingerprint = ""
        self.last_source_snapshot: str | None = None
        self.consecutive_occurrences = 0

    def observe_json_line(
        self,
        line: str,
        *,
        source_snapshot: str | None = None,
        source_changed: bool | None = None,
        serial_reproduction: bool | None = None,
    ) -> dict[str, object] | None:
        """Observe one JSONL event and return stop metadata at the limit.

        Keyword overrides are useful for callers that already track workspace
        state or know that a command is a diagnostic replay.  Otherwise the
        configured snapshot callback and command-line classification are used.
        """
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            return None
        if event.get("type") != "item.completed":
            return None
        item = event.get("item")
        if not isinstance(item, dict) or item.get("type") != "command_execution":
            return None
        exit_code = item.get("exit_code")
        if exit_code == 0:
            return None
        if exit_code is None and item.get("status") not in {"failed", "error"}:
            return None
        output = item.get("aggregated_output")
        if not isinstance(output, str):
            output = "\n".join(
                value for key in ("stdout", "stderr", "output")
                if isinstance((value := item.get(key)), str)
            )
        normalized = normalize_failure(output)
        if normalized is None:
            return None
        fingerprint, diagnostic = normalized
        count = self.counts.get(fingerprint, 0) + 1
        self.counts[fingerprint] = count
        current_snapshot = source_snapshot
        if current_snapshot is None and self.source_snapshot is not None:
            try:
                current_snapshot = str(self.source_snapshot() or "")
            except Exception:
                current_snapshot = ""
        current_snapshot = str(current_snapshot or "")
        source_changed = bool(
            current_snapshot
            and self.last_source_snapshot
            and current_snapshot != self.last_source_snapshot
        ) if source_changed is None else bool(source_changed)
        if fingerprint == self.last_fingerprint and not source_changed:
            self.consecutive_occurrences += 1
        else:
            self.consecutive_occurrences = 1
        if serial_reproduction is None:
            serial_reproduction = bool(item.get(
                "serial_reproduction",
                is_serial_reproduction(str(item.get("command", ""))),
            ))
        else:
            serial_reproduction = bool(serial_reproduction)
        eligible = self.consecutive_occurrences >= self.limit and not serial_reproduction
        stop_reason = (
            "same_root_failure_consecutive_without_source_change"
            if eligible
            else ""
        )
        metadata: dict[str, object] = {
            "event": "normalized_command_failure",
            "fingerprint": fingerprint,
            "occurrence": count,
            "consecutive_occurrence": self.consecutive_occurrences,
            "limit": self.limit,
            "diagnostic": diagnostic,
            "command": str(item.get("command", ""))[:2000],
            "source_changed": source_changed,
            "serial_reproduction": serial_reproduction,
            "eligible_for_termination": eligible,
            "stop": eligible,
            "stop_reason": stop_reason,
            "termination_reason": stop_reason,
        }
        self.last_fingerprint = fingerprint
        self.last_source_snapshot = current_snapshot or self.last_source_snapshot
        self._audit(metadata)
        return metadata if eligible else None

    def _audit(self, metadata: dict[str, object]) -> None:
        if self.audit_path is None:
            return
        self.audit_path.parent.mkdir(parents=True, exist_ok=True)
        with self.audit_path.open("a", encoding="utf-8") as output:
            output.write(json.dumps(metadata, ensure_ascii=False) + "\n")
