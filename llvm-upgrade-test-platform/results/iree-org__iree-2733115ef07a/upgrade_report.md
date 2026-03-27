# LLVM Upgrade Report
**Date:** 2026-03-18 17:57 UTC
**Target LLVM:**  (8cb4b3e21e03)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `third_party/llvm-project`
- `third_party/torch-mlir`
- `third_party/pybind11/`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DataFlowSolver propagateIfChanged now requires solver to be running
- **[mlir]** createPrintStrCall now returns LogicalResult instead of void
- **[llvm]** StringTable validation relaxed to only require null termination at end
- **[llvm]** CMake linker flags updated to exclude Emscripten from -Wl,-z,defs
- **[llvm]** LLVM_ENABLE_FATLTO now supported on Fuchsia in addition to Unix
- **[llvm]** CMake linker wrapper flag used for clang compiler-rt libpath

*Full analysis: see `analysis.md`*