# LLVM Upgrade Report
**Date:** 2026-03-21 18:27 UTC
**Target LLVM:**  (e76780b9da76)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Mesh dialect renamed to Shard dialect throughout MLIR
- **[mlir]** MeshSharding class renamed to Sharding in shard dialect
- **[mlir]** MeshAxis type renamed to GridAxis in shard dialect
- **[mlir]** MeshAxesAttr renamed to GridAxesAttr in shard dialect
- **[mlir]** MeshOp renamed to GridOp in shard dialect
- **[mlir]** ShardingInterface getMeshSharding methods renamed to getSharding
- **[mlir]** spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
- **[mlir]** spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
- **[mlir]** spmdize function renamed to partition in ShardingInterfaceImpl
- **[mlir]** Mesh dialect header paths changed to Shard dialect paths
- **[mlir]** ConvertMeshToMPIPass renamed to ConvertShardToMPIPass
- **[mlir]** Mesh to MPI conversion header path changed
- **[mlir]** registerMeshShardingInterfaceExternalModels renamed to registerShardingInterfaceExternalModels
- **[mlir]** Op creation pattern changed from builder.create<OpT> to OpT::create
- **[mlir]** OpBuilder create method signature changed to static factory method
- **[mlir]** LLVM dialect removed direct LLVM IR header includes
- **[mlir]** Affine dialect getTileableBands function removed
- **[mlir]** EmitC populateFuncPatterns signature changed
- **[mlir]** ArmNeon pattern function name corrected
- **[mlir]** ArmSVE pattern function name corrected
- **[mlir]** Linalg dropUnitDims function signature changed
- **[mlir]** LLVM SelectOp create method changed
- **[mlir]** Linalg vectorize transform op attributes expanded
- **[mlir]** OpenACC bindName attributes changed to variant type
- **[mlir]** OpenACC getBindNameValue return type changed
- **[mlir]** SPIRV MemberDecorationInfo constructor and operators changed
- **[mlir]** SPIRV MemberDecorationInfo comparison operators changed to friend functions
- **[mlir]** XeGPU tensor encoding accessor changed
- **[mlir]** AMDGPU FatRawBufferCastOp changed from Property to Attr
- **[mlir]** Vector utility function signature extended with scalableDims parameter
- **[mlir]** Tosa conversion pattern creation changed to static factory method
- **[mlir]** Tosa ConstOp creation changed to static factory method
- **[mlir]** VectorToLLVM matrix conversion patterns function removed
- **[mlir]** Bufferization rewriter.create changed to static factory method
- **[mlir]** OpBuilder create method changed to static factory method
- **[mlir]** PatternRewriter create method changed to static factory method
- **[mlir]** ViewLikeInterface create method changed to static factory method
- **[mlir]** OpPrintingFlags default parameter changed from std::nullopt to {}
- **[mlir]** Operation print method default parameter changed from std::nullopt to {}
- **[llvm]** DenseMapInfo getEmptyKey/getTombstoneKey changed from inline to constexpr
- **[llvm]** EquivalenceClasses insert changed to try_emplace
- **[llvm]** STLForwardCompat transformOptional signature generalized
- **[llvm]** DebugInfo findDbgDeclares and findDbgValues signatures changed
- **[llvm]** DebugInfo VarRecord constructor changed
- **[llvm]** DebugInfoMetadata DbgVariableIntrinsic constructor removed
- **[llvm]** CommandLine opt template extern declarations changed to LLVM_TEMPLATE_ABI
- **[mlir]** Conversion Passes header changed from MeshToMPI to ShardToMPI
- **[mlir]** Conversion Passes.td pass name changed from convert-mesh-to-mpi to convert-shard-to-mpi
- **[mlir]** LLVM dialect removed direct IR header dependencies
- **[mlir]** LLVM intrinsic ops operand bundles attribute changed
- **[mlir]** LLVM op builder pattern changed from create to static factory

*Full analysis: see `analysis.md`*