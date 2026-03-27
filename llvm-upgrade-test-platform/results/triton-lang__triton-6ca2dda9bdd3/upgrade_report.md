# LLVM Upgrade Report
**Date:** 2026-03-22 09:04 UTC
**Target LLVM:**  (bc773632355b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/Transforms/PartitionBuilder.h`
- `include/triton/Dialect/TritonGPU/Transforms/Schedule.h`
- `lib/Conversion/TritonInstrumentToLLVM/InstrumentationToLLVM.cpp`
- `lib/Dialect/TritonGPU/Transforms/FuseNestedLoops.cpp`
- `lib/Dialect/TritonGPU/Transforms/OptimizeThreadLocality.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/PipeliningUtility.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `lib/Dialect/TritonInstrument/Transforms/ConcurrencySanitizer.cpp`

*9 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Mesh dialect renamed to Shard dialect throughout MLIR
- **[mlir]** MeshSharding class renamed to Sharding in shard dialect
- **[mlir]** MeshAxis type renamed to GridAxis in shard dialect
- **[mlir]** MeshAxesAttr renamed to GridAxesAttr in shard dialect
- **[mlir]** ShardingInterface getMeshSharding renamed to getSharding
- **[mlir]** spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
- **[mlir]** spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
- **[mlir]** spmdize function renamed to partition in shard dialect
- **[mlir]** ConvertMeshToMPIPass renamed to ConvertShardToMPIPass
- **[mlir]** Mesh dialect header moved from mlir/Dialect/Mesh to mlir/Dialect/Shard
- **[mlir]** registerMeshShardingInterfaceExternalModels renamed to registerShardingInterfaceExternalModels
- **[mlir]** Op creation pattern changed from builder.create<OpT> to OpT::create
- **[mlir]** ImplicitLocOpBuilder moved from separate header to IR/Builders.h
- **[mlir]** WalkResult moved to separate header mlir/Support/WalkResult.h
- **[mlir]** Linalg vectorize function signature changed to return FailureOr<VectorizationResult>
- **[mlir]** Linalg populateWinogradConv2DPatterns signature changed
- **[mlir]** SCF tileAndFuseConsumerOfSlice renamed to tileAndFuseConsumerOfSlices
- **[mlir]** SCF TilingInterface ReductionTilingStrategy moved to mlir::Interfaces
- **[mlir]** TilingInterface getIterationDomainTileFromOperandTile renamed to getIterationDomainTileFromOperandTiles
- **[mlir]** TilingInterface getTileableLoops signature changed to use SetVector<unsigned>
- **[mlir]** Tensor replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
- **[mlir]** Affine getTileableBands function removed
- **[mlir]** Affine replaceAllMemRefUsesWith signature changed to use function_ref filter
- **[mlir]** Arith ConstantIntOp build and create methods signature changed
- **[mlir]** Arith ConstantFloatOp build and create methods signature changed
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
- **[mlir]** ArmSVE populateLowerContractionToSVEI8MMPatternPatterns renamed
- **[mlir]** Bufferization BaseMemRefType renamed to BufferLikeType
- **[mlir]** Bufferization analyzeModuleOp and bufferizeModuleOp now take Operation* instead of ModuleOp
- **[mlir]** CommonFolders template parameters changed for result type flexibility
- **[mlir]** GPU transform ops blockDims parameter renamed to blockSizes
- **[mlir]** LLVM intrinsic ops lifetime base class operand count changed
- **[mlir]** LLVM call op builder changed to use create factory method
- **[mlir]** LLVM binary ops changed to use create factory method
- **[mlir]** NVVM ldmatrix and stmatrix ops changed to support element type
- **[mlir]** SPIRV struct decoration info refactored
- **[mlir]** SPIRV structure ops builtin attribute renamed to built_in
- **[mlir]** Linalg populateFoldIntoPackAndUnpackPatterns signature changed
- **[mlir]** Linalg LinalgBase.td block builder signature changed
- **[mlir]** Linalg structured ops block builder signature changed
- **[mlir]** Linalg transform ops vectorize attributes changed
- **[mlir]** OpenACC dialect refactored with variant bind name support
- **[mlir]** OpenACC loop op attributes changed

*Full analysis: see `analysis.md`*