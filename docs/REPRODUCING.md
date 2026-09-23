# Reproduction guide

## Offline result reproduction

Install `requirements-java.txt` in a Python 3.11+ environment, then run:

```bash
python syncbots.py report
python syncbots.py check
python syncbots.py test
```

The report verifies all 396 LLVM task outcomes against original result records,
recounts the audited build/test groups, applies both budget caps, and checks
repository totals and Pass@n against the frozen paper snapshot. It also checks
cross-model and Java task outcomes. Outputs are `experiments/derived/summary.json`
and `task-outcomes.csv`. Reproduction does not invoke a model or rebuild the five
projects. Raw compressed traces let reviewers inspect the original event groups.

## LLVM execution prerequisites

The release is tested on Linux. Install Git, CMake, Ninja, Clang 19, `g++`, Conda,
and the native Codex executable used by the original executor. Model names and
CLI options reflect the archived experiment; availability depends on the chosen
provider and installed client. For the API executor, use a compatible Responses
endpoint. No provider key or account configuration is shipped.

Create disposable clones outside the tracked release. The native harness checks
out revisions and runs repository cleaning commands in these clones.

```bash
export SYNCBOTS_REPOS="$PWD/external/repos"
mkdir -p "$SYNCBOTS_REPOS"
git clone https://github.com/llvm/llvm-project.git "$SYNCBOTS_REPOS/llvm-project"
git clone --recurse-submodules https://github.com/openxla/stablehlo.git "$SYNCBOTS_REPOS/stablehlo"
git clone --recurse-submodules https://github.com/llvm/circt.git "$SYNCBOTS_REPOS/circt"
git clone --recurse-submodules https://github.com/llvm/torch-mlir.git "$SYNCBOTS_REPOS/torch-mlir"
git clone --recurse-submodules https://github.com/iree-org/iree.git "$SYNCBOTS_REPOS/iree"
git clone --recurse-submodules https://github.com/triton-lang/triton.git "$SYNCBOTS_REPOS/triton"
```

All required old/new revisions are in the dataset. Ensure the corresponding Git
objects and submodule objects are available; shallow clones may need fetching.
Native commands live in `SyncBots/repository_commands.py`; controlled API
commands use `SyncBots/llvm_upgrader/repos/`. Environment manifests
live in `llvm-upgrade-test-platform/config/environments/`. Create those Conda
environments with `conda env create -f <manifest>`; inspect platform-specific
compiler/tool versions before running. The Python/LLVM builds are substantial
external dependencies, not installed by the Python requirements file.

Configuration is `llvm-upgrade-test-platform/config/repos.yaml`. It expands
`${SYNCBOTS_ROOT}`, `${SYNCBOTS_REPOS}`, `${CONDA_EXE}`, and environment variables
at load time. `SYNCBOTS_ROOT` defaults to this checkout; `SYNCBOTS_REPOS` defaults
to its ignored `external/repos/`. `CONDA_EXE` is discovered on PATH. For custom
commands or model settings, copy the YAML outside tracked configuration and pass
`--config <file>`.

```bash
export SYNCBOTS_API_BASE='https://YOUR-PROVIDER/v1'
# Set SYNCBOTS_API_KEY through your local credential environment.
python syncbots.py baseline --action preflight
python syncbots.py run --instance-id openxla__stablehlo-03597b1e5921 \
  --results-dir runs/syncbots-one
python syncbots.py ablation --category category2 \
  --instance-id openxla__stablehlo-03597b1e5921 --results-dir runs/category2-one
python syncbots.py ablation --category category1 \
  --instance-id openxla__stablehlo-03597b1e5921 --results-dir runs/category1-one
```

Use `--batch` to run the full frozen benchmark; its default sample size is zero
(all tasks). Select `--repo-filter` only for a explicitly documented subset.
Always use separate result directories. The full method's default Skill path
points to the packaged Skill; no personal Skill installation is needed.

For the 20-task API protocol, use `cross-model --action plan`, `preflight`,
`run --instance-id <id>`, or `batch`, with a separate config/output per model.
The literature executor is `baseline` and supports the same actions. Do not
merge results produced by different protocols, prompts, or model settings.

## Collection and MCP

```bash
python syncbots.py collect --mode local --repo-path "$SYNCBOTS_REPOS/circt" \
  --output-dir runs/collected-circt
python syncbots.py ledger --help
python syncbots.py knowledge --help
python syncbots.py mcp --help
```

MCP requires an instance context rather than exposing the whole task dataset.
The harness creates this context and configures the service automatically.
See `mcp/README.md` for standalone use. The bundled SQLite ledgers/cards allow
querying the published knowledge without rebuilding it.

## Java execution

See `llvm-upgrade-baselines/java-transfer/README.md`. JDKs, Maven, BUMP source
snapshots and Maven caches are external. Preserve each task's specified Java
version and verify the old version passes before invoking repair. The official
Byam/BUMP versions and the frozen sample are in `experiments/java/data/selection.json`.
The package includes upstream Git cards and archived v4 results; running a new
model session requires fresh local qualification records and a locally prepared
cohort, not reuse of historical machine paths or qualification hashes.
