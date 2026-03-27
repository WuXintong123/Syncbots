# LLVM Upgrade Report
**Date:** 2026-03-22 03:36 UTC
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

- **[llvm]** LLVM_ABI_FRIEND macro removed, replaced with LLVM_ABI
- **[llvm]** APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** ArrayRef constructors refactored with std::nullopt support
- **[llvm]** RuntimeLibcalls.def moved to generated RuntimeLibcalls.inc via TableGen
- **[llvm]** DIBuilder createMemberType signature changed with Annotations parameter
- **[llvm]** DIBuilder createStructType signature changed with NumExtraInhabitants parameter
- **[llvm]** DIBuilder createMethod signature changed with UseKeyInstructions parameter
- **[llvm]** DIBasicType refactored to store SizeInBits as Metadata instead of uint64_t
- **[llvm]** DIFixedPointType refactored to store SizeInBits as Metadata
- **[llvm]** DIStringType refactored to store SizeInBits as Metadata
- **[llvm]** DIDerivedType refactored to store SizeInBits and OffsetInBits as Metadata
- **[llvm]** DICompositeType refactored to store SizeInBits and OffsetInBits as Metadata
- **[llvm]** DISubprogram refactored with UseKeyInstructions parameter
- **[llvm]** Function.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** Compiler.h LLVM_ABI macros simplified, LLVM_ABI_FRIEND removed
- **[llvm]** ConvertUTF.h functions marked with LLVM_ABI
- **[llvm]** Error.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** FileSystem.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** JSON.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** KnownFPClass.h methods marked with LLVM_ABI
- **[llvm]** MathExtras.h template functions marked constexpr
- **[llvm]** Path.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** ProgramStack.h functions marked with LLVM_ABI
- **[llvm]** TextEncoding.h static methods marked with LLVM_ABI
- **[llvm]** Timer.h friend declaration changed from implicit to LLVM_ABI
- **[mlir]** Affine Utils replaceAffineParallelWithNewYieldedValues signature changed
- **[mlir]** Arith ConstantOp build signature changed parameter order
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
- **[mlir]** Linalg LinalgBase.td builder callback signature changed
- **[mlir]** Linalg LinalgStructuredOps.td builder callbacks now include emitError parameter
- **[mlir]** Linalg Transforms vectorize return type changed to FailureOr<VectorizationResult>
- **[mlir]** Linalg Transforms populateWinogradConv2DPatterns signature changed
- **[mlir]** SCF TileUsingInterface.h refactored with ReductionTilingStrategy and setReductionDims
- **[mlir]** SCF TileUsingInterface tileAndFuseConsumerOfSlice renamed to tileAndFuseConsumerOfSlices
- **[mlir]** Tensor Transforms replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
- **[mlir]** Utils StaticValueUtils.h decomposeMixedValues parameter changed to ArrayRef
- **[mlir]** XeGPU IR attribute syntax changed from braces to angle brackets
- **[mlir]** XeGPU IR removed transpose attribute from load/store operations
- **[mlir]** XeGPU Utils moved targetinfo constants to XeGPUTargetInfo.h
- **[mlir]** IR Matchers.h changed std::nullopt to empty braces in fold call
- **[mlir]** IR OpDefinition.h dump method marked with LLVM_DUMP_METHOD
- **[mlir]** IR Visitors.h WalkResult moved to separate WalkResult.h header
- **[mlir]** Interfaces TilingInterface getIterationDomainTileFromOperandTile renamed to getIterationDomainTileFromOperandTiles
- **[mlir]** Interfaces TilingInterface tileReductionUsingScf signature changed
- **[cmake]** GetClangResourceDir.cmake refactored to use cmake_path

*Full analysis: see `analysis.md`*