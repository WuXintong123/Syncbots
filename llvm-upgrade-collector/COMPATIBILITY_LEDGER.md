# LLVM Compatibility Ledger Prototype

This experimental builder extracts compatibility evidence from LLVM upstream
history without invoking an LLM. Schema v1 covers public include trees,
TableGen/ODS files, and CMake modules. It stores commits, exact file/hunk
evidence, contract deltas, symbols, risk scores, change episodes, and auditable
episode links in SQLite.

Build one calendar year ending at the selected revision:

```bash
python -m llvm_upgrade_collector.compatibility_ledger build \
  --repo-path /path/to/llvm-project \
  --revision upstream/main \
  --years 1 \
  --database ./out-ledger/llvm-compatibility.sqlite \
  --report ./out-ledger/report.md \
  --stats-json ./out-ledger/stats.json
```

Query by API, TableGen record, path, or commit text:

```bash
python -m llvm_upgrade_collector.compatibility_ledger query \
  --database ./out-ledger/llvm-compatibility.sqlite \
  --text OperationName \
  --limit 10
```

Print aggregate statistics:

```bash
python -m llvm_upgrade_collector.compatibility_ledger stats \
  --database ./out-ledger/llvm-compatibility.sqlite
```

The first schema does not yet link downstream usage sites, compiler
diagnostics, repair patches, or build/test verification. Those relations are
the next extension required for a full commit-to-repair provenance graph.
