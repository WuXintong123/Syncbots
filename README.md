# SyncBots — SANER reproduction package

SyncBots repairs downstream LLVM/MLIR compatibility after an upstream revision
change using migration cards, an upgrade Skill, and compiler/test feedback.
This repository packages the Sync-Bench collector, evaluation harness, ablations,
literature adaptations, and the evidence used in the paper.

## Repository layout

| Directory | Contents |
| --- | --- |
| `SyncBots/` | SyncBots method, prompt policy, Codex integration, migration-card retrieval, repository command adapters |
| `llvm-upgrade-test-platform/` | Shared task preparation, validation, batching, and ablation harness |
| `llvm-upgrade-baselines/` | F&K and Byam MLIR adaptations; Java transfer implementation |
| `llvm-upgrade-collector/` | Dependency-change collection, task qualification, upstream compatibility ledger |
| `skills/upgrade-llvm-dependencies/` | Packaged upgrade Skill and supporting scripts/reference guides |
| `mcp/` | Read-only migration knowledge service documentation and frozen LLVM card/ledger databases |
| `experiments/` | Frozen datasets, individual outcomes, compressed traces, Java cards, paper evidence, and derived tables |
| `tools/` | Offline result reconstruction, publication checks, and reproduction setup |
| `docs/` | Reproduction instructions, protocol definitions, and paper alignment |

The full method is named **SyncBots** (`syncbots` in command-line identifiers).
`category3` is retained only in historical evidence to identify original runs.
The two ablations remain `category1` (no compilation feedback) and `category2`
(no knowledge guidance, including no upgrade Skill). Compatibility symlinks in
the platform point to the implementation in `SyncBots/`; there is one source
copy of the method. Dataset/knowledge symlinks similarly avoid duplicate data.
Linux with symbolic-link support is required.

## Start here

Use Python 3.11 or later. All commands below run from the repository root.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-java.txt
python syncbots.py --help
python syncbots.py report
python syncbots.py check
python syncbots.py test
```

`report`, `check`, and the regression tests run without model requests or
benchmark builds. Some tests compile tiny synthetic C++ programs and need `g++`.
The collector tests and Java parser tests use synthetic local repositories.

| Configuration | Budget-qualified passes | Tasks | Pass |
| --- | ---: | ---: | ---: |
| SyncBots | 115 | 132 | 87.1% |
| No knowledge guidance | 102 | 132 | 77.3% |
| No compilation feedback | 89 | 132 | 67.4% |

The category2 archive contains 121 raw final passes. Nineteen exceed the paper
budget and are excluded from budget-qualified success; their traces remain in
the release. Counts are derived from completed validation rounds, never clipped
or rewritten to make an over-budget execution appear compliant.

Cross-model results on the fixed 20 tasks are 19/20 (Sol), 17/20 (DeepSeek), and
13/20 (Terra). The Java transfer has 6/20 test-passing deliveries versus 5/20 in
Byam's historical o3-mini/P8 results. Final compilation passes are 11/20 versus
9/20, including one protocol-violating delivery that compiled successfully.
The replacement attempts and selected
20-case results are in [Java experiment evidence](experiments/java/selected-20/README.md).
See [paper alignment](docs/PAPER_ALIGNMENT.md)
for the metric definitions and comparison limits.

## Re-run experiments

Start with [reproduction instructions](docs/REPRODUCING.md). The five downstream
repositories, LLVM source/build trees, virtual environments, model credentials,
and Java/Maven installations are external prerequisites and are not bundled.
Only their metadata, commands, fixed revisions, and experiment evidence are
included. The package does not silently download them during offline checks.

```bash
# Inspect the fixed task matrix without contacting a model.
python syncbots.py baseline --action plan
python syncbots.py cross-model --action plan

# After configuring disposable repository clones, tools, and model credentials:
python syncbots.py run --instance-id openxla__stablehlo-03597b1e5921 \
  --results-dir runs/syncbots-first
python syncbots.py ablation --category category2 \
  --instance-id openxla__stablehlo-03597b1e5921 --results-dir runs/no-knowledge-first
```

These two execution commands perform real model calls and builds. Use fresh
output directories for every independent run. `python -m SyncBots` is an alias
for `python syncbots.py run`.

See [protocol](docs/PROTOCOL.md), [data provenance](experiments/README.md),
[MCP](mcp/README.md), and [third-party notices](NOTICE.md).
