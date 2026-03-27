# LLVM Upgrade Report
**Date:** 2026-03-22 03:23 UTC
**Target LLVM:**  (6d4a0935c850)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/StablehloOps.td`
- `stablehlo/tools/CMakeLists.txt`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Mesh dialect renamed to Shard dialect throughout MLIR
- **[mlir]** Mesh sharding terminology replaced with grid/shard terminology
- **[mlir]** MeshAxis type renamed to GridAxis
- **[mlir]** Mesh collective communication ops renamed with grid terminology
- **[mlir]** ShardingInterface method spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
- **[mlir]** ShardingInterface method spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
- **[mlir]** Mesh dialect header paths moved from mlir/Dialect/Mesh to mlir/Dialect/Shard
- **[mlir]** MeshToMPI conversion pass renamed to ShardToMPI
- **[mlir]** Mesh sharding interface implementation header moved and renamed
- **[mlir]** Mesh spmdization transforms renamed to partition transforms
- **[mlir]** getMeshAxisAssignmentForLoopIterators renamed to getGridAxisAssignmentForLoopIterators
- **[mlir]** getReductionMeshAxes renamed to getReductionGridAxes
- **[mlir]** Linalg sharding interface implementation header renamed
- **[mlir]** SPIRV struct decorations API changed to support StructDecorationInfo
- **[mlir]** SPIRV MemberDecorationInfo API refactored to remove hasValue field
- **[mlir]** NVVM special register ops split into pure and rangeable variants
- **[mlir]** LLVM op creation pattern changed from builder.create to Op::create
- **[mlir]** LLVM intrinsic ops now use arg_attrs and res_attrs instead of op_bundle_tags
- **[mlir]** GPU transform ops blockDims parameter renamed to blockSizes
- **[mlir]** GPU id builder API extended with predicate ops and lane id support
- **[mlir]** Linalg fold into pack/unpack patterns API changed
- **[mlir]** Linalg contraction to Neon patterns function renamed
- **[mlir]** ArmSVE contraction patterns function renamed
- **[mlir]** ArmNeon contraction patterns function renamed
- **[mlir]** Bufferization BaseMemRefType renamed to BufferLikeType
- **[mlir]** Bufferization module operations now accept Operation* instead of ModuleOp
- **[mlir]** Affine MemRefAccess constructor changed parameter name
- **[mlir]** Affine getTileableBands function removed
- **[mlir]** EmitC func patterns API changed
- **[mlir]** Vector transfer collapse inner most contiguous dims patterns renamed
- **[mlir]** Tosa conversion utils op creation pattern changed
- **[mlir]** Tosa quant utils const op creation pattern changed
- **[mlir]** XeGPU tensor desc type API refactored
- **[mlir]** XeGPU chunk size accessor renamed
- **[mlir]** XeGPU load/store/prefetch ops extended with const_offsets and alignment
- **[mlir]** OpenACC bind name attributes changed from string to variant
- **[mlir]** OpenACC loop op extended with nohost and implicit attributes
- **[mlir]** OpenMP interfaces header reorganized
- **[mlir]** SPIRV struct type decorations API extended
- **[mlir]** Linalg transform ops matmul parameters changed
- **[mlir]** Linalg transform ops vectorize options extended
- **[mlir]** AMDGPU FatRawBufferCastOp properties changed to attributes

*Full analysis: see `analysis.md`*