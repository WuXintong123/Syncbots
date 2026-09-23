# LLVM/MLIR migration repair playbooks

Always fix the first genuine failure before cascades. Search for every occurrence
of the same old API before rebuilding. Read the target region before editing and
keep changes downstream, minimal, and reviewable.

## Classify the failure

- compiler diagnostics, missing members, overload/type errors: compile;
- undefined references, duplicate symbols, missing libraries: linker;
- errors in generated `.inc` files or TableGen invocation: TableGen;
- `CMake Error`, missing modules/targets, no build rule: CMake;
- lit, FileCheck, CTest, assertion, or runtime mismatch: test;
- unclear logs: search for the earliest `error:`, `FAILED`, or command exit and
  classify by its producer before editing.

## Compile

- `no member named`: inspect the focused upstream header diff for rename/removal.
- `no matching function`: compare the new signature and adapt all call sites.
- `undeclared identifier`: check symbol rename and header moves.
- conversion errors: adapt changed LLVM/MLIR wrapper and value types explicitly.
- Never silence migration errors by deleting paths or adding broad casts without
  confirming semantics.

## Linker

- Locate the missing symbol and every CMake reference with exact `rg` searches.
- Check whether the implementation moved libraries or a target was renamed.
- Update `target_link_libraries`, `LLVM_LINK_COMPONENTS`, or MLIR dependency
  declarations narrowly.
- Distinguish a missing definition from link-order, visibility, or duplicate
  definition problems.

## TableGen

- Never edit `.inc`, `.cpp.inc`, or `.h.inc` outputs.
- Trace the failing operation/interface to its downstream `.td` definition.
- Check new required methods, traits, fields, backend syntax, and generated C++
  contracts.
- If the definition is in the LLVM dependency, adapt downstream use rather than
  patching vendored upstream source.

## CMake

- Search the exact failing helper, module, or target in `CMakeLists.txt` and
  `*.cmake`.
- Check renamed MLIR helpers, moved modules, `find_package`, `MLIR_DIR`,
  `LLVM_DIR`, target names, and new link components.
- Treat stale cache paths separately from source migration; reconfigure or clean
  only with explicit approval.

## Tests and FileCheck

- Decide whether output formatting changed or behavior regressed.
- Read each test's `RUN` line and execute the exact command against the upgraded
  binary.
- Update `CHECK`, `CHECK-NEXT`, labels, and capture variables to match correct new
  output; never delete, disable, or `XFAIL` a test merely to pass.
- Batch identical output changes, then inspect every edited assertion region.
- For real regressions, fix source behavior instead of rewriting expectations.

## Repeated or unknown failures

Normalize line numbers, addresses, temporary paths, and large volatile numbers
when comparing failures. If the same root failure appears three times, stop and
report the attempted fixes and evidence. If no meaningful repository diff was
produced, diagnose toolchain, missing dependency, permissions, disk, or command
configuration before another code edit.
