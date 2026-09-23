#!/usr/bin/env python3
"""Read-only STDIO MCP server for one instance's LLVM migration context."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

PLATFORM_ROOT = Path(__file__).resolve().parents[1]
if str(PLATFORM_ROOT) not in sys.path:
    sys.path.insert(0, str(PLATFORM_ROOT))
from migration_knowledge import (
    CARD_DELIVERY_POLICY,
    UNVERIFIED_CARD_CAP,
    annotate_card_priority,
    card_priority_counts,
    select_cards_for_delivery,
)

SERVER_NAME = "llvm-migration-knowledge"
SERVER_VERSION = "1.0.0"
TOOL_NAME = "get_migration_context"
LATEST_PROTOCOL_VERSION = "2025-06-18"
SERVER_INSTRUCTIONS = (
    "Before editing downstream compatibility code, call "
    "get_migration_context before editing and treat its LLVM "
    "migration cards as supplementary, potentially incomplete evidence. "
    "Use exact target contracts and build/test diagnostics when cards are missing "
    "or inapplicable. After a build or "
    "test failure, call it again with the diagnostic/query to retrieve focused "
    "cards. Prefer cards with confirmed exact-contract or symbol-level downstream "
    "uses. Unverified cards are a small exploratory tail and must not drive edits "
    "alone. Verify only the repair you intend to apply, not every returned card. "
    "Priority measures retrieval evidence, not target API correctness. This server is read-only."
)


def load_context(path: Path) -> dict[str, Any]:
    """Load and validate the compact, dataset-independent instance context."""
    if not path.is_file():
        raise RuntimeError(f"migration context not found: {path}")
    try:
        context = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"invalid migration context JSON: {error}") from error
    if not isinstance(context, dict) or not isinstance(context.get("cards"), list):
        raise RuntimeError("migration context must be an object containing cards")
    serialized = json.dumps(context, ensure_ascii=False)
    forbidden = ("source_dataset", "qualified-dataset", "out-v2")
    if any(marker in serialized for marker in forbidden):
        raise RuntimeError("migration context contains a forbidden dataset reference")
    return context


def _response(request_id: object, result: object) -> dict[str, object]:
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def _error(
    request_id: object,
    code: int,
    message: str,
) -> dict[str, object]:
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": code, "message": message},
    }


def _tool_definition() -> dict[str, object]:
    return {
        "name": TOOL_NAME,
        "title": "Get LLVM migration context",
        "description": (
            "Return repository-matched LLVM migration cards. Call once before "
            "editing, then optionally pass a compiler/test diagnostic for focused "
            "follow-up retrieval."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Compiler or test diagnostic."},
                "diagnostic": {"type": "string", "description": "Full failure text."},
                "file": {"type": "string", "description": "Failing downstream file path."},
                "symbols": {"type": "array", "items": {"type": "string"}},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20},
                "search_source": {"type": "boolean", "description": "Search exact target source when cards are missing or rejected; available in evidence-v2 sessions."},
            },
            "additionalProperties": False,
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    }


def _append_audit(path: Path | None, cards: list[dict], query: str = "", evidence: dict | None = None) -> None:
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as output:
        # Diagnostics can contain private repository paths or benchmark text.
        # Keep only a stable digest and a length for aggregate auditing.
        output.write(json.dumps({
            "server": SERVER_NAME,
            "tool": TOOL_NAME,
            "cards_returned": len(cards),
            "card_ids": [card.get("card_id") for card in cards],
            "matched_uses": sum(bool(card.get("downstream_uses")) for card in cards),
            "card_delivery_policy": CARD_DELIVERY_POLICY,
            "card_priority_counts": card_priority_counts(cards),
            "no_match": not cards,
            "query_sha256": hashlib.sha256(query.encode("utf-8")).hexdigest()
            if query else "",
            "query_length": len(query),
            **({"source_search_status": evidence["status"],
                "source_evidence_hits": len(evidence["hits"])} if evidence is not None else {}),
        }, ensure_ascii=False) + "\n")


def _query_tokens(value: str) -> set[str]:
    tokens = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", (value or "").lower()))
    # Also match the individual components of qualified names and paths.
    for token in list(tokens):
        tokens.update(part for part in re.split(r"[_:/.-]+", token) if len(part) >= 3)
    return tokens


def _focused_cards(context: dict[str, Any], arguments: dict[str, Any]) -> list[dict[str, Any]]:
    query = " ".join(str(arguments.get(key, "")) for key in ("query", "diagnostic", "file"))
    query += " " + " ".join(str(item) for item in (arguments.get("symbols") or []))
    tokens = _query_tokens(query)
    backend = context.get("_retrieval_backend")
    if tokens and backend:
        # Search the full read-only index again; the initial pool is not a recall ceiling.
        scripts = str(Path(__file__).resolve().parents[1] / "scripts")
        platform_root = str(Path(__file__).resolve().parents[1])
        if platform_root not in sys.path:
            sys.path.insert(0, platform_root)
        if scripts not in sys.path:
            sys.path.insert(0, scripts)
        from migration_knowledge import retrieve_context
        from codex_kb_runner.integration import compact_migration_context
        focused = retrieve_context(
            Path(backend["index_path"]), Path(backend["repo_path"]),
            Path(backend["llvm_repo"]) if backend.get("llvm_repo") else None,
            backend["llvm_before"], backend["llvm_after"],
            limit=int(arguments.get("limit") or 5),
            excluded_paths=tuple(backend.get("excluded_paths", [])), query=query,
        )
        return compact_migration_context(focused)["cards"]
    pool = context.get("card_pool") or context.get("cards") or []
    if not tokens or not isinstance(pool, list):
        initial_limit = int(arguments.get("limit", (context.get("retrieval") or {}).get("limit", 5)))
        return select_cards_for_delivery(pool, initial_limit)
    ranked: list[tuple[float, dict[str, Any]]] = []
    for card in pool:
        if not isinstance(card, dict):
            continue
        text = json.dumps({
            "title": card.get("title", ""),
            "component": card.get("component", ""),
            "symbols": card.get("matched_symbols", []),
            "summary": card.get("summary", ""),
            "action": card.get("migration_action", ""),
            "evidence": card.get("contract_evidence", []),
            "examples": card.get("examples", []),
        }, ensure_ascii=False).lower()
        card_tokens = _query_tokens(text)
        overlap = tokens & card_tokens
        score = float(len(overlap))
        if str(arguments.get("file", "")).lower() and str(arguments["file"]).lower() in text:
            score += 8.0
        for needle in tokens:
            if needle in text:
                score += 0.15
        if score > 0:
            ranked.append((score, card))
    ranked.sort(key=lambda item: (-item[0], -float(item[1].get("retrieval_score", 0)), item[1].get("card_id", "")))
    limit = int(arguments.get("limit") or 10)
    return select_cards_for_delivery(
        [card for _, card in ranked], limit, unverified_cap=UNVERIFIED_CARD_CAP,
    )


def handle_request(
    request: dict[str, Any],
    context: dict[str, Any],
    audit_path: Path | None,
) -> dict[str, object] | None:
    """Handle the small MCP subset advertised by this server."""
    method = request.get("method")
    request_id = request.get("id")
    if request_id is None:
        return None
    if method == "initialize":
        params = request.get("params") or {}
        protocol_version = params.get("protocolVersion", LATEST_PROTOCOL_VERSION)
        return _response(request_id, {
            "protocolVersion": protocol_version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            "instructions": SERVER_INSTRUCTIONS,
        })
    if method == "ping":
        return _response(request_id, {})
    if method == "tools/list":
        return _response(request_id, {"tools": [_tool_definition()]})
    if method == "tools/call":
        params = request.get("params") or {}
        if params.get("name") != TOOL_NAME:
            return _error(request_id, -32602, "unknown tool")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _error(request_id, -32602, "arguments must be an object")
        allowed = {"query", "diagnostic", "file", "symbols", "limit", "search_source"}
        if set(arguments) - allowed:
            return _error(request_id, -32602, "unknown argument")
        if "search_source" in arguments and not isinstance(arguments["search_source"], bool):
            return _error(request_id, -32602, "search_source must be boolean")
        if "limit" in arguments and (type(arguments["limit"]) is not int or not 1 <= arguments["limit"] <= 20):
            return _error(request_id, -32602, "limit must be an integer between 1 and 20")
        cards = _focused_cards(context, arguments)
        cards = [annotate_card_priority(card) for card in cards]
        response_context = dict(context)
        response_context["cards"] = cards
        # Keep the bounded pool private to this server; returning it on every
        # call would waste context and encourage the model to scan low-ranked
        # noise instead of the focused cards.
        response_context.pop("card_pool", None)
        response_context.pop("_retrieval_backend", None)
        query_text = " ".join(
            str(arguments.get(key, "")) for key in ("query", "diagnostic", "file")
        ).strip()
        response_context["retrieval"] = dict(context.get("retrieval") or {})
        response_context["retrieval"].update({
            "selected_cards": len(cards),
            "delivered_cards": len(cards),
            "query_token_count": len(_query_tokens(query_text)),
            "delivery_policy": CARD_DELIVERY_POLICY,
            "delivery_priority_counts": card_priority_counts(cards),
            "unverified_card_cap": UNVERIFIED_CARD_CAP,
        })
        evidence = None
        backend = context.get("_retrieval_backend") or {}
        focused_request = bool(query_text or arguments.get("symbols"))
        if backend.get("source_fallback") and focused_request:
            platform_root = str(Path(__file__).resolve().parents[1])
            if platform_root not in sys.path:
                sys.path.insert(0, platform_root)
            from codex_kb_runner.source_evidence import search_target_source
            evidence = search_target_source(backend, arguments)
            response_context["target_source_evidence"] = evidence
        status_path = backend.get("validation_status_path")
        if status_path:
            try:
                response_context["validation_status"] = json.loads(Path(status_path).read_text())
            except (OSError, ValueError):
                response_context["validation_status"] = {"state": "not_yet_available"}
        _append_audit(audit_path, cards, query_text, evidence)
        payload = json.dumps(response_context, ensure_ascii=False, separators=(",", ":"))
        return _response(request_id, {
            "content": [{"type": "text", "text": payload}],
            "isError": False,
        })
    if method == "logging/setLevel":
        return _response(request_id, {})
    return _error(request_id, -32601, f"method not found: {method}")


def serve(context: dict[str, Any], audit_path: Path | None = None) -> None:
    """Serve newline-delimited JSON-RPC over stdin/stdout."""
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        request: object = {}
        try:
            request = json.loads(line)
            if not isinstance(request, dict):
                raise ValueError("request must be a JSON object")
            response = handle_request(request, context, audit_path)
        except (json.JSONDecodeError, ValueError) as error:
            response = _error(None, -32700, str(error))
        except Exception as error:  # Keep protocol output valid on server errors.
            response = _error(
                request.get("id") if isinstance(request, dict) else None,
                -32603,
                str(error),
            )
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", type=Path, required=True)
    parser.add_argument("--audit", type=Path)
    parser.add_argument(
        "--validate", action="store_true",
        help="Validate the context and exit without starting STDIO transport",
    )
    args = parser.parse_args()
    context = load_context(args.context.resolve())
    if args.validate:
        print(json.dumps({
            "valid": True,
            "cards": len(context["cards"]),
            "tool": TOOL_NAME,
        }))
        return
    serve(context, args.audit.resolve() if args.audit else None)


if __name__ == "__main__":
    main()
