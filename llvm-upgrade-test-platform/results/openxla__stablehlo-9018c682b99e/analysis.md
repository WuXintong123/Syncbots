# LLVM Changelog Analysis
**From:** f8cb7987c64d
**To:** 6d4a0935c850

## Breaking Changes

- **[mlir]** Mesh dialect renamed to Shard dialect throughout MLIR
  - Old: `mlir::mesh::MeshOp`
  - New: `mlir::shard::GridOp`
  - Grep patterns: mesh::MeshOp, mesh::MeshSharding, MeshAxis, MeshAxesAttr
- **[mlir]** Mesh sharding terminology replaced with grid/shard terminology
  - Old: `mlir::mesh::MeshSharding`
  - New: `mlir::shard::Sharding`
  - Grep patterns: MeshSharding, mesh::Sharding, partial_axes, partial_type
- **[mlir]** MeshAxis type renamed to GridAxis
  - Old: `mlir::mesh::MeshAxis`
  - New: `mlir::shard::GridAxis`
  - Grep patterns: MeshAxis, GridAxis, MeshAxesAttr, GridAxesAttr
- **[mlir]** Mesh collective communication ops renamed with grid terminology
  - Old: `mlir::mesh::CollectiveCommunicationOpBase`
  - New: `mlir::shard::CollectiveCommunicationOpBase`
  - Grep patterns: meshAxes, gridAxes, MeshOp, GridOp
- **[mlir]** ShardingInterface method spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
  - Old: `mlir::mesh::spmdizeFullyReplicatedOperation`
  - New: `mlir::shard::partitionFullyReplicatedOperation`
  - Grep patterns: spmdizeFullyReplicatedOperation, spmdizedOperands, partitionFullyReplicatedOperation, partitionedOperands
- **[mlir]** ShardingInterface method spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
  - Old: `mlir::mesh::spmdizeTriviallyShardableOperation`
  - New: `mlir::shard::partitionTriviallyShardableOperation`
  - Grep patterns: spmdizeTriviallyShardableOperation, partitionTriviallyShardableOperation
- **[mlir]** Mesh dialect header paths moved from mlir/Dialect/Mesh to mlir/Dialect/Shard
  - Old: `mlir/Dialect/Mesh/IR/MeshOps.h`
  - New: `mlir/Dialect/Shard/IR/ShardOps.h`
  - Grep patterns: Dialect/Mesh, Dialect/Shard, MeshOps.h, ShardOps.h
- **[mlir]** MeshToMPI conversion pass renamed to ShardToMPI
  - Old: `mlir::mesh::ConvertMeshToMPIPass`
  - New: `mlir::shard::ConvertShardToMPIPass`
  - Grep patterns: ConvertMeshToMPI, ConvertShardToMPI, convert-mesh-to-mpi, convert-shard-to-mpi
- **[mlir]** Mesh sharding interface implementation header moved and renamed
  - Old: `mlir/Dialect/Mesh/Transforms/ShardingInterfaceImpl.h`
  - New: `mlir/Dialect/Shard/Transforms/ShardingInterfaceImpl.h`
  - Grep patterns: MeshShardingInterfaceImpl, ShardShardingInterfaceImpl, registerMeshShardingInterfaceExternalModels
- **[mlir]** Mesh spmdization transforms renamed to partition transforms
  - Old: `mlir/Dialect/Mesh/Transforms/Spmdization.h`
  - New: `mlir/Dialect/Shard/Transforms/Partition.h`
  - Grep patterns: Spmdization.h, Partition.h, spmdize, partition
- **[mlir]** getMeshAxisAssignmentForLoopIterators renamed to getGridAxisAssignmentForLoopIterators
  - Old: `mlir::mesh::getMeshAxisAssignmentForLoopIterators`
  - New: `mlir::shard::getGridAxisAssignmentForLoopIterators`
  - Grep patterns: getMeshAxisAssignmentForLoopIterators, getGridAxisAssignmentForLoopIterators, meshAxisAssignmentForLoopIterators
- **[mlir]** getReductionMeshAxes renamed to getReductionGridAxes
  - Old: `mlir::mesh::getReductionMeshAxes`
  - New: `mlir::shard::getReductionGridAxes`
  - Grep patterns: getReductionMeshAxes, getReductionGridAxes
- **[mlir]** Linalg sharding interface implementation header renamed
  - Old: `mlir/Dialect/Linalg/Transforms/MeshShardingInterfaceImpl.h`
  - New: `mlir/Dialect/Linalg/Transforms/ShardShardingInterfaceImpl.h`
  - Grep patterns: MeshShardingInterfaceImpl, ShardShardingInterfaceImpl, registerMeshShardingInterfaceExternalModels, registerShardingInterfaceExternalModels
- **[mlir]** SPIRV struct decorations API changed to support StructDecorationInfo
  - Old: `mlir::spirv::StructType constructor with memberDecorations only`
  - New: `mlir::spirv::StructType constructor with memberDecorations and structDecorations`
  - Grep patterns: StructDecorationInfo, structDecorations, hasDecoration, getStructDecorations
- **[mlir]** SPIRV MemberDecorationInfo API refactored to remove hasValue field
  - Old: `mlir::spirv::MemberDecorationInfo with hasValue field`
  - New: `mlir::spirv::MemberDecorationInfo with hasValue() method`
  - Grep patterns: MemberDecorationInfo, hasValue, decorationValue
- **[mlir]** NVVM special register ops split into pure and rangeable variants
  - Old: `mlir::NVVM::NVVM_SpecialRegisterOp`
  - New: `mlir::NVVM::NVVM_PureSpecialRegisterOp, mlir::NVVM::NVVM_SpecialRegisterOp`
  - Grep patterns: NVVM_SpecialRegisterOp, NVVM_PureSpecialRegisterOp, NVVM_SpecialRangeableRegisterOp, NVVM_PureSpecialRangeableRegisterOp
- **[mlir]** LLVM op creation pattern changed from builder.create to Op::create
  - Old: `rewriter.create<LLVM::AddOp>(loc, lhs, rhs)`
  - New: `LLVM::AddOp::create(rewriter, loc, lhs, rhs)`
  - Grep patterns: builder.create<LLVM, LLVM::.*::create, $_builder.create
- **[mlir]** LLVM intrinsic ops now use arg_attrs and res_attrs instead of op_bundle_tags
  - Old: `OptionalAttr<ArrayAttr>:$op_bundle_tags`
  - New: `OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs`
  - Grep patterns: op_bundle_tags, DictArrayAttr
- **[mlir]** GPU transform ops blockDims parameter renamed to blockSizes
  - Old: `scf::ForallOp forallOp, ArrayRef<int64_t> blockDims`
  - New: `scf::ForallOp forallOp, ArrayRef<int64_t> blockSizes`
  - Grep patterns: blockDims, blockSizes, availableMappingSizes, activeMappingSizes
- **[mlir]** GPU id builder API extended with predicate ops and lane id support
  - Old: `mlir::gpu::GpuBlockIdBuilder, mlir::gpu::GpuThreadIdBuilder`
  - New: `mlir::gpu::GpuBlockIdBuilder, mlir::gpu::GpuThreadIdBuilder, mlir::gpu::GpuLaneIdBuilder`
  - Grep patterns: GpuBlockIdBuilder, GpuThreadIdBuilder, GpuLaneIdBuilder, predicateOps, warpSize
- **[mlir]** Linalg fold into pack/unpack patterns API changed
  - Old: `void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns)`
  - New: `void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns, ControlFoldIntoPackUnpackFn controlFn)`
  - Grep patterns: populateFoldIntoPackAndUnpackPatterns, ControlFoldIntoPackUnpackFn
- **[mlir]** Linalg contraction to Neon patterns function renamed
  - Old: `populateLowerContractionToNeonI8MMPatternPatterns`
  - New: `populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns`
  - Grep patterns: populateLowerContractionToNeonI8MMPatternPatterns, populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns
- **[mlir]** ArmSVE contraction patterns function renamed
  - Old: `populateLowerContractionToSVEI8MMPatternPatterns`
  - New: `populateLowerContractionToSVEI8MMPatterns, populateLowerContractionToSVEBFMMLAPatterns`
  - Grep patterns: populateLowerContractionToSVEI8MMPatternPatterns, populateLowerContractionToSVEI8MMPatterns, populateLowerContractionToSVEBFMMLAPatterns
- **[mlir]** ArmNeon contraction patterns function renamed
  - Old: `populateLowerContractionToNeonI8MMPatternPatterns`
  - New: `populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns`
  - Grep patterns: populateLowerContractionToNeonI8MMPatternPatterns, populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns
- **[mlir]** Bufferization BaseMemRefType renamed to BufferLikeType
  - Old: `FailureOr<BaseMemRefType> getBufferType(...)`
  - New: `FailureOr<BufferLikeType> getBufferType(...)`
  - Grep patterns: BaseMemRefType, BufferLikeType
- **[mlir]** Bufferization module operations now accept Operation* instead of ModuleOp
  - Old: `analyzeModuleOp(ModuleOp moduleOp, ...)`
  - New: `analyzeModuleOp(Operation *moduleOp, ...)`
  - Grep patterns: analyzeModuleOp, bufferizeModuleOp, removeBufferizationAttributesInModule, ModuleOp
- **[mlir]** Affine MemRefAccess constructor changed parameter name
  - Old: `explicit MemRefAccess(Operation *opInst)`
  - New: `explicit MemRefAccess(Operation *memOp)`
  - Grep patterns: MemRefAccess, opInst
- **[mlir]** Affine getTileableBands function removed
  - Old: `void getTileableBands(func::FuncOp f, std::vector<SmallVector<AffineForOp, 6>> *bands)`
  - New: `N/A`
  - Grep patterns: getTileableBands
- **[mlir]** EmitC func patterns API changed
  - Old: `void populateFuncPatterns(RewritePatternSet &patterns, StringRef namedAttribute)`
  - New: `void populateFuncPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateFuncPatterns, namedAttribute
- **[mlir]** Vector transfer collapse inner most contiguous dims patterns renamed
  - Old: `populateVectorTransferCollapseInnerMostContiguousDimsPatterns`
  - New: `populateDropInnerMostUnitDimsXferOpPatterns`
  - Grep patterns: populateVectorTransferCollapseInnerMostContiguousDimsPatterns, populateDropInnerMostUnitDimsXferOpPatterns
- **[mlir]** Tosa conversion utils op creation pattern changed
  - Old: `auto op = builder.create<TosaOp>(resultTy, args...)`
  - New: `auto op = TosaOp::create(builder, resultTy, args...)`
  - Grep patterns: builder.create<Tosa, TosaOp::create
- **[mlir]** Tosa quant utils const op creation pattern changed
  - Old: `auto const_op = builder.create<tosa::ConstOp>(loc, const_type, const_attr)`
  - New: `auto const_op = tosa::ConstOp::create(builder, loc, const_type, const_attr)`
  - Grep patterns: builder.create<tosa::ConstOp, tosa::ConstOp::create
- **[mlir]** XeGPU tensor desc type API refactored
  - Old: `getEncodingAsBlockTensorDescAttr(), getEncodingAsScatterTensorDescAttr()`
  - New: `getEncodingOfType<BlockTensorDescAttr>(), getEncodingOfType<ScatterTensorDescAttr>()`
  - Grep patterns: getEncodingAsBlockTensorDescAttr, getEncodingAsScatterTensorDescAttr, getEncodingOfType
- **[mlir]** XeGPU chunk size accessor renamed
  - Old: `int getChunkSize()`
  - New: `int getChunkSizeAsInt()`
  - Grep patterns: getChunkSize, getChunkSizeAsInt
- **[mlir]** XeGPU load/store/prefetch ops extended with const_offsets and alignment
  - Old: `Optional<XeGPU_OffsetType>:$offsets`
  - New: `Optional<XeGPU_OffsetType>:$offsets, OptionalAttr<DenseI64ArrayAttr>:$const_offsets, OptionalAttr<I64Attr>:$chunk_size`
  - Grep patterns: const_offsets, XeGPU_OffsetType
- **[mlir]** OpenACC bind name attributes changed from string to variant
  - Old: `OptionalAttr<StrArrayAttr>:$bindName`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$bindIdName, OptionalAttr<StrArrayAttr>:$bindStrName`
  - Grep patterns: bindName, bindIdName, bindStrName, getBindNameValue
- **[mlir]** OpenACC loop op extended with nohost and implicit attributes
  - Old: `OptionalAttr<DeviceTypeArrayAttr>:$gang`
  - New: `UnitAttr:$nohost, UnitAttr:$implicit, OptionalAttr<DeviceTypeArrayAttr>:$gang`
  - Grep patterns: nohost, implicit
- **[mlir]** OpenMP interfaces header reorganized
  - Old: `mlir/Dialect/OpenMP/OpenMPInterfaces.h includes LLVMIR`
  - New: `mlir/Dialect/OpenMP/OpenMPInterfaces.h includes OpenMPClauseOperands`
  - Grep patterns: OpenMPInterfaces.h, OpenMPClauseOperands.h
- **[mlir]** SPIRV struct type decorations API extended
  - Old: `ArrayRef<MemberDecorationInfo> memberDecorations = {}`
  - New: `ArrayRef<MemberDecorationInfo> memberDecorations = {}, ArrayRef<StructDecorationInfo> structDecorations = {}`
  - Grep patterns: structDecorations, StructDecorationInfo, hasDecoration, getStructDecorations
- **[mlir]** Linalg transform ops matmul parameters changed
  - Old: `"ArrayRef<OpFoldResult>":$mixedMatmulPackedSizes, "ArrayRef<int64_t>":$matmulPaddededSizesNextMultipleOf`
  - New: `DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$static_vector_sizes`
  - Grep patterns: mixedMatmulPackedSizes, matmulPaddededSizesNextMultipleOf, static_vector_sizes
- **[mlir]** Linalg transform ops vectorize options extended
  - Old: `OptionalAttr<UnitAttr>:$vectorize_nd_extract`
  - New: `OptionalAttr<UnitAttr>:$vectorize_nd_extract, OptionalAttr<UnitAttr>:$assume_dynamic_dims_match_vec_sizes, OptionalAttr<UnitAttr>:$create_named_contraction, DefaultValuedOptionalAttr<DenseBoolArrayAttr, "{}">:$scalable_sizes`
  - Grep patterns: vectorize_nd_extract, assume_dynamic_dims_match_vec_sizes, create_named_contraction, scalable_sizes
- **[mlir]** AMDGPU FatRawBufferCastOp properties changed to attributes
  - Old: `DefaultValuedProp<BoolProp, "true">:$boundsCheck, UnitProp:$resetOffset`
  - New: `DefaultValuedAttr<BoolAttr, "true">:$boundsCheck, UnitAttr:$resetOffset`
  - Grep patterns: boundsCheck, resetOffset, DefaultValuedProp, UnitProp

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect renamed to Shard dialect throughout MLIR
OLD_API: mlir::mesh::MeshOp
NEW_API: mlir::shard::GridOp
GREP_PATTERNS: mesh::MeshOp, mesh::MeshSharding, MeshAxis, MeshAxesAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh sharding terminology replaced with grid/shard terminology
OLD_API: mlir::mesh::MeshSharding
NEW_API: mlir::shard::Sharding
GREP_PATTERNS: MeshSharding, mesh::Sharding, partial_axes, partial_type
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshAxis type renamed to GridAxis
OLD_API: mlir::mesh::MeshAxis
NEW_API: mlir::shard::GridAxis
GREP_PATTERNS: MeshAxis, GridAxis, MeshAxesAttr, GridAxesAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh collective communication ops renamed with grid terminology
OLD_API: mlir::mesh::CollectiveCommunicationOpBase
NEW_API: mlir::shard::CollectiveCommunicationOpBase
GREP_PATTERNS: meshAxes, gridAxes, MeshOp, GridOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ShardingInterface method spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
OLD_API: mlir::mesh::spmdizeFullyReplicatedOperation
NEW_API: mlir::shard::partitionFullyReplicatedOperation
GREP_PATTERNS: spmdizeFullyReplicatedOperation, spmdizedOperands, partitionFullyReplicatedOperation, partitionedOperands
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ShardingInterface method spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
OLD_API: mlir::mesh::spmdizeTriviallyShardableOperation
NEW_API: mlir::shard::partitionTriviallyShardableOperation
GREP_PATTERNS: spmdizeTriviallyShardableOperation, partitionTriviallyShardableOperation
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect header paths moved from mlir/Dialect/Mesh to mlir/Dialect/Shard
OLD_API: mlir/Dialect/Mesh/IR/MeshOps.h
NEW_API: mlir/Dialect/Shard/IR/ShardOps.h
GREP_PATTERNS: Dialect/Mesh, Dialect/Shard, MeshOps.h, ShardOps.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshToMPI conversion pass renamed to ShardToMPI
OLD_API: mlir::mesh::ConvertMeshToMPIPass
NEW_API: mlir::shard::ConvertShardToMPIPass
GREP_PATTERNS: ConvertMeshToMPI, ConvertShardToMPI, convert-mesh-to-mpi, convert-shard-to-mpi
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh sharding interface implementation header moved and renamed
OLD_API: mlir/Dialect/Mesh/Transforms/ShardingInterfaceImpl.h
NEW_API: mlir/Dialect/Shard/Transforms/ShardingInterfaceImpl.h
GREP_PATTERNS: MeshShardingInterfaceImpl, ShardShardingInterfaceImpl, registerMeshShardingInterfaceExternalModels
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh spmdization transforms renamed to partition transforms
OLD_API: mlir/Dialect/Mesh/Transforms/Spmdization.h
NEW_API: mlir/Dialect/Shard/Transforms/Partition.h
GREP_PATTERNS: Spmdization.h, Partition.h, spmdize, partition
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: getMeshAxisAssignmentForLoopIterators renamed to getGridAxisAssignmentForLoopIterators
OLD_API: mlir::mesh::getMeshAxisAssignmentForLoopIterators
NEW_API: mlir::shard::getGridAxisAssignmentForLoopIterators
GREP_PATTERNS: getMeshAxisAssignmentForLoopIterators, getGridAxisAssignmentForLoopIterators, meshAxisAssignmentForLoopIterators
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: getReductionMeshAxes renamed to getReductionGridAxes
OLD_API: mlir::mesh::getReductionMeshAxes
NEW_API: mlir::shard::getReductionGridAxes
GREP_PATTERNS: getReductionMeshAxes, getReductionGridAxes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg sharding interface implementation header renamed
OLD_API: mlir/Dialect/Linalg/Transforms/MeshShardingInterfaceImpl.h
NEW_API: mlir/Dialect/Linalg/Transforms/ShardShardingInterfaceImpl.h
GREP_PATTERNS: MeshShardingInterfaceImpl, ShardShardingInterfaceImpl, registerMeshShardingInterfaceExternalModels, registerShardingInterfaceExternalModels
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New XeVM dialect added to LLVMIR
OLD_API: N/A
NEW_API: mlir::xevm::XeVMDialect
GREP_PATTERNS: XeVMDialect, XeVMOps.td, xevm, XeVMToLLVM
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New XeVMToLLVM conversion pass added
OLD_API: N/A
NEW_API: mlir::ConvertXeVMToLLVMPass
GREP_PATTERNS: ConvertXeVMToLLVM, XeVMToLLVM, convert-xevm-to-llvm
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ComplexToROCDLLibraryCalls conversion pass added
OLD_API: N/A
NEW_API: mlir::ConvertComplexToROCDLLibraryCallsPass
GREP_PATTERNS: ComplexToROCDLLibraryCalls, populateComplexToROCDLLibraryCallsConversionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV TensorArmType added to support ARM tensor operations
OLD_API: N/A
NEW_API: mlir::spirv::TensorArmType
GREP_PATTERNS: TensorArmType, TensorArmTypeStorage, spirv.arm.tensor
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV struct decorations API changed to support StructDecorationInfo
OLD_API: mlir::spirv::StructType constructor with memberDecorations only
NEW_API: mlir::spirv::StructType constructor with memberDecorations and structDecorations
GREP_PATTERNS: StructDecorationInfo, structDecorations, hasDecoration, getStructDecorations
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV MemberDecorationInfo API refactored to remove hasValue field
OLD_API: mlir::spirv::MemberDecorationInfo with hasValue field
NEW_API: mlir::spirv::MemberDecorationInfo with hasValue() method
GREP_PATTERNS: MemberDecorationInfo, hasValue, decorationValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM special register ops split into pure and rangeable variants
OLD_API: mlir::NVVM::NVVM_SpecialRegisterOp
NEW_API: mlir::NVVM::NVVM_PureSpecialRegisterOp, mlir::NVVM::NVVM_SpecialRegisterOp
GREP_PATTERNS: NVVM_SpecialRegisterOp, NVVM_PureSpecialRegisterOp, NVVM_SpecialRangeableRegisterOp, NVVM_PureSpecialRangeableRegisterOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM module-level assembly attribute added
OLD_API: N/A
NEW_API: llvm.module_asm attribute
GREP_PATTERNS: llvm.module_asm, getModuleLevelAsmAttrName, module_asm
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IFunc operation added with resolver support
OLD_API: N/A
NEW_API: mlir::LLVM::IFuncOp
GREP_PATTERNS: IFuncOp, getIFunc, resolver, i_func_type
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM op creation pattern changed from builder.create to Op::create
OLD_API: rewriter.create<LLVM::AddOp>(loc, lhs, rhs)
NEW_API: LLVM::AddOp::create(rewriter, loc, lhs, rhs)
GREP_PATTERNS: builder.create<LLVM, LLVM::.*::create, $_builder.create
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic ops now use arg_attrs and res_attrs instead of op_bundle_tags
OLD_API: OptionalAttr<ArrayAttr>:$op_bundle_tags
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: op_bundle_tags, arg_attrs, res_attrs, DictArrayAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform dialect TuneExtension added
OLD_API: N/A
NEW_API: mlir::transform::TuneExtension
GREP_PATTERNS: TuneExtension, TuneExtensionOps, registerTuneExtension
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU transform ops blockDims parameter renamed to blockSizes
OLD_API: scf::ForallOp forallOp, ArrayRef<int64_t> blockDims
NEW_API: scf::ForallOp forallOp, ArrayRef<int64_t> blockSizes
GREP_PATTERNS: blockDims, blockSizes, availableMappingSizes, activeMappingSizes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU id builder API extended with predicate ops and lane id support
OLD_API: mlir::gpu::GpuBlockIdBuilder, mlir::gpu::GpuThreadIdBuilder
NEW_API: mlir::gpu::GpuBlockIdBuilder, mlir::gpu::GpuThreadIdBuilder, mlir::gpu::GpuLaneIdBuilder
GREP_PATTERNS: GpuBlockIdBuilder, GpuThreadIdBuilder, GpuLaneIdBuilder, predicateOps, warpSize
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg vectorization options extended with new flags
OLD_API: vectorizeNDExtract, flatten1DDepthwiseConv parameters
NEW_API: vectorizeNDExtract, flatten1DDepthwiseConv, assumeDynamicDimsMatchVecSizes, createNamedContraction parameters
GREP_PATTERNS: vectorizeNDExtract, assumeDynamicDimsMatchVecSizes, createNamedContraction
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg dropUnitDims function signature changed
OLD_API: N/A
NEW_API: FailureOr<DropUnitDimsResult> dropUnitDims(RewriterBase &rewriter, IndexingMapOpInterface op, bool useOriginalSubviewSize, ...)
GREP_PATTERNS: dropUnitDims, DropUnitDimsResult, useOriginalSubviewSize
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg fold into pack/unpack patterns API changed
OLD_API: void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns)
NEW_API: void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns, ControlFoldIntoPackUnpackFn controlFn)
GREP_PATTERNS: populateFoldIntoPackAndUnpackPatterns, ControlFoldIntoPackUnpackFn
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg contraction to Neon patterns function renamed
OLD_API: populateLowerContractionToNeonI8MMPatternPatterns
NEW_API: populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns
GREP_PATTERNS: populateLowerContractionToNeonI8MMPatternPatterns, populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE contraction patterns function renamed
OLD_API: populateLowerContractionToSVEI8MMPatternPatterns
NEW_API: populateLowerContractionToSVEI8MMPatterns, populateLowerContractionToSVEBFMMLAPatterns
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, populateLowerContractionToSVEI8MMPatterns, populateLowerContractionToSVEBFMMLAPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon contraction patterns function renamed
OLD_API: populateLowerContractionToNeonI8MMPatternPatterns
NEW_API: populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns
GREP_PATTERNS: populateLowerContractionToNeonI8MMPatternPatterns, populateLowerContractionToNeonI8MMPatterns, populateLowerContractionToNeonBFMMLAPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization BaseMemRefType renamed to BufferLikeType
OLD_API: FailureOr<BaseMemRefType> getBufferType(...)
NEW_API: FailureOr<BufferLikeType> getBufferType(...)
GREP_PATTERNS: BaseMemRefType, BufferLikeType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization module operations now accept Operation* instead of ModuleOp
OLD_API: analyzeModuleOp(ModuleOp moduleOp, ...)
NEW_API: analyzeModuleOp(Operation *moduleOp, ...)
GREP_PATTERNS: analyzeModuleOp, bufferizeModuleOp, removeBufferizationAttributesInModule, ModuleOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine MemRefAccess constructor changed parameter name
OLD_API: explicit MemRefAccess(Operation *opInst)
NEW_API: explicit MemRefAccess(Operation *memOp)
GREP_PATTERNS: MemRefAccess, opInst, memOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine MemRefAccess added bool conversion operator
OLD_API: N/A
NEW_API: explicit operator bool() const { return !!memref; }
GREP_PATTERNS: MemRefAccess, operator bool
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine DMA operations added create factory methods
OLD_API: N/A
NEW_API: AffineDmaStartOp::create(...), AffineDmaWaitOp::create(...)
GREP_PATTERNS: AffineDmaStartOp::create, AffineDmaWaitOp::create
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine getTileableBands function removed
OLD_API: void getTileableBands(func::FuncOp f, std::vector<SmallVector<AffineForOp, 6>> *bands)
NEW_API: N/A
GREP_PATTERNS: getTileableBands
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith constant operations added create factory methods
OLD_API: N/A
NEW_API: ConstantIntOp::create(...), ConstantFloatOp::create(...), ConstantIndexOp::create(...)
GREP_PATTERNS: ConstantIntOp::create, ConstantFloatOp::create, ConstantIndexOp::create, getZeroConstant
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith getZeroConstant utility function added
OLD_API: N/A
NEW_API: Value getZeroConstant(OpBuilder &builder, Location loc, Type type)
GREP_PATTERNS: getZeroConstant
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC func patterns API changed
OLD_API: void populateFuncPatterns(RewritePatternSet &patterns, StringRef namedAttribute)
NEW_API: void populateFuncPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFuncPatterns, namedAttribute
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector transfer ops alignment attribute added
OLD_API: DefaultValuedOptionalAttr<BoolAttr, "false">:$nontemporal
NEW_API: DefaultValuedOptionalAttr<BoolAttr, "false">:$nontemporal, ConfinedAttr<OptionalAttr<I64Attr>, [IntPositive]>:$alignment
GREP_PATTERNS: nontemporal, alignment, ConfinedAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector transfer collapse inner most contiguous dims patterns renamed
OLD_API: populateVectorTransferCollapseInnerMostContiguousDimsPatterns
NEW_API: populateDropInnerMostUnitDimsXferOpPatterns
GREP_PATTERNS: populateVectorTransferCollapseInnerMostContiguousDimsPatterns, populateDropInnerMostUnitDimsXferOpPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector utils scalable dims parameter added
OLD_API: bool useInBoundsInsteadOfMasking = false
NEW_API: bool useInBoundsInsteadOfMasking = false, ArrayRef<bool> scalableDims = {}
GREP_PATTERNS: useInBoundsInsteadOfMasking, scalableDims
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector lowering patterns extended with new functions
OLD_API: N/A
NEW_API: populateVectorToFromElementsToShuffleTreePatterns, populateVectorContractToMatrixMultiply, populateVectorTransposeToFlatTranspose
GREP_PATTERNS: populateVectorToFromElementsToShuffleTreePatterns, populateVectorContractToMatrixMultiply, populateVectorTransposeToFlatTranspose
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa conversion utils op creation pattern changed
OLD_API: auto op = builder.create<TosaOp>(resultTy, args...)
NEW_API: auto op = TosaOp::create(builder, resultTy, args...)
GREP_PATTERNS: builder.create<Tosa, TosaOp::create
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa quant utils const op creation pattern changed
OLD_API: auto const_op = builder.create<tosa::ConstOp>(loc, const_type, const_attr)
NEW_API: auto const_op = tosa::ConstOp::create(builder, loc, const_type, const_attr)
GREP_PATTERNS: builder.create<tosa::ConstOp, tosa::ConstOp::create
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU tensor desc type API refactored
OLD_API: getEncodingAsBlockTensorDescAttr(), getEncodingAsScatterTensorDescAttr()
NEW_API: getEncodingOfType<BlockTensorDescAttr>(), getEncodingOfType<ScatterTensorDescAttr>()
GREP_PATTERNS: getEncodingAsBlockTensorDescAttr, getEncodingAsScatterTensorDescAttr, getEncodingOfType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU chunk size accessor renamed
OLD_API: int getChunkSize()
NEW_API: int getChunkSizeAsInt()
GREP_PATTERNS: getChunkSize, getChunkSizeAsInt
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU load/store/prefetch ops extended with const_offsets and alignment
OLD_API: Optional<XeGPU_OffsetType>:$offsets
NEW_API: Optional<XeGPU_OffsetType>:$offsets, OptionalAttr<DenseI64ArrayAttr>:$const_offsets, OptionalAttr<I64Attr>:$chunk_size
GREP_PATTERNS: const_offsets, chunk_size, XeGPU_OffsetType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU utils removeLayoutAttr functions added
OLD_API: N/A
NEW_API: void removeLayoutAttr(const T &operandOrResult), void removeLayoutAttrs(Operation *op)
GREP_PATTERNS: removeLayoutAttr, removeLayoutAttrs
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef load/store ops alignment attribute added
OLD_API: DefaultValuedOptionalAttr<BoolAttr, "false">:$nontemporal
NEW_API: DefaultValuedOptionalAttr<BoolAttr, "false">:$nontemporal, ConfinedAttr<OptionalAttr<I64Attr>, [IntPositive]>:$alignment
GREP_PATTERNS: nontemporal, alignment, ConfinedAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef reify result shapes pass added
OLD_API: N/A
NEW_API: ReifyResultShapesPass
GREP_PATTERNS: ReifyResultShapesPass, reify-result-shapes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef utils resolve source indices functions added
OLD_API: N/A
NEW_API: LogicalResult resolveSourceIndicesExpandShape(...), LogicalResult resolveSourceIndicesCollapseShape(...)
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC bind name attributes changed from string to variant
OLD_API: OptionalAttr<StrArrayAttr>:$bindName
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$bindIdName, OptionalAttr<StrArrayAttr>:$bindStrName
GREP_PATTERNS: bindName, bindIdName, bindStrName, getBindNameValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC loop op extended with nohost and implicit attributes
OLD_API: OptionalAttr<DeviceTypeArrayAttr>:$gang
NEW_API: UnitAttr:$nohost, UnitAttr:$implicit, OptionalAttr<DeviceTypeArrayAttr>:$gang
GREP_PATTERNS: nohost, implicit, gang
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP CanonicalLoopInfoType added
OLD_API: N/A
NEW_API: mlir::omp::CanonicalLoopInfoType
GREP_PATTERNS: CanonicalLoopInfoType, cli, getInductionVar
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP unroll construct added
OLD_API: N/A
NEW_API: mlir::omp::UnrollOp
GREP_PATTERNS: UnrollOp, unroll, unrollLoopHeuristic
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP atomic control attribute added
OLD_API: N/A
NEW_API: OptionalAttr<AtomicControlAttr>:$atomic_control
GREP_PATTERNS: atomic_control, AtomicControlAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP align and allocator clause skips added
OLD_API: N/A
NEW_API: OpenMP_AlignClauseSkip, OpenMP_AllocatorClauseSkip
GREP_PATTERNS: OpenMP_AlignClauseSkip, OpenMP_AllocatorClauseSkip, align, allocator
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP decodeCli utility function added
OLD_API: N/A
NEW_API: std::tuple<NewCliOp, OpOperand *, OpOperand *> decodeCli(mlir::Value cli)
GREP_PATTERNS: decodeCli
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP transform ops base class added
OLD_API: N/A
NEW_API: OpenMPTransform_Op
GREP_PATTERNS: OpenMPTransform_Op
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP clause operands header added
OLD_API: N/A
NEW_API: mlir/Dialect/OpenMP/OpenMPClauseOperands.h
GREP_PATTERNS: OpenMPClauseOperands.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP interfaces header reorganized
OLD_API: mlir/Dialect/OpenMP/OpenMPInterfaces.h includes LLVMIR
NEW_API: mlir/Dialect/OpenMP/OpenMPInterfaces.h includes OpenMPClauseOperands
GREP_PATTERNS: OpenMPInterfaces.h, OpenMPClauseOperands.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF execute_region no_inline attribute added
OLD_API: N/A
NEW_API: UnitAttr:$no_inline
GREP_PATTERNS: no_inline, execute_region
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF forall device mapping interface extended
OLD_API: N/A
NEW_API: SmallVector<DeviceMappingAttrInterface> getDeviceMappingAttrs(), FailureOr<DeviceMaskingAttrInterface> getDeviceMaskingAttr(), bool usesLinearMapping()
GREP_PATTERNS: getDeviceMappingAttrs, getDeviceMaskingAttr, usesLinearMapping
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV cooperative matrix ops alignment attribute added
OLD_API: OptionalAttr<SPIRV_MemoryAccessAttr>:$memory_operand
NEW_API: OptionalAttr<SPIRV_MemoryAccessAttr>:$memory_operand, OptionalAttr<I32Attr>:$alignment
GREP_PATTERNS: memory_operand, alignment
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV image ops image operands attribute added
OLD_API: N/A
NEW_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands
GREP_PATTERNS: image_operands, SPIRV_ImageOperandsAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV logical ops documentation updated
OLD_API: N/A
NEW_API: N/A
GREP_PATTERNS: SPIRV_LogicalOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV struct type decorations API extended
OLD_API: ArrayRef<MemberDecorationInfo> memberDecorations = {}
NEW_API: ArrayRef<MemberDecorationInfo> memberDecorations = {}, ArrayRef<StructDecorationInfo> structDecorations = {}
GREP_PATTERNS: structDecorations, StructDecorationInfo, hasDecoration, getStructDecorations
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV TensorArmType added for ARM tensor operations
OLD_API: N/A
NEW_API: mlir::spirv::TensorArmType
GREP_PATTERNS: TensorArmType, spirv.arm.tensor, ShapedTypeTraits
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV conversion emulateUnsupportedFloatTypes option added
OLD_API: N/A
NEW_API: bool emulateUnsupportedFloatTypes{true}
GREP_PATTERNS: emulateUnsupportedFloatTypes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg packed outer shape utility function added
OLD_API: N/A
NEW_API: SmallVector<int64_t> getPackedOuterShapeWithoutTransposition(OpTy packOrUnPack)
GREP_PATTERNS: getPackedOuterShapeWithoutTransposition
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg canFoldSliceOp utility function added
OLD_API: N/A
NEW_API: bool canFoldSliceOp(tensor::ExtractSliceOp sliceOp)
GREP_PATTERNS: canFoldSliceOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform ops matmul parameters changed
OLD_API: "ArrayRef<OpFoldResult>":$mixedMatmulPackedSizes, "ArrayRef<int64_t>":$matmulPaddededSizesNextMultipleOf
NEW_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$static_vector_sizes
GREP_PATTERNS: mixedMatmulPackedSizes, matmulPaddededSizesNextMultipleOf, static_vector_sizes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform ops vectorize options extended
OLD_API: OptionalAttr<UnitAttr>:$vectorize_nd_extract
NEW_API: OptionalAttr<UnitAttr>:$vectorize_nd_extract, OptionalAttr<UnitAttr>:$assume_dynamic_dims_match_vec_sizes, OptionalAttr<UnitAttr>:$create_named_contraction, DefaultValuedOptionalAttr<DenseBoolArrayAttr, "{}">:$scalable_sizes
GREP_PATTERNS: vectorize_nd_extract, assume_dynamic_dims_match_vec_sizes, create_named_contraction, scalable_sizes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU FatRawBufferCastOp properties changed to attributes
OLD_API: DefaultValuedProp<BoolProp, "true">:$boundsCheck, UnitProp:$resetOffset
NEW_API: DefaultValuedAttr<BoolAttr, "true">:$boundsCheck, UnitAttr:$resetOffset
GREP_PATTERNS: boundsCheck, resetOffset, DefaultValuedProp, UnitProp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU memory counter wait op added
OLD_API: N/A
NEW_API: mlir::amdgpu