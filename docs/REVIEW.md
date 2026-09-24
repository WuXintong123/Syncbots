# Publication review

Status: publication contents approved for submission on 2026-09-23.
Target: `https://github.com/WuXintong123/Syncbots`, branch `main`.
Remote base inspected: `b0442cdf305aa766748d709b1f6c1d902fff350b`.

## Prepared changes

- Retain the three requested projects as top-level directories.
- Move the full method into `SyncBots/`, including the native integration,
  card retrieval, prompt policy, and controlled API executor. New runs use
  `syncbots`; original evidence retains `category3`.
- Provide `syncbots.py` as the common command entry and `python -m SyncBots`
  as the full-method alias. Preserve internal relative compatibility symlinks.
- Package the upgrade Skill, read-only MCP server/client, LLVM knowledge
  ledger/cards, Java upstream cards, and necessary Java endpoint archives.
- Consolidate the selected paper experiment inputs, raw results/traces,
  available frozen executors, model requests/responses, patches, costs,
  and derived tables in `experiments/`.
- Replace Chinese READMEs with English documentation and use checkout-relative
  configuration or environment variables instead of personal machine paths.
- Exclude the five downstream repository clones, LLVM source/build trees,
  virtual environments, tool installations, caches, and credentials.
- Replace the outdated remote file layout with this reviewed release in a
  normal successor commit after approval; no history rewrite is prepared.

## Result verification

All three main configurations retain 132 tasks. Budget-qualified passes are
115 (SyncBots), 102 (no knowledge guidance), and 89 (no compilation feedback).
Category2's raw 121 passes remain recorded. Nineteen are excluded for exceeding
three build rounds or four composite validation rounds. Same-candidate build
and following test count once. No counters or raw outcomes have been falsified.

The reproduction script rebuilds the cycle pairings from all 396 compressed
Codex traces, verifies original group membership, compares per-task original
outcomes, and regenerates repository totals/Pass@n. It reproduces mean validation
rounds (2.39), model cost per task ($3.51), and mean daily cost ($0.193).
The cross-model 19/17/13 out of 20 and the original Java 6 versus 5 test passes,
10 versus 9 protocol-valid builds were checked against their task evidence and
historical Byam CSV. The current Java paper table uses a later rerun and counts
11 versus 9 final build passes without a protocol-validity filter; its separate
selected report and validation evidence are in `experiments/java/selected-20/`.
The supplied English paper's hash is recorded in `experiments/paper/`.

## Validation and limits

A clean copy exported from the staged index was tested from another directory;
all 189 tests passed there as well. Java endpoint-source hydration was exercised
on the AssertJ task without downloading, building, or calling a model.

189 offline regression tests pass: 5 release/integration checks, 115 platform
checks, 24 baseline checks, 35 Java checks, and 10 collector checks. Tests include
real synthetic C++ compilation and MCP transport checks; they do not rerun the
132-task experiment or call paid models. The release checker validates all file
hashes, internal links, English READMEs, the exporting machine's home-path
removal, credential patterns, runtime Python syntax, SQLite integrity, and the
100 MiB per-file limit. Upstream illustrative/CI paths remain upstream evidence.

Reproduction of the archived tables is offline. New repair runs require external
repositories, fixed Git objects, native build environments, and model access.
Archived executor snapshots are included where available, but live model
behavior and environments are not claimed to be bitwise reproducible. Java
preparation produces local qualification records; it does not reuse historical
machine paths as live state. Protocol and attribution limits are documented in
`PROTOCOL.md` and `PAPER_ALIGNMENT.md`.

## Publication scope

This release replaces the target branch's previous file contents in a normal
successor commit. The original three local experiment workspaces were not
modified by this packaging task.
