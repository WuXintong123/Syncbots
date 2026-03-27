# LLVM Upgrade Report
**Date:** 2026-03-22 04:44 UTC
**Target LLVM:**  (c60f24dca96d)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** OneToNTypeConversion header removed and functionality merged into DialectConversion
- **[mlir]** MemRefToLLVM AllocLikeConversion header removed and helpers moved to implementation
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
- **[mlir]** Func dialect OneToNFuncConversions header removed
- **[mlir]** SCF dialect populateSCFStructuralOneToNTypeConversions removed
- **[mlir]** Vector dialect populateShapeCastFoldingPatterns removed
- **[mlir]** SPIRV dialect no longer includes OneToNTypeConversion header
- **[mlir]** Vector dialect readShape parameter renamed to inputVectorSizes
- **[mlir]** SMT dialect smt.declare operation renamed to smt.declare_fun
- **[mlir]** XeGPU dialect dpas operation type constraints changed
- **[mlir]** LLVM intrinsic operations extended for vector support
- **[mlir]** IR builder tryFold now accepts optional materializedConstants parameter
- **[mlir]** CommonTypeConstraints adds TensorOrMemRef constraint
- **[mlir]** AttrTypeBase adds APIntParameter
- **[mlir]** DataFlow analysis framework renames ProgramPoint to LatticeAnchor
- **[mlir]** DataFlowSolver adds equivalence class support for lattice anchors
- **[mlir]** LLVMCommon Pattern adds value decomposition/composition utilities
- **[mlir]** EmitC dialect removes Operation *def assignment in td file
- **[llvm]** Intrinsics.h getAttributes now requires FunctionType parameter
- **[llvm]** Intrinsics.td adds Range property for parameter constraints
- **[llvm]** AArch64 intrinsics rename SME2 classes to SVE2 for vector operations
- **[llvm]** AArch64 intrinsics add SME2 Add/Sub Write operations
- **[llvm]** AArch64 intrinsics add SME outer product TMOP operation
- **[llvm]** AMDGPU intrinsics refactor preload register intrinsic classes
- **[llvm]** NVVM intrinsics add CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16 classes
- **[llvm]** PowerPC intrinsics add MMA_DMR multiclass
- **[llvm]** Support Caching CachedFileStream now requires commit() implementation
- **[llvm]** Support ELFAttributes removes Name field
- **[llvm]** Support ErrorOr compareThisIfSameType parameters changed to unnamed
- **[llvm]** Support UnicodeCharRanges contains method inlined
- **[llvm]** ADT Hashing adds hash_combine_range template function
- **[llvm]** ADT Hashing includes ADL header
- **[amdgpu]** AMDGPU dialect adds AnyIntegerOrFloat and AnyIntegerOrFloatOr1DVector type constraints

*Full analysis: see `analysis.md`*