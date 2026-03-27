# LLVM Upgrade Report
**Date:** 2026-03-19 03:19 UTC
**Target LLVM:**  (0729a74e66ae)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** AMDGPU dialect adds new TDM type C API bindings
- **[mlir]** IntegerRangeAnalysis changes loop bound handling from optional to direct OpFoldResult

*Full analysis: see `analysis.md`*