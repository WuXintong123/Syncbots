# LLVM Upgrade Report
**Date:** 2026-03-22 02:54 UTC
**Target LLVM:**  (f87109f018fa)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/SMTToZ3LLVM/LowerSMTToZ3LLVM.cpp`
- `lib/Dialect/ESI/Passes/ESILowerTypes.cpp`
- `lib/Tools/circt-bmc/LowerToBMC.cpp`
- `lib/Tools/circt-lec/ConstructLEC.cpp`
- `llvm`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** OneToNTypeConversion header removed and merged into DialectConversion
- **[mlir]** AllocLikeConversion.h header removed and helpers moved to MemRefToLLVM.cpp
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
- **[mlir]** DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
- **[mlir]** SCF structural one-to-N type conversion patterns removed
- **[mlir]** Vector shape cast folding patterns removed
- **[mlir]** Vector pad operation parameter renamed from readShape to inputVectorSizes
- **[mlir]** SPIRV conversion no longer includes OneToNTypeConversion header
- **[mlir]** Func dialect OneToNFuncConversions header removed
- **[mlir]** TypeConverter argumentMaterializations removed from DialectConversion
- **[mlir]** LLVM intrinsic getAttributes signature changed to require FunctionType
- **[mlir]** LLVM IntRoundIntrOpBase now supports element type parameter
- **[mlir]** XeGPU DPAS operation operand types renamed
- **[mlir]** SMT dialect declare operation renamed to declare_fun
- **[llvm]** UnicodeCharRanges contains method inlined
- **[llvm]** ErrorOr compareThisIfSameType parameters changed to unnamed

*Full analysis: see `analysis.md`*