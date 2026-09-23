# Source and third-party notices

This package reorganizes the existing SyncBots collector, harness, baseline
adaptations, Skill, and experimental evidence. It does not contain full LLVM,
IREE, CIRCT, StableHLO, Torch-MLIR, or Triton source/build trees.

Upstream source excerpts and historical patches remain subject to their original
repository licenses. Task records preserve repository URLs and commit IDs.
Java endpoint source archives retain their upstream notices. The published Byam
comparison CSV comes from chains-project/bacardi at the revision recorded in
`experiments/java/data/selection.json`; its license is retained in
`llvm-upgrade-baselines/references/byam-LICENSE`.

The F&K reference implementation and Byam reference prompt/template retain their
licenses under `llvm-upgrade-baselines/references/`. Exact URLs, versions, and
original hashes are recorded in `references/sources.json`. Adapted prompts and
executors are explicitly labeled as adaptations, not the original tools.
No new blanket license is assigned to third-party material by this packaging.
