# LLVM Upgrade Report
**Date:** 2026-03-18 19:09 UTC
**Target LLVM:**  (3c53adec68b3)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added new C API structs for PDL pattern rewriting
- **[mlir]** Added PDL value casting functions to C API
- **[mlir]** Modified backward slice analysis to respect IsIsolatedFromAbove trait
- **[llvm]** Replaced std::make_pair with brace initialization in DenseMapInfo
- **[llvm]** Removed EnableIfTrivial and IsSizeLessThanThresholdT from FunctionExtras
- **[llvm]** Added NVPTX64 exception to colored diagnostics linker flag

*Full analysis: see `analysis.md`*