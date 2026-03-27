# LLVM Upgrade Report
**Date:** 2026-03-19 01:29 UTC
**Target LLVM:**  (bc773632355b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ExecutionEngine initialization function removed from C API
- **[mlir]** IntegerRelation addLocalFloorDiv no longer returns column position
- **[llvm]** SetVector set operations use explicit iterators instead of range-based loops
- **[llvm]** SmallPtrSet internal field renamed from NumEntries to NumNonEmpty

*Full analysis: see `analysis.md`*