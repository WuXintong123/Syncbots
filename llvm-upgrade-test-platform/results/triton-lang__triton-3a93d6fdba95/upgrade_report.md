# LLVM Upgrade Report
**Date:** 2026-03-19 08:06 UTC
**Target LLVM:**  (f6ded0be897e)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/TritonGPUToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/Utility.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TritonGPUToLLVM.cpp`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** CMake TableGen target macros renamed for dialect and generic targets
- **[mlir]** DenseMap iterator API refactored with bidirectional iteration support
- **[mlir]** DenseMapInfo specializations consolidated into template for integral types
- **[llvm]** BitVector iterator changed from forward to bidirectional with retreat() method
- **[mlir]** DataLayout pointer properties renamed from IsNonIntegral to HasUnstableRepresentation
- **[mlir]** GlobalObject setSectionPrefix return type changed from void to bool
- **[mlir]** LLVMRemarkStreamer API refactored with LLVMRemarkFileHandle wrapper class
- **[mlir]** Metadata hash dispatch methods simplified by removing bool_type parameter
- **[mlir]** PatternMatch API refactored with ap_match template replacing apint_match and apfloat_match
- **[mlir]** PatternMatch adds ShiftLike_match and m_*OrSelf patterns for shift operations
- **[mlir]** Verifier TBAA methods changed from Instruction& to const Instruction
- **[mlir]** Affine analysis init() method signature changed to include fullAffineDependences parameter
- **[mlir]** ArithToAMDGPU conversion patterns API expanded with supportsScaledExtTrunc parameter
- **[mlir]** Conversion pass CMakeLists changed from add_public_tablegen_target to add_mlir_generic_tablegen_target
- **[mlir]** GPUToROCDL pass header refactored with forward declaration of Pass class
- **[mlir]** Vector contract and transpose lowering enum values renamed from Matmul/Flat to LLVMIntr
- **[mlir]** XeVMToLLVM conversion patterns API changed to require ConversionTarget parameter
- **[mlir]** AMDGPU FatRawBufferCastOp validBytes operand type changed from I32 to I64
- **[mlir]** Complex dialect adds fastmath attribute to operations
- **[mlir]** EmitC dialect adds isFundamentalType utility function
- **[mlir]** EmitC dialect adds hasSideEffects and createBody methods to operations
- **[mlir]** GPU dialect adds BroadcastType enum and lane attribute to operations
- **[mlir]** GPU dialect Transforms API changed for populateGpuPromoteShuffleToAMDGPUPatterns
- **[mlir]** IRDL dialect CMakeLists changed to use add_mlir_generic_tablegen_target
- **[mlir]** LLVMIR BasicPtxBuilderInterface API refactored with LogicalResult return and manual register mapping
- **[mlir]** LLVMIR dialect adds target and mmra attributes to module
- **[mlir]** LLVMIR LLVMTypes adds isLoadableType and isTypeCompatibleWithAtomicOp functions
- **[mlir]** NVVM dialect memory space enum changed from kSharedMemorySpace to Shared
- **[mlir]** NVVM PrefetchOp API changed from getIntrinsicID to getIntrinsicIDAndArgs
- **[mlir]** NVVM CpAsyncBulkTensorPrefetchOp and CpAsyncBulkTensorReduceOp API changed to getIntrinsicIDAndArgs
- **[mlir]** NVVM Tcgen05GroupKind enum renamed to CTAGroupKind
- **[mlir]** NVVM adds ClusterLaunchControlTryCancelOp and ClusterLaunchControlQueryCancelOp
- **[mlir]** ROCDL dialect adds vector type definitions for V2I32, V3I32, V8BF16, etc.
- **[mlir]** Linalg dialect adds requirePaddingValueStrict static method
- **[mlir]** Linalg Passes reorganized with LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
- **[mlir]** Linalg Transforms API changed with new pattern population functions
- **[mlir]** Math dialect adds clampf operation
- **[mlir]** Math Transforms API consolidated with populateExpansionPatterns
- **[mlir]** Math Transforms adds MathExpandOpsPass
- **[mlir]** MemRef dialect includes MemOpInterfaces instead of CopyOpInterface
- **[mlir]** MemRef ops alignment attribute changed to IntValidAlignment<I64Attr>
- **[mlir]** MemRef dialect adds MemorySpaceCastOpInterface and related methods
- **[mlir]** MemRef Transforms adds populateFlattenVectorOpsOnMemrefPatterns and populateFlattenMemrefOpsPatterns
- **[mlir]** NVGPU dialect constant kMaxTMALastdimByte renamed to kTMALastdimByte with value change
- **[mlir]** OpenACC dialect adds reduction operation documentation and methods
- **[mlir]** OpenMP dialect AllocatorHandleAttr changed to Optional<I64>
- **[mlir]** OpenMP dialect adds CollapseClauseSkip and TileSizesClauseSkip classes
- **[mlir]** Ptr dialect MemorySpaceInterfaces refactored with enum type changes
- **[mlir]** Ptr dialect PtrAttrs includes PtrEnums header
- **[mlir]** Ptr dialect PtrOps includes InferTypeOpInterface
- **[mlir]** SCF TileUsingInterface adds CustomLoopHeaderInfo and custom loop generation functions
- **[mlir]** SCF Utils adds isPerfectlyNestedForLoops function
- **[mlir]** SPIRV dialect adds ARM vendor operations and graph operations
- **[mlir]** SPIRV memory and cooperative matrix ops alignment attribute changed to IntValidAlignment
- **[mlir]** Tensor dialect InParallelOpInterface replaces ParallelCombiningOpInterface
- **[mlir]** Tensor Transforms adds getCollapsedExtractSliceInfo and getExpandedExtractSliceInfo functions
- **[mlir]** Transform dialect adds SMTExtension subdirectory and operations
- **[mlir]** Vector dialect adds getSource deprecated method and changes getIndexVec to getIndices
- **[mlir]** Vector ops alignment attribute changed to IntValidAlignment<I64Attr>
- **[mlir]** Vector Transforms adds populateVectorShuffleLoweringPatterns and unroll patterns
- **[mlir]** Vector Utils unrollVectorValue API changed with optional padValue parameter
- **[mlir]** XeGPU dialect DistributeLayoutAttr methods refactored with Effective prefix

*Full analysis: see `analysis.md`*