# LLVM Upgrade Report
**Date:** 2026-03-18 22:58 UTC
**Target LLVM:**  (113f01aa82d0)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/tosa/transforms/StablehloQuantLegalizeToTosaRescale.cpp`
- `stablehlo/conversions/tosa/transforms/TosaRescaleLegalizeToStablehlo.cpp`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add mlirExecutionEngineInitialize function to C API
- **[mlir]** Add mlirModuleEqual and mlirModuleHashValue functions to C API
- **[mlir]** Fix ViewLikeOpInterface handling in LocalAliasAnalysis
- **[mlir]** Add operation support and scope exit to DeadCodeAnalysis
- **[llvm]** Remove APFloat exact inverse and integer conversion methods
- **[llvm]** Add convertFromUnsignedParts method to DoubleAPFloat
- **[cmake]** Add CMake policy CMP0182 for AIX shared library archives
- **[cmake]** Fix CMake string comparison syntax for system names
- **[llvm]** Add RISC-V big-endian support to config.guess

*Full analysis: see `analysis.md`*