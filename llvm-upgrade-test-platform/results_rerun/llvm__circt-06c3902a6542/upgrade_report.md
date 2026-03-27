# LLVM Upgrade Report
**Date:** 2026-03-26 06:57 UTC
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
- **[mlir]** Func dialect OneToNFuncConversions header removed
- **[mlir]** LLVM intrinsic ops extended with vector support and type parameters
- **[mlir]** SMT dialect declare operation renamed to declare_fun
- **[mlir]** SCF structural one-to-N type conversion patterns removed
- **[mlir]** SPIRV conversion no longer includes OneToNTypeConversion
- **[mlir]** Vector shape cast folding patterns removed
- **[mlir]** Vector padValue parameter renamed to inputVectorSizes with default value
- **[mlir]** XeGPU DPAS operation type constraints changed
- **[mlir]** AMDGPU DPP operation marked as Pure and formatting adjusted
- **[mlir]** DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
- **[mlir]** DenseAnalysis getLatticeFor methods now virtual
- **[mlir]** DialectConversion argumentMaterializations removed
- **[llvm]** Intrinsics getAttributes signature changed to include FunctionType parameter
- **[llvm]** AMDGPU intrinsic class signatures updated with template parameters
- **[llvm]** ErrorOr compareThisIfSameType parameters changed to unnamed
- **[llvm]** UnicodeCharRanges contains method inlined

*Full analysis: see `analysis.md`*