# SyncBots

The full method combines upstream migration cards, the packaged upgrade Skill,
and build/test feedback. Its implementation is physically separated from the
shared evaluation platform.

- `codex_kb_runner/`: prompts, Skill integration, MCP service/client, guards, and source evidence.
- `migration_knowledge.py`: card construction, indexing, filtering, and retrieval.
- `llvm_upgrader/`: lightweight repository command configuration adapters.
- `__main__.py`: `python -m SyncBots`, forwarding to the unified `run` entry.

From the release root, run `python syncbots.py run --help` or
`python syncbots.py cross-model --action plan`. The platform retains compatibility
symlinks so shared validation and baseline code import this implementation
without maintaining another copy. Historical category3 records remain unchanged;
the executable method identifier is `syncbots`.
