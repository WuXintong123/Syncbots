# LLVM Changelog Analysis
**From:** d9190f814166
**To:** e76780b9da76

## Breaking Changes

- **[mlir]** Mesh dialect renamed to Shard dialect throughout MLIR
  - Old: `mlir::mesh::`
  - New: `mlir::shard::`
  - Grep patterns: mesh::, MeshOp, MeshAxis, MeshAxesAttr, MeshSharding
- **[mlir]** MeshSharding class renamed to Sharding in shard dialect
  - Old: `mlir::mesh::MeshSharding`
  - New: `mlir::shard::Sharding`
  - Grep patterns: MeshSharding, mesh::MeshSharding
- **[mlir]** MeshAxis type renamed to GridAxis in shard dialect
  - Old: `mlir::mesh::MeshAxis`
  - New: `mlir::shard::GridAxis`
  - Grep patterns: MeshAxis, GridAxis
- **[mlir]** MeshAxesAttr renamed to GridAxesAttr in shard dialect
  - Old: `mlir::mesh::MeshAxesAttr`
  - New: `mlir::shard::GridAxesAttr`
  - Grep patterns: MeshAxesAttr, GridAxesAttr
- **[mlir]** MeshOp renamed to GridOp in shard dialect
  - Old: `mlir::mesh::MeshOp`
  - New: `mlir::shard::GridOp`
  - Grep patterns: MeshOp, GridOp
- **[mlir]** ShardingInterface getMeshSharding methods renamed to getSharding
  - Old: `getMeshSharding`
  - New: `getSharding`
  - Grep patterns: getMeshSharding, getSharding
- **[mlir]** spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
  - Old: `spmdizeFullyReplicatedOperation`
  - New: `partitionFullyReplicatedOperation`
  - Grep patterns: spmdizeFullyReplicatedOperation, partitionFullyReplicatedOperation
- **[mlir]** spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
  - Old: `spmdizeTriviallyShardableOperation`
  - New: `partitionTriviallyShardableOperation`
  - Grep patterns: spmdizeTriviallyShardableOperation, partitionTriviallyShardableOperation
- **[mlir]** spmdize function renamed to partition in ShardingInterfaceImpl
  - Old: `spmdize`
  - New: `partition`
  - Grep patterns: spmdize, partition
- **[mlir]** Mesh dialect header paths changed to Shard dialect paths
  - Old: `mlir/Dialect/Mesh/IR/MeshOps.h`
  - New: `mlir/Dialect/Shard/IR/ShardOps.h`
  - Grep patterns: Dialect/Mesh, Dialect/Shard
- **[mlir]** ConvertMeshToMPIPass renamed to ConvertShardToMPIPass
  - Old: `ConvertMeshToMPIPass`
  - New: `ConvertShardToMPIPass`
  - Grep patterns: ConvertMeshToMPIPass, ConvertShardToMPIPass
- **[mlir]** Mesh to MPI conversion header path changed
  - Old: `mlir/Conversion/MeshToMPI/MeshToMPI.h`
  - New: `mlir/Conversion/ShardToMPI/ShardToMPI.h`
  - Grep patterns: MeshToMPI, ShardToMPI
- **[mlir]** registerMeshShardingInterfaceExternalModels renamed to registerShardingInterfaceExternalModels
  - Old: `registerMeshShardingInterfaceExternalModels`
  - New: `registerShardingInterfaceExternalModels`
  - Grep patterns: registerMeshShardingInterfaceExternalModels, registerShardingInterfaceExternalModels
- **[mlir]** Op creation pattern changed from builder.create<OpT> to OpT::create
  - Old: `rewriter.create<OpTy>(location, args...)`
  - New: `OpTy::create(rewriter, location, args...)`
  - Grep patterns: create<, ::create
- **[mlir]** OpBuilder create method signature changed to static factory method
  - Old: `builder.create<SomeOp>(loc, args...)`
  - New: `SomeOp::create(builder, loc, args...)`
  - Grep patterns: builder.create, ::create
- **[mlir]** LLVM dialect removed direct LLVM IR header includes
  - Old: `#include "llvm/IR/DerivedTypes.h" in LLVMDialect.h`
  - New: `Use parentLLVMModule helper function instead`
  - Grep patterns: llvm/IR/DerivedTypes.h, llvm/IR/InstrTypes.h, llvm/IR/LLVMContext.h
- **[mlir]** Affine dialect getTileableBands function removed
  - Old: `getTileableBands(func::FuncOp f, std::vector<SmallVector<AffineForOp, 6>> *bands)`
  - New: `Function removed; use alternative tiling utilities`
  - Grep patterns: getTileableBands
- **[mlir]** EmitC populateFuncPatterns signature changed
  - Old: `populateFuncPatterns(RewritePatternSet &patterns, StringRef namedAttribute)`
  - New: `populateFuncPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateFuncPatterns
- **[mlir]** ArmNeon pattern function name corrected
  - Old: `populateLowerContractionToNeonI8MMPatternPatterns`
  - New: `populateLowerContractionToNeonI8MMPatterns`
  - Grep patterns: populateLowerContractionToNeonI8MMPatternPatterns, populateLowerContractionToNeonI8MMPatterns
- **[mlir]** ArmSVE pattern function name corrected
  - Old: `populateLowerContractionToSVEI8MMPatternPatterns`
  - New: `populateLowerContractionToSVEI8MMPatterns`
  - Grep patterns: populateLowerContractionToSVEI8MMPatternPatterns, populateLowerContractionToSVEI8MMPatterns
- **[mlir]** Linalg dropUnitDims function signature changed
  - Old: `dropUnitDims returns void or different type`
  - New: `dropUnitDims returns FailureOr<DropUnitDimsResult>`
  - Grep patterns: dropUnitDims, DropUnitDimsResult
- **[mlir]** LLVM SelectOp create method changed
  - Old: `builder.create<LLVM::SelectOp>(...)`
  - New: `LLVM::SelectOp::create(builder, ...)`
  - Grep patterns: LLVM::SelectOp::create
- **[mlir]** Linalg vectorize transform op attributes expanded
  - Old: `static_vector_sizes, vectorize_nd_extract, scalable_sizes`
  - New: `Added assume_dynamic_dims_match_vec_sizes, create_named_contraction`
  - Grep patterns: static_vector_sizes, assume_dynamic_dims_match_vec_sizes, create_named_contraction
- **[mlir]** OpenACC bindName attributes changed to variant type
  - Old: `OptionalAttr<StrArrayAttr>:$bindName`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$bindIdName, OptionalAttr<StrArrayAttr>:$bindStrName`
  - Grep patterns: bindName, bindIdName, bindStrName
- **[mlir]** OpenACC getBindNameValue return type changed
  - Old: `std::optional<llvm::StringRef> getBindNameValue()`
  - New: `std::optional<std::variant<mlir::SymbolRefAttr, mlir::StringAttr>> getBindNameValue(DeviceType)`
  - Grep patterns: getBindNameValue
- **[mlir]** SPIRV MemberDecorationInfo constructor and operators changed
  - Old: `MemberDecorationInfo(uint32_t index, uint32_t hasValue, Decoration decoration, Attribute decorationValue)`
  - New: `MemberDecorationInfo(uint32_t index, Decoration decoration, Attribute decorationValue)`
  - Grep patterns: MemberDecorationInfo, hasValue
- **[mlir]** SPIRV MemberDecorationInfo comparison operators changed to friend functions
  - Old: `bool operator==(const MemberDecorationInfo &other) const`
  - New: `friend bool operator==(const MemberDecorationInfo &lhs, const MemberDecorationInfo &rhs)`
  - Grep patterns: operator==, operator<
- **[mlir]** XeGPU tensor encoding accessor changed
  - Old: `getEncodingAsBlockTensorDescAttr(), getEncodingAsScatterTensorDescAttr()`
  - New: `getEncodingOfType<T>() template method`
  - Grep patterns: getEncodingAsBlockTensorDescAttr, getEncodingAsScatterTensorDescAttr, getEncodingOfType
- **[mlir]** AMDGPU FatRawBufferCastOp changed from Property to Attr
  - Old: `DefaultValuedProp<BoolProp, "true">:$boundsCheck, UnitProp:$resetOffset`
  - New: `DefaultValuedAttr<BoolAttr, "true">:$boundsCheck, UnitAttr:$resetOffset`
  - Grep patterns: FatRawBufferCastOp, boundsCheck, resetOffset
- **[mlir]** Vector utility function signature extended with scalableDims parameter
  - Old: `vectorizeAnyLinalgOp(..., bool useInBoundsInsteadOfMasking = false)`
  - New: `vectorizeAnyLinalgOp(..., bool useInBoundsInsteadOfMasking = false, ArrayRef<bool> scalableDims = {})`
  - Grep patterns: vectorizeAnyLinalgOp, scalableDims
- **[mlir]** Tosa conversion pattern creation changed to static factory method
  - Old: `builder.create<TosaOp>(resultTy, args...)`
  - New: `TosaOp::create(builder, resultTy, args...)`
  - Grep patterns: TosaOp::create
- **[mlir]** Tosa ConstOp creation changed to static factory method
  - Old: `builder.create<tosa::ConstOp>(loc, const_type, const_attr)`
  - New: `tosa::ConstOp::create(builder, loc, const_type, const_attr)`
  - Grep patterns: tosa::ConstOp::create
- **[mlir]** VectorToLLVM matrix conversion patterns function removed
  - Old: `populateVectorToLLVMMatrixConversionPatterns`
  - New: `Function removed; use alternative conversion patterns`
  - Grep patterns: populateVectorToLLVMMatrixConversionPatterns
- **[mlir]** Bufferization rewriter.create changed to static factory method
  - Old: `rewriter.create<OpTy>(op->getLoc(), std::forward<Args>(args)...)`
  - New: `OpTy::create(rewriter, op->getLoc(), std::forward<Args>(args)...)`
  - Grep patterns: BufferizableOpInterface
- **[mlir]** OpBuilder create method changed to static factory method
  - Old: `create<OpTy>(location, std::forward<Args>(args)...)`
  - New: `OpTy::create(*this, location, std::forward<Args>(args)...)`
  - Grep patterns: OpBuilder
- **[mlir]** PatternRewriter create method changed to static factory method
  - Old: `create<OpTy>(op->getLoc(), std::forward<Args>(args)...)`
  - New: `OpTy::create(builder, op->getLoc(), std::forward<Args>(args)...)`
  - Grep patterns: PatternRewriter
- **[mlir]** ViewLikeInterface create method changed to static factory method
  - Old: `builder.create<OpType>(...)`
  - New: `OpType::create(rewriter, op.getLoc(), resultType, op.getSource(), ...)`
  - Grep patterns: ViewLikeInterface
- **[mlir]** OpPrintingFlags default parameter changed from std::nullopt to {}
  - Old: `void print(raw_ostream &os, OpPrintingFlags flags = std::nullopt)`
  - New: `void print(raw_ostream &os, OpPrintingFlags flags = {})`
  - Grep patterns: OpPrintingFlags, std::nullopt
- **[mlir]** Operation print method default parameter changed from std::nullopt to {}
  - Old: `void print(raw_ostream &os, const OpPrintingFlags &flags = std::nullopt)`
  - New: `void print(raw_ostream &os, const OpPrintingFlags &flags = {})`
  - Grep patterns: Operation::print, std::nullopt
- **[llvm]** DenseMapInfo getEmptyKey/getTombstoneKey changed from inline to constexpr
  - Old: `static inline T* getEmptyKey()`
  - New: `static constexpr T *getEmptyKey()`
  - Grep patterns: getEmptyKey, getTombstoneKey, constexpr
- **[llvm]** EquivalenceClasses insert changed to try_emplace
  - Old: `auto I = TheMapping.insert({Data, nullptr})`
  - New: `auto [I, Inserted] = TheMapping.try_emplace(Data)`
  - Grep patterns: EquivalenceClasses, try_emplace
- **[llvm]** STLForwardCompat transformOptional signature generalized
  - Old: `auto transformOptional(const std::optional<T> &O, const Function &F)`
  - New: `template<typename Optional, typename Function, typename Value = ...> transformOptional(Optional &&O, Function &&F)`
  - Grep patterns: transformOptional
- **[llvm]** DebugInfo findDbgDeclares and findDbgValues signatures changed
  - Old: `LLVM_ABI TinyPtrVector<DbgDeclareInst *> findDbgDeclares(Value *V)`
  - New: `findDbgUsers(Value *V, SmallVectorImpl<DbgVariableRecord *> &DbgVariableRecords)`
  - Grep patterns: findDbgDeclares, findDbgValues, findDbgUsers
- **[llvm]** DebugInfo VarRecord constructor changed
  - Old: `VarRecord(DbgVariableIntrinsic *DVI)`
  - New: `Constructor signature changed; uses DbgVariableRecord instead`
  - Grep patterns: VarRecord, DbgVariableIntrinsic
- **[llvm]** DebugInfoMetadata DbgVariableIntrinsic constructor removed
  - Old: `LLVM_ABI DebugVariable(const DbgVariableIntrinsic *DII)`
  - New: `Constructor removed; use DbgVariableRecord instead`
  - Grep patterns: DbgVariableIntrinsic, DebugVariable
- **[llvm]** CommandLine opt template extern declarations changed to LLVM_TEMPLATE_ABI
  - Old: `extern template class opt<unsigned>`
  - New: `extern template class LLVM_TEMPLATE_ABI opt<unsigned>`
  - Grep patterns: LLVM_TEMPLATE_ABI, extern template
- **[mlir]** Conversion Passes header changed from MeshToMPI to ShardToMPI
  - Old: `#include "mlir/Conversion/MeshToMPI/MeshToMPI.h"`
  - New: `#include "mlir/Conversion/ShardToMPI/ShardToMPI.h"`
  - Grep patterns: MeshToMPI, ShardToMPI
- **[mlir]** Conversion Passes.td pass name changed from convert-mesh-to-mpi to convert-shard-to-mpi
  - Old: `def ConvertMeshToMPIPass : Pass<"convert-mesh-to-mpi">`
  - New: `def ConvertShardToMPIPass : Pass<"convert-shard-to-mpi">`
  - Grep patterns: convert-mesh-to-mpi, convert-shard-to-mpi
- **[mlir]** LLVM dialect removed direct IR header dependencies
  - Old: `#include "llvm/IR/DerivedTypes.h", "llvm/IR/InstrTypes.h", etc.`
  - New: `Use parentLLVMModule(Operation *op) helper function`
  - Grep patterns: llvm/IR/, parentLLVMModule
- **[mlir]** LLVM intrinsic ops operand bundles attribute changed
  - Old: `"ArrayRef<llvm::OperandBundleDefT<Value>>":$opBundles`
  - New: `Attribute signature changed or removed`
  - Grep patterns: opBundles, OperandBundleDefT
- **[mlir]** LLVM op builder pattern changed from create to static factory
  - Old: `auto op = $_builder.create<$_qualCppClassName>($_location, $lhs, $rhs)`
  - New: `auto op = $_qualCppClassName::create($_builder, $_location, $lhs, $rhs)`
  - Grep patterns: $_builder.create, ::create

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect renamed to Shard dialect throughout MLIR
OLD_API: mlir::mesh::*
NEW_API: mlir::shard::*
GREP_PATTERNS: mesh::, MeshOp, MeshAxis, MeshAxesAttr, MeshSharding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshSharding class renamed to Sharding in shard dialect
OLD_API: mlir::mesh::MeshSharding
NEW_API: mlir::shard::Sharding
GREP_PATTERNS: MeshSharding, mesh::MeshSharding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshAxis type renamed to GridAxis in shard dialect
OLD_API: mlir::mesh::MeshAxis
NEW_API: mlir::shard::GridAxis
GREP_PATTERNS: MeshAxis, GridAxis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshAxesAttr renamed to GridAxesAttr in shard dialect
OLD_API: mlir::mesh::MeshAxesAttr
NEW_API: mlir::shard::GridAxesAttr
GREP_PATTERNS: MeshAxesAttr, GridAxesAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshOp renamed to GridOp in shard dialect
OLD_API: mlir::mesh::MeshOp
NEW_API: mlir::shard::GridOp
GREP_PATTERNS: MeshOp, GridOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ShardingInterface getMeshSharding methods renamed to getSharding
OLD_API: getMeshSharding
NEW_API: getSharding
GREP_PATTERNS: getMeshSharding, getSharding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: spmdizeFullyReplicatedOperation renamed to partitionFullyReplicatedOperation
OLD_API: spmdizeFullyReplicatedOperation
NEW_API: partitionFullyReplicatedOperation
GREP_PATTERNS: spmdizeFullyReplicatedOperation, partitionFullyReplicatedOperation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: spmdizeTriviallyShardableOperation renamed to partitionTriviallyShardableOperation
OLD_API: spmdizeTriviallyShardableOperation
NEW_API: partitionTriviallyShardableOperation
GREP_PATTERNS: spmdizeTriviallyShardableOperation, partitionTriviallyShardableOperation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: spmdize function renamed to partition in ShardingInterfaceImpl
OLD_API: spmdize
NEW_API: partition
GREP_PATTERNS: spmdize, partition
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect header paths changed to Shard dialect paths
OLD_API: mlir/Dialect/Mesh/IR/MeshOps.h
NEW_API: mlir/Dialect/Shard/IR/ShardOps.h
GREP_PATTERNS: Dialect/Mesh, Dialect/Shard
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConvertMeshToMPIPass renamed to ConvertShardToMPIPass
OLD_API: ConvertMeshToMPIPass
NEW_API: ConvertShardToMPIPass
GREP_PATTERNS: ConvertMeshToMPIPass, ConvertShardToMPIPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh to MPI conversion header path changed
OLD_API: mlir/Conversion/MeshToMPI/MeshToMPI.h
NEW_API: mlir/Conversion/ShardToMPI/ShardToMPI.h
GREP_PATTERNS: MeshToMPI, ShardToMPI
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: registerMeshShardingInterfaceExternalModels renamed to registerShardingInterfaceExternalModels
OLD_API: registerMeshShardingInterfaceExternalModels
NEW_API: registerShardingInterfaceExternalModels
GREP_PATTERNS: registerMeshShardingInterfaceExternalModels, registerShardingInterfaceExternalModels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Op creation pattern changed from builder.create<OpT> to OpT::create
OLD_API: rewriter.create<OpTy>(location, args...)
NEW_API: OpTy::create(rewriter, location, args...)
GREP_PATTERNS: create<, ::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpBuilder create method signature changed to static factory method
OLD_API: builder.create<SomeOp>(loc, args...)
NEW_API: SomeOp::create(builder, loc, args...)
GREP_PATTERNS: builder.create, ::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect removed direct LLVM IR header includes
OLD_API: #include "llvm/IR/DerivedTypes.h" in LLVMDialect.h
NEW_API: Use parentLLVMModule helper function instead
GREP_PATTERNS: llvm/IR/DerivedTypes.h, llvm/IR/InstrTypes.h, llvm/IR/LLVMContext.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect getTileableBands function removed
OLD_API: getTileableBands(func::FuncOp f, std::vector<SmallVector<AffineForOp, 6>> *bands)
NEW_API: Function removed; use alternative tiling utilities
GREP_PATTERNS: getTileableBands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC populateFuncPatterns signature changed
OLD_API: populateFuncPatterns(RewritePatternSet &patterns, StringRef namedAttribute)
NEW_API: populateFuncPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFuncPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon pattern function name corrected
OLD_API: populateLowerContractionToNeonI8MMPatternPatterns
NEW_API: populateLowerContractionToNeonI8MMPatterns
GREP_PATTERNS: populateLowerContractionToNeonI8MMPatternPatterns, populateLowerContractionToNeonI8MMPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon BFMMLA pattern function added
OLD_API: N/A
NEW_API: populateLowerContractionToNeonBFMMLAPatterns
GREP_PATTERNS: populateLowerContractionToNeonBFMMLAPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE pattern function name corrected
OLD_API: populateLowerContractionToSVEI8MMPatternPatterns
NEW_API: populateLowerContractionToSVEI8MMPatterns
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, populateLowerContractionToSVEI8MMPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE BFMMLA pattern function added
OLD_API: N/A
NEW_API: populateLowerContractionToSVEBFMMLAPatterns
GREP_PATTERNS: populateLowerContractionToSVEBFMMLAPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg vectorization options expanded with new parameters
OLD_API: vectorizeNDExtract, flatten1DDepthwiseConv parameters only
NEW_API: Added assumeDynamicDimsMatchVecSizes, createNamedContraction parameters
GREP_PATTERNS: vectorizeNDExtract, assumeDynamicDimsMatchVecSizes, createNamedContraction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg dropUnitDims function signature changed
OLD_API: dropUnitDims returns void or different type
NEW_API: dropUnitDims returns FailureOr<DropUnitDimsResult>
GREP_PATTERNS: dropUnitDims, DropUnitDimsResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg DroppedUnitDimsBuilder callback type added
OLD_API: N/A
NEW_API: using DroppedUnitDimsBuilder = std::function<IndexingMapOpInterface(...)>
GREP_PATTERNS: DroppedUnitDimsBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef load/store operations extended with optional offset attribute
OLD_API: load/store without offset attribute
NEW_API: ConfinedAttr<OptionalAttr<I64Attr>> for offset parameter
GREP_PATTERNS: MemRefOps.td, load, store, offset
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector load/store operations extended with optional offset attribute
OLD_API: vector load/store without offset attribute
NEW_API: ConfinedAttr<OptionalAttr<I64Attr>> for offset parameter
GREP_PATTERNS: VectorOps.td, load, store, offset
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef utility functions for shape resolution added
OLD_API: N/A
NEW_API: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantIntOp create methods added with multiple overloads
OLD_API: N/A
NEW_API: ConstantIntOp::create with OpBuilder and ImplicitLocOpBuilder variants
GREP_PATTERNS: ConstantIntOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantFloatOp create methods added
OLD_API: N/A
NEW_API: ConstantFloatOp::create with OpBuilder and ImplicitLocOpBuilder variants
GREP_PATTERNS: ConstantFloatOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantIndexOp create methods added
OLD_API: N/A
NEW_API: ConstantIndexOp::create with OpBuilder and ImplicitLocOpBuilder variants
GREP_PATTERNS: ConstantIndexOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine DMA operations create methods added
OLD_API: N/A
NEW_API: AffineDmaStartOp::create, AffineDmaWaitOp::create with multiple overloads
GREP_PATTERNS: AffineDmaStartOp::create, AffineDmaWaitOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IFuncOp added with create methods
OLD_API: N/A
NEW_API: IFuncOp::getIFunc, OpBuilder for IFuncOp
GREP_PATTERNS: IFuncOp, getIFunc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM SelectOp create method changed
OLD_API: builder.create<LLVM::SelectOp>(...)
NEW_API: LLVM::SelectOp::create(builder, ...)
GREP_PATTERNS: LLVM::SelectOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg getPackedOuterShapeWithoutTransposition function added
OLD_API: N/A
NEW_API: getPackedOuterShapeWithoutTransposition<OpTy>
GREP_PATTERNS: getPackedOuterShapeWithoutTransposition
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg canFoldSliceOp function added
OLD_API: N/A
NEW_API: canFoldSliceOp(tensor::ExtractSliceOp sliceOp)
GREP_PATTERNS: canFoldSliceOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg vectorize transform op attributes expanded
OLD_API: static_vector_sizes, vectorize_nd_extract, scalable_sizes
NEW_API: Added assume_dynamic_dims_match_vec_sizes, create_named_contraction
GREP_PATTERNS: static_vector_sizes, assume_dynamic_dims_match_vec_sizes, create_named_contraction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC bindName attributes changed to variant type
OLD_API: OptionalAttr<StrArrayAttr>:$bindName
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$bindIdName, OptionalAttr<StrArrayAttr>:$bindStrName
GREP_PATTERNS: bindName, bindIdName, bindStrName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC getBindNameValue return type changed
OLD_API: std::optional<llvm::StringRef> getBindNameValue()
NEW_API: std::optional<std::variant<mlir::SymbolRefAttr, mlir::StringAttr>> getBindNameValue(DeviceType)
GREP_PATTERNS: getBindNameValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV MemberDecorationInfo constructor and operators changed
OLD_API: MemberDecorationInfo(uint32_t index, uint32_t hasValue, Decoration decoration, Attribute decorationValue)
NEW_API: MemberDecorationInfo(uint32_t index, Decoration decoration, Attribute decorationValue)
GREP_PATTERNS: MemberDecorationInfo, hasValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV MemberDecorationInfo hasValue method added
OLD_API: hasValue member variable
NEW_API: hasValue() method checking for UnitAttr
GREP_PATTERNS: hasValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV MemberDecorationInfo comparison operators changed to friend functions
OLD_API: bool operator==(const MemberDecorationInfo &other) const
NEW_API: friend bool operator==(const MemberDecorationInfo &lhs, const MemberDecorationInfo &rhs)
GREP_PATTERNS: operator==, operator<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU tensor encoding accessor changed
OLD_API: getEncodingAsBlockTensorDescAttr(), getEncodingAsScatterTensorDescAttr()
NEW_API: getEncodingOfType<T>() template method
GREP_PATTERNS: getEncodingAsBlockTensorDescAttr, getEncodingAsScatterTensorDescAttr, getEncodingOfType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout attribute removal utilities added
OLD_API: N/A
NEW_API: removeLayoutAttr<T>, removeLayoutAttrs(Operation*)
GREP_PATTERNS: removeLayoutAttr, removeLayoutAttrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU operations extended with const_offsets attribute
OLD_API: Operations without const_offsets
NEW_API: OptionalAttr<DenseI64ArrayAttr>:$const_offsets with custom parser
GREP_PATTERNS: const_offsets, OptionalDynamicIndexList
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU FatRawBufferCastOp changed from Property to Attr
OLD_API: DefaultValuedProp<BoolProp, "true">:$boundsCheck, UnitProp:$resetOffset
NEW_API: DefaultValuedAttr<BoolAttr, "true">:$boundsCheck, UnitAttr:$resetOffset
GREP_PATTERNS: FatRawBufferCastOp, boundsCheck, resetOffset
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU MemoryCounterWaitOp added
OLD_API: N/A
NEW_API: AMDGPU_MemoryCounterWaitOp with load, store, ds, exp attributes
GREP_PATTERNS: MemoryCounterWaitOp, memory_counter_wait
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU AmdgpuFoldMemRefOpsPass added
OLD_API: N/A
NEW_API: AmdgpuFoldMemRefOpsPass, populateAmdgpuFoldMemRefOpsPatterns
GREP_PATTERNS: AmdgpuFoldMemRefOpsPass, amdgpu-fold-memrefs-ops
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector transform patterns added for contract and transpose
OLD_API: N/A
NEW_API: populateVectorContractToMatrixMultiply, populateVectorTransposeToFlatTranspose
GREP_PATTERNS: populateVectorContractToMatrixMultiply, populateVectorTransposeToFlatTranspose
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector utility function signature extended with scalableDims parameter
OLD_API: vectorizeAnyLinalgOp(..., bool useInBoundsInsteadOfMasking = false)
NEW_API: vectorizeAnyLinalgOp(..., bool useInBoundsInsteadOfMasking = false, ArrayRef<bool> scalableDims = {})
GREP_PATTERNS: vectorizeAnyLinalgOp, scalableDims
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa conversion pattern creation changed to static factory method
OLD_API: builder.create<TosaOp>(resultTy, args...)
NEW_API: TosaOp::create(builder, resultTy, args...)
GREP_PATTERNS: TosaOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa ConstOp creation changed to static factory method
OLD_API: builder.create<tosa::ConstOp>(loc, const_type, const_attr)
NEW_API: tosa::ConstOp::create(builder, loc, const_type, const_attr)
GREP_PATTERNS: tosa::ConstOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorToLLVM matrix conversion patterns function removed
OLD_API: populateVectorToLLVMMatrixConversionPatterns
NEW_API: Function removed; use alternative conversion patterns
GREP_PATTERNS: populateVectorToLLVMMatrixConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization rewriter.create changed to static factory method
OLD_API: rewriter.create<OpTy>(op->getLoc(), std::forward<Args>(args)...)
NEW_API: OpTy::create(rewriter, op->getLoc(), std::forward<Args>(args)...)
GREP_PATTERNS: BufferizableOpInterface, create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpBuilder create method changed to static factory method
OLD_API: create<OpTy>(location, std::forward<Args>(args)...)
NEW_API: OpTy::create(*this, location, std::forward<Args>(args)...)
GREP_PATTERNS: OpBuilder, create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternRewriter create method changed to static factory method
OLD_API: create<OpTy>(op->getLoc(), std::forward<Args>(args)...)
NEW_API: OpTy::create(builder, op->getLoc(), std::forward<Args>(args)...)
GREP_PATTERNS: PatternRewriter, create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ViewLikeInterface create method changed to static factory method
OLD_API: builder.create<OpType>(...)
NEW_API: OpType::create(rewriter, op.getLoc(), resultType, op.getSource(), ...)
GREP_PATTERNS: ViewLikeInterface, create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpPrintingFlags default parameter changed from std::nullopt to {}
OLD_API: void print(raw_ostream &os, OpPrintingFlags flags = std::nullopt)
NEW_API: void print(raw_ostream &os, OpPrintingFlags flags = {})
GREP_PATTERNS: OpPrintingFlags, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Operation print method default parameter changed from std::nullopt to {}
OLD_API: void print(raw_ostream &os, const OpPrintingFlags &flags = std::nullopt)
NEW_API: void print(raw_ostream &os, const OpPrintingFlags &flags = {})
GREP_PATTERNS: Operation::print, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpWithFlags class added for stream-based operation printing
OLD_API: N/A
NEW_API: class OpWithFlags with operator<< overload
GREP_PATTERNS: OpWithFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NamedAttrList deprecation warning added
OLD_API: NamedAttrList(std::nullopt_t)
NEW_API: NamedAttrList() with deprecation warning
GREP_PATTERNS: NamedAttrList, LLVM_DEPRECATED
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpPrintingFlags deprecation warning added
OLD_API: OpPrintingFlags(std::nullopt_t)
NEW_API: OpPrintingFlags() with deprecation warning
GREP_PATTERNS: OpPrintingFlags, LLVM_DEPRECATED
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternLoggingListener class added for pattern rewriting diagnostics
OLD_API: N/A
NEW_API: struct PatternLoggingListener : public RewriterBase::ForwardingListener
GREP_PATTERNS: PatternLoggingListener
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMapInfo getEmptyKey/getTombstoneKey changed from inline to constexpr
OLD_API: static inline T* getEmptyKey()
NEW_API: static constexpr T *getEmptyKey()
GREP_PATTERNS: getEmptyKey, getTombstoneKey, constexpr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructor added for std::nullopt_t
OLD_API: N/A
NEW_API: MutableArrayRef(std::nullopt_t) : ArrayRef<T>() {}
GREP_PATTERNS: ArrayRef, std::nullopt_t
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: EquivalenceClasses insert changed to try_emplace
OLD_API: auto I = TheMapping.insert({Data, nullptr})
NEW_API: auto [I, Inserted] = TheMapping.try_emplace(Data)
GREP_PATTERNS: EquivalenceClasses, try_emplace
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLForwardCompat transformOptional signature generalized
OLD_API: auto transformOptional(const std::optional<T> &O, const Function &F)
NEW_API: template<typename Optional, typename Function, typename Value = ...> transformOptional(Optional &&O, Function &&F)
GREP_PATTERNS: transformOptional
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringTable offset method added
OLD_API: N/A
NEW_API: Offset offset() const { return O; }
GREP_PATTERNS: StringTable, offset
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfo findDbgDeclares and findDbgValues signatures changed
OLD_API: LLVM_ABI TinyPtrVector<DbgDeclareInst *> findDbgDeclares(Value *V)
NEW_API: findDbgUsers(Value *V, SmallVectorImpl<DbgVariableRecord *> &DbgVariableRecords)
GREP_PATTERNS: findDbgDeclares, findDbgValues, findDbgUsers
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfo VarRecord constructor changed
OLD_API: VarRecord(DbgVariableIntrinsic *DVI)
NEW_API: Constructor signature changed; uses DbgVariableRecord instead
GREP_PATTERNS: VarRecord, DbgVariableIntrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfoMetadata DbgVariableIntrinsic constructor removed
OLD_API: LLVM_ABI DebugVariable(const DbgVariableIntrinsic *DII)
NEW_API: Constructor removed; use DbgVariableRecord instead
GREP_PATTERNS: DbgVariableIntrinsic, DebugVariable
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR metadata callee_type kind added
OLD_API: N/A
NEW_API: LLVM_FIXED_MD_KIND(MD_callee_type, "callee_type", 42)
GREP_PATTERNS: MD_callee_type, callee_type
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata getMergedCalleeTypeMetadata function added
OLD_API: N/A
NEW_API: LLVM_ABI static MDNode *getMergedCalleeTypeMetadata(const MDNode *A, const MDNode *B)
GREP_PATTERNS: getMergedCalleeTypeMetadata
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata hasGeneralizedMDString method added
OLD_API: N/A
NEW_API: bool hasGeneralizedMDString()
GREP_PATTERNS: hasGeneralizedMDString
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsic utility functions added
OLD_API: N/A
NEW_API: UnaryMathIntrinsicShouldFTZ, RCPShouldFTZ, GetRCPRoundingMode, GetNVVMDenromMode
GREP_PATTERNS: UnaryMathIntrinsicShouldFTZ, RCPShouldFTZ, GetRCPRoundingMode, GetNVVMDenromMode
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect OptDisable class added
OLD_API: N/A
NEW_API: class LLVM_ABI OptDisable : public OptPassGate with shouldRunPass, setDisabled, isEnabled
GREP_PATTERNS: OptDisable, shouldRunPass, setDisabled
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManager clearAnalysis method added
OLD_API: N/A
NEW_API: template<typename AnalysisT> void clearAnalysis(IRUnitT &IR)
GREP_PATTERNS: clearAnalysis
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch bind_and_match_ty struct added
OLD_API: N/A
NEW_API: template<typename Class, typename MatchTy> struct bind_and_match_ty with m_Value, m_Instruction helpers
GREP_PATTERNS: bind_and_match_ty, m_Value, m_Instruction
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls getSupportedLibcallImpl and getRecognizedLibcallImpls added
OLD_API: N/A
NEW_API: RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName), getRecognizedLibcallImpls(StringRef FuncName)
GREP_PATTERNS: getSupportedLibcallImpl, getRecognizedLibcallImpls
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64AttributeParser struct added with PauthSubSection
OLD_API: N/A
NEW_API: struct AArch64BuildAttrSubsections with struct PauthSubSection
GREP_PATTERNS: AArch64BuildAttrSubsections, PauthSubSection
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AlwaysTrue header added with getNonFoldableAlwaysTrue function
OLD_API: N/A
NEW_API: #include "llvm/Support/AlwaysTrue.h", inline bool getNonFoldableAlwaysTrue()
GREP_PATTERNS: AlwaysTrue, getNonFoldableAlwaysTrue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine opt template extern declarations changed to LLVM_TEMPLATE_ABI
OLD_API: extern template class opt<unsigned>
NEW_API: extern template class LLVM_TEMPLATE_ABI opt<unsigned>
GREP_PATTERNS: LLVM_TEMPLATE_ABI, extern template
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLog header added with LDBG macro
OLD_API: N/A
NEW_API: #include "llvm/Support/DebugLog.h", #define LDBG() macro
GREP_PATTERNS: DebugLog, LDBG, DEBUGLOG_WITH_STREAM_AND_TYPE
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Presburger IntegerRelation rangeProduct function added
OLD_API: N/A
NEW_API: IntegerRelation rangeProduct(const IntegerRelation &rel)
GREP_PATTERNS: rangeProduct
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAMDGPU conversion header includes PatternMatch
OLD_API: N/A
NEW_API: #include "mlir/IR/PatternMatch.h" added
GREP_PATTERNS: ArithToAMDGPU, PatternMatch
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes header changed from MeshToMPI to ShardToMPI
OLD_API: #include "mlir/Conversion/MeshToMPI/MeshToMPI.h"
NEW_API: #include "mlir/Conversion/ShardToMPI/ShardToMPI.h"
GREP_PATTERNS: MeshToMPI, ShardToMPI
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes.td pass name changed from convert-mesh-to-mpi to convert-shard-to-mpi
OLD_API: def ConvertMeshToMPIPass : Pass<"convert-mesh-to-mpi">
NEW_API: def ConvertShardToMPIPass : Pass<"convert-shard-to-mpi">
GREP_PATTERNS: convert-mesh-to-mpi, convert-shard-to-mpi
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect removed direct IR header dependencies
OLD_API: #include "llvm/IR/DerivedTypes.h", "llvm/IR/InstrTypes.h", etc.
NEW_API: Use parentLLVMModule(Operation *op) helper function
GREP_PATTERNS: llvm/IR/, parentLLVMModule
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic ops operand bundles attribute changed
OLD_API: "ArrayRef<llvm::OperandBundleDefT<Value>>":$opBundles
NEW_API: Attribute signature changed or removed
GREP_PATTERNS: opBundles, OperandBundleDefT
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM op builder pattern changed from create to static factory
OLD_API: auto op = $_builder.create<$_qualCppClassName>($_location, $lhs, $rhs)
NEW_API: auto op = $_qualCppClassName::create($_builder, $_location, $lhs, $rhs)
GREP_PATTERNS: $_builder.create, ::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg header includes Tensor dialect
OLD_API: N/A
NEW_API: #include "mlir/Dialect/Tensor/IR/Tensor.h" added to Linalg.h
GREP_PATTERNS: Linalg.h, Tensor/IR/Tensor.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC variant type added