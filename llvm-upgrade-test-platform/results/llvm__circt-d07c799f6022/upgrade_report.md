# LLVM Upgrade Report
**Date:** 2026-03-22 03:01 UTC
**Target LLVM:**  (9deb08a30196)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from AffineExpr
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Attribute
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Type
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Location
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Value
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from PDLL AST types
- **[mlir]** EnumProp now takes EnumInfo parameter instead of string storage type
- **[mlir]** IntegerOverflowFlags changed from I32BitEnumAttr to I32BitEnum with new property form
- **[mlir]** AArch64 intrinsic class names changed from SME2 to SVE2 for vector operations
- **[llvm]** Removed isIEEE() member function from APFloat and Type
- **[llvm]** Removed Name field from ELFAttributes header
- **[cmake]** TableGen CMake flag handling changed for MLIR_SRC_SHARDER

*Full analysis: see `analysis.md`*