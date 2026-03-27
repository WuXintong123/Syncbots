# LLVM Upgrade Report
**Date:** 2026-03-22 04:15 UTC
**Target LLVM:**  (2b8bff6f66fd)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/tests/transforms/stablehlo_convert_to_signless.mlir`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat and APFixedPoint constructors and methods now marked with LLVM_ABI
- **[llvm]** APInt arithmetic operations now marked with LLVM_ABI
- **[llvm]** StringRef utility functions now marked with LLVM_ABI
- **[llvm]** CommandLine parser functions now marked with LLVM_ABI
- **[llvm]** BinaryStream reader/writer functions now marked with LLVM_ABI
- **[llvm]** APFloat friend functions now marked with LLVM_ABI_FRIEND
- **[llvm]** Statistic registration and printing functions now marked with LLVM_ABI
- **[llvm]** FoldingSet base class methods now marked with LLVM_ABI
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects
- **[llvm]** Value.def reordered constant value definitions
- **[llvm]** User class bitfield members now use LLVM_PREFERRED_TYPE
- **[llvm]** Metadata class bitfield members now use LLVM_PREFERRED_TYPE
- **[llvm]** ModuleSummaryIndex bitfield members now use LLVM_PREFERRED_TYPE
- **[llvm]** ImmutableSet bitfield members now use LLVM_PREFERRED_TYPE
- **[llvm]** IRBuilder memory intrinsic functions removed TBAA tag parameters
- **[llvm]** Intrinsics.td reordered objc intrinsic definitions
- **[mlir]** SliceAnalysis getBackwardSlice now returns LogicalResult
- **[mlir]** LLVMCommon Pattern getStridedElementPtr signature changed
- **[mlir]** Bufferization foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
- **[mlir]** Func dialect pass declaration macro changed
- **[mlir]** LLVMIR LegalizeForExport pass declaration macro changed
- **[mlir]** LLVMIR OptimizeForNVVM pass moved to LLVM namespace and renamed
- **[mlir]** LLVMIR RequestCWrappers pass declaration macro changed
- **[mlir]** ROCDL ROCDLOps.td refactored vector type definitions
- **[mlir]** OpenACC OpenACCOps.td renamed privatizations to privatizationRecipes
- **[mlir]** OpenACC OpenACCOps.td renamed firstprivatizations to firstprivatizationRecipes
- **[mlir]** Polynomial dialect removed from CMakeLists.txt
- **[mlir]** Polynomial IR CMakeLists.txt removed
- **[mlir]** Polynomial IR headers removed
- **[mlir]** Utils StaticValueUtils renamed isZeroIndex to isZeroInteger
- **[mlir]** Vector VectorOps.td changed getDpsInitsMutable to return getBaseMutable
- **[mlir]** X86Vector X86Vector.td changed getIntrinsicOperands signature
- **[mlir]** XeGPU XeGPUAttrs.td changed lane_layout and lane_data to int32_t arrays
- **[mlir]** IR Operation removed getTrailingObjects call in regions accessor
- **[mlir]** Interfaces FunctionInterfaces.td changed eraseResult return type
- **[mlir]** Tools PDLL AST Nodes changed getArguments and getAttributes return types
- **[mlir]** AMDGPU GatherToLDSOp documentation updated
- **[mlir]** AMDGPU GatherToLDSOp documentation clarified padding behavior

*Full analysis: see `analysis.md`*