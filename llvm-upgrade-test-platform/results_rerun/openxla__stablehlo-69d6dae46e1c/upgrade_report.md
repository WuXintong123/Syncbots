# LLVM Upgrade Report
**Date:** 2026-03-26 07:08 UTC
**Target LLVM:**  (f8cb7987c64d)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgConvolution.cpp`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgDotProduct.cpp`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** LLVM_ABI_FRIEND macro replaced with LLVM_ABI
- **[llvm]** ArrayRef constructors refactored with std::nullopt support
- **[llvm]** APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** SlowDynamicAPInt friend functions changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** RuntimeLibcalls.def moved to generated RuntimeLibcalls.inc via TableGen
- **[llvm]** RuntimeLibcalls.h API refactored from name-based to impl-based
- **[llvm]** DIBuilder createMemberType signature changed to remove SizeInBits parameter
- **[llvm]** DIBuilder createStructType signature changed to add NumExtraInhabitants parameter
- **[llvm]** DIBuilder createMethod signature changed to add UseKeyInstructions parameter
- **[llvm]** DIBasicType refactored to store SizeInBits as Metadata instead of uint64_t
- **[llvm]** DIFixedPointType refactored to store SizeInBits as Metadata
- **[llvm]** DIStringType refactored to store SizeInBits as Metadata
- **[llvm]** DIDerivedType refactored to store SizeInBits and OffsetInBits as Metadata
- **[llvm]** DICompositeType refactored to store SizeInBits and OffsetInBits as Metadata
- **[llvm]** Function.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** ConvertUTF.h functions marked with LLVM_ABI
- **[llvm]** Error.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** FileSystem.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** JSON.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** KnownFPClass.h methods marked with LLVM_ABI
- **[llvm]** MathExtras.h template functions made constexpr
- **[llvm]** Path.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** ProgramStack.h functions marked with LLVM_ABI
- **[llvm]** TextEncoding.h static methods marked with LLVM_ABI
- **[llvm]** Timer.h friend declaration changed from implicit to LLVM_ABI
- **[llvm]** Compiler.h LLVM_ABI macros simplified to always use visibility attribute
- **[mlir]** Linalg block builder callback signature changed to include emitError parameter
- **[mlir]** Affine replaceAllMemRefUsesWith signature changed to use userFilterFn callback
- **[mlir]** Arith ConstantOp and ConstantFloatOp build methods reordered type parameter
- **[mlir]** ArmNeon pattern function renamed from SMML to NeonI8MM
- **[mlir]** Linalg vectorize function signature changed to return VectorizationResult
- **[mlir]** Linalg WinogradConv2D patterns API changed
- **[mlir]** SCF TileUsingInterface added reductionDims and changed tileAndFuseConsumerOfSlice
- **[mlir]** Tensor replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
- **[mlir]** XeGPU ops changed attribute syntax from {} to <>
- **[mlir]** XeGPU removed transpose attribute from load/store ops
- **[mlir]** XeGPU moved targetinfo constants from Utils to IR/XeGPUTargetInfo.h
- **[mlir]** Matchers.h changed fold operands from std::nullopt to empty ArrayRef
- **[mlir]** OpDefinition.h dump method marked with LLVM_DUMP_METHOD
- **[mlir]** TilingInterface getIterationDomainTileFromOperandTile changed to getIterationDomainTileFromOperandTiles
- **[mlir]** TilingInterface getIterationDomainTileFromOperandTile signature changed to support multiple operands
- **[mlir]** TilingInterface getPartialReductionIterationDomain changed to use SetVector<unsigned> for reductionDims
- **[mlir]** TilingInterface getPartialReductionResults changed to use SetVector<unsigned> and splitReductionIvs
- **[mlir]** TilingInterface getMergeOperandsAndResults changed to use SetVector<unsigned> and splitReductionIvs
- **[mlir]** StaticValueUtils.h decomposeMixedValues changed parameter from SmallVectorImpl to ArrayRef
- **[cmake]** GetClangResourceDir.cmake changed to use cmake_path instead of string concatenation

*Full analysis: see `analysis.md`*