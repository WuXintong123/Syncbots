# Codex + Upgrade Skill + LLVM Knowledge Adapter

This directory is the deterministic adapter used by the LLVM upgrade test
platform. It is not a second knowledge base and does not contain dataset rows.

For every instance, `scripts/run_instance.py` performs the following:

1. validates the configured `upgrade-llvm-dependencies/SKILL.md` and exposes it
   temporarily through the target repository's `.agents/skills` directory;
2. applies the three-way matrix: category1 and SyncBots retrieve a compact context
   capped at 5 cards with concrete downstream symbol uses and three contract
   examples per card, while diagnostic follow-ups re-query the full index and category 2
   receives no migration knowledge;
3. renders `prompt_template.md` and stores the exact prompt as
   `codex_prompt.md` in the protocol/category-scoped instance result directory;
4. for category1 and SyncBots, registers the local read-only `mcp_server.py` as a
   required STDIO MCP server and exposes only `get_migration_context`; the tool
   accepts optional compiler/test diagnostics and returns focused cards for
   follow-up queries; category 2 has no knowledge MCP configuration;
5. invokes `codex exec --json` once with an explicit
   `$upgrade-llvm-dependencies` mention;
6. allows category2 and SyncBots to run the configured build/test commands inside
   the one Codex session; their command events are fingerprinted and the
   process is terminated only when the same root failure is consecutive, no
   effective downstream source changed between occurrences, and the current
   command is not only a serial (`-j1`) replay; category 1 is prohibited from
   compiling;
7. runs one independent final build and, after a successful build, one final
   test without sending those results back to Codex.

The temporary repository Skill symlink is removed after the Codex process, and
an existing repository Skill is never overwritten. The Codex process runs with
`--ephemeral --strict-config --sandbox danger-full-access` and
`approval_policy="never"`. The outer harness isolates the evaluation repository;
disabling the inner filesystem sandbox prevents bubblewrap namespace failures on
hosts where unprivileged user namespaces are unavailable. The full
knowledge SQLite database and evaluation dataset are never named in the prompt.
The optional `mcp-cli` pilot transport supplies a concrete client command (and
its context/audit paths), prohibits inspecting those internal files, and uses
the same stdio MCP service without native tool discovery. Native MCP transport
also keeps the compact-context path out of the prompt.
MCP returns only the selected compact cards and
records successful tool calls and diagnostic queries in
`knowledge_mcp_calls.jsonl`. Delivered cards do
not contain model-review labels or confidence fields; one Codex agent evaluates
the underlying evidence directly. Category2 has no
knowledge context at all. Repeated-failure observations are stored separately
in `codex_guardrail.jsonl`.

Run through the normal platform entry point:

```bash
python syncbots.py run --instance-id llvm__circt-EXAMPLE
```

Configuration lives under the `codex` mapping in `config/repos.yaml`.
