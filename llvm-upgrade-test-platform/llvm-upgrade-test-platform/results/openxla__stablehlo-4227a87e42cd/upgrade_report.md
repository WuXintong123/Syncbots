# LLVM Upgrade Report
**Date:** 2026-03-18 22:50 UTC
**Target LLVM:**  (3a6b818132e3)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/tests/interpret/probe.mlir`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** LLVM DICompileUnit C API adds splitDebugFilename parameter
- **[mlir]** MLIR C API adds mlirOperationSetLocation function
- **[mlir]** MLIR Pass C API adds display mode enumeration for statistics
- **[llvm]** AllocatorList methods marked const and nodiscard
- **[llvm]** ArrayRef comparison operators with SmallVectorImpl made const
- **[llvm]** BitVector iterator adds retreat() method for bidirectional iteration
- **[llvm]** CMake adds -Wno-pass-failed flag to disable pragma optimization warnings
- **[llvm]** LLVM_BUILD_INSTRUMENTED cache variable adds CSIR and CSSPGO options
- **[mlir]** DataFlow analysis debug logging uses pointer dereference for program points

*Full analysis: see `analysis.md`*