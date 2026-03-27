# LLVM Upgrade Report
**Date:** 2026-03-18 18:20 UTC
**Target LLVM:**  (b32e067e9700)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added mlirBlockArgumentSetLocation function to MLIR C API
- **[mlir]** Added mlirLLVMPointerTypeGetTypeID function to LLVM dialect C API
- **[mlir]** Added mlirLLVMStructTypeGetTypeID function to LLVM dialect C API
- **[llvm]** Added carry-less multiply operations to APInt
- **[llvm]** Added at() method to DenseMap for bounds-checked access
- **[llvm]** Fixed LLVM_TABLEGEN_FLAGS handling in cross-compilation CMake
- **[mlir]** Added removeConstraint method to IntegerRelation
- **[mlir]** Fixed diagonal element handling in Barvinok solver

*Full analysis: see `analysis.md`*