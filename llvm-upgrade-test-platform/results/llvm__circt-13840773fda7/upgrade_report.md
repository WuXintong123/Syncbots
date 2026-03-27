# LLVM Upgrade Report
**Date:** 2026-03-18 19:01 UTC
**Target LLVM:**  (f767f231e8ba)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added splitDebugFilename parameter to mlirLLVMDICompileUnitAttrGet C API
- **[mlir]** Added mlirOperationSetLocation function to C API
- **[mlir]** Added pass display mode enumeration to C API
- **[mlir]** Added DistinctObjectsTrait support to local alias analysis
- **[cmake]** Improved gRPC finding to prefer CMake config over install path
- **[llvm]** Refactored APFloat class hierarchy with detail namespace
- **[cmake]** Added -Wno-pass-failed flag for Clang builds
- **[cmake]** Extended LLVM_BUILD_INSTRUMENTED to support CSIR and CSSPGO

*Full analysis: see `analysis.md`*