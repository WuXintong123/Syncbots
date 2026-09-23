#!/usr/bin/env python3
"""One-shot stdio client for the same read-only migration MCP service.

Useful when a model runtime cannot discover a registered MCP tool. No retrieval
logic lives here: requests and audit records still go through mcp_server.py.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def query_context(context: Path, audit: Path, arguments: dict, server: Path | None = None) -> dict:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {},
            "clientInfo": {"name": "migration-cli", "version": "1"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
            "name": "get_migration_context", "arguments": arguments}},
    ]
    completed = subprocess.run(
        [sys.executable, str(server or Path(__file__).with_name("mcp_server.py")),
         "--context", str(context), "--audit", str(audit)],
        input="".join(json.dumps(request) + "\n" for request in requests),
        text=True, capture_output=True, timeout=90, check=True,
    )
    responses = [json.loads(line) for line in completed.stdout.splitlines()]
    response = next(item for item in responses if item.get("id") == 2)
    if "error" in response or response.get("result", {}).get("isError"):
        raise RuntimeError(f"MCP query failed: {response}")
    return json.loads(response["result"]["content"][0]["text"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", required=True, type=Path)
    parser.add_argument("--audit", required=True, type=Path)
    parser.add_argument("--server", type=Path)
    parser.add_argument("--query", default="")
    parser.add_argument("--file", default="")
    parser.add_argument("--symbols", nargs="*", default=[])
    parser.add_argument("--search-source", action="store_true")
    args = parser.parse_args()
    result = query_context(args.context, args.audit, {
        "query": args.query, "file": args.file, "symbols": args.symbols,
        "search_source": args.search_source,
    }, server=args.server)
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
