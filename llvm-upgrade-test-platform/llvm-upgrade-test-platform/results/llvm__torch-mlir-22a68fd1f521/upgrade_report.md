# LLVM Upgrade Report
**Date:** 2026-03-18 21:27 UTC
**Target LLVM:**  (03f616eb3acf)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** AbstractSparseForwardDataFlowAnalysis adds virtual visitCallOperation and visitCallableOperation methods
- **[llvm]** DenseMap lookup_or method now accepts forwarding reference for default value
- **[llvm]** GenericUniformityImpl adds irreducible cycle ancestor handling in computeJoinPoints
- **[llvm]** CMake adds LLVM_USE_STATIC_ZSTD option for static zstd library linking
- **[llvm]** CrossCompile.cmake fixes CMake variable quoting in llvm_create_cross_target

*Full analysis: see `analysis.md`*