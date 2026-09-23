# Dependency-repair baselines

This package contains explicit C++/MLIR adaptations of published Java/Maven
repair methods and a separate Java transfer experiment.

| Method | Behavior |
| --- | --- |
| `fk-mlir` | F&K-inspired read/search/edit/validate tool loop |
| `byam-p8-mlir` | P8-style complete-file generation, one batch, then validation |
| `byam-p8-iter-mlir` | P8-style batches with subsequent diagnostic feedback; an experimental extension |
| `syncbots` | Cards and Skill with the shared controlled tool interface |

Use `python syncbots.py baseline --action plan` from the release root to inspect
the fixed 20-task matrix. `preflight` checks configuration/revisions without
model calls; `run`, `batch`, and `smoke` invoke the configured model. Smoke tests
are synthetic implementation checks, not benchmark results.

```bash
python syncbots.py baseline --action run --method fk-mlir \
  --instance-id iree-org__iree-e3c311577a40 --output runs/fk-one
python syncbots.py baseline --action batch --methods fk-mlir byam-p8-iter-mlir \
  --output runs/literature-baselines
python syncbots.py baseline --action summarize --output runs/literature-baselines
```

The controlled protocol permits three builds and four composite validations;
request count defaults to unlimited and no client output-token cap is set.
Each run preserves inputs, hashes, tool traces, usage, validation events, and
patches. Use fresh output directories; missing/infrastructure-error results do
not become successes. The adaptation runs are not claimed as paper results.
See [DESIGN.md](DESIGN.md), [NOTICE.md](NOTICE.md), and
[java-transfer/README.md](java-transfer/README.md).
