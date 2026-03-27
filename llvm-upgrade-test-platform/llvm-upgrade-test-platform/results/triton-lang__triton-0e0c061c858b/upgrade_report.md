# LLVM Upgrade Report
**Date:** 2026-03-19 00:51 UTC
**Target LLVM:**  (064f02dac0c8)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `third_party/amd/python/triton_amd.cc`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Removed MLIR C API module equality and hash functions
- **[mlir]** Removed MLIR C API operation hash function
- **[mlir]** Removed MLIR C API greedy rewrite pattern application with operation
- **[mlir]** Simplified ViewLikeOpInterface unwrapping logic in alias analysis
- **[llvm]** Added new APFloat conversion methods for integer types
- **[llvm]** Added APFloat exact multiplicative inverse method
- **[llvm]** Removed DoubleAPFloat unsigned parts conversion methods
- **[cmake]** Removed CMake policy CMP0182 for AIX shared library archives
- **[cmake]** Fixed CMake system name string comparisons

*Full analysis: see `analysis.md`*