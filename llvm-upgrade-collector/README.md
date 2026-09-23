# LLVM upgrade collector

The collector mines dependency synchronization commits, constructs task records,
qualifies historical tasks, and builds upstream compatibility ledgers. Upgrade
selection uses diffs: a commit must change an identifiable LLVM/MLIR dependency
anchor and at least one other file. Commit titles alone do not qualify a task.

From the release root:

```bash
python syncbots.py collect --mode local --repo-path external/repos/circt \
  --output-dir runs/circt-collection
python syncbots.py collect --mode github --repo llvm/circt \
  --output-dir runs/github-circt --token "$GITHUB_TOKEN"
python syncbots.py collect --help
python syncbots.py ledger --help
```

The pipeline first emits raw commit JSONL, then enriched dataset JSONL.
Records include repository and commit identifiers, parent commit, timestamp,
old/new LLVM revisions, dependency anchor, changed files, patches, and optional
GitHub PR/issue metadata. `--skip-collect` or `--skip-build` selects one stage.
The local mode uses existing Git objects; GitHub mode requires network access.

`llvm_upgrade_collector/compatibility_ledger.py` extracts declaration/contract
changes and groups evidence into episodes. The migration-card index builder is
in `../SyncBots/migration_knowledge.py`. Frozen task inputs and upstream SQLite
evidence are in `../experiments/` and `../mcp/knowledge/`, respectively.

The package can also be installed with `pip install -e llvm-upgrade-collector`.
Its Python entry points are `collect-llvm-upgrades` and `validate-llvm-upgrades`.
