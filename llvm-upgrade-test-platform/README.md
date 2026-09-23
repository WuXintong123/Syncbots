# LLVM upgrade evaluation platform

This directory contains the shared benchmark harness: task preparation,
dependency-only qualification, native Codex launch, independent final scoring,
batching, and validation auditing. The SyncBots method now resides in
`../SyncBots/`; `codex_kb_runner` and `scripts/migration_knowledge.py` are
compatibility symlinks. `data` points to the unified experiment archive and
`knowledge` points to the MCP knowledge directory.

Use the release-root entry point:

```bash
python syncbots.py run --help
python syncbots.py ablation --category category1 --help
python syncbots.py ablation --category category2 --help
python syncbots.py cross-model --action plan
```

The main benchmark is the fixed 132-task IREE70 dataset. Category1 receives cards
and Skill but no in-session compilation feedback; category2 uses the minimal
no-Skill prompt with feedback. Both receive independent final scoring.
The full method is named SyncBots. See `../docs/PROTOCOL.md` for the budget and
historical runtime-versus-audit distinction, and `../docs/REPRODUCING.md` for
external clone/environment setup. One-off machine-specific continuation shell
scripts are omitted; reusable Python launchers and tests are retained.
