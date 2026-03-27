# LLVM Changelog Analysis
**From:** 570885128351
**To:** bc773632355b

## Breaking Changes

- **[mlir]** Mesh dialect renamed to Shard dialect throughout MLIR
  - Old: `mlir::mesh::MeshOp`
  - New: `mlir::shard::GridOp`
  - Grep patterns: mesh::MeshOp, mesh::MeshSharding, MeshAxis, MeshAxesAttr
- **[mlir]** MeshSharding class renamed to Sharding in shard dialect
  - Old: `mlir::mesh::MeshSharding`
  - New: `mlir::shard::Sharding`
  - Grep patterns: MeshSharding, mesh::Sharding
- **[mlir]** MeshAxis type renamed to GridAxis in shard dialect
  - Old: `mlir::mesh::MeshAxis`
  - New: `mlir::shard::GridAxis`
  - Grep patterns: MeshAxis, GridAxis
- **[mlir]** MeshAxesAttr renamed to GridAxesAttr in shard dialect
  - Old: `mlir::mesh::MeshAxesAttr`
  - New: `mlir::shard::GridAxesAttr`
  - Grep patterns: MeshAxesAttr, GridAxesAttr
- **[mlir]** ShardingInterface getMeshSharding renamed to getSharding
  - Old: `ShardingInterface::getMeshSharding`
  - New: `ShardingInterface::getSharding`
  - Grep patterns: getMeshSharding, getSharding
- **[mlir]** spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
  - Old: `mlir::shard::spmdizeFullyReplicatedOperation`
  - New: `mlir::shard::partitionFullyReplicatedOperation`
  - Grep patterns: spmdizeFullyReplicatedOperation, partitionFullyReplicatedOperation
- **[mlir]** spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
  - Old: `mlir::shard::spmdizeTriviallyShardableOperation`
  - New: `mlir::shard::partitionTriviallyShardableOperation`
  - Grep patterns: spmdizeTriviallyShardableOperation, partitionTriviallyShardableOperation
- **[mlir]** spmdize function renamed to partition in shard dialect
  - Old: `mlir::shard::spmdize`
  - New: `mlir::shard::partition`
  - Grep patterns: spmdize, partition
- **[mlir]** ConvertMeshToMPIPass renamed to ConvertShardToMPIPass
  - Old: `mlir::mesh::ConvertMeshToMPIPass`
  - New: `mlir::shard::ConvertShardToMPIPass`
  - Grep patterns: ConvertMeshToMPI, ConvertShardToMPI
- **[mlir]** Mesh dialect header moved from mlir/Dialect/Mesh to mlir/Dialect/Shard
  - Old: `mlir/Dialect/Mesh/IR/MeshOps.h`
  - New: `mlir/Dialect/Shard/IR/ShardOps.h`
  - Grep patterns: Dialect/Mesh, Dialect/Shard
- **[mlir]** registerMeshShardingInterfaceExternalModels renamed to registerShardingInterfaceExternalModels
  - Old: `mlir::mesh::registerMeshShardingInterfaceExternalModels`
  - New: `mlir::shard::registerShardingInterfaceExternalModels`
  - Grep patterns: registerMeshShardingInterfaceExternalModels, registerShardingInterfaceExternalModels
- **[mlir]** Op creation pattern changed from builder.create<OpT> to OpT::create
  - Old: `builder.create<OpT>(loc, args)`
  - New: `OpT::create(builder, loc, args)`
  - Grep patterns: builder.create<, ::create(
- **[mlir]** ImplicitLocOpBuilder moved from separate header to IR/Builders.h
  - Old: `mlir/IR/ImplicitLocOpBuilder.h`
  - New: `mlir/IR/Builders.h`
  - Grep patterns: ImplicitLocOpBuilder.h, IR/Builders.h
- **[mlir]** WalkResult moved to separate header mlir/Support/WalkResult.h
  - Old: `mlir/IR/Visitors.h (WalkResult definition)`
  - New: `mlir/Support/WalkResult.h`
  - Grep patterns: WalkResult, Support/WalkResult.h
- **[mlir]** Linalg vectorize function signature changed to return FailureOr<VectorizationResult>
  - Old: `LogicalResult vectorize(RewriterBase &rewriter, Operation *op, ...)`
  - New: `FailureOr<VectorizationResult> vectorize(RewriterBase &rewriter, Operation *op, ...)`
  - Grep patterns: vectorize, VectorizationResult
- **[mlir]** Linalg populateWinogradConv2DPatterns signature changed
  - Old: `void populateWinogradConv2DPatterns(RewritePatternSet &patterns, int64_t m, int64_t r)`
  - New: `void populateWinogradConv2DPatterns(RewritePatternSet &patterns, WinogradConv2DFmr fmr)`
  - Grep patterns: populateWinogradConv2DPatterns, WinogradConv2DFmr
- **[mlir]** SCF tileAndFuseConsumerOfSlice renamed to tileAndFuseConsumerOfSlices
  - Old: `tileAndFuseConsumerOfSlice(RewriterBase &rewriter, Operation *candidateSliceOp, MutableArrayRef<LoopLikeOpInterface> loops)`
  - New: `tileAndFuseConsumerOfSlices(RewriterBase &rewriter, ArrayRef<Operation *> candidateSlices, MutableArrayRef<LoopLikeOpInterface> loops)`
  - Grep patterns: tileAndFuseConsumerOfSlice, tileAndFuseConsumerOfSlices
- **[mlir]** SCF TilingInterface ReductionTilingStrategy moved to mlir::Interfaces
  - Old: `mlir::scf::ReductionTilingStrategy`
  - New: `mlir::ReductionTilingStrategy`
  - Grep patterns: scf::ReductionTilingStrategy, ReductionTilingStrategy
- **[mlir]** TilingInterface getIterationDomainTileFromOperandTile renamed to getIterationDomainTileFromOperandTiles
  - Old: `TilingInterface::getIterationDomainTileFromOperandTile`
  - New: `TilingInterface::getIterationDomainTileFromOperandTiles`
  - Grep patterns: getIterationDomainTileFromOperandTile, getIterationDomainTileFromOperandTiles
- **[mlir]** TilingInterface getTileableLoops signature changed to use SetVector<unsigned>
  - Old: `getTileableLoops(ArrayRef<int> reductionDim)`
  - New: `getTileableLoops(const SetVector<unsigned> &reductionDims)`
  - Grep patterns: getTileableLoops, SetVector<unsigned>
- **[mlir]** Tensor replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
  - Old: `replaceInsertSliceWithTiledConsumer(OpBuilder &builder, tensor::InsertSliceOp sliceOp, OpOperand *consumerOperand)`
  - New: `replaceInsertSlicesWithTiledConsumer(OpBuilder &builder, ArrayRef<tensor::InsertSliceOp> sliceOps, ArrayRef<OpOperand *> consumerOperands)`
  - Grep patterns: replaceInsertSliceWithTiledConsumer, replaceInsertSlicesWithTiledConsumer
- **[mlir]** Affine getTileableBands function removed
  - Old: `void getTileableBands(func::FuncOp f, std::vector<SmallVector<AffineForOp, 6>> *bands)`
  - New: `(removed - use alternative approach)`
  - Grep patterns: getTileableBands
- **[mlir]** Affine replaceAllMemRefUsesWith signature changed to use function_ref filter
  - Old: `replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands, Operation *domOpFilter, Operation *postDomOpFilter, bool allowNonDereferencingOps, bool replaceInDeallocOp)`
  - New: `replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands, llvm::function_ref<bool(Operation *)> userFilterFn, bool allowNonDereferencingOps, bool replaceInDeallocOp)`
  - Grep patterns: replaceAllMemRefUsesWith, userFilterFn
- **[mlir]** Arith ConstantIntOp build and create methods signature changed
  - Old: `static void build(OpBuilder &builder, OperationState &result, int64_t value, Type type)`
  - New: `static void build(OpBuilder &builder, OperationState &result, Type type, int64_t value)`
  - Grep patterns: ConstantIntOp::build, ConstantIntOp::create
- **[mlir]** Arith ConstantFloatOp build and create methods signature changed
  - Old: `static void build(OpBuilder &builder, OperationState &result, const APFloat &value, FloatType type)`
  - New: `static void build(OpBuilder &builder, OperationState &result, FloatType type, const APFloat &value)`
  - Grep patterns: ConstantFloatOp::build, ConstantFloatOp::create
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
  - Old: `void populateLowerContractionToSMMLAPatternPatterns(RewritePatternSet &patterns)`
  - New: `void populateLowerContractionToNeonI8MMPatterns(RewritePatternSet &patterns), void populateLowerContractionToNeonBFMMLAPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatterns
- **[mlir]** ArmSVE populateLowerContractionToSVEI8MMPatternPatterns renamed
  - Old: `void populateLowerContractionToSVEI8MMPatternPatterns(RewritePatternSet &patterns)`
  - New: `void populateLowerContractionToSVEI8MMPatterns(RewritePatternSet &patterns), void populateLowerContractionToSVEBFMMLAPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateLowerContractionToSVEI8MMPatternPatterns, populateLowerContractionToSVEI8MMPatterns
- **[mlir]** Bufferization BaseMemRefType renamed to BufferLikeType
  - Old: `FailureOr<BaseMemRefType> getBufferType(...)`
  - New: `FailureOr<BufferLikeType> getBufferType(...)`
  - Grep patterns: BaseMemRefType, BufferLikeType
- **[mlir]** Bufferization analyzeModuleOp and bufferizeModuleOp now take Operation* instead of ModuleOp
  - Old: `LogicalResult analyzeModuleOp(ModuleOp moduleOp, OneShotAnalysisState &state, ...)`
  - New: `LogicalResult analyzeModuleOp(Operation *moduleOp, OneShotAnalysisState &state, ...)`
  - Grep patterns: analyzeModuleOp, bufferizeModuleOp, removeBufferizationAttributesInModule
- **[mlir]** CommonFolders template parameters changed for result type flexibility
  - Old: `template<class AttrElementT, class ElementValueT = typename AttrElementT::ValueType, ...>`
  - New: `template<class AttrElementT, class ResultAttrElementT = AttrElementT, class ResultElementValueT = typename ResultAttrElementT::ValueType, ...>`
  - Grep patterns: constFoldBinaryOp, constFoldUnaryOp, CommonFolders
- **[mlir]** GPU transform ops blockDims parameter renamed to blockSizes
  - Old: `scf::ForallOp forallOp, ArrayRef<int64_t> blockDims`
  - New: `scf::ForallOp forallOp, ArrayRef<int64_t> blockSizes`
  - Grep patterns: blockDims, blockSizes
- **[mlir]** LLVM intrinsic ops lifetime base class operand count changed
  - Old: `class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [1], ...>`
  - New: `class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [0], ...>`
  - Grep patterns: LLVM_LifetimeBaseOp, LLVM_ZeroResultIntrOp
- **[mlir]** LLVM call op builder changed to use create factory method
  - Old: `auto op = $_builder.create<$_qualCppClassName>($_location, ...)`
  - New: `auto op = $_qualCppClassName::create($_builder, $_location, ...)`
  - Grep patterns: LLVM_CallOp, create factory
- **[mlir]** LLVM binary ops changed to use create factory method
  - Old: `auto op = $_builder.create<$_qualCppClassName>($_location, $lhs, $rhs)`
  - New: `auto op = $_qualCppClassName::create($_builder, $_location, $lhs, $rhs)`
  - Grep patterns: LLVM binary ops, create factory
- **[mlir]** NVVM ldmatrix and stmatrix ops changed to support element type
  - Old: `auto intId = getLdMatrixIntrinsicId($layout, $num)`
  - New: `auto intId = getLdMatrixIntrinsicId($layout, $num, $shape, $eltType)`
  - Grep patterns: getLdMatrixIntrinsicId, getStMatrixIntrinsicId, LdStMatrixEltType
- **[mlir]** SPIRV struct decoration info refactored
  - Old: `struct MemberDecorationInfo with hasValue field`
  - New: `struct MemberDecorationInfo without hasValue, struct StructDecorationInfo added`
  - Grep patterns: MemberDecorationInfo, StructDecorationInfo, hasValue
- **[mlir]** SPIRV structure ops builtin attribute renamed to built_in
  - Old: `OptionalAttr<StrAttr>:$builtin`
  - New: `OptionalAttr<StrAttr>:$built_in`
  - Grep patterns: builtin, built_in
- **[mlir]** Linalg populateFoldIntoPackAndUnpackPatterns signature changed
  - Old: `void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns)`
  - New: `void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns, ControlFoldIntoPackUnpackFn controlFn)`
  - Grep patterns: populateFoldIntoPackAndUnpackPatterns, ControlFoldIntoPackUnpackFn
- **[mlir]** Linalg LinalgBase.td block builder signature changed
  - Old: `void(ImplicitLocOpBuilder &b, Block &, ArrayRef<NamedAttribute>)`
  - New: `void(ImplicitLocOpBuilder &b, Block &, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)`
  - Grep patterns: block builder, emitError
- **[mlir]** Linalg structured ops block builder signature changed
  - Old: `Block &, ArrayRef<NamedAttribute>)>`
  - New: `Block &, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)>`
  - Grep patterns: structured ops, block builder
- **[mlir]** Linalg transform ops vectorize attributes changed
  - Old: `DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">: $vector_sizes`
  - New: `DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$static_vector_sizes, OptionalAttr<UnitAttr>:$assume_dynamic_dims_match_vec_sizes, OptionalAttr<UnitAttr>:$create_named_contraction, DefaultValuedOptionalAttr<DenseBoolArrayAttr, "{}">:$scalable_sizes`
  - Grep patterns: static_vector_sizes, assume_dynamic_dims_match_vec_sizes, create_named_contraction
- **[mlir]** OpenACC dialect refactored with variant bind name support
  - Old: `std::optional<llvm::StringRef> getBindNameValue()`
  - New: `std::optional<::std::variant<mlir::SymbolRefAttr, mlir::StringAttr>> getBindNameValue(mlir::acc::DeviceType deviceType)`
  - Grep patterns: getBindNameValue, bindIdName, bindStrName
- **[mlir]** OpenACC loop op attributes changed
  - Old: `OptionalAttr<StrArrayAttr>:$bindName, OptionalAttr<DeviceTypeArrayAttr>:$bindNameDeviceType`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$bindIdName, OptionalAttr<StrArrayAttr>:$bindStrName, OptionalAttr<DeviceTypeArrayAttr>:$bindIdNameDeviceType, OptionalAttr<DeviceTypeArrayAttr>:$bindStrNameDeviceType`
  - Grep patterns: bindIdName, bindStrName, bindIdName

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
SUMMARY: MeshSharding class renamed to Sharding in shard dialect
OLD_API: mlir::mesh::MeshSharding
NEW_API: mlir::shard::Sharding
GREP_PATTERNS: MeshSharding, mesh::Sharding
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshAxis type renamed to GridAxis in shard dialect
OLD_API: mlir::mesh::MeshAxis
NEW_API: mlir::shard::GridAxis
GREP_PATTERNS: MeshAxis, GridAxis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshAxesAttr renamed to GridAxesAttr in shard dialect
OLD_API: mlir::mesh::MeshAxesAttr
NEW_API: mlir::shard::GridAxesAttr
GREP_PATTERNS: MeshAxesAttr, GridAxesAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ShardingInterface getMeshSharding renamed to getSharding
OLD_API: ShardingInterface::getMeshSharding
NEW_API: ShardingInterface::getSharding
GREP_PATTERNS: getMeshSharding, getSharding
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
OLD_API: mlir::shard::spmdizeFullyReplicatedOperation
NEW_API: mlir::shard::partitionFullyReplicatedOperation
GREP_PATTERNS: spmdizeFullyReplicatedOperation, partitionFullyReplicatedOperation
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
OLD_API: mlir::shard::spmdizeTriviallyShardableOperation
NEW_API: mlir::shard::partitionTriviallyShardableOperation
GREP_PATTERNS: spmdizeTriviallyShardableOperation, partitionTriviallyShardableOperation
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: spmdize function renamed to partition in shard dialect
OLD_API: mlir::shard::spmdize
NEW_API: mlir::shard::partition
GREP_PATTERNS: spmdize, partition
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConvertMeshToMPIPass renamed to ConvertShardToMPIPass
OLD_API: mlir::mesh::ConvertMeshToMPIPass
NEW_API: mlir::shard::ConvertShardToMPIPass
GREP_PATTERNS: ConvertMeshToMPI, ConvertShardToMPI
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect header moved from mlir/Dialect/Mesh to mlir/Dialect/Shard
OLD_API: mlir/Dialect/Mesh/IR/MeshOps.h
NEW_API: mlir/Dialect/Shard/IR/ShardOps.h
GREP_PATTERNS: Dialect/Mesh, Dialect/Shard
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: registerMeshShardingInterfaceExternalModels renamed to registerShardingInterfaceExternalModels
OLD_API: mlir::mesh::registerMeshShardingInterfaceExternalModels
NEW_API: mlir::shard::registerShardingInterfaceExternalModels
GREP_PATTERNS: registerMeshShardingInterfaceExternalModels, registerShardingInterfaceExternalModels
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Op creation pattern changed from builder.create<OpT> to OpT::create
OLD_API: builder.create<OpT>(loc, args)
NEW_API: OpT::create(builder, loc, args)
GREP_PATTERNS: builder.create<, ::create(
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ImplicitLocOpBuilder moved from separate header to IR/Builders.h
OLD_API: mlir/IR/ImplicitLocOpBuilder.h
NEW_API: mlir/IR/Builders.h
GREP_PATTERNS: ImplicitLocOpBuilder.h, IR/Builders.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: WalkResult moved to separate header mlir/Support/WalkResult.h
OLD_API: mlir/IR/Visitors.h (WalkResult definition)
NEW_API: mlir/Support/WalkResult.h
GREP_PATTERNS: WalkResult, Support/WalkResult.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New XeVM dialect added for Intel Xe GPU support
OLD_API: (none - new dialect)
NEW_API: mlir::xevm::XeVMDialect
GREP_PATTERNS: XeVMDialect, xevm::
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New WasmSSA dialect added for WebAssembly SSA representation
OLD_API: (none - new dialect)
NEW_API: mlir::wasmssa::WasmSSADialect
GREP_PATTERNS: WasmSSADialect, wasmssa::
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New Shard dialect replaces Mesh dialect for distributed computing
OLD_API: mlir::mesh namespace
NEW_API: mlir::shard namespace
GREP_PATTERNS: namespace mesh, namespace shard
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New Transform TuneExtension added for tuning passes
OLD_API: (none - new extension)
NEW_API: mlir::transform::TuneExtension
GREP_PATTERNS: TuneExtension, TuneExtensionOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg vectorize function signature changed to return FailureOr<VectorizationResult>
OLD_API: LogicalResult vectorize(RewriterBase &rewriter, Operation *op, ...)
NEW_API: FailureOr<VectorizationResult> vectorize(RewriterBase &rewriter, Operation *op, ...)
GREP_PATTERNS: vectorize, VectorizationResult
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg dropUnitDims function added with new signature
OLD_API: (none - new function)
NEW_API: FailureOr<DropUnitDimsResult> dropUnitDims(RewriterBase &rewriter, IndexingMapOpInterface op, bool useOriginalSubviewSize, DroppedUnitDimsBuilder builder)
GREP_PATTERNS: dropUnitDims, DropUnitDimsResult
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg populateWinogradConv2DPatterns signature changed
OLD_API: void populateWinogradConv2DPatterns(RewritePatternSet &patterns, int64_t m, int64_t r)
NEW_API: void populateWinogradConv2DPatterns(RewritePatternSet &patterns, WinogradConv2DFmr fmr)
GREP_PATTERNS: populateWinogradConv2DPatterns, WinogradConv2DFmr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF tileAndFuseConsumerOfSlice renamed to tileAndFuseConsumerOfSlices
OLD_API: tileAndFuseConsumerOfSlice(RewriterBase &rewriter, Operation *candidateSliceOp, MutableArrayRef<LoopLikeOpInterface> loops)
NEW_API: tileAndFuseConsumerOfSlices(RewriterBase &rewriter, ArrayRef<Operation *> candidateSlices, MutableArrayRef<LoopLikeOpInterface> loops)
GREP_PATTERNS: tileAndFuseConsumerOfSlice, tileAndFuseConsumerOfSlices
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TilingInterface ReductionTilingStrategy moved to mlir::Interfaces
OLD_API: mlir::scf::ReductionTilingStrategy
NEW_API: mlir::ReductionTilingStrategy
GREP_PATTERNS: scf::ReductionTilingStrategy, ReductionTilingStrategy
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getIterationDomainTileFromOperandTile renamed to getIterationDomainTileFromOperandTiles
OLD_API: TilingInterface::getIterationDomainTileFromOperandTile
NEW_API: TilingInterface::getIterationDomainTileFromOperandTiles
GREP_PATTERNS: getIterationDomainTileFromOperandTile, getIterationDomainTileFromOperandTiles
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getTileableLoops signature changed to use SetVector<unsigned>
OLD_API: getTileableLoops(ArrayRef<int> reductionDim)
NEW_API: getTileableLoops(const SetVector<unsigned> &reductionDims)
GREP_PATTERNS: getTileableLoops, SetVector<unsigned>
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
OLD_API: replaceInsertSliceWithTiledConsumer(OpBuilder &builder, tensor::InsertSliceOp sliceOp, OpOperand *consumerOperand)
NEW_API: replaceInsertSlicesWithTiledConsumer(OpBuilder &builder, ArrayRef<tensor::InsertSliceOp> sliceOps, ArrayRef<OpOperand *> consumerOperands)
GREP_PATTERNS: replaceInsertSliceWithTiledConsumer, replaceInsertSlicesWithTiledConsumer
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine getTileableBands function removed
OLD_API: void getTileableBands(func::FuncOp f, std::vector<SmallVector<AffineForOp, 6>> *bands)
NEW_API: (removed - use alternative approach)
GREP_PATTERNS: getTileableBands
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New SimplifyAffineMinMaxPass added to affine dialect
OLD_API: (none - new pass)
NEW_API: mlir::affine::SimplifyAffineMinMaxPass
GREP_PATTERNS: SimplifyAffineMinMaxPass, simplifyAffineMinOp, simplifyAffineMaxOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine simplifyAffineMinOp and simplifyAffineMaxOp functions added
OLD_API: (none - new functions)
NEW_API: bool simplifyAffineMinOp(RewriterBase &rewriter, AffineMinOp op), bool simplifyAffineMaxOp(RewriterBase &rewriter, AffineMaxOp op)
GREP_PATTERNS: simplifyAffineMinOp, simplifyAffineMaxOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine replaceAllMemRefUsesWith signature changed to use function_ref filter
OLD_API: replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands, Operation *domOpFilter, Operation *postDomOpFilter, bool allowNonDereferencingOps, bool replaceInDeallocOp)
NEW_API: replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands, llvm::function_ref<bool(Operation *)> userFilterFn, bool allowNonDereferencingOps, bool replaceInDeallocOp)
GREP_PATTERNS: replaceAllMemRefUsesWith, userFilterFn
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantIntOp build and create methods signature changed
OLD_API: static void build(OpBuilder &builder, OperationState &result, int64_t value, Type type)
NEW_API: static void build(OpBuilder &builder, OperationState &result, Type type, int64_t value)
GREP_PATTERNS: ConstantIntOp::build, ConstantIntOp::create
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantFloatOp build and create methods signature changed
OLD_API: static void build(OpBuilder &builder, OperationState &result, const APFloat &value, FloatType type)
NEW_API: static void build(OpBuilder &builder, OperationState &result, FloatType type, const APFloat &value)
GREP_PATTERNS: ConstantFloatOp::build, ConstantFloatOp::create
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith getZeroConstant helper function added
OLD_API: (none - new function)
NEW_API: Value getZeroConstant(OpBuilder &builder, Location loc, Type type)
GREP_PATTERNS: getZeroConstant
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
OLD_API: void populateLowerContractionToSMMLAPatternPatterns(RewritePatternSet &patterns)
NEW_API: void populateLowerContractionToNeonI8MMPatterns(RewritePatternSet &patterns), void populateLowerContractionToNeonBFMMLAPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE populateLowerContractionToSVEI8MMPatternPatterns renamed
OLD_API: void populateLowerContractionToSVEI8MMPatternPatterns(RewritePatternSet &patterns)
NEW_API: void populateLowerContractionToSVEI8MMPatterns(RewritePatternSet &patterns), void populateLowerContractionToSVEBFMMLAPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, populateLowerContractionToSVEI8MMPatterns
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
SUMMARY: Bufferization analyzeModuleOp and bufferizeModuleOp now take Operation* instead of ModuleOp
OLD_API: LogicalResult analyzeModuleOp(ModuleOp moduleOp, OneShotAnalysisState &state, ...)
NEW_API: LogicalResult analyzeModuleOp(Operation *moduleOp, OneShotAnalysisState &state, ...)
GREP_PATTERNS: analyzeModuleOp, bufferizeModuleOp, removeBufferizationAttributesInModule
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CommonFolders template parameters changed for result type flexibility
OLD_API: template<class AttrElementT, class ElementValueT = typename AttrElementT::ValueType, ...>
NEW_API: template<class AttrElementT, class ResultAttrElementT = AttrElementT, class ResultElementValueT = typename ResultAttrElementT::ValueType, ...>
GREP_PATTERNS: constFoldBinaryOp, constFoldUnaryOp, CommonFolders
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC class operation added with new syntax
OLD_API: (none - new operation)
NEW_API: emitc.class @className { ... }
GREP_PATTERNS: emitc.class, EmitCClassOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC get_field operation added
OLD_API: (none - new operation)
NEW_API: emitc.get_field %instance, "fieldName"
GREP_PATTERNS: emitc.get_field, GetFieldOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC WrapFuncInClassPass added
OLD_API: (none - new pass)
NEW_API: mlir::emitc::WrapFuncInClassPass
GREP_PATTERNS: WrapFuncInClassPass, wrap-emitc-func-in-class
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func replaceFuncWithNewOrder and replaceCallOpWithNewOrder utilities added
OLD_API: (none - new utilities)
NEW_API: FailureOr<FuncOp> replaceFuncWithNewOrder(RewriterBase &rewriter, FuncOp funcOp, ArrayRef<unsigned> newArgsOrder, ArrayRef<unsigned> newResultsOrder)
GREP_PATTERNS: replaceFuncWithNewOrder, replaceCallOpWithNewOrder
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU transform ops blockDims parameter renamed to blockSizes
OLD_API: scf::ForallOp forallOp, ArrayRef<int64_t> blockDims
NEW_API: scf::ForallOp forallOp, ArrayRef<int64_t> blockSizes
GREP_PATTERNS: blockDims, blockSizes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU IdBuilder infrastructure refactored with new GpuLaneIdBuilder
OLD_API: GpuBlockIdBuilder, GpuThreadIdBuilder
NEW_API: GpuBlockIdBuilder, GpuThreadIdBuilder, GpuLaneIdBuilder
GREP_PATTERNS: GpuIdBuilder, GpuLaneIdBuilder, predicateOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect parentLLVMModule utility function added
OLD_API: (none - new function)
NEW_API: Operation *parentLLVMModule(Operation *op)
GREP_PATTERNS: parentLLVMModule
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect module-level asm attribute name accessor added
OLD_API: (none - new method)
NEW_API: static StringRef getModuleLevelAsmAttrName()
GREP_PATTERNS: getModuleLevelAsmAttrName, llvm.module_asm
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic ops lifetime base class operand count changed
OLD_API: class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [1], ...>
NEW_API: class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [0], ...>
GREP_PATTERNS: LLVM_LifetimeBaseOp, LLVM_ZeroResultIntrOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM call op builder changed to use create factory method
OLD_API: auto op = $_builder.create<$_qualCppClassName>($_location, ...)
NEW_API: auto op = $_qualCppClassName::create($_builder, $_location, ...)
GREP_PATTERNS: LLVM_CallOp, create factory
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM binary ops changed to use create factory method
OLD_API: auto op = $_builder.create<$_qualCppClassName>($_location, $lhs, $rhs)
NEW_API: auto op = $_qualCppClassName::create($_builder, $_location, $lhs, $rhs)
GREP_PATTERNS: LLVM binary ops, create factory
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IFuncOp added for indirect function support
OLD_API: (none - new operation)
NEW_API: mlir::LLVM::IFuncOp
GREP_PATTERNS: IFuncOp, getIFunc
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM special register ops refactored with new class hierarchy
OLD_API: class NVVM_SpecialRegisterOp, class NVVM_SpecialRangeableRegisterOp
NEW_API: class NVVM_PureSpecialRegisterOp, class NVVM_SpecialRegisterOp, class NVVM_PureSpecialRangeableRegisterOp
GREP_PATTERNS: NVVM_SpecialRegisterOp, NVVM_PureSpecialRegisterOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM ldmatrix and stmatrix ops changed to support element type
OLD_API: auto intId = getLdMatrixIntrinsicId($layout, $num)
NEW_API: auto intId = getLdMatrixIntrinsicId($layout, $num, $shape, $eltType)
GREP_PATTERNS: getLdMatrixIntrinsicId, getStMatrixIntrinsicId, LdStMatrixEltType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL ops added requiresArgAndResultAttrs parameter
OLD_API: int requiresAccessGroup = 0, int requiresAliasAnalysis = 0, list<int> immArgPositions = []
NEW_API: int requiresAccessGroup = 0, int requiresAliasAnalysis = 0, int requiresArgAndResultAttrs = 0, list<int> immArgPositions = []
GREP_PATTERNS: requiresArgAndResultAttrs, ROCDL_ConcretePair
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV struct decoration info refactored
OLD_API: struct MemberDecorationInfo with hasValue field
NEW_API: struct MemberDecorationInfo without hasValue, struct StructDecorationInfo added
GREP_PATTERNS: MemberDecorationInfo, StructDecorationInfo, hasValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV TensorArmType added for ARM tensor support
OLD_API: (none - new type)
NEW_API: mlir::spirv::TensorArmType
GREP_PATTERNS: TensorArmType, spirv.arm.tensor
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV cooperative matrix ops alignment attribute added
OLD_API: OptionalAttr<SPIRV_MemoryAccessAttr>:$memory_operand
NEW_API: OptionalAttr<SPIRV_MemoryAccessAttr>:$memory_operand, OptionalAttr<I32Attr>:$alignment
GREP_PATTERNS: cooperative matrix, alignment
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV image ops image_operands attribute added
OLD_API: (none - attribute added)
NEW_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands
GREP_PATTERNS: image_operands, SPIRV_ImageOperandsAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV structure ops builtin attribute renamed to built_in
OLD_API: OptionalAttr<StrAttr>:$builtin
NEW_API: OptionalAttr<StrAttr>:$built_in
GREP_PATTERNS: builtin, built_in
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV conversion emulateUnsupportedFloatTypes option added
OLD_API: (none - new option)
NEW_API: bool emulateUnsupportedFloatTypes{true}
GREP_PATTERNS: emulateUnsupportedFloatTypes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg IndexingMapOpInterface added
OLD_API: (none - new interface)
NEW_API: mlir::IndexingMapOpInterface
GREP_PATTERNS: IndexingMapOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg MatmulTransposeAOp and MatmulTransposeBOp added
OLD_API: (none - new operations)
NEW_API: mlir::linalg::MatmulTransposeAOp, mlir::linalg::MatmulTransposeBOp
GREP_PATTERNS: MatmulTransposeAOp, MatmulTransposeBOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg BatchMatmulTransposeAOp and BatchMatmulTransposeBOp added
OLD_API: (none - new operations)
NEW_API: mlir::linalg::BatchMatmulTransposeAOp, mlir::linalg::BatchMatmulTransposeBOp
GREP_PATTERNS: BatchMatmulTransposeAOp, BatchMatmulTransposeBOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgMorphOpsPass added
OLD_API: (none - new pass)
NEW_API: mlir::linalg::LinalgMorphOpsPass
GREP_PATTERNS: LinalgMorphOpsPass, linalg-morph-ops
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg populateLinalgNamedToElementwisePatterns added
OLD_API: (none - new function)
NEW_API: void populateLinalgNamedToElementwisePatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateLinalgNamedToElementwisePatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg vectorize function added assumeDynamicDimsMatchVecSizes and createNamedContraction parameters
OLD_API: FailureOr<VectorizationResult> vectorize(RewriterBase &rewriter, Operation *op, ArrayRef<int64_t> inputVectorSizes, ...)
NEW_API: FailureOr<VectorizationResult> vectorize(RewriterBase &rewriter, Operation *op, ArrayRef<int64_t> inputVectorSizes, ..., bool assumeDynamicDimsMatchVecSizes, bool createNamedContraction)
GREP_PATTERNS: assumeDynamicDimsMatchVecSizes, createNamedContraction
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg populateFoldIntoPackAndUnpackPatterns signature changed
OLD_API: void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns)
NEW_API: void populateFoldIntoPackAndUnpackPatterns(RewritePatternSet &patterns, ControlFoldIntoPackUnpackFn controlFn)
GREP_PATTERNS: populateFoldIntoPackAndUnpackPatterns, ControlFoldIntoPackUnpackFn
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgBase.td block builder signature changed
OLD_API: void(ImplicitLocOpBuilder &b, Block &, ArrayRef<NamedAttribute>)
NEW_API: void(ImplicitLocOpBuilder &b, Block &, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)
GREP_PATTERNS: block builder, emitError
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops block builder signature changed
OLD_API: Block &, ArrayRef<NamedAttribute>)>
NEW_API: Block &, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)>
GREP_PATTERNS: structured ops, block builder
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform ops vectorize attributes changed
OLD_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">: $vector_sizes
NEW_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$static_vector_sizes, OptionalAttr<UnitAttr>:$assume_dynamic_dims_match_vec_sizes, OptionalAttr<UnitAttr>:$create_named_contraction, DefaultValuedOptionalAttr<DenseBoolArrayAttr, "{}">:$scalable_sizes
GREP_PATTERNS: static_vector_sizes, assume_dynamic_dims_match_vec_sizes, create_named_contraction
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef ReifyResultShapesPass added
OLD_API: (none - new pass)
NEW_API: mlir::memref::ReifyResultShapesPass
GREP_PATTERNS: ReifyResultShapesPass, reify-result-shapes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef resolveSourceIndicesExpandShape and resolveSourceIndicesCollapseShape utilities added
OLD_API: (none - new utilities)
NEW_API: LogicalResult resolveSourceIndicesExpandShape(...), LogicalResult resolveSourceIndicesCollapseShape(...)
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef load/store ops alignment attribute added
OLD_API: DefaultValuedOptionalAttr<BoolAttr, "false">:$nontemporal
NEW_API: DefaultValuedOptionalAttr<BoolAttr, "false">:$nontemporal, ConfinedAttr<OptionalAttr<I64Attr>, [IntPositive]>:$alignment
GREP_PATTERNS: alignment attribute, load/store ops
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MPI dialect SideEffectInterfaces include added
OLD_API: (none - include added)
NEW_API: #include "mlir/Interfaces/SideEffectInterfaces.h"
GREP_PATTERNS: MPI dialect, SideEffectInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect refactored with variant bind name support
OLD_API: std::optional<llvm::StringRef> getBindNameValue()
NEW_API: std::optional<::std::variant<mlir::SymbolRefAttr, mlir::StringAttr>> getBindNameValue(mlir::acc::DeviceType deviceType)
GREP_PATTERNS: getBindNameValue, bindIdName, bindStrName
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC loop op attributes changed
OLD_API: OptionalAttr<StrArrayAttr>:$bindName, OptionalAttr<DeviceTypeArrayAttr>:$bindNameDeviceType
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$bindIdName, OptionalAttr<StrArrayAttr>:$bindStrName, OptionalAttr<DeviceTypeArrayAttr>:$bindIdNameDeviceType, OptionalAttr<DeviceTypeArrayAttr>:$bindStrNameDeviceType
GREP_PATTERNS: bindIdName, bindStrName, bindIdName