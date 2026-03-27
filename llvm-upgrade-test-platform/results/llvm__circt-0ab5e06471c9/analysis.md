# LLVM Changelog Analysis
**From:** 4425b513f3f6
**To:** 945ce1aa3d29

## Breaking Changes

- **[llvm-ir]** Attributes.h API marked with LLVM_ABI for stability
  - Old: `static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0);`
  - New: `LLVM_ABI static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0);`
  - Grep patterns: Attribute::get, AttributeSet::get, AttributeList::get
- **[llvm-ir]** Constants.h API marked with LLVM_ABI for stability
  - Old: `static ConstantInt *getTrue(LLVMContext &Context);`
  - New: `LLVM_ABI static ConstantInt *getTrue(LLVMContext &Context);`
  - Grep patterns: ConstantInt::get, ConstantFP::get, ConstantArray::get
- **[llvm-ir]** BasicBlock.h API marked with LLVM_ABI for stability
  - Old: `explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr);`
  - New: `LLVM_ABI explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr);`
  - Grep patterns: BasicBlock::, getModule, removeFromParent, splitBasicBlock
- **[llvm-ir]** ConstantRange.h API marked with LLVM_ABI for stability
  - Old: `explicit ConstantRange(uint32_t BitWidth, bool isFullSet);`
  - New: `LLVM_ABI explicit ConstantRange(uint32_t BitWidth, bool isFullSet);`
  - Grep patterns: ConstantRange::, intersectWith, unionWith, binaryOp
- **[llvm-ir]** DataLayout.h API marked with LLVM_ABI for stability
  - Old: `explicit DataLayout(StringRef LayoutString);`
  - New: `LLVM_ABI explicit DataLayout(StringRef LayoutString);`
  - Grep patterns: DataLayout::, getPointerSize, getABITypeAlign, getStructLayout
- **[llvm-ir]** DIBuilder.h API marked with LLVM_ABI for stability
  - Old: `explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr);`
  - New: `LLVM_ABI explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr);`
  - Grep patterns: DIBuilder::, createFunction, createClassType, createStructType
- **[llvm-cmake]** PURE_WINDOWS CMake variable removed, use WIN32 instead
  - Old: `if( WIN32 AND NOT CYGWIN ) set(PURE_WINDOWS 1) endif()`
  - New: `if(NOT WIN32) ... endif()`
  - Grep patterns: PURE_WINDOWS, config-ix.cmake
- **[mlir]** ArrayRef(std::nullopt) replaced with ArrayRef({}) throughout MLIR
  - Old: `ArrayRef<Type> types = std::nullopt`
  - New: `ArrayRef<Type> types = {}`
  - Grep patterns: std::nullopt, TypeRange, ValueRange, BlockRange
- **[mlir]** SymbolTableCollection methods made virtual for extensibility
  - Old: `Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol);`
  - New: `virtual Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol);`
  - Grep patterns: SymbolTableCollection, lookupSymbolIn, lookupNearestSymbolFrom
- **[mlir]** BufferizableOpInterface getBufferType returns BufferLikeType instead of BaseMemRefType
  - Old: `FailureOr<BaseMemRefType> getBufferType(Value value, const BufferizationOptions &options);`
  - New: `FailureOr<BufferLikeType> getBufferType(Value value, const BufferizationOptions &options);`
  - Grep patterns: getBufferType, BufferLikeType, BufferizableOpInterface
- **[mlir]** EmitC dialect replaced traits with interfaces
  - Old: `#include "mlir/Dialect/EmitC/IR/EmitCTraits.h"`
  - New: `#include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"`
  - Grep patterns: EmitCTraits, EmitCInterfaces, hasSideEffects
- **[mlir]** Tosa VariableOp parsing API changed
  - Old: `ParseResult parseTypeOrAttr(OpAsmParser &parser, TypeAttr &typeAttr, Attribute &initialValue);`
  - New: `ParseResult parseVariableOpTypeOrInitialValue(OpAsmParser &parser, TypeAttr &typeAttr, Attribute &initialValue);`
  - Grep patterns: parseTypeOrAttr, parseVariableOpTypeOrInitialValue, VariableOp
- **[mlir]** Transform dialect attributes moved to separate TableGen file
  - Old: `Transform dialect ops defined in TransformOps.td`
  - New: `Transform attributes defined in TransformAttrs.td with separate CMake target`
  - Grep patterns: TransformAttrs.h.inc, TransformAttrs.cpp.inc, MLIRTransformDialectAttributesIncGen
- **[mlir]** DataFlow analysis framework adds visitCallOperation and visitCallableOperation methods
  - Old: `class SparseForwardDataFlowAnalysis`
  - New: `class SparseForwardDataFlowAnalysis with virtual visitCallOperation and visitCallableOperation`
  - Grep patterns: visitCallOperation, visitCallableOperation, SparseAnalysis.h
- **[mlir]** Pass printAsTextualPipeline API adds optional pretty parameter
  - Old: `void printAsTextualPipeline(raw_ostream &os);`
  - New: `void printAsTextualPipeline(raw_ostream &os, bool pretty = false);`
  - Grep patterns: printAsTextualPipeline, Pass.h, PassManager.h
- **[mlir]** LLVMIR dialect llvm.call op adds no_inline and reciprocal_estimates attributes
  - Old: `llvm.call @func(%arg0) : (i32) -> i32`
  - New: `llvm.call @func(%arg0) {no_inline, reciprocal_estimates = "..."} : (i32) -> i32`
  - Grep patterns: llvm.call, no_inline, reciprocal_estimates, LLVMOps.td
- **[mlir]** NVVM dialect adds PrefetchOp with cache eviction priority
  - Old: `nvvm.prefetch`
  - New: `nvvm.prefetch with evictPriority attribute`
  - Grep patterns: PrefetchOp, evictPriority, NVVMOps.td
- **[mlir]** ArmNeon and ArmSVE dialects add TransformOps subdirectories
  - Old: `No transform ops for ArmNeon/ArmSVE`
  - New: `mlir/Dialect/ArmNeon/TransformOps/ and mlir/Dialect/ArmSVE/TransformOps/`
  - Grep patterns: ArmNeonVectorTransformOps, ArmSVEVectorTransformOps, registerTransformDialectExtension
- **[mlir]** Mesh dialect adds TraversalOrder enum for sharding propagation
  - Old: `No traversal order specification`
  - New: `enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }`
  - Grep patterns: TraversalOrder, Forward, Backward, Mesh/Transforms/Passes.td
- **[mlir]** Bufferization DeallocationState constructor requires SymbolTableCollection
  - Old: `DeallocationState(Operation *op);`
  - New: `DeallocationState(Operation *op, SymbolTableCollection &symbolTables);`
  - Grep patterns: DeallocationState, BufferDeallocationOpInterface.h
- **[mlir]** SCF TileUsingInterface parameter renamed from tileSize to tileSizes
  - Old: `ArrayRef<OpFoldResult> tileSize`
  - New: `ArrayRef<OpFoldResult> tileSizes`
  - Grep patterns: tileSize, tileSizes, TileUsingInterface.h
- **[mlir]** Tensor dialect adds populateFoldCollapseExtractPatterns
  - Old: `No fold collapse extract patterns`
  - New: `void populateFoldCollapseExtractPatterns(RewritePatternSet &patterns);`
  - Grep patterns: populateFoldCollapseExtractPatterns, Tensor.h
- **[mlir]** Tensor dialect adds RuntimeOpVerification registration
  - Old: `No runtime op verification for tensor ops`
  - New: `void registerRuntimeVerifiableOpInterfaceExternalModels(DialectRegistry &registry);`
  - Grep patterns: registerRuntimeVerifiableOpInterfaceExternalModels, RuntimeOpVerification.h
- **[mlir]** XeGPU dialect adds utility functions for layout and value extraction
  - Old: `No layout utility functions`
  - New: `getLayoutName, getLayoutAttr, setLayoutAttr, extractVectorsWithShapeFromValue`
  - Grep patterns: getLayoutName, getLayoutAttr, XeGPUUtils.h
- **[mlir]** Linalg Transforms adds LinalgPaddingOptions and PadTilingInterfaceOptions
  - Old: `LinalgPaddingOptions only`
  - New: `PadTilingInterfaceOptions with padding values, dimensions, and sizes`
  - Grep patterns: PadTilingInterfaceOptions, setSizeToPadTo, setPaddingValues, Transforms.h
- **[mlir]** Builders.h adds getF8E8M0Type and changes default parameters from std::nullopt to {}
  - Old: `createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt);`
  - New: `createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {});`
  - Grep patterns: getF8E8M0Type, createBlock, std::nullopt, Builders.h
- **[mlir]** BuiltinTypes getShape() returns empty ArrayRef instead of std::nullopt
  - Old: `ArrayRef<int64_t> getShape() const { return std::nullopt; }`
  - New: `ArrayRef<int64_t> getShape() const { return {}; }`
  - Grep patterns: getShape, std::nullopt, BuiltinTypes.td
- **[mlir]** IR Location.h adds findInstanceOfOrUnknown template method
  - Old: `No findInstanceOfOrUnknown method`
  - New: `LocationAttr findInstanceOfOrUnknown()`
  - Grep patterns: findInstanceOfOrUnknown, Location.h
- **[mlir]** OperationSupport.h LLVM_MARK_AS_BITMASK_ENUM updated to IgnoreProperties
  - Old: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)`
  - New: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)`
  - Grep patterns: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties, OperationSupport.h
- **[mlir]** PatternMatch.h mergeBlocks adds default empty ValueRange parameter
  - Old: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues);`
  - New: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {});`
  - Grep patterns: mergeBlocks, PatternMatch.h
- **[mlir]** Region.h RegionRange constructor default parameter changed from std::nullopt to {}
  - Old: `RegionRange(MutableArrayRef<Region> regions = std::nullopt);`
  - New: `RegionRange(MutableArrayRef<Region> regions = {});`
  - Grep patterns: RegionRange, std::nullopt, Region.h
- **[mlir]** TypeRange constructor default parameter changed from std::nullopt to {}
  - Old: `TypeRange(ArrayRef<Type> types = std::nullopt);`
  - New: `TypeRange(ArrayRef<Type> types = {});`
  - Grep patterns: TypeRange, std::nullopt, TypeRange.h
- **[mlir]** ValueRange constructor default parameter changed from std::nullopt to {}
  - Old: `ValueRange(ArrayRef<Value> values = std::nullopt);`
  - New: `ValueRange(ArrayRef<Value> values = {});`
  - Grep patterns: ValueRange, std::nullopt, ValueRange.h
- **[mlir]** BlockSupport.h BlockRange constructor default parameter changed from std::nullopt to {}
  - Old: `BlockRange(ArrayRef<Block *> blocks = std::nullopt);`
  - New: `BlockRange(ArrayRef<Block *> blocks = {});`
  - Grep patterns: BlockRange, std::nullopt, BlockSupport.h
- **[mlir]** ControlFlowInterfaces adds branch weight verification functions
  - Old: `No verifyBranchWeights or verifyRegionBranchWeights`
  - New: `LogicalResult verifyBranchWeights(Operation *op); LogicalResult verifyRegionBranchWeights(Operation *op);`
  - Grep patterns: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces.h
- **[mlir]** FrozenRewritePatternSet constructor adds default empty ArrayRef parameters
  - Old: `FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels, ArrayRef<std::string> enabledPatternLabels);`
  - New: `FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels = {}, ArrayRef<std::string> enabledPatternLabels = {});`
  - Grep patterns: FrozenRewritePatternSet, disabledPatternLabels, enabledPatternLabels
- **[mlir]** Transforms passes add default empty ArrayRef parameters
  - Old: `ArrayRef<std::string> disabledPatterns, ArrayRef<std::string> enabledPatterns`
  - New: `ArrayRef<std::string> disabledPatterns = {}, ArrayRef<std::string> enabledPatterns = {}`
  - Grep patterns: disabledPatterns, enabledPatterns, Transforms/Passes.h
- **[mlir]** PDLL TupleType::get adds default empty ArrayRef parameter
  - Old: `static TupleType get(Context &context, ArrayRef<Type> elementTypes);`
  - New: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = {});`
  - Grep patterns: TupleType::get, elementTypes, PDLL/AST/Types.h
- **[mlir]** LSP server adds workDoneProgress capability
  - Old: `No workDoneProgress field`
  - New: `bool workDoneProgress = false;`
  - Grep patterns: workDoneProgress, Protocol.h
- **[mlir]** LSP server adds MlirLspRegistryFunction header
  - Old: `No MlirLspRegistryFunction.h`
  - New: `mlir/Tools/mlir-lsp-server/MlirLspRegistryFunction.h with DialectRegistryFn typedef`
  - Grep patterns: MlirLspRegistryFunction, DialectRegistryFn, MlirLspServerMain.h
- **[mlir]** Arith dialect adds F4E2M1FN support and scaling operations
  - Old: `No F4E2M1FN or scaling operations`
  - New: `arith.extf_scaled and arith.truncf_scaled with scale values`
  - Grep patterns: F4E2M1FN, extf_scaled, truncf_scaled, ArithOps.td
- **[mlir]** Arith Transforms adds populateExpandF4E2M1Patterns and populateExpandScalingExtTruncPatterns
  - Old: `No F4E2M1 or scaling expansion patterns`
  - New: `void populateExpandF4E2M1Patterns(RewritePatternSet &patterns); void populateExpandScalingExtTruncPatterns(RewritePatternSet &patterns);`
  - Grep patterns: populateExpandF4E2M1Patterns, populateExpandScalingExtTruncPatterns, Arith/Transforms/Passes.h
- **[mlir]** AMDGPU dialect adds ScaledExtPackedOp
  - Old: `No scaled_ext_packed operation`
  - New: `amdgpu.scaled_ext_packed with source, scale, and index operands`
  - Grep patterns: ScaledExtPackedOp, scaled_ext_packed, AMDGPU.td
- **[mlir]** AMDGPU Transforms adds populateAmdgpuResolveStridedMetadataPatterns and populateAmdgpuTransferReadToLoadPatterns with TypeConverter parameter
  - Old: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns);`
  - New: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, TypeConverter &typeConverter);`
  - Grep patterns: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, AMDGPU/Transforms/Passes.h
- **[mlir]** AMX dialect adds registerConvertAMXToLLVMInterface
  - Old: `No registerConvertAMXToLLVMInterface`
  - New: `void registerConvertAMXToLLVMInterface(DialectRegistry &registry);`
  - Grep patterns: registerConvertAMXToLLVMInterface, AMX/Transforms.h
- **[mlir]** Affine Transforms adds lowerAffineDelinearizeIndexOp and lowerAffineLinearizeIndexOp
  - Old: `No delinearize/linearize lowering functions`
  - New: `LogicalResult lowerAffineDelinearizeIndexOp(RewriterBase &rewriter, AffineDelinearizeIndexOp op); LogicalResult lowerAffineLinearizeIndexOp(RewriterBase &rewriter, AffineLinearizeIndexOp op);`
  - Grep patterns: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp, Affine/Transforms/Transforms.h
- **[mlir]** ArmSVE Transforms adds populateLowerContractionToSVEI8MMPatternPatterns
  - Old: `No SVE I8MM contraction lowering patterns`
  - New: `void populateLowerContractionToSVEI8MMPatternPatterns(RewritePatternSet &patterns);`
  - Grep patterns: populateLowerContractionToSVEI8MMPatternPatterns, ArmSVE/Transforms/Transforms.h
- **[mlir]** Linalg Utils padding parameter renamed from pad to padding
  - Old: `Value source, Value pad, bool nofold`
  - New: `Value source, Value padding, bool nofold`
  - Grep patterns: padding, Linalg/Utils/Utils.h
- **[mlir]** Mesh IR removes maybeInsertTargetShardingAnnotation function
  - Old: `void maybeInsertTargetShardingAnnotation(MeshSharding sharding, Operation *op);`
  - New: `Function removed`
  - Grep patterns: maybeInsertTargetShardingAnnotation, Mesh/IR/MeshOps.h
- **[mlir]** Bufferization Transforms deallocateBuffersOwnershipBased returns FailureOr
  - Old: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, const BufferizationOptions &options);`
  - New: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, const BufferizationOptions &options);`
  - Grep patterns: deallocateBuffersOwnershipBased, Bufferization/Transforms/Passes.h
- **[mlir]** OpenACC dialect adds getEnclosingComputeOp function
  - Old: `No getEnclosingComputeOp`
  - New: `mlir::Operation *getEnclosingComputeOp(mlir::Region &region);`
  - Grep patterns: getEnclosingComputeOp, OpenACC.h
- **[mlir]** OpenACC dialect adds hasParallelismFlag and hasDefaultGangWorkerVector methods
  - Old: `No hasParallelismFlag or hasDefaultGangWorkerVector`
  - New: `bool hasParallelismFlag(DeviceType); bool hasDefaultGangWorkerVector();`
  - Grep patterns: hasParallelismFlag, hasDefaultGangWorkerVector, OpenACCOps.td
- **[mlir]** SPIRV dialect CooperativeMatrixType adds cloneWith method
  - Old: `No cloneWith method`
  - New: `CooperativeMatrixType cloneWith(std::optional<ArrayRef<int64_t>> shape, Type elementType) const;`
  - Grep patterns: cloneWith, CooperativeMatrixType, SPIRVTypes.h
- **[mlir]** SPIRV dialect adds getShape method to shaped types
  - Old: `No getShape method`
  - New: `ArrayRef<int64_t> getShape() const;`
  - Grep patterns: getShape, SPIRVTypes.h
- **[mlir]** SPIRV dialect adds operator ShapedType conversion
  - Old: `No operator ShapedType`
  - New: `operator ShapedType() const { return llvm::cast<ShapedType>(*this); }`
  - Grep patterns: operator ShapedType, SPIRVTypes.h
- **[mlir]** Tosa dialect adds hasUniqueConstantScatterIndices utility
  - Old: `No hasUniqueConstantScatterIndices`
  - New: `bool hasUniqueConstantScatterIndices(ShapedType indicesType, ArrayRef<int64_t> scatterDims);`
  - Grep patterns: hasUniqueConstantScatterIndices, Tosa/Utils/ConversionUtils.h
- **[mlir]** Tosa dialect VariableOp adds getVariableType helper
  - Old: `No getVariableType function`
  - New: `RankedTensorType getVariableType(VariableOp variableOp);`
  - Grep patterns: getVariableType, VariableOp, Tosa/IR/TosaOps.h
- **[mlir]** Vector dialect deprecates getRes in favor of getResult
  - Old: `::mlir::Value getRes()`
  - New: `[[deprecated("Use getResult instead!")]] ::mlir::Value getRes()`
  - Grep patterns: getRes, getResult, VectorOps.td
- **[mlir]** Linalg LinalgInterfaces indexing maps iteration order changed
  - Old: `auto range = $_op.getIndexingMaps()`
  - New: `auto indexingMaps = $_op.getIndexingMaps()`
  - Grep patterns: getIndexingMaps, LinalgInterfaces.td
- **[mlir]** Linalg TransformOps adds pad operation with padding dimensions and sizes
  - Old: `No pad operation in transform dialect`
  - New: `transform.structured.pad with paddingDimensions and paddingSizes`
  - Grep patterns: transform.structured.pad, paddingDimensions, paddingSizes, LinalgTransformOps.td
- **[mlir]** Tensor Utils dynOutDims parameter removed
  - Old: `SmallVector<Value> dynOutDims = {}`
  - New: `Parameter removed from function signature`
  - Grep patterns: dynOutDims, Tensor/Utils/Utils.h
- **[mlir]** Constraints.td AttrTypeConstraint and AttrConstraint updated
  - Old: `class AttrConstraint<Pred predicate, string summary = "">`
  - New: `class AttrConstraint<Pred predicate, string summary = "", string cppClassName = "">`
  - Grep patterns: AttrTypeConstraint, AttrConstraint, Constraints.td
- **[mlir]** OpBase.td adds ShapedTypeMatchesElementCountAndTypes constraint
  - Old: `No ShapedTypeMatchesElementCountAndTypes`
  - New: `class ShapedTypeMatchesElementCountAndTypes<string shapedArg, string elementsArg>`
  - Grep patterns: ShapedTypeMatchesElementCountAndTypes, OpBase.td
- **[mlir]** Conversion LLVMCommon Pattern adds ConvertOpInterfaceToLLVMPattern
  - Old: `No ConvertOpInterfaceToLLVMPattern`
  - New: `class ConvertOpInterfaceToLLVMPattern : public ConvertToLLVMPattern`
  - Grep patterns: ConvertOpInterfaceToLLVMPattern, LLVMCommon/Pattern.h
- **[mlir]** XeGPU dialect fixes variable name in memrefType.getStridesAndOffset
  - Old: `auto [strides, offset] = memrefType.getStridesAndOffset();`
  - New: `auto [strides, _] = memrefType.getStridesAndOffset();`
  - Grep patterns: getStridesAndOffset, XeGPUOps.td
- **[mlir]** XeGPU Transforms adds block operation summary
  - Old: `No summary for block pass`
  - New: `let summary = "Block XeGPU ops into smaller size.";`
  - Grep patterns: Block XeGPU ops, XeGPU/Transforms/Passes.td
- **[mlir]** ReshapeOpsUtils fixes variable name in shape comparison
  - Old: `llvm::count_if(srcSubShape, ShapedType::isDynamic) >= 2`
  - New: `llvm::count_if(resultSubShape, ShapedType::isDynamic) >= 2`
  - Grep patterns: resultSubShape, ReshapeOpsUtils.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to IR API for ABI stability
OLD_API: bool hasNonNullAttr(bool AllowUndefOrPoison = true) const;
NEW_API: LLVM_ABI bool hasNonNullAttr(bool AllowUndefOrPoison = true) const;
GREP_PATTERNS: hasNonNullAttr, hasByValAttr, hasNoCaptureAttr, Argument::
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes.h API marked with LLVM_ABI for stability
OLD_API: static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0);
NEW_API: LLVM_ABI static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0);
GREP_PATTERNS: Attribute::get, AttributeSet::get, AttributeList::get
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants.h API marked with LLVM_ABI for stability
OLD_API: static ConstantInt *getTrue(LLVMContext &Context);
NEW_API: LLVM_ABI static ConstantInt *getTrue(LLVMContext &Context);
GREP_PATTERNS: ConstantInt::get, ConstantFP::get, ConstantArray::get
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock.h API marked with LLVM_ABI for stability
OLD_API: explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr);
NEW_API: LLVM_ABI explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr);
GREP_PATTERNS: BasicBlock::, getModule, removeFromParent, splitBasicBlock
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ConstantRange.h API marked with LLVM_ABI for stability
OLD_API: explicit ConstantRange(uint32_t BitWidth, bool isFullSet);
NEW_API: LLVM_ABI explicit ConstantRange(uint32_t BitWidth, bool isFullSet);
GREP_PATTERNS: ConstantRange::, intersectWith, unionWith, binaryOp
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DataLayout.h API marked with LLVM_ABI for stability
OLD_API: explicit DataLayout(StringRef LayoutString);
NEW_API: LLVM_ABI explicit DataLayout(StringRef LayoutString);
GREP_PATTERNS: DataLayout::, getPointerSize, getABITypeAlign, getStructLayout
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DIBuilder.h API marked with LLVM_ABI for stability
OLD_API: explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr);
NEW_API: LLVM_ABI explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr);
GREP_PATTERNS: DIBuilder::, createFunction, createClassType, createStructType
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: PURE_WINDOWS CMake variable removed, use WIN32 instead
OLD_API: if( WIN32 AND NOT CYGWIN ) set(PURE_WINDOWS 1) endif()
NEW_API: if(NOT WIN32) ... endif()
GREP_PATTERNS: PURE_WINDOWS, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: HAVE_SYS_IOCTL_H added to CMake configuration
OLD_API: set(HAVE_UNISTD_H 1)
NEW_API: set(HAVE_UNISTD_H 1) set(HAVE_SYS_IOCTL_H 1)
GREP_PATTERNS: HAVE_SYS_IOCTL_H, check_include_file
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArrayRef(std::nullopt) replaced with ArrayRef({}) throughout MLIR
OLD_API: ArrayRef<Type> types = std::nullopt
NEW_API: ArrayRef<Type> types = {}
GREP_PATTERNS: std::nullopt, TypeRange, ValueRange, BlockRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolTableCollection methods made virtual for extensibility
OLD_API: Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol);
NEW_API: virtual Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol);
GREP_PATTERNS: SymbolTableCollection, lookupSymbolIn, lookupNearestSymbolFrom
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BufferizableOpInterface getBufferType returns BufferLikeType instead of BaseMemRefType
OLD_API: FailureOr<BaseMemRefType> getBufferType(Value value, const BufferizationOptions &options);
NEW_API: FailureOr<BufferLikeType> getBufferType(Value value, const BufferizationOptions &options);
GREP_PATTERNS: getBufferType, BufferLikeType, BufferizableOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow branch_weights attribute added to cf.cond_br
OLD_API: cf.cond_br %cond, ^bb1, ^bb2
NEW_API: cf.cond_br %cond, ^bb1, ^bb2 {branch_weights = array<i32: 1, 1>}
GREP_PATTERNS: branch_weights, cf.cond_br, ControlFlowOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect replaced traits with interfaces
OLD_API: #include "mlir/Dialect/EmitC/IR/EmitCTraits.h"
NEW_API: #include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"
GREP_PATTERNS: EmitCTraits, EmitCInterfaces, hasSideEffects
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg padding API refactored with new PadTilingInterfaceOptions
OLD_API: LinalgPaddingOptions
NEW_API: PadTilingInterfaceOptions with setSizeToPadTo, setPaddingValues, setPaddingDimensions
GREP_PATTERNS: LinalgPaddingOptions, PadTilingInterfaceOptions, rewriteAsPaddedOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa VariableOp parsing API changed
OLD_API: ParseResult parseTypeOrAttr(OpAsmParser &parser, TypeAttr &typeAttr, Attribute &initialValue);
NEW_API: ParseResult parseVariableOpTypeOrInitialValue(OpAsmParser &parser, TypeAttr &typeAttr, Attribute &initialValue);
GREP_PATTERNS: parseTypeOrAttr, parseVariableOpTypeOrInitialValue, VariableOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform dialect attributes moved to separate TableGen file
OLD_API: Transform dialect ops defined in TransformOps.td
NEW_API: Transform attributes defined in TransformAttrs.td with separate CMake target
GREP_PATTERNS: TransformAttrs.h.inc, TransformAttrs.cpp.inc, MLIRTransformDialectAttributesIncGen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework adds visitCallOperation and visitCallableOperation methods
OLD_API: class SparseForwardDataFlowAnalysis
NEW_API: class SparseForwardDataFlowAnalysis with virtual visitCallOperation and visitCallableOperation
GREP_PATTERNS: visitCallOperation, visitCallableOperation, SparseAnalysis.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pass printAsTextualPipeline API adds optional pretty parameter
OLD_API: void printAsTextualPipeline(raw_ostream &os);
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false);
GREP_PATTERNS: printAsTextualPipeline, Pass.h, PassManager.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect llvm.call op adds no_inline and reciprocal_estimates attributes
OLD_API: llvm.call @func(%arg0) : (i32) -> i32
NEW_API: llvm.call @func(%arg0) {no_inline, reciprocal_estimates = "..."} : (i32) -> i32
GREP_PATTERNS: llvm.call, no_inline, reciprocal_estimates, LLVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect adds PrefetchOp with cache eviction priority
OLD_API: nvvm.prefetch
NEW_API: nvvm.prefetch with evictPriority attribute
GREP_PATTERNS: PrefetchOp, evictPriority, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon and ArmSVE dialects add TransformOps subdirectories
OLD_API: No transform ops for ArmNeon/ArmSVE
NEW_API: mlir/Dialect/ArmNeon/TransformOps/ and mlir/Dialect/ArmSVE/TransformOps/
GREP_PATTERNS: ArmNeonVectorTransformOps, ArmSVEVectorTransformOps, registerTransformDialectExtension
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect adds TraversalOrder enum for sharding propagation
OLD_API: No traversal order specification
NEW_API: enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }
GREP_PATTERNS: TraversalOrder, Forward, Backward, Mesh/Transforms/Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization DeallocationState constructor requires SymbolTableCollection
OLD_API: DeallocationState(Operation *op);
NEW_API: DeallocationState(Operation *op, SymbolTableCollection &symbolTables);
GREP_PATTERNS: DeallocationState, BufferDeallocationOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface parameter renamed from tileSize to tileSizes
OLD_API: ArrayRef<OpFoldResult> tileSize
NEW_API: ArrayRef<OpFoldResult> tileSizes
GREP_PATTERNS: tileSize, tileSizes, TileUsingInterface.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect adds populateFoldCollapseExtractPatterns
OLD_API: No fold collapse extract patterns
NEW_API: void populateFoldCollapseExtractPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateFoldCollapseExtractPatterns, Tensor.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect adds RuntimeOpVerification registration
OLD_API: No runtime op verification for tensor ops
NEW_API: void registerRuntimeVerifiableOpInterfaceExternalModels(DialectRegistry &registry);
GREP_PATTERNS: registerRuntimeVerifiableOpInterfaceExternalModels, RuntimeOpVerification.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect adds utility functions for layout and value extraction
OLD_API: No layout utility functions
NEW_API: getLayoutName, getLayoutAttr, setLayoutAttr, extractVectorsWithShapeFromValue
GREP_PATTERNS: getLayoutName, getLayoutAttr, XeGPUUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms adds LinalgPaddingOptions and PadTilingInterfaceOptions
OLD_API: LinalgPaddingOptions only
NEW_API: PadTilingInterfaceOptions with padding values, dimensions, and sizes
GREP_PATTERNS: PadTilingInterfaceOptions, setSizeToPadTo, setPaddingValues, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Builders.h adds getF8E8M0Type and changes default parameters from std::nullopt to {}
OLD_API: createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt);
NEW_API: createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {});
GREP_PATTERNS: getF8E8M0Type, createBlock, std::nullopt, Builders.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinTypes getShape() returns empty ArrayRef instead of std::nullopt
OLD_API: ArrayRef<int64_t> getShape() const { return std::nullopt; }
NEW_API: ArrayRef<int64_t> getShape() const { return {}; }
GREP_PATTERNS: getShape, std::nullopt, BuiltinTypes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Location.h adds findInstanceOfOrUnknown template method
OLD_API: No findInstanceOfOrUnknown method
NEW_API: LocationAttr findInstanceOfOrUnknown()
GREP_PATTERNS: findInstanceOfOrUnknown, Location.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OperationSupport.h LLVM_MARK_AS_BITMASK_ENUM updated to IgnoreProperties
OLD_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)
NEW_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)
GREP_PATTERNS: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties, OperationSupport.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch.h mergeBlocks adds default empty ValueRange parameter
OLD_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues);
NEW_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {});
GREP_PATTERNS: mergeBlocks, PatternMatch.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Region.h RegionRange constructor default parameter changed from std::nullopt to {}
OLD_API: RegionRange(MutableArrayRef<Region> regions = std::nullopt);
NEW_API: RegionRange(MutableArrayRef<Region> regions = {});
GREP_PATTERNS: RegionRange, std::nullopt, Region.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeRange constructor default parameter changed from std::nullopt to {}
OLD_API: TypeRange(ArrayRef<Type> types = std::nullopt);
NEW_API: TypeRange(ArrayRef<Type> types = {});
GREP_PATTERNS: TypeRange, std::nullopt, TypeRange.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ValueRange constructor default parameter changed from std::nullopt to {}
OLD_API: ValueRange(ArrayRef<Value> values = std::nullopt);
NEW_API: ValueRange(ArrayRef<Value> values = {});
GREP_PATTERNS: ValueRange, std::nullopt, ValueRange.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BlockSupport.h BlockRange constructor default parameter changed from std::nullopt to {}
OLD_API: BlockRange(ArrayRef<Block *> blocks = std::nullopt);
NEW_API: BlockRange(ArrayRef<Block *> blocks = {});
GREP_PATTERNS: BlockRange, std::nullopt, BlockSupport.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces adds branch weight verification functions
OLD_API: No verifyBranchWeights or verifyRegionBranchWeights
NEW_API: LogicalResult verifyBranchWeights(Operation *op); LogicalResult verifyRegionBranchWeights(Operation *op);
GREP_PATTERNS: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FrozenRewritePatternSet constructor adds default empty ArrayRef parameters
OLD_API: FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels, ArrayRef<std::string> enabledPatternLabels);
NEW_API: FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels = {}, ArrayRef<std::string> enabledPatternLabels = {});
GREP_PATTERNS: FrozenRewritePatternSet, disabledPatternLabels, enabledPatternLabels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms passes add default empty ArrayRef parameters
OLD_API: ArrayRef<std::string> disabledPatterns, ArrayRef<std::string> enabledPatterns
NEW_API: ArrayRef<std::string> disabledPatterns = {}, ArrayRef<std::string> enabledPatterns = {}
GREP_PATTERNS: disabledPatterns, enabledPatterns, Transforms/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDLL TupleType::get adds default empty ArrayRef parameter
OLD_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes);
NEW_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = {});
GREP_PATTERNS: TupleType::get, elementTypes, PDLL/AST/Types.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LSP server adds workDoneProgress capability
OLD_API: No workDoneProgress field
NEW_API: bool workDoneProgress = false;
GREP_PATTERNS: workDoneProgress, Protocol.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LSP server adds MlirLspRegistryFunction header
OLD_API: No MlirLspRegistryFunction.h
NEW_API: mlir/Tools/mlir-lsp-server/MlirLspRegistryFunction.h with DialectRegistryFn typedef
GREP_PATTERNS: MlirLspRegistryFunction, DialectRegistryFn, MlirLspServerMain.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect adds F4E2M1FN support and scaling operations
OLD_API: No F4E2M1FN or scaling operations
NEW_API: arith.extf_scaled and arith.truncf_scaled with scale values
GREP_PATTERNS: F4E2M1FN, extf_scaled, truncf_scaled, ArithOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith Transforms adds populateExpandF4E2M1Patterns and populateExpandScalingExtTruncPatterns
OLD_API: No F4E2M1 or scaling expansion patterns
NEW_API: void populateExpandF4E2M1Patterns(RewritePatternSet &patterns); void populateExpandScalingExtTruncPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateExpandF4E2M1Patterns, populateExpandScalingExtTruncPatterns, Arith/Transforms/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect adds ScaledExtPackedOp
OLD_API: No scaled_ext_packed operation
NEW_API: amdgpu.scaled_ext_packed with source, scale, and index operands
GREP_PATTERNS: ScaledExtPackedOp, scaled_ext_packed, AMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU Transforms adds populateAmdgpuResolveStridedMetadataPatterns and populateAmdgpuTransferReadToLoadPatterns with TypeConverter parameter
OLD_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns);
NEW_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, TypeConverter &typeConverter);
GREP_PATTERNS: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, AMDGPU/Transforms/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect adds registerConvertAMXToLLVMInterface
OLD_API: No registerConvertAMXToLLVMInterface
NEW_API: void registerConvertAMXToLLVMInterface(DialectRegistry &registry);
GREP_PATTERNS: registerConvertAMXToLLVMInterface, AMX/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Transforms adds lowerAffineDelinearizeIndexOp and lowerAffineLinearizeIndexOp
OLD_API: No delinearize/linearize lowering functions
NEW_API: LogicalResult lowerAffineDelinearizeIndexOp(RewriterBase &rewriter, AffineDelinearizeIndexOp op); LogicalResult lowerAffineLinearizeIndexOp(RewriterBase &rewriter, AffineLinearizeIndexOp op);
GREP_PATTERNS: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp, Affine/Transforms/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE Transforms adds populateLowerContractionToSVEI8MMPatternPatterns
OLD_API: No SVE I8MM contraction lowering patterns
NEW_API: void populateLowerContractionToSVEI8MMPatternPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, ArmSVE/Transforms/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Utils padding parameter renamed from pad to padding
OLD_API: Value source, Value pad, bool nofold
NEW_API: Value source, Value padding, bool nofold
GREP_PATTERNS: pad, padding, Linalg/Utils/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh IR removes maybeInsertTargetShardingAnnotation function
OLD_API: void maybeInsertTargetShardingAnnotation(MeshSharding sharding, Operation *op);
NEW_API: Function removed
GREP_PATTERNS: maybeInsertTargetShardingAnnotation, Mesh/IR/MeshOps.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization Transforms deallocateBuffersOwnershipBased returns FailureOr
OLD_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, const BufferizationOptions &options);
NEW_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, const BufferizationOptions &options);
GREP_PATTERNS: deallocateBuffersOwnershipBased, Bufferization/Transforms/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect adds getEnclosingComputeOp function
OLD_API: No getEnclosingComputeOp
NEW_API: mlir::Operation *getEnclosingComputeOp(mlir::Region &region);
GREP_PATTERNS: getEnclosingComputeOp, OpenACC.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect adds hasParallelismFlag and hasDefaultGangWorkerVector methods
OLD_API: No hasParallelismFlag or hasDefaultGangWorkerVector
NEW_API: bool hasParallelismFlag(DeviceType); bool hasDefaultGangWorkerVector();
GREP_PATTERNS: hasParallelismFlag, hasDefaultGangWorkerVector, OpenACCOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect CooperativeMatrixType adds cloneWith method
OLD_API: No cloneWith method
NEW_API: CooperativeMatrixType cloneWith(std::optional<ArrayRef<int64_t>> shape, Type elementType) const;
GREP_PATTERNS: cloneWith, CooperativeMatrixType, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect adds getShape method to shaped types
OLD_API: No getShape method
NEW_API: ArrayRef<int64_t> getShape() const;
GREP_PATTERNS: getShape, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect adds operator ShapedType conversion
OLD_API: No operator ShapedType
NEW_API: operator ShapedType() const { return llvm::cast<ShapedType>(*this); }
GREP_PATTERNS: operator ShapedType, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect adds hasUniqueConstantScatterIndices utility
OLD_API: No hasUniqueConstantScatterIndices
NEW_API: bool hasUniqueConstantScatterIndices(ShapedType indicesType, ArrayRef<int64_t> scatterDims);
GREP_PATTERNS: hasUniqueConstantScatterIndices, Tosa/Utils/ConversionUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect VariableOp adds getVariableType helper
OLD_API: No getVariableType function
NEW_API: RankedTensorType getVariableType(VariableOp variableOp);
GREP_PATTERNS: getVariableType, VariableOp, Tosa/IR/TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect deprecates getRes in favor of getResult
OLD_API: ::mlir::Value getRes()
NEW_API: [[deprecated("Use getResult instead!")]] ::mlir::Value getRes()
GREP_PATTERNS: getRes, getResult, VectorOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgInterfaces indexing maps iteration order changed
OLD_API: auto range = $_op.getIndexingMaps()
NEW_API: auto indexingMaps = $_op.getIndexingMaps()
GREP_PATTERNS: getIndexingMaps, LinalgInterfaces.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg TransformOps adds pad operation with padding dimensions and sizes
OLD_API: No pad operation in transform dialect
NEW_API: transform.structured.pad with paddingDimensions and paddingSizes
GREP_PATTERNS: transform.structured.pad, paddingDimensions, paddingSizes, LinalgTransformOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor Utils dynOutDims parameter removed
OLD_API: SmallVector<Value> dynOutDims = {}
NEW_API: Parameter removed from function signature
GREP_PATTERNS: dynOutDims, Tensor/Utils/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Constraints.td AttrTypeConstraint and AttrConstraint updated
OLD_API: class AttrConstraint<Pred predicate, string summary = "">
NEW_API: class AttrConstraint<Pred predicate, string summary = "", string cppClassName = "">
GREP_PATTERNS: AttrTypeConstraint, AttrConstraint, Constraints.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpBase.td adds ShapedTypeMatchesElementCountAndTypes constraint
OLD_API: No ShapedTypeMatchesElementCountAndTypes
NEW_API: class ShapedTypeMatchesElementCountAndTypes<string shapedArg, string elementsArg>
GREP_PATTERNS: ShapedTypeMatchesElementCountAndTypes, OpBase.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion LLVMCommon Pattern adds ConvertOpInterfaceToLLVMPattern
OLD_API: No ConvertOpInterfaceToLLVMPattern
NEW_API: class ConvertOpInterfaceToLLVMPattern : public ConvertToLLVMPattern
GREP_PATTERNS: ConvertOpInterfaceToLLVMPattern, LLVMCommon/Pattern.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect fixes variable name in memrefType.getStridesAndOffset
OLD_API: auto [strides, offset] = memrefType.getStridesAndOffset();
NEW_API: auto [strides, _] = memrefType.getStridesAndOffset();
GREP_PATTERNS: getStridesAndOffset, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU Transforms adds block operation summary
OLD_API: No summary for block pass
NEW_API: let summary = "Block XeGPU ops into smaller size.";
GREP_PATTERNS: Block XeGPU ops, XeGPU/Transforms/Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ReshapeOpsUtils fixes variable name in shape comparison
OLD_API: llvm::count_if(srcSubShape, ShapedType::isDynamic) >= 2
NEW_API: llvm::count_if(resultSubShape, ShapedType::isDynamic) >= 2
GREP_PATTERNS: resultSubShape, ReshapeOpsUtils.h
---