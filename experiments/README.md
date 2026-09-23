# Experiment evidence

| Path | Purpose |
| --- | --- |
| `datasets/qualified-dataset-iree70-v1-20260917/` | Canonical 132-task benchmark and selection metadata |
| `datasets/qualified-dataset/` | Legacy input retained for older pilot compatibility; not the paper denominator |
| `paper/` | Frozen paper snapshot, RQ3 tables/cost provenance, and audit evidence |
| `llvm/raw/{category1,category2,SyncBots}/<id>/` | Original result row, compressed Codex trace, and available patch/validation/MCP artifacts |
| `cross-model/` | Selected completed DeepSeek/Terra results, frozen executors, compressed model requests/responses, tool/validation logs, and patches |
| `java/data/` | Fixed cohorts, selection/provenance, upstream version specifications and Git knowledge indexes |
| `java/run/` | Original v4 cohort, results, frozen executor snapshots, repair stages, MCP audit, and intermediate/final validation logs |
| `java/selected-20/` | Paper-selected 20-case progress, comparison summary, two replacement attempts, and a separately excluded supplementary rerun |
| `java/byam-rq1-p8.csv` | Published historical Byam outcomes used for the matched comparison |
| `derived/` | Regenerated budget-aware per-task CSV and summary JSON |
| `export-manifest.json` | Original input hashes and initial sanitized-export hashes |

Source and export hashes differ when personal paths were replaced or SQLite
files were compacted. `export-manifest.json` documents the initial export,
before the selected Java replacement outcomes were added;
`SHA256SUMS.json` at the repository root describes the final reviewed package.
Historical source paths are identifiers, not runnable links. Paths beginning
`${SYNCBOTS_WORKSPACE}` designate the original workspace layout without exposing
its user's home directory. Operational files use the new layout instead.

The `category3` identifier inside historical JSON/logs means SyncBots. Keeping
that identifier preserves provenance; new executions use `syncbots`.
Raw outcomes and observed validation counts have not been changed. Nineteen raw
category2 passes exceed the budget and are excluded from its reported 102
passes. All 132 tasks remain in every denominator, including failures and
budget exclusions. Twenty-two category2 executions exceed at least one cap.

Review a compressed original trace with:

```bash
gzip -cd experiments/llvm/raw/category2/iree-org__iree-c6c633dce9a0/codex_stdout.log.gz
```

The paper snapshot retains per-command groups, event positions, pairings,
original log hashes, cost estimates, patch comparisons, card reviews, and
interpretation limits. The offline script uses these existing audit decisions;
it does not pretend a new shell-command heuristic independently validates every
historical command. Build/checkouts, virtual environments, caches, discarded
pilot runs, and credentials are omitted. Source-code excerpts and patches in
evidence are not full downstream repository copies.
