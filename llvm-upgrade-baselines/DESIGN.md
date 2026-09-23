# Adaptation design

The controlled executor shares task preparation, file access, validation
commands, initial diagnostics, and budgets across the compared methods.
It creates a fresh local clone and virtual environment for each task.

F&K-inspired-MLIR exposes read/search/edit/validate tools and iterates on build
feedback. Byam-P8-MLIR supplies complete erroneous files, error locations,
diagnostics, and bounded upstream API differences, then applies one batch.
Byam-P8-Iter-MLIR adds new batches after feedback; this is an extension to the
original P8 protocol. SyncBots adds migration cards and Skill guidance.

Only tracked downstream source files are editable. Dependency anchors, path
traversal, symlinks, hidden metadata, and arbitrary shell/history access are
restricted by the tool interface. Target APIs are read at the specified LLVM
revision. The historical native Codex executor has different access boundaries;
its results must not be mislabeled as this controlled protocol.

Existing qualification diagnostics are replayed without a new build. Any new
build consumes the three-build budget. Each build plus following tests counts
as one of at most four validation rounds. The fourth may run tests only when
compiled source is unchanged. Later edits invalidate a prior success.
Triton's paired install commands count as one build pipeline.

Methods record protocol, model, script/data/knowledge/Skill hashes, every model
request and usage, tools, validation events, and patches. Unknown model prices
and missing usage are not substituted with zero cost. Incomplete paired matrices
remain incomplete. Reference repairs are used for offline review, not supplied
through repair tools. No formal literature-baseline success total is asserted
by this package.
