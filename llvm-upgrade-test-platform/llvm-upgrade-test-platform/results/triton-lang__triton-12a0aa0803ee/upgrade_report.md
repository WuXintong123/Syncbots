# LLVM Upgrade Report
**Date:** 2026-03-19 01:11 UTC
**Target LLVM:**  (0a83e96f6616)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUTransforms/CanonicalizePointers.cpp`
- `third_party/amd/python/triton_amd.cc`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add hash and equality functions to MLIR C API for modules and operations
- **[mlir]** Add mlirApplyPatternsAndFoldGreedilyWithOp function to C API rewrite interface
- **[mlir]** Fix ViewLikeOpInterface handling in LocalAliasAnalysis to check result equality
- **[mlir]** Add OperationSupport.h include to DeadCodeAnalysis
- **[llvm]** Remove deprecated APFloat conversion methods
- **[cmake]** Add CMake policy CMP0182 for AIX shared library archives
- **[cmake]** Fix CMake string comparison syntax for system name checks
- **[cmake]** Add RISC-V big-endian support to config.guess

*Full analysis: see `analysis.md`*