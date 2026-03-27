# LLVM Changelog Analysis
**From:** 4425b513f3f6
**To:** 945ce1aa3d29

## Breaking Changes

- **[llvm-ir]** Argument class methods now have LLVM_ABI annotations
  - Old: `Argument::hasNonNullAttr, Argument::getDereferenceableBytes, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, Argument::, hasNonNullAttr
- **[llvm-ir]** BasicBlock methods now have LLVM_ABI annotations
  - Old: `BasicBlock::getModule, BasicBlock::removeFromParent, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, BasicBlock::, getModule
- **[llvm-ir]** Constant class methods now have LLVM_ABI annotations
  - Old: `Constant::isNullValue, Constant::getNullValue, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, Constant::, isNullValue
- **[llvm-ir]** ConstantRange class methods now have LLVM_ABI annotations
  - Old: `ConstantRange::isFullSet, ConstantRange::contains, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, ConstantRange::, isFullSet
- **[llvm-ir]** Constants.h API expanded with LLVM_ABI annotations
  - Old: `ConstantInt::get, ConstantFP::get, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, ConstantInt::, ConstantFP::
- **[llvm-ir]** DataLayout class methods now have LLVM_ABI annotations
  - Old: `DataLayout::getPointerSize, DataLayout::getABITypeAlign, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, DataLayout::, getPointerSize
- **[llvm-ir]** DIBuilder class methods now have LLVM_ABI annotations
  - Old: `DIBuilder::createBasicType, DIBuilder::createFunction, etc.`
  - New: `Same methods with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, DIBuilder::, createBasicType
- **[llvm-ir]** AutoUpgrade functions now have LLVM_ABI annotations
  - Old: `UpgradeIntrinsicFunction, UpgradeIntrinsicCall, etc.`
  - New: `Same functions with LLVM_ABI macro`
  - Grep patterns: LLVM_ABI, UpgradeIntrinsicFunction, UpgradeIntrinsicCall
- **[llvm-cmake]** PURE_WINDOWS CMake variable removed, replaced with WIN32
  - Old: `if(PURE_WINDOWS)`
  - New: `if(WIN32)`
  - Grep patterns: PURE_WINDOWS, config-ix.cmake
- **[mlir]** MLIR migrated away from ArrayRef(std::nullopt) to ArrayRef({})
  - Old: `ArrayRef<T>(std::nullopt), TypeRange(std::nullopt), ValueRange(std::nullopt)`
  - New: `ArrayRef<T>({}), TypeRange({}), ValueRange({})`
  - Grep patterns: std::nullopt, ArrayRef, TypeRange, ValueRange
- **[mlir]** BlockRange constructor changed default parameter
  - Old: `BlockRange(ArrayRef<Block *> blocks = std::nullopt)`
  - New: `BlockRange(ArrayRef<Block *> blocks = {})`
  - Grep patterns: BlockRange, std::nullopt
- **[mlir]** RegionRange constructor changed default parameter
  - Old: `RegionRange(MutableArrayRef<Region> regions = std::nullopt)`
  - New: `RegionRange(MutableArrayRef<Region> regions = {})`
  - Grep patterns: RegionRange, std::nullopt
- **[mlir]** FrozenRewritePatternSet constructor changed default parameters
  - Old: `FrozenRewritePatternSet(..., ArrayRef<std::string> disabledPatternLabels = std::nullopt, ...)`
  - New: `FrozenRewritePatternSet(..., ArrayRef<std::string> disabledPatternLabels = {}, ...)`
  - Grep patterns: FrozenRewritePatternSet, std::nullopt
- **[mlir]** BuiltinTypes.td getShape() changed return type
  - Old: `ArrayRef<int64_t> getShape() const { return std::nullopt; }`
  - New: `ArrayRef<int64_t> getShape() const { return {}; }`
  - Grep patterns: getShape, std::nullopt, BuiltinTypes.td
- **[mlir]** Builders.h createBlock changed default parameters
  - Old: `createBlock(..., TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)`
  - New: `createBlock(..., TypeRange argTypes = {}, ArrayRef<Location> locs = {})`
  - Grep patterns: createBlock, std::nullopt
- **[mlir]** PatternMatch.h mergeBlocks changed default parameter
  - Old: `mergeBlocks(Block *source, Block *dest, ValueRange argValues)`
  - New: `mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})`
  - Grep patterns: mergeBlocks, ValueRange
- **[mlir]** SymbolTable API made virtual in SymbolTableCollection
  - Old: `lookupSymbolIn, lookupNearestSymbolFrom, getSymbolTable, invalidateSymbolTable as non-virtual`
  - New: `Same methods now virtual in SymbolTableCollection base class`
  - Grep patterns: SymbolTableCollection, lookupSymbolIn
- **[mlir]** Bufferization API changed getBufferType return type
  - Old: `FailureOr<BaseMemRefType> getBufferType(Value value, ...)`
  - New: `FailureOr<BufferLikeType> getBufferType(Value value, ...)`
  - Grep patterns: getBufferType, BufferLikeType, BaseMemRefType
- **[mlir]** Bufferization DeallocationState constructor changed signature
  - Old: `DeallocationState(Operation *op)`
  - New: `DeallocationState(Operation *op, SymbolTableCollection &symbolTables)`
  - Grep patterns: DeallocationState, SymbolTableCollection
- **[mlir]** EmitC dialect replaced EmitCTraits with EmitCInterfaces
  - Old: `mlir/Dialect/EmitC/IR/EmitCTraits.h with CExpression trait`
  - New: `mlir/Dialect/EmitC/IR/EmitCInterfaces.h with hasSideEffects interface`
  - Grep patterns: EmitCTraits, EmitCInterfaces, hasSideEffects
- **[mlir]** Linalg Utils changed pad parameter name
  - Old: `Value pad parameter in padding functions`
  - New: `Value padding parameter`
  - Grep patterns: padding, Linalg
- **[mlir]** SCF TileUsingInterface changed parameter name
  - Old: `ArrayRef<OpFoldResult> tileSize`
  - New: `ArrayRef<OpFoldResult> tileSizes`
  - Grep patterns: tileSizes, tileSize, TileUsingInterface
- **[mlir]** SPIRV dialect expanded GLOps documentation
  - Old: `Minimal documentation for GLSL operations`
  - New: `Expanded documentation with result type and operand constraints`
  - Grep patterns: SPIRVGLOps, Result Type, constraints
- **[mlir]** Tensor Utils changed dynOutDims parameter
  - Old: `SmallVector<Value> dynOutDims = {}`
  - New: `Parameter removed or changed`
  - Grep patterns: dynOutDims, Tensor
- **[mlir]** Tosa dialect changed VariableOp parsing API
  - Old: `parseTypeOrAttr, printTypeOrAttr functions`
  - New: `parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue`
  - Grep patterns: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue, VariableOp
- **[mlir]** Transform dialect updated TransformOps documentation
  - Old: `Minimal documentation for transform operations`
  - New: `Expanded documentation with parameter descriptions`
  - Grep patterns: TransformOps, applyToOne, Transform
- **[mlir]** Vector dialect deprecated getRes method in favor of getResult
  - Old: `::mlir::Value getRes()`
  - New: `[[deprecated("Use getResult instead!")]] ::mlir::Value getRes()`
  - Grep patterns: getRes, getResult, Vector
- **[mlir]** XeGPU dialect fixed variable naming in getStridesAndOffset
  - Old: `auto [strides, offset] = memrefType.getStridesAndOffset()`
  - New: `auto [strides, _] = memrefType.getStridesAndOffset()`
  - Grep patterns: getStridesAndOffset
- **[mlir]** Bufferization Transforms deallocateBuffersOwnershipBased return type changed
  - Old: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)`
  - New: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...) with different signature`
  - Grep patterns: deallocateBuffersOwnershipBased, Bufferization
- **[mlir]** OperationSupport.h updated LLVM_MARK_AS_BITMASK_ENUM
  - Old: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)`
  - New: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)`
  - Grep patterns: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties, OperationSupport
- **[mlir]** LSP server updated MlirLspServerMain signature
  - Old: `MlirLspServerMain in MlirLspServerMain.h`
  - New: `llvm::LogicalResult MlirLspServerMain(int argc, char **argv, ...)`
  - Grep patterns: MlirLspServerMain, MlirLspServerMain.h
- **[mlir]** Transforms Passes changed default parameters
  - Old: `ArrayRef<std::string> disabledPatterns = std::nullopt`
  - New: `ArrayRef<std::string> disabledPatterns = {}`
  - Grep patterns: disabledPatterns, enabledPatterns, std::nullopt, Transforms
- **[mlir]** PDLL Tools TupleType changed default parameter
  - Old: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)`
  - New: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})`
  - Grep patterns: TupleType, std::nullopt
- **[mlir]** Linalg Interfaces updated indexing map documentation
  - Old: `Minimal indexing map documentation`
  - New: `Expanded documentation with getIndexingMaps examples`
  - Grep patterns: getIndexingMaps, Linalg, Interfaces
- **[mlir]** Mesh dialect removed maybeInsertTargetShardingAnnotation function
  - Old: `void maybeInsertTargetShardingAnnotation(MeshSharding sharding, ...)`
  - New: `Function removed or moved`
  - Grep patterns: maybeInsertTargetShardingAnnotation
- **[mlir]** Utils ReshapeOpsUtils fixed variable name in condition
  - Old: `llvm::count_if(srcSubShape, ShapedType::isDynamic) >= 2`
  - New: `llvm::count_if(resultSubShape, ShapedType::isDynamic) >= 2`
  - Grep patterns: resultSubShape, srcSubShape, ReshapeOpsUtils
- **[mlir]** Bufferization OpsInterface changed TensorType to TensorLikeType
  - Old: `TensorType getType() in BufferizationOps.td`
  - New: `::mlir::bufferization::TensorLikeType getType()`
  - Grep patterns: TensorLikeType, TensorType, BufferizationOps.td
- **[mlir]** Bufferization UnstructuredControlFlow updated type casting
  - Old: `FailureOr<BaseMemRefType> maybeCallerType = ...; callerType = *maybeCallerType`

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to IR API for ABI stability
OLD_API: Various IR classes without LLVM_ABI annotation
NEW_API: Same classes with LLVM_ABI macro on public methods
GREP_PATTERNS: LLVM_ABI, llvm/include/llvm/IR/
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes.h API expanded with LLVM_ABI annotations
OLD_API: Attribute::get, AttributeSet methods without LLVM_ABI
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, Attribute::get, AttributeSet::
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Argument class methods now have LLVM_ABI annotations
OLD_API: Argument::hasNonNullAttr, Argument::getDereferenceableBytes, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, Argument::, hasNonNullAttr
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock methods now have LLVM_ABI annotations
OLD_API: BasicBlock::getModule, BasicBlock::removeFromParent, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, BasicBlock::, getModule
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constant class methods now have LLVM_ABI annotations
OLD_API: Constant::isNullValue, Constant::getNullValue, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, Constant::, isNullValue
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ConstantRange class methods now have LLVM_ABI annotations
OLD_API: ConstantRange::isFullSet, ConstantRange::contains, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, ConstantRange::, isFullSet
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants.h API expanded with LLVM_ABI annotations
OLD_API: ConstantInt::get, ConstantFP::get, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, ConstantInt::, ConstantFP::
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DataLayout class methods now have LLVM_ABI annotations
OLD_API: DataLayout::getPointerSize, DataLayout::getABITypeAlign, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, DataLayout::, getPointerSize
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DIBuilder class methods now have LLVM_ABI annotations
OLD_API: DIBuilder::createBasicType, DIBuilder::createFunction, etc.
NEW_API: Same methods with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, DIBuilder::, createBasicType
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: AutoUpgrade functions now have LLVM_ABI annotations
OLD_API: UpgradeIntrinsicFunction, UpgradeIntrinsicCall, etc.
NEW_API: Same functions with LLVM_ABI macro
GREP_PATTERNS: LLVM_ABI, UpgradeIntrinsicFunction, UpgradeIntrinsicCall
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: PURE_WINDOWS CMake variable removed, replaced with WIN32
OLD_API: if(PURE_WINDOWS)
NEW_API: if(WIN32)
GREP_PATTERNS: PURE_WINDOWS, WIN32, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: HAVE_SYS_IOCTL_H added to CMake configuration
OLD_API: No HAVE_SYS_IOCTL_H check
NEW_API: check_include_file(sys/ioctl.h HAVE_SYS_IOCTL_H)
GREP_PATTERNS: HAVE_SYS_IOCTL_H, sys/ioctl.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR migrated away from ArrayRef(std::nullopt) to ArrayRef({})
OLD_API: ArrayRef<T>(std::nullopt), TypeRange(std::nullopt), ValueRange(std::nullopt)
NEW_API: ArrayRef<T>({}), TypeRange({}), ValueRange({})
GREP_PATTERNS: std::nullopt, ArrayRef, TypeRange, ValueRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BlockRange constructor changed default parameter
OLD_API: BlockRange(ArrayRef<Block *> blocks = std::nullopt)
NEW_API: BlockRange(ArrayRef<Block *> blocks = {})
GREP_PATTERNS: BlockRange, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionRange constructor changed default parameter
OLD_API: RegionRange(MutableArrayRef<Region> regions = std::nullopt)
NEW_API: RegionRange(MutableArrayRef<Region> regions = {})
GREP_PATTERNS: RegionRange, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FrozenRewritePatternSet constructor changed default parameters
OLD_API: FrozenRewritePatternSet(..., ArrayRef<std::string> disabledPatternLabels = std::nullopt, ...)
NEW_API: FrozenRewritePatternSet(..., ArrayRef<std::string> disabledPatternLabels = {}, ...)
GREP_PATTERNS: FrozenRewritePatternSet, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinTypes.td getShape() changed return type
OLD_API: ArrayRef<int64_t> getShape() const { return std::nullopt; }
NEW_API: ArrayRef<int64_t> getShape() const { return {}; }
GREP_PATTERNS: getShape, std::nullopt, BuiltinTypes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Builders.h createBlock changed default parameters
OLD_API: createBlock(..., TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)
NEW_API: createBlock(..., TypeRange argTypes = {}, ArrayRef<Location> locs = {})
GREP_PATTERNS: createBlock, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Builders.h added getF8E8M0Type method
OLD_API: No getF8E8M0Type method
NEW_API: FloatType getF8E8M0Type()
GREP_PATTERNS: getF8E8M0Type, Builders.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch.h mergeBlocks changed default parameter
OLD_API: mergeBlocks(Block *source, Block *dest, ValueRange argValues)
NEW_API: mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})
GREP_PATTERNS: mergeBlocks, ValueRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolTable API made virtual in SymbolTableCollection
OLD_API: lookupSymbolIn, lookupNearestSymbolFrom, getSymbolTable, invalidateSymbolTable as non-virtual
NEW_API: Same methods now virtual in SymbolTableCollection base class
GREP_PATTERNS: SymbolTableCollection, virtual, lookupSymbolIn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization API changed getBufferType return type
OLD_API: FailureOr<BaseMemRefType> getBufferType(Value value, ...)
NEW_API: FailureOr<BufferLikeType> getBufferType(Value value, ...)
GREP_PATTERNS: getBufferType, BufferLikeType, BaseMemRefType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization added new BufferizationTypeInterfaces header
OLD_API: No BufferizationTypeInterfaces.h
NEW_API: mlir/Dialect/Bufferization/IR/BufferizationTypeInterfaces.h
GREP_PATTERNS: BufferizationTypeInterfaces, BufferLikeType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization DeallocationState constructor changed signature
OLD_API: DeallocationState(Operation *op)
NEW_API: DeallocationState(Operation *op, SymbolTableCollection &symbolTables)
GREP_PATTERNS: DeallocationState, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow dialect added branch_weights attribute to cf.cond_br
OLD_API: cf.cond_br without branch_weights
NEW_API: cf.cond_br with OptionalAttr<DenseI32ArrayAttr>:$branch_weights
GREP_PATTERNS: branch_weights, cf.cond_br, DenseI32ArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect replaced EmitCTraits with EmitCInterfaces
OLD_API: mlir/Dialect/EmitC/IR/EmitCTraits.h with CExpression trait
NEW_API: mlir/Dialect/EmitC/IR/EmitCInterfaces.h with hasSideEffects interface
GREP_PATTERNS: EmitCTraits, EmitCInterfaces, hasSideEffects
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added ScaledExtPackedOp operation
OLD_API: No amdgpu.scaled_ext_packed operation
NEW_API: amdgpu.scaled_ext_packed operation with scale and index parameters
GREP_PATTERNS: ScaledExtPackedOp, scaled_ext_packed, AMDGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added PackedScaledTruncOp operation
OLD_API: No amdgpu.packed_scaled_trunc operation
NEW_API: amdgpu.packed_scaled_trunc operation
GREP_PATTERNS: PackedScaledTruncOp, packed_scaled_trunc, AMDGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added new float conversion operations
OLD_API: No extf/truncf with scaling
NEW_API: arith.extf and arith.truncf with optional scale parameters
GREP_PATTERNS: extf, truncf, scaling, Arith
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added new pattern population functions
OLD_API: No populateExpandF4E2M1Patterns, populateExpandScalingExtTruncPatterns
NEW_API: populateExpandF4E2M1Patterns, populateExpandScalingExtTruncPatterns
GREP_PATTERNS: populateExpandF4E2M1Patterns, populateExpandScalingExtTruncPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon dialect added TransformOps subdirectory
OLD_API: No ArmNeon TransformOps
NEW_API: mlir/Dialect/ArmNeon/TransformOps/ with ArmNeonVectorTransformOps
GREP_PATTERNS: ArmNeonVectorTransformOps, TransformOps, ArmNeon
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE dialect added TransformOps subdirectory
OLD_API: No ArmSVE TransformOps
NEW_API: mlir/Dialect/ArmSVE/TransformOps/ with ArmSVEVectorTransformOps
GREP_PATTERNS: ArmSVEVectorTransformOps, TransformOps, ArmSVE
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg dialect added PadTilingInterface transformation
OLD_API: No PadTilingInterface or rewriteAsPaddedOp
NEW_API: PadTilingInterface with rewriteAsPaddedOp and PadTilingInterfaceOptions
GREP_PATTERNS: PadTilingInterface, rewriteAsPaddedOp, PadTilingInterfaceOptions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg dialect added LinalgPaddingOptions
OLD_API: No LinalgPaddingOptions
NEW_API: LinalgPaddingOptions with setSizeToPadTo method
GREP_PATTERNS: LinalgPaddingOptions, setSizeToPadTo
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Utils changed pad parameter name
OLD_API: Value pad parameter in padding functions
NEW_API: Value padding parameter
GREP_PATTERNS: padding, pad, Linalg, Utils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect added TraversalOrder enum
OLD_API: No TraversalOrder enum
NEW_API: enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }
GREP_PATTERNS: TraversalOrder, Forward, Backward, Mesh
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect added getEnclosingComputeOp function
OLD_API: No getEnclosingComputeOp function
NEW_API: mlir::Operation *getEnclosingComputeOp(mlir::Region &region)
GREP_PATTERNS: getEnclosingComputeOp, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect added hasParallelismFlag and hasDefaultGangWorkerVector methods
OLD_API: No hasParallelismFlag, hasDefaultGangWorkerVector methods
NEW_API: bool hasParallelismFlag(DeviceType), bool hasDefaultGangWorkerVector()
GREP_PATTERNS: hasParallelismFlag, hasDefaultGangWorkerVector, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface changed parameter name
OLD_API: ArrayRef<OpFoldResult> tileSize
NEW_API: ArrayRef<OpFoldResult> tileSizes
GREP_PATTERNS: tileSizes, tileSize, TileUsingInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect expanded GLOps documentation
OLD_API: Minimal documentation for GLSL operations
NEW_API: Expanded documentation with result type and operand constraints
GREP_PATTERNS: SPIRVGLOps, Result Type, constraints
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect added image_operands attribute to image operations
OLD_API: No image_operands attribute
NEW_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands
GREP_PATTERNS: image_operands, SPIRV_ImageOperandsAttr, SPIRVImageOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV CooperativeMatrixType added cloneWith method
OLD_API: No cloneWith method
NEW_API: CooperativeMatrixType cloneWith(std::optional<ArrayRef<int64_t>> shape, Type elementType)
GREP_PATTERNS: cloneWith, CooperativeMatrixType, SPIRVTypes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect added populateFoldCollapseExtractPatterns
OLD_API: No populateFoldCollapseExtractPatterns function
NEW_API: void populateFoldCollapseExtractPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFoldCollapseExtractPatterns, Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect added RuntimeOpVerification header
OLD_API: No RuntimeOpVerification.h
NEW_API: mlir/Dialect/Tensor/Transforms/RuntimeOpVerification.h
GREP_PATTERNS: RuntimeOpVerification, registerRuntimeVerifiableOpInterfaceExternalModels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor Utils changed dynOutDims parameter
OLD_API: SmallVector<Value> dynOutDims = {}
NEW_API: Parameter removed or changed
GREP_PATTERNS: dynOutDims, Tensor, Utils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect changed VariableOp parsing API
OLD_API: parseTypeOrAttr, printTypeOrAttr functions
NEW_API: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue
GREP_PATTERNS: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue, VariableOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect added getVariableType function
OLD_API: No getVariableType function
NEW_API: RankedTensorType getVariableType(VariableOp variableOp)
GREP_PATTERNS: getVariableType, VariableOp, Tosa
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa Utils added hasUniqueConstantScatterIndices function
OLD_API: No hasUniqueConstantScatterIndices function
NEW_API: bool hasUniqueConstantScatterIndices(ShapedType indicesType, ...)
GREP_PATTERNS: hasUniqueConstantScatterIndices, Tosa, Utils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform dialect added TransformAttrs.h header
OLD_API: No TransformAttrs.h
NEW_API: mlir/Dialect/Transform/IR/TransformAttrs.h with attribute definitions
GREP_PATTERNS: TransformAttrs, Transform_Attr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform dialect updated TransformOps documentation
OLD_API: Minimal documentation for transform operations
NEW_API: Expanded documentation with parameter descriptions
GREP_PATTERNS: TransformOps, applyToOne, Transform
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect deprecated getRes method in favor of getResult
OLD_API: ::mlir::Value getRes()
NEW_API: [[deprecated("Use getResult instead!")]] ::mlir::Value getRes()
GREP_PATTERNS: getRes, getResult, deprecated, Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect fixed variable naming in getStridesAndOffset
OLD_API: auto [strides, offset] = memrefType.getStridesAndOffset()
NEW_API: auto [strides, _] = memrefType.getStridesAndOffset()
GREP_PATTERNS: getStridesAndOffset, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect added block transformation pass
OLD_API: No block transformation pass
NEW_API: Block XeGPU ops into smaller size pass
GREP_PATTERNS: block, XeGPU, Passes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU Utils added comprehensive utility functions
OLD_API: Minimal XeGPU utility functions
NEW_API: flattenValues, getLayoutName, getLayoutAttr, setLayoutAttr, extractVectorsWithShapeFromValue, etc.
GREP_PATTERNS: flattenValues, getLayoutName, getLayoutAttr, XeGPU, Utils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis added SparseAnalysis virtual methods
OLD_API: No visitCallOperation, visitCallableOperation methods
NEW_API: virtual LogicalResult visitCallOperation, virtual void visitCallableOperation
GREP_PATTERNS: visitCallOperation, visitCallableOperation, SparseAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow Utils added loadBaselineAnalyses helper
OLD_API: No loadBaselineAnalyses function
NEW_API: inline void loadBaselineAnalyses(DataFlowSolver &solver)
GREP_PATTERNS: loadBaselineAnalyses, DataFlowUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM Conversion Pattern added ConvertOpInterfaceToLLVMPattern
OLD_API: No ConvertOpInterfaceToLLVMPattern class
NEW_API: class ConvertOpInterfaceToLLVMPattern : public ConvertToLLVMPattern
GREP_PATTERNS: ConvertOpInterfaceToLLVMPattern, LLVMCommon, Pattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU Transforms added populateAmdgpuResolveStridedMetadataPatterns overload
OLD_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)
NEW_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateAmdgpuResolveStridedMetadataPatterns, AMDGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU Transforms added populateAmdgpuTransferReadToLoadPatterns overload
OLD_API: void populateAmdgpuTransferReadToLoadPatterns(RewritePatternSet &patterns)
NEW_API: void populateAmdgpuTransferReadToLoadPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateAmdgpuTransferReadToLoadPatterns, AMDGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX Transforms added registerConvertAMXToLLVMInterface
OLD_API: No registerConvertAMXToLLVMInterface function
NEW_API: void registerConvertAMXToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertAMXToLLVMInterface, AMX
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Transforms added delinearize/linearize index operations
OLD_API: No lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp
NEW_API: LogicalResult lowerAffineDelinearizeIndexOp, LogicalResult lowerAffineLinearizeIndexOp
GREP_PATTERNS: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp, Affine
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE Transforms added populateLowerContractionToSVEI8MMPatternPatterns
OLD_API: No populateLowerContractionToSVEI8MMPatternPatterns function
NEW_API: void populateLowerContractionToSVEI8MMPatternPatterns(...)
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, ArmSVE
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization Transforms deallocateBuffersOwnershipBased return type changed
OLD_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)
NEW_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...) with different signature
GREP_PATTERNS: deallocateBuffersOwnershipBased, Bufferization
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg TransformOps added pad operation
OLD_API: No pad operation in transform ops
NEW_API: transform.structured.pad operation with padding options
GREP_PATTERNS: transform.structured.pad, paddingDimensions, paddingSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect added no_inline and reciprocal_estimates attributes
OLD_API: llvm.call without no_inline and reciprocal_estimates
NEW_API: llvm.call with UnitAttr:$no_inline and OptionalAttr<StrAttr>:$reciprocal_estimates
GREP_PATTERNS: no_inline, reciprocal_estimates, LLVMIR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect added PrefetchOp with cache eviction priority
OLD_API: No PrefetchOp or cache eviction priority
NEW_API: NVVM::PrefetchOp with OptionalAttr<CacheEvictionPriorityAttr>:$evictPriority
GREP_PATTERNS: PrefetchOp, evictPriority, CacheEvictionPriorityAttr, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect added DotAccumulate2WayOp intrinsic support
OLD_API: No DotAccumulate2WayOp::getIntrinsicIDAndArgs
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt)
GREP_PATTERNS: DotAccumulate2WayOp, getIntrinsicIDAndArgs, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pass infrastructure added pretty printing option
OLD_API: void printAsTextualPipeline(raw_ostream &os)
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false)
GREP_PATTERNS: printAsTextualPipeline, pretty, Pass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Constraints.td added AttrTypeConstraint class
OLD_API: No AttrTypeConstraint class
NEW_API: class AttrTypeConstraint<Pred pred, string summary = "", ...>
GREP_PATTERNS: AttrTypeConstraint, Constraints.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpBase.td added ShapedTypeMatchesElementCountAndTypes constraint
OLD_API: No ShapedTypeMatchesElementCountAndTypes constraint
NEW_API: class ShapedTypeMatchesElementCountAndTypes<string shapedArg, ...>
GREP_PATTERNS: ShapedTypeMatchesElementCountAndTypes, OpBase.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OperationSupport.h updated LLVM_MARK_AS_BITMASK_ENUM
OLD_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)
NEW_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)
GREP_PATTERNS: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties, OperationSupport
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Location.h added findInstanceOfOrUnknown method
OLD_API: No findInstanceOfOrUnknown method
NEW_API: LocationAttr findInstanceOfOrUnknown()
GREP_PATTERNS: findInstanceOfOrUnknown, Location.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LSP server support added workDoneProgress capability
OLD_API: No workDoneProgress field
NEW_API: bool workDoneProgress = false in Protocol.h
GREP_PATTERNS: workDoneProgress, Protocol.h, lsp-server-support
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LSP server added MlirLspRegistryFunction header
OLD_API: No MlirLspRegistryFunction.h
NEW_API: mlir/Tools/mlir-lsp-server/MlirLspRegistryFunction.h with DialectRegistryFn
GREP_PATTERNS: MlirLspRegistryFunction, DialectRegistryFn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LSP server updated MlirLspServerMain signature
OLD_API: MlirLspServerMain in MlirLspServerMain.h
NEW_API: llvm::LogicalResult MlirLspServerMain(int argc, char **argv, ...)
GREP_PATTERNS: MlirLspServerMain, MlirLspServerMain.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms Passes changed default parameters
OLD_API: ArrayRef<std::string> disabledPatterns = std::nullopt
NEW_API: ArrayRef<std::string> disabledPatterns = {}
GREP_PATTERNS: disabledPatterns, enabledPatterns, std::nullopt, Transforms
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDLL Tools TupleType changed default parameter
OLD_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)
NEW_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})
GREP_PATTERNS: TupleType, std::nullopt, PDLL
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow Interfaces added branch weight verification
OLD_API: No verifyBranchWeights, verifyRegionBranchWeights
NEW_API: namespace detail { LogicalResult verifyBranchWeights(Operation *op), LogicalResult verifyRegionBranchWeights(Operation *op) }
GREP_PATTERNS: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow Interfaces added branch_weights documentation
OLD_API: No branch_weights documentation
NEW_API: Expanded documentation for branch weights in cf.br and cf.switch
GREP_PATTERNS: branch_weights, ControlFlowInterfaces, sum of the weights
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Interfaces updated indexing map documentation
OLD_API: Minimal indexing map documentation
NEW_API: Expanded documentation with getIndexingMaps examples
GREP_PATTERNS: getIndexingMaps, Linalg, Interfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect removed maybeInsertTargetShardingAnnotation function
OLD_API: void maybeInsertTargetShardingAnnotation(MeshSharding sharding, ...)
NEW_API: Function removed or moved
GREP_PATTERNS: maybeInsertTargetShardingAnnotation, Mesh
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Utils ReshapeOpsUtils fixed variable name in condition
OLD_API: llvm::count_if(srcSubShape, ShapedType::isDynamic) >= 2
NEW_API: llvm::count_if(resultSubShape, ShapedType::isDynamic) >= 2
GREP_PATTERNS: resultSubShape, srcSubShape, ReshapeOpsUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect added EmitCInterfaces.td and CMakeLists.txt
OLD_API: No EmitCInterfaces.td or interface generation
NEW_API: mlir/Dialect/EmitC/IR/EmitCInterfaces.td with interface definitions
GREP_PATTERNS: EmitCInterfaces, mlir_tablegen, EmitC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization OpsInterface changed TensorType to TensorLikeType
OLD_API: TensorType getType() in BufferizationOps.td
NEW_API: ::mlir::bufferization::TensorLikeType getType()
GREP_PATTERNS: TensorLikeType, TensorType, BufferizationOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization UnstructuredControlFlow updated type casting
OLD_API: FailureOr<BaseMemRefType> maybeCallerType = ...; callerType = *maybeCallerType