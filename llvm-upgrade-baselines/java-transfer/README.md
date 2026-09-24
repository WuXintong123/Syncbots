# Java migration-knowledge transfer

The paper uses the selected cases from `stratified-one-feedback-v4`, with
one fresh replacement attempt for each of two invalid original deliveries,
and 20 frozen BUMP tasks with historical Byam o3-mini/P8 outcomes. The sample has
5 historical build successes, 4 test failures, and 11 compilation failures.
After an additional user-requested `open-pdf-sign` rerun, the selected results
are 6 test passes, 5 raw test failures, and 9 compilation failures. Final
build passes are 11/20 versus Byam's 9/20; this includes one protocol-violating
delivery whose compilation passed but tests failed. Protocol-valid build passes
are 10/20. All original and intervening results remain archived. See
`../../experiments/java/selected-20/README.md`.
These are system-level historical comparisons, not a controlled knowledge-only
ablation. Earlier exploratory protocols remain implementation helpers, not
additional paper observations.

## Knowledge

Cards are built from each upgraded dependency's upstream Git version interval,
without downstream diagnostics or reference patches as construction inputs.
Java declarations and Maven shading changes reuse the shared ledger, episode,
and card-index implementation. MCP retrieval uses current diagnostics, the
owning API type, and old/new source endpoints; unrelated same-named methods and
generic names are filtered. Zero cards is valid. A real MCP request is required.

`data` is a symlink into `../../experiments/java/data`. The final cohort uses
18 dependency/version pairs. The public package retains original index hashes
in historical manifests and records the repacked index hash in `public-index.json`.
Endpoint source archives preserve upstream files and available license notices.

## Offline inspection and setup

From the release root:

```bash
python syncbots.py java prepare
python syncbots.py java prepare --help
python syncbots.py java prepare --hydrate-only
python syncbots.py java run --help
```

Hydration unpacks the upstream endpoint sources required by strict retrieval;
it does not download repositories or run a build/model. Unpacked endpoint trees
are ignored by Git; the archived copies remain the publication source.
Install `requirements-java.txt` for the pinned tree-sitter Java parser.
Use the BUMP-specified JDK for each task and Maven 3.8.6. Native tools and Maven
caches are not bundled.

## New repair execution

Prepare fresh qualification records; the historical absolute paths and hashes
must not be used as a local runtime configuration. The preparation tool uses the
fixed cohort without selecting new tasks based on observed repair outcomes:

```bash
python syncbots.py java prepare --execute \
  --commit 1a2fb9f65e12d6c43a8472b9b035299b29a75ce8 \
  --java-home /path/to/jdk11 --maven /path/to/maven/bin/mvn \
  --output runs/java-preparation
```

Preparation fetches the original downstream task revision and verifies a passing
old revision and failing upgraded revision. If Git source is unavailable, use
`java export` and the retained `qualify_export.py` helper to reconstruct the BUMP
snapshot from its public OCI image. Export/qualification failures are not repair
failures and must not be silently replaced with another sample.

Create a model YAML with `codex.connection.model`, `base_url`, `env_key`, and
`reasoning_effort`. The paper model is `o3-mini-2025-01-31`; a different provider
or model is a new configuration. The Java runner takes an explicit local key
file via `--api-key-file` and one-based `--api-index`. Keep that file outside
tracked content. Preparation outputs a local cohort and task records, usable by:

```bash
python syncbots.py java queue --name reproduction \
  --state-root runs/java-preparation --cohort-manifest runs/java-preparation/cohort.json \
  --repair-protocol one-feedback --knowledge-transport mcp-cli \
  --config /path/to/model.yaml --api-key-file /path/to/private-key-file --api-index 1
```

The v4 protocol performs source edits, one host-run intermediate build, a second
edit stage when that build fails, then independent final scoring. The final
result is not returned to the model. Source changes and MCP calls are audited;
textual patch proposals alone are not code delivery. No-source-change and
protocol-violating deliveries remain invalid. Use new output directories and
preserve all failed attempts. Do not claim exact historical bitwise reproduction
from a different executor revision, provider, or reconstructed environment.
