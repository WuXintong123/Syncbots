---
name: upgrade-llvm-dependencies
description: Complete an end-to-end LLVM/MLIR revision or submodule upgrade in a downstream repository, including anchor discovery, compatibility repair, build, and test. Use for projects such as buddy-mlir, CIRCT, IREE, StableHLO, torch-mlir, and Triton; not for general package-manager upgrades.
---

# Upgrade an LLVM/MLIR dependency

Perform the upgrade directly unless the user asks for analysis only. Continue
through discovery, repair, and validation without stopping at a plan.
Use the same evidence-driven workflow throughout discovery, repair, and review.
Base decisions on repository state, target APIs, diagnostics, and validation
results.

## Boundaries

- Treat the request as authorization to update the LLVM anchor, make required
  downstream compatibility edits, and run normal configure, build, and tests.
- Infer routine details from Git metadata, CI, documentation, build files, and
  existing build directories. Ask only when ambiguity changes the target or
  additional authority is required.
- Do not reset, clean, stash, switch branches, commit, push, or open a PR unless
  separately requested.
- Before editing, require a clean worktree, no active Git operation, one
  unambiguous anchor and upstream, a resolved target, and credible build and
  test commands. Keep logs outside the repository.
- Modify only the downstream anchor, sources, build files, and tests required by
  the migration. Never edit vendored LLVM, generated files, or unrelated
  third-party code.

Read [references/repository-conventions.md](references/repository-conventions.md)
while resolving the repository contract. After a build or test failure, read
[references/repair-playbooks.md](references/repair-playbooks.md).

## 1. Discover and preflight

1. Use the current directory unless the user names another repository.
2. Run the read-only preflight:

   ~~~~bash
   python <skill-dir>/scripts/preflight.py \
     --repo <target-repo> \
     --target-llvm <requested-revision-if-any>
   ~~~~

   Exit 2 indicates a safety or anchor blocker. Exit 1 identifies input that
   still needs resolution. Exit 0 clears the script checks but does not replace
   validation-command discovery.
3. Resolve the committed LLVM anchor and its current revision. For submodules,
   require the gitlink and checkout to agree.
4. Resolve the configured LLVM upstream and preserve project forks and release
   branches. Resolve the requested target, or the existing upstream branch tip
   for "latest", to a full commit hash.
5. Discover non-empty build and test commands, preferring configured build
   trees, presets, project scripts, documentation, and CI in that order.
6. Record the base, target, anchor, upstream, validation commands, and log
   location before editing. The surrounding test harness controls the build
   and test validation budget externally.

Stop before modification on user changes, an active Git operation, mismatched
submodule state, an unresolved target or upstream, or missing build/test commands.

## 2. Upgrade and validate

1. Update only the dependency anchor to the target revision.
2. Inspect upstream changes that affect public headers, TableGen definitions,
   CMake modules, or components actually consumed downstream.
3. Find downstream uses of affected identifiers, excluding build output,
   vendored code, and the LLVM dependency itself.
4. Apply minimal semantic edits, configure when needed, build, and then test.
   Save complete logs outside the repository.

## Compilation driver

- Discover the repository's configured configure, complete build, and complete
  test commands from the repository contract, build tree, CI, or project
  scripts.
- Run the complete build before the complete test suite. Use the configured
  commands as written; do not add build parallelism flags or substitute
  unrelated validation commands.
- Use targeted builds, single-file tests, and diagnostic commands only to
  investigate or validate a focused repair.
- Treat the earliest genuine build or test failure as the next repair input.
- The surrounding harness controls the validation budget externally. Do not
  skip a complete build or test stage merely because targeted validation
  succeeds.

## 3. Repair failures

- Fix the earliest genuine failure before cascades. Compare the exact target
  API, update every occurrence of the same migration pattern, and rebuild
  incrementally.
- Batch failures by normalized root cause. When a diagnostic identifies a
  removed, renamed, moved, or signature-changed API, search the entire
  downstream repository for every use of that API and its equivalent wrapper
  patterns before rebuilding. Apply one coherent semantic migration to all
  confirmed occurrences across headers, sources, TableGen/ODS, CMake, and
  tests as appropriate. Do not treat repeated diagnostics from those
  occurrences as unrelated failures, and do not patch merely similar names
  without matching contract evidence.
- After a batched repair, classify the next result as either the same root
  cause with an unpatched occurrence or a genuinely new root cause. Use the
  earliest diagnostic from the batch to drive the repair and preserve the
  complete failure output for any remaining occurrence.
- Segment the LLVM interval only when a large or mixed change set prevents
  attribution, or a direct upgrade fails. Choose evidence-based intermediate
  revisions, include the final target, and validate each selected segment.
- Continue while a safe relevant repair remains and use the configured complete
  build and test commands as the validation path. The surrounding harness may
  stop validation externally; also stop for unavailable credentials or
  hardware, an environmental blocker, or a required forbidden-file edit.

## 4. Prove completion

1. Run the complete configure, build, and test sequence at the exact target.
2. Verify the anchor equals the full target hash.
3. Inspect tracked, staged, and untracked changes for artifacts, generated or
   third-party edits, credentials, disabled tests, weakened assertions, and
   unrelated churn.
4. Report the base and target, changed source files, validation outcomes, log
   paths, and residual risks.

Claim completion only when the final anchor is correct and all credible build
and test validation passes. Otherwise report the exact blocker and preserve the
useful worktree changes for review.
