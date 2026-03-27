# LLVM Upgrade Report
**Date:** 2026-03-18 20:43 UTC
**Target LLVM:**  (8007c56fa699)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

*9 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** LLVM DICompileUnitAttr constructor adds splitDebugFilename parameter
- **[mlir]** LocalAliasAnalysis refactors RegionBranchOpInterface handling
- **[cmake]** CMake policy CMP0182 for AIX shared library archives
- **[cmake]** FindGRPC.cmake prefers CMake config over custom paths
- **[llvm]** APFloat internal classes moved to detail namespace
- **[llvm]** APFloatBase changed from struct to class
- **[cmake]** CMake system name comparisons use quoted variables

*Full analysis: see `analysis.md`*