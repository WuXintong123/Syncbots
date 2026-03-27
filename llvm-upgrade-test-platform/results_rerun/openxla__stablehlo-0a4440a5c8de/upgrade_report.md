# LLVM Upgrade Report
**Date:** 2026-03-25 19:50 UTC
**Target LLVM:**  (113f01aa82d0)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/CMakeLists.txt`
- `stablehlo/conversions/tosa/transforms/CMakeLists.txt`
- `stablehlo/conversions/tosa/transforms/StablehloQuantLegalizeToTosaRescale.cpp`
- `stablehlo/conversions/tosa/transforms/TosaRescaleLegalizeToStablehlo.cpp`
- `stablehlo/dialect/CMakeLists.txt`
- `stablehlo/integrations/cpp/builder/CMakeLists.txt`
- `stablehlo/reference/CMakeLists.txt`
- `stablehlo/tests/CMakeLists.txt`
- `stablehlo/transforms/CMakeLists.txt`
- `stablehlo/transforms/optimization/CMakeLists.txt`

*11 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat API refactored - convertFromSignExtendedInteger and convertFromZeroExtendedInteger removed
- **[llvm]** APFloat getExactInverse parameter renamed from inv to Inv
- **[llvm]** BitVector find_prev_unset now const
- **[llvm]** DenseMap iterator API refactored - makeIterator and makeConstIterator signatures changed
- **[llvm]** DenseMap end() implementation changed
- **[llvm]** DenseMapInfo specializations for integer types consolidated into template
- **[llvm]** DenseMap init parameter renamed from InitialReserve to NumElementsToReserve
- **[llvm]** BasicBlock Number field initialization changed from -1u to ~0u
- **[llvm]** DataLayout getTypeAllocSize now returns TypeSize instead of inline implementation
- **[llvm]** GlobalObject setSectionPrefix now returns bool instead of void
- **[llvm]** Instruction dropUBImplyingAttrsAndMetadata now accepts optional Keep parameter
- **[llvm]** PatternMatch refactored - apint_match and apfloat_match replaced with ap_match template
- **[llvm]** RuntimeLibcalls API refactored - getLibcallName now returns StringRef, getSupportedLibcallImpl changed
- **[llvm]** LLVMRemarkStreamer refactored - LLVMRemarkFileHandle class added, setupLLVMOptimizationRemarks return type changed
- **[llvm]** Metadata dispatchRecalculateHash and dispatchResetHash signatures simplified
- **[mlir]** IntegerRelation addLocalFloorDiv and addLocalModulo now return unsigned
- **[mlir]** Matrix LLL method parameter changed from Fraction to const Fraction&
- **[mlir]** ArithToAMDGPU conversion patterns now include supportsScaledExtTrunc parameter
- **[mlir]** CMake tablegen macros refactored - add_public_tablegen_target replaced with add_mlir_dialect_tablegen_target and add_mlir_generic_tablegen_target
- **[mlir]** Affine Analysis Utils init method now accepts fullAffineDependences parameter
- **[mlir]** LLVMTypeConverter packFunctionResults and convertCallingConventionType signatures changed
- **[mlir]** XeVMToLLVM conversion patterns signature changed
- **[mlir]** AMDGPU Transforms CMakeLists.txt refactored to use add_mlir_dialect_tablegen_target
- **[mlir]** Func Utils replaceFuncWithNewOrder and replaceCallOpWithNewOrder signatures changed
- **[mlir]** GPU Transforms populateGpuPromoteShuffleToAMDGPUPatterns signature changed
- **[mlir]** IRDL CMakeLists.txt refactored to use add_mlir_generic_tablegen_target
- **[mlir]** LLVMIR BasicPtxBuilderInterface refactored - insertValue now returns LogicalResult
- **[mlir]** LLVMIR NVVMMemorySpace enum refactored with comparison operators
- **[mlir]** LLVMIR NVVMOps.td PrefetchOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
- **[mlir]** LLVMIR NVVMOps.td CpAsyncBulkTensorPrefetchOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
- **[mlir]** LLVMIR NVVMOps.td CpAsyncBulkTensorReduceOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
- **[mlir]** LLVMIR NVVMOps.td Tcgen05GroupKind renamed to CTAGroupKind
- **[mlir]** Linalg Passes.td refactored - pass definitions reordered
- **[mlir]** Linalg Transforms populateLinalgNamedOpConversionPatterns removed, populateSimplifyDepthwiseConvPatterns added
- **[mlir]** Math Transforms Passes.h refactored - individual expand functions replaced with populateExpansionPatterns
- **[mlir]** MemRef MemRefOps.td alignment attributes changed to IntValidAlignment
- **[mlir]** NVGPU kMaxTMALastdimByte constant renamed to kTMALastdimByte with value change
- **[mlir]** OpenMP OpenMPClauses.td AllocatorHandleAttr replaced with Optional<I64>
- **[mlir]** Ptr MemorySpaceInterfaces refactored - AtomicBinOp and AtomicOrdering changed from uint64_t to uint32_t

*Full analysis: see `analysis.md`*