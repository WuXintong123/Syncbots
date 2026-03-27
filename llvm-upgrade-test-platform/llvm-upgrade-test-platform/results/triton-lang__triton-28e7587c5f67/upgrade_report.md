# LLVM Upgrade Report
**Date:** 2026-03-19 03:41 UTC
**Target LLVM:**  (ebf5d9ef7de2)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `test/Conversion/warp_specialize_to_llvm.mlir`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added mlirBlockArgumentSetLocation function to C API
- **[mlir]** Added TypeID getters for LLVM dialect pointer and struct types
- **[mlir]** Python bindings now use TypeID for LLVM pointer and struct type subclasses
- **[mlir]** Operation creation now captures and propagates error diagnostics
- **[llvm]** Added carry-less multiply operations to APInt
- **[llvm]** Added at() method to DenseMap for bounds-checked access
- **[llvm]** AIX platform excluded from semantic interposition flag
- **[llvm]** AIX-specific ThinLTO cache path configuration

*Full analysis: see `analysis.md`*