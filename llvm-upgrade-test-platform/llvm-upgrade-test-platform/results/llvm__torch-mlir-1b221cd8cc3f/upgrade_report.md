# LLVM Upgrade Report
**Date:** 2026-03-18 19:56 UTC
**Target LLVM:**  (3ca2a5fc0b84)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** MLIR C API adds attribute name getter functions
- **[mlir]** RegionBranchOpInterface getSuccessorInputs method signature change
- **[mlir]** RegionSuccessor constructor change for parent operation
- **[llvm]** LLVM version number incremented from 22 to 23
- **[llvm]** APFloat adds arbitrary floating-point format validation
- **[llvm]** New floating-point nonfinite behavior and NaN encoding enums
- **[llvm]** CMake RTTI and exception handling flags refactored into variables

*Full analysis: see `analysis.md`*