# Migration knowledge MCP

The read-only stdio service implementation is
`SyncBots/codex_kb_runner/mcp_server.py`; its client is `mcp_client.py` in the
same directory. `python syncbots.py mcp` is the unified service entry. The
single exposed repair tool is `get_migration_context`.

The harness prepares an instance context and registers the server automatically.
To inspect standalone options, run:

```bash
python syncbots.py mcp --help
python syncbots.py knowledge --help
```

`knowledge/llvm-migration-cards.sqlite` contains the frozen LLVM migration cards.
`knowledge/llvm-upstream-2024-08-07-to-2026-08-07.sqlite` and its JSONL export
retain the upstream compatibility evidence. Index metadata and upstream hashes
record the construction interval. These files contain upstream evidence, not
benchmark task rows or model repair answers.

Initial delivery prioritizes exact contract and symbol evidence with a small
bounded exploratory tail; later queries use current compiler/test diagnostics.
Cards are guidance and must be checked against the exact target revision.
Empty retrieval is valid. MCP audit records identify actual tool calls and
returned cards; starting a stdio server without JSON-RPC requests is not retrieval.

Java uses `llvm-upgrade-baselines/java-transfer/scripts/java_mcp.py` with the
same shared MCP transport. Its upstream indexes are under `experiments/java/data/`.
The v4 Java filter additionally checks diagnostic relevance and old/new release
endpoint evidence. See the Java README for source-archive hydration.
