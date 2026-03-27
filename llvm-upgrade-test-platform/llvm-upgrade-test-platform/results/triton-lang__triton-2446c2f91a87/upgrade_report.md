# LLVM Upgrade Report
**Date:** 2026-03-19 03:32 UTC
**Target LLVM:**  (a992f29451b9)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added unified constraint indexing methods to IntegerRelation
- **[mlir]** Added removeConstraint method to IntegerRelation
- **[llvm]** Added const_arg_type to SetVector template

*Full analysis: see `analysis.md`*