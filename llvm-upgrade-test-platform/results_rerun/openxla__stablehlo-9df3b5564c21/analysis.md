# LLVM Changelog Analysis
**From:** af65cb68f553
**To:** 7a3356951053

## Breaking Changes

- **[mlir]** std::nullopt replaced with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
  - Old: `ArrayRef<T>(std::nullopt)`
  - New: `ArrayRef<T>({})`
  - Grep patterns: std::nullopt, ArrayRef, TypeRange, ValueRange, RegionRange, BlockRange
- **[mlir]** Affine min/max operations now support optional composeAffineMin parameter
  - Old: `makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)`
  - New: `makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)`
  - Grep patterns: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
- **[mlir]** AMDGPU pattern population functions now accept PatternBenefit parameter
  - Old: `populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)`
  - New: `populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, PatternBenefit benefit = 1)`
  - Grep patterns: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, populateAmdgpuEmulateAtomicsPatterns
- **[mlir]** Bufferization API changed from BaseMemRefType to BufferLikeType
  - Old: `FailureOr<BaseMemRefType> getBufferType(Value value, const BufferizationOptions &options)`
  - New: `FailureOr<BufferLikeType> getBufferType(Value value, const BufferizationOptions &options)`
  - Grep patterns: getBufferType, BufferLikeType, BaseMemRefType, asMemRefType
- **[mlir]** Bufferization type interface verification now uses BufferLikeType
  - Old: `verifyCompatibleBufferType(BaseMemRefType bufferType)`
  - New: `verifyCompatibleBufferType(BufferLikeType bufferType)`
  - Grep patterns: verifyCompatibleBufferType, BufferLikeType, TensorLikeType
- **[mlir]** Control flow branch weights now use DenseI32ArrayAttr instead of operand ranges
  - Old: `cf::BranchOp with ValueRange trueOperands, ValueRange falseOperands`
  - New: `cf::BranchOp with OptionalAttr<DenseI32ArrayAttr> branch_weights`
  - Grep patterns: branch_weights, DenseI32ArrayAttr, cf::BranchOp
- **[mlir]** EmitC dialect replaced traits with interfaces
  - Old: `#include "mlir/Dialect/EmitC/IR/EmitCTraits.h"`
  - New: `#include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"`
  - Grep patterns: EmitCTraits, EmitCInterfaces, CExpression, hasSideEffects
- **[mlir]** LLVM function call utilities now require SymbolTableCollection parameter
  - Old: `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - New: `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreateMallocFn, SymbolTableCollection
- **[mlir]** Assert to LLVM conversion pattern signature changed
  - Old: `populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)`
  - New: `populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: populateAssertToLLVMConversionPattern, LLVMTypeConverter
- **[mlir]** Print call helper now requires SymbolTableCollection parameter
  - Old: `printCToOStream(OpBuilder &b, Value value, bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {})`
  - New: `printCToOStream(OpBuilder &b, Value value, bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: printCToOStream, SymbolTableCollection
- **[mlir]** Linalg utils padding parameter renamed from pad to padding
  - Old: `Value source, Value pad, bool nofold`
  - New: `Value source, Value padding, bool nofold`
  - Grep patterns: Value pad, Value padding, nofold
- **[mlir]** PDL op builder default argument changed from std::nullopt to {}
  - Old: `OpBuilder<(ins CArg<"ArrayRef<StringRef>", "std::nullopt">:$attrNames)>`
  - New: `OpBuilder<(ins CArg<"ArrayRef<StringRef>", "{}">:$attrNames)>`
  - Grep patterns: PDLOps, attrNames, std::nullopt
- **[mlir]** Vector dialect deprecated getRes() in favor of getResult()
  - Old: `Value getRes()`
  - New: `[[deprecated("Use getResult instead!")]] Value getRes()`
  - Grep patterns: getRes, getResult, vector::CreateMaskOp, vector::ExtractOp
- **[mlir]** XeGPU layout propagation analysis renamed from subgroup map propagation
  - Old: `subgroup map propagation analysis`
  - New: `layout propagation analysis`
  - Grep patterns: layout propagation, subgroup map
- **[mlir]** Block creation now uses {} instead of std::nullopt for default arguments
  - Old: `createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)`
  - New: `createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {})`
  - Grep patterns: createBlock, std::nullopt, TypeRange, ArrayRef<Location>
- **[mlir]** BuiltinAttributes default argument changed from std::nullopt to {}
  - Old: `AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "std::nullopt">:$value)>`
  - New: `AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "{}">:$value)>`
  - Grep patterns: NamedAttribute, std::nullopt, AttrBuilder
- **[mlir]** MemRefType getStridesAndOffset now const
  - Old: `std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset()`
  - New: `std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset() const`
  - Grep patterns: getStridesAndOffset, MemRefType
- **[mlir]** UnrankedMemRefType getShape now returns empty ArrayRef instead of std::nullopt
  - Old: `ArrayRef<int64_t> getShape() const { return std::nullopt; }`
  - New: `ArrayRef<int64_t> getShape() const { return {}; }`
  - Grep patterns: UnrankedMemRefType, getShape, std::nullopt
- **[mlir]** PatternMatch mergeBlocks now accepts ValueRange for argument values
  - Old: `void mergeBlocks(Block *source, Block *dest)`
  - New: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})`
  - Grep patterns: mergeBlocks, ValueRange
- **[mlir]** RegionRange default argument changed from std::nullopt to {}
  - Old: `RegionRange(MutableArrayRef<Region> regions = std::nullopt)`
  - New: `RegionRange(MutableArrayRef<Region> regions = {})`
  - Grep patterns: RegionRange, std::nullopt
- **[mlir]** TypeRange default argument changed from std::nullopt to {}
  - Old: `TypeRange(ArrayRef<Type> types = std::nullopt)`
  - New: `TypeRange(ArrayRef<Type> types = {})`
  - Grep patterns: TypeRange, std::nullopt
- **[mlir]** ValueRange default argument changed from std::nullopt to {}
  - Old: `ValueRange(ArrayRef<Value> values = std::nullopt)`
  - New: `ValueRange(ArrayRef<Value> values = {})`
  - Grep patterns: ValueRange, std::nullopt, OperandSegment
- **[mlir]** ValueBoundsOpInterface Variable constructor and comparison methods changed
  - Old: `Variable(AffineMap map, ArrayRef<Value> mapOperands)`
  - New: `getMap(), strongCompare(const Variable &lhs, ...), strongComparePos(int64_t lhsPos, ...)`
  - Grep patterns: ValueBoundsOpInterface, Variable, strongCompare, strongComparePos
- **[mlir]** FrozenRewritePatternSet default arguments changed from std::nullopt to {}
  - Old: `FrozenRewritePatternSet(ArrayRef<std::string> disabledPatternLabels = std::nullopt, ArrayRef<std::string> enabledPatternLabels = std::nullopt)`
  - New: `FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels = {}, ArrayRef<std::string> enabledPatternLabels = {})`
  - Grep patterns: FrozenRewritePatternSet, std::nullopt, disabledPatternLabels, enabledPatternLabels
- **[mlir]** PDLL TupleType default argument changed from std::nullopt to {}
  - Old: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)`
  - New: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})`
  - Grep patterns: TupleType, elementTypes, std::nullopt
- **[mlir]** DialectConversion replaceUsesOfBlockArgument now accepts ValueRange
  - Old: `void replaceUsesOfBlockArgument(BlockArgument from, Value to)`
  - New: `void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)`
  - Grep patterns: replaceUsesOfBlockArgument, BlockArgument, ValueRange
- **[mlir]** Transforms passes default arguments changed from std::nullopt to {}
  - Old: `createGreedyPatternRewriteDriver(ArrayRef<std::string> disabledPatterns = std::nullopt, ArrayRef<std::string> enabledPatterns = std::nullopt)`
  - New: `createGreedyPatternRewriteDriver(ArrayRef<std::string> disabledPatterns = {}, ArrayRef<std::string> enabledPatterns = {})`
  - Grep patterns: disabledPatterns, enabledPatterns, std::nullopt
- **[llvm]** IntrinsicInst accessor methods no longer use const_cast
  - Old: `Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }`
  - New: `Value *getLHS() const { return getArgOperand(0); }`
  - Grep patterns: IntrinsicInst, getLHS, getRHS, getDest, getSrc, getArgList, const_cast
- **[llvm]** IntrinsicInst getNameValue and getTargetValue now use stripPointerCasts and cast
  - Old: `Value *getNameValue() const { ... }, Value *getTargetValue() const { ... }`
  - New: `Value *getNameValue() const { return getArgOperand(0)->stripPointerCasts(); }, Value *getTargetValue() const { return cast<Value>(getArgOperand(2)); }`
  - Grep patterns: getNameValue, getTargetValue, stripPointerCasts, IntrinsicInst
- **[llvm]** IntrinsicInst getMCDCCondBitmapAddr now uses cast
  - Old: `Value *getMCDCCondBitmapAddr() const { ... }`
  - New: `Value *getMCDCCondBitmapAddr() const { return cast<Value>(getArgOperand(3)); }`
  - Grep patterns: getMCDCCondBitmapAddr, IntrinsicInst
- **[llvm]** RuntimeLibcalls now requires CodeGen.h and accepts FloatABI/EABI parameters
  - Old: `explicit RuntimeLibcallsInfo(const Triple &TT), void initLibcalls(const Triple &TT)`
  - New: `explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, EABI EABIVersion = EABI::Default, StringRef ABIName = ""), void initLibcalls(const Triple &TT, ExceptionHandling ExceptionModel, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)`
  - Grep patterns: RuntimeLibcallsInfo, initLibcalls, FloatABI, ExceptionHandling
- **[mlir]** Mesh simplifications now use cast<ShapedType> for type safety
  - Old: `auto inType = allReduceOp.getInput().getType()`
  - New: `auto inType = cast<ShapedType>(allReduceOp.getInput().getType())`
  - Grep patterns: Mesh/Transforms/Simplifications.h, cast<ShapedType>
- **[mlir]** Linalg interfaces now reorder indexing map access in generated code
  - Old: `auto range = $_op.getIndexingMaps(); auto indexingMaps = ...`
  - New: `auto indexingMaps = ...; auto range = $_op.getIndexingMaps()`
  - Grep patterns: LinalgInterfaces.td, getIndexingMaps
- **[cmake]** ASAN Windows linking changed to use dynamic runtime for all configurations
  - Old: `/wholearchive:clang_rt.asan-${arch}.lib /wholearchive:clang_rt.asan_cxx-${arch}.lib`
  - New: `clang_rt.asan_dynamic-${arch}.lib with /wholearchive:clang_rt.asan_static_runtime_thunk-${arch}.lib or /wholearchive:clang_rt.asan_dynamic_runtime_thunk-${arch}.lib`
  - Grep patterns: clang_rt.asan, Windows, HandleLLVMOptions.cmake
- **[cmake]** MLIR Python extension nanobind target detection simplified
  - Old: `Iterate over BUILDSYSTEM_TARGETS to find nanobind-* target`
  - New: `Get NB_LIBRARY_TARGET_NAME from LINK_LIBRARIES property of extension target`
  - Grep patterns: nanobind, NB_LIBRARY_TARGET_NAME, LINK_LIBRARIES, AddMLIRPython.cmake

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: std::nullopt replaced with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
OLD_API: ArrayRef<T>(std::nullopt)
NEW_API: ArrayRef<T>({})
GREP_PATTERNS: std::nullopt, ArrayRef, TypeRange, ValueRange, RegionRange, BlockRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine min/max operations now support optional composeAffineMin parameter
OLD_API: makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)
NEW_API: makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)
GREP_PATTERNS: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New affine min/max simplification functions added to Affine transforms
OLD_API: N/A
NEW_API: simplifyAffineMinOp, simplifyAffineMaxOp, simplifyAffineMinMaxOps
GREP_PATTERNS: simplifyAffineMinOp, simplifyAffineMaxOp, simplifyAffineMinMaxOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU pattern population functions now accept PatternBenefit parameter
OLD_API: populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)
NEW_API: populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, PatternBenefit benefit = 1)
GREP_PATTERNS: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, populateAmdgpuEmulateAtomicsPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization API changed from BaseMemRefType to BufferLikeType
OLD_API: FailureOr<BaseMemRefType> getBufferType(Value value, const BufferizationOptions &options)
NEW_API: FailureOr<BufferLikeType> getBufferType(Value value, const BufferizationOptions &options)
GREP_PATTERNS: getBufferType, BufferLikeType, BaseMemRefType, asMemRefType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization type interface verification now uses BufferLikeType
OLD_API: verifyCompatibleBufferType(BaseMemRefType bufferType)
NEW_API: verifyCompatibleBufferType(BufferLikeType bufferType)
GREP_PATTERNS: verifyCompatibleBufferType, BufferLikeType, TensorLikeType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Control flow branch weights now use DenseI32ArrayAttr instead of operand ranges
OLD_API: cf::BranchOp with ValueRange trueOperands, ValueRange falseOperands
NEW_API: cf::BranchOp with OptionalAttr<DenseI32ArrayAttr> branch_weights
GREP_PATTERNS: branch_weights, DenseI32ArrayAttr, cf::BranchOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect replaced traits with interfaces
OLD_API: #include "mlir/Dialect/EmitC/IR/EmitCTraits.h"
NEW_API: #include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"
GREP_PATTERNS: EmitCTraits, EmitCInterfaces, CExpression, hasSideEffects
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM function call utilities now require SymbolTableCollection parameter
OLD_API: lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)
NEW_API: lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreateMallocFn, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Assert to LLVM conversion pattern signature changed
OLD_API: populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)
NEW_API: populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: populateAssertToLLVMConversionPattern, LLVMTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Print call helper now requires SymbolTableCollection parameter
OLD_API: printCToOStream(OpBuilder &b, Value value, bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {})
NEW_API: printCToOStream(OpBuilder &b, Value value, bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: printCToOStream, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg padding interface now supports padding dimensions and sizes
OLD_API: N/A
NEW_API: PadTilingInterfaceOptions with paddingValues, paddingDimensions, paddingSizes, padToMultipleOf
GREP_PATTERNS: PadTilingInterfaceOptions, paddingValues, paddingDimensions, paddingSizes, padToMultipleOf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg padding computation functions added
OLD_API: N/A
NEW_API: computePaddedShape, computeIndexingMapOpInterfacePaddedShape, rewriteAsPaddedOp
GREP_PATTERNS: computePaddedShape, computeIndexingMapOpInterfacePaddedShape, rewriteAsPaddedOp, PadSizeComputationFunction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg utils padding parameter renamed from pad to padding
OLD_API: Value source, Value pad, bool nofold
NEW_API: Value source, Value padding, bool nofold
GREP_PATTERNS: Value pad, Value padding, nofold
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect added TraversalOrder enum for simplification passes
OLD_API: N/A
NEW_API: enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }
GREP_PATTERNS: TraversalOrder, Forward, Backward, ForwardBackward, BackwardForward
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect added process linear index creation utility
OLD_API: N/A
NEW_API: createProcessLinearIndex(StringRef mesh, ValueRange processInGroupMultiIndex, ArrayRef<MeshAxis> meshAxes)
GREP_PATTERNS: createProcessLinearIndex, processInGroupMultiIndex
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDL op builder default argument changed from std::nullopt to {}
OLD_API: OpBuilder<(ins CArg<"ArrayRef<StringRef>", "std::nullopt">:$attrNames)>
NEW_API: OpBuilder<(ins CArg<"ArrayRef<StringRef>", "{}">:$attrNames)>
GREP_PATTERNS: PDLOps, attrNames, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect added PtrLikeTypeInterface with metadata support
OLD_API: N/A
NEW_API: PtrLikeTypeInterface with getElementType, clonePtrWith, hasPtrMetadata methods
GREP_PATTERNS: PtrLikeTypeInterface, getElementType, clonePtrWith, hasPtrMetadata, ptr_metadata
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect deprecated getRes() in favor of getResult()
OLD_API: Value getRes()
NEW_API: [[deprecated("Use getResult instead!")]] Value getRes()
GREP_PATTERNS: getRes, getResult, vector::CreateMaskOp, vector::ExtractOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout propagation analysis renamed from subgroup map propagation
OLD_API: subgroup map propagation analysis
NEW_API: layout propagation analysis
GREP_PATTERNS: layout propagation, subgroup map, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU added target info utilities with subgroup size and packing constants
OLD_API: N/A
NEW_API: xegpu::targetinfo with subgroupSize, packedSizeInBitsForDefault, packedSizeInBitsForDpasB
GREP_PATTERNS: xegpu::targetinfo, subgroupSize, packedSizeInBitsForDefault, packedSizeInBitsForDpasB
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Block creation now uses {} instead of std::nullopt for default arguments
OLD_API: createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)
NEW_API: createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {})
GREP_PATTERNS: createBlock, std::nullopt, TypeRange, ArrayRef<Location>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributes default argument changed from std::nullopt to {}
OLD_API: AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "std::nullopt">:$value)>
NEW_API: AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "{}">:$value)>
GREP_PATTERNS: NamedAttribute, std::nullopt, AttrBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefType getStridesAndOffset now const
OLD_API: std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset()
NEW_API: std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset() const
GREP_PATTERNS: getStridesAndOffset, MemRefType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: UnrankedMemRefType getShape now returns empty ArrayRef instead of std::nullopt
OLD_API: ArrayRef<int64_t> getShape() const { return std::nullopt; }
NEW_API: ArrayRef<int64_t> getShape() const { return {}; }
GREP_PATTERNS: UnrankedMemRefType, getShape, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectResourceBlobManager now provides getBlobMap accessor
OLD_API: N/A
NEW_API: void getBlobMap(llvm::function_ref<void(const llvm::StringMap<BlobEntry> &)>)
GREP_PATTERNS: getBlobMap, DialectResourceBlobManager, BlobEntry
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ODSSupport added int8_t and uint8_t attribute conversion functions
OLD_API: N/A
NEW_API: convertFromAttribute(int8_t &storage, Attribute attr, function_ref<InFlightDiagnostic()> emitError), convertToAttribute(MLIRContext *ctx, int8_t storage)
GREP_PATTERNS: convertFromAttribute, convertToAttribute, int8_t, uint8_t
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpBase added ShapedTypeMatchesElementCountAndTypes constraint
OLD_API: N/A
NEW_API: class ShapedTypeMatchesElementCountAndTypes<string shapedArg, string elementsArg>
GREP_PATTERNS: ShapedTypeMatchesElementCountAndTypes, OpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpImplementation added printInteger template method
OLD_API: N/A
NEW_API: std::enable_if_t<std::is_integral_v<IntT>, void> printInteger(IntT value)
GREP_PATTERNS: printInteger, OpImplementation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch mergeBlocks now accepts ValueRange for argument values
OLD_API: void mergeBlocks(Block *source, Block *dest)
NEW_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})
GREP_PATTERNS: mergeBlocks, ValueRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionRange default argument changed from std::nullopt to {}
OLD_API: RegionRange(MutableArrayRef<Region> regions = std::nullopt)
NEW_API: RegionRange(MutableArrayRef<Region> regions = {})
GREP_PATTERNS: RegionRange, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolTable now provides getSymbolsInModule utility
OLD_API: N/A
NEW_API: ArrayRef<Operation *> getSymbolsInModule(Operation *module)
GREP_PATTERNS: getSymbolsInModule, SymbolTable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeRange default argument changed from std::nullopt to {}
OLD_API: TypeRange(ArrayRef<Type> types = std::nullopt)
NEW_API: TypeRange(ArrayRef<Type> types = {})
GREP_PATTERNS: TypeRange, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ValueRange default argument changed from std::nullopt to {}
OLD_API: ValueRange(ArrayRef<Value> values = std::nullopt)
NEW_API: ValueRange(ArrayRef<Value> values = {})
GREP_PATTERNS: ValueRange, std::nullopt, OperandSegment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces now verify branch and region branch weights
OLD_API: N/A
NEW_API: verifyBranchWeights(Operation *op), verifyRegionBranchWeights(Operation *op)
GREP_PATTERNS: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ValueBoundsOpInterface Variable constructor and comparison methods changed
OLD_API: Variable(AffineMap map, ArrayRef<Value> mapOperands)
NEW_API: getMap(), strongCompare(const Variable &lhs, ...), strongComparePos(int64_t lhsPos, ...)
GREP_PATTERNS: ValueBoundsOpInterface, Variable, strongCompare, strongComparePos
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FrozenRewritePatternSet default arguments changed from std::nullopt to {}
OLD_API: FrozenRewritePatternSet(ArrayRef<std::string> disabledPatternLabels = std::nullopt, ArrayRef<std::string> enabledPatternLabels = std::nullopt)
NEW_API: FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels = {}, ArrayRef<std::string> enabledPatternLabels = {})
GREP_PATTERNS: FrozenRewritePatternSet, std::nullopt, disabledPatternLabels, enabledPatternLabels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDLL TupleType default argument changed from std::nullopt to {}
OLD_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)
NEW_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})
GREP_PATTERNS: TupleType, elementTypes, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion replaceUsesOfBlockArgument now accepts ValueRange
OLD_API: void replaceUsesOfBlockArgument(BlockArgument from, Value to)
NEW_API: void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)
GREP_PATTERNS: replaceUsesOfBlockArgument, BlockArgument, ValueRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms passes default arguments changed from std::nullopt to {}
OLD_API: createGreedyPatternRewriteDriver(ArrayRef<std::string> disabledPatterns = std::nullopt, ArrayRef<std::string> enabledPatterns = std::nullopt)
NEW_API: createGreedyPatternRewriteDriver(ArrayRef<std::string> disabledPatterns = {}, ArrayRef<std::string> enabledPatterns = {})
GREP_PATTERNS: disabledPatterns, enabledPatterns, std::nullopt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst accessor methods no longer use const_cast
OLD_API: Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }
NEW_API: Value *getLHS() const { return getArgOperand(0); }
GREP_PATTERNS: IntrinsicInst, getLHS, getRHS, getDest, getSrc, getArgList, const_cast
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst getNameValue and getTargetValue now use stripPointerCasts and cast
OLD_API: Value *getNameValue() const { ... }, Value *getTargetValue() const { ... }
NEW_API: Value *getNameValue() const { return getArgOperand(0)->stripPointerCasts(); }, Value *getTargetValue() const { return cast<Value>(getArgOperand(2)); }
GREP_PATTERNS: getNameValue, getTargetValue, stripPointerCasts, IntrinsicInst
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst getMCDCCondBitmapAddr now uses cast
OLD_API: Value *getMCDCCondBitmapAddr() const { ... }
NEW_API: Value *getMCDCCondBitmapAddr() const { return cast<Value>(getArgOperand(3)); }
GREP_PATTERNS: getMCDCCondBitmapAddr, IntrinsicInst
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsics added multiclass AMDGPUWaveReduceOps
OLD_API: N/A
NEW_API: multiclass AMDGPUWaveReduceOps in IntrinsicsAMDGPU.td
GREP_PATTERNS: AMDGPUWaveReduceOps, IntrinsicsAMDGPU
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch added m_c_NSWAdd commutative no-signed-wrap add matcher
OLD_API: N/A
NEW_API: inline OverflowingBinaryOp_match<LHS, RHS, Instruction::Add, OverflowingBinaryOperator::NoSignedWrap> m_c_NSWAdd(const LHS &L, const RHS &R)
GREP_PATTERNS: m_c_NSWAdd, PatternMatch, OverflowingBinaryOp_match
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls now requires CodeGen.h and accepts FloatABI/EABI parameters
OLD_API: explicit RuntimeLibcallsInfo(const Triple &TT), void initLibcalls(const Triple &TT)
NEW_API: explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, EABI EABIVersion = EABI::Default, StringRef ABIName = ""), void initLibcalls(const Triple &TT, ExceptionHandling ExceptionModel, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)
GREP_PATTERNS: RuntimeLibcallsInfo, initLibcalls, FloatABI, EABI, ExceptionHandling
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CodeGen.h now defines ExceptionHandling, FloatABI, and EABI enums
OLD_API: N/A
NEW_API: enum class ExceptionHandling, namespace FloatABI with enum ABIType, enum class EABI
GREP_PATTERNS: ExceptionHandling, FloatABI, EABI, CodeGen.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis added Utils.h with loadBaselineAnalyses helper
OLD_API: N/A
NEW_API: mlir/Analysis/DataFlow/Utils.h with inline void loadBaselineAnalyses(DataFlowSolver &solver)
GREP_PATTERNS: loadBaselineAnalyses, DataFlowSolver, DataFlow/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform ops now support padding with pad_tiling_interface
OLD_API: N/A
NEW_API: pad_tiling_interface operation with staticPaddingSizes, mixedPadPaddingSizes, getMixedPaddingSizes
GREP_PATTERNS: pad_tiling_interface, staticPaddingSizes, mixedPadPaddingSizes, getMixedPaddingSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms added LinalgPaddingOptions and PadTilingInterfaceOptions
OLD_API: N/A
NEW_API: struct LinalgPaddingOptions with setSizeToPadTo, struct PadTilingInterfaceOptions with paddingValues, paddingDimensions, paddingSizes, padToMultipleOf
GREP_PATTERNS: LinalgPaddingOptions, PadTilingInterfaceOptions, setSizeToPadTo, paddingValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MPI dialect now includes SideEffectInterfaces
OLD_API: N/A
NEW_API: #include "mlir/Interfaces/SideEffectInterfaces.h" in MPI.h
GREP_PATTERNS: MPI.h, SideEffectInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect getMixedAsValues utility added
OLD_API: void maybeInsertTargetShardingAnnotation(MeshSharding sharding, ...)
NEW_API: SmallVector<Value> getMixedAsValues(OpBuilder b, const Location &loc, llvm::ArrayRef<int64_t> statics, ValueRange dynamics, Type type = Type())
GREP_PATTERNS: getMixedAsValues, MeshOps, maybeInsertTargetShardingAnnotation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh simplifications now use cast<ShapedType> for type safety
OLD_API: auto inType = allReduceOp.getInput().getType()
NEW_API: auto inType = cast<ShapedType>(allReduceOp.getInput().getType())
GREP_PATTERNS: Mesh/Transforms/Simplifications.h, cast<ShapedType>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh transforms added createProcessLinearIndex utility
OLD_API: N/A
NEW_API: Value createProcessLinearIndex(StringRef mesh, ValueRange processInGroupMultiIndex, ArrayRef<MeshAxis> meshAxes, OpBuilder &b, Location loc)
GREP_PATTERNS: createProcessLinearIndex, Mesh/Transforms/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg interfaces now reorder indexing map access in generated code
OLD_API: auto range = $_op.getIndexingMaps(); auto indexingMaps = ...
NEW_API: auto indexingMaps = ...; auto range = $_op.getIndexingMaps()
GREP_PATTERNS: LinalgInterfaces.td, getIndexingMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM ops added no_inline unit attribute to call operations
OLD_API: OptionalAttr<DenseI32ArrayAttr>:$branch_weights, OptionalAttr<DictArrayAttr>:$res_attrs
NEW_API: OptionalAttr<DictArrayAttr>:$res_attrs, UnitAttr:$no_inline
GREP_PATTERNS: no_inline, LLVMOps.td, call
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: ASAN Windows linking changed to use dynamic runtime for all configurations
OLD_API: /wholearchive:clang_rt.asan-${arch}.lib /wholearchive:clang_rt.asan_cxx-${arch}.lib
NEW_API: clang_rt.asan_dynamic-${arch}.lib with /wholearchive:clang_rt.asan_static_runtime_thunk-${arch}.lib or /wholearchive:clang_rt.asan_dynamic_runtime_thunk-${arch}.lib
GREP_PATTERNS: clang_rt.asan, ASAN, Windows, HandleLLVMOptions.cmake
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIR Python extension nanobind target detection simplified
OLD_API: Iterate over BUILDSYSTEM_TARGETS to find nanobind-* target
NEW_API: Get NB_LIBRARY_TARGET_NAME from LINK_LIBRARIES property of extension target
GREP_PATTERNS: nanobind, NB_LIBRARY_TARGET_NAME, LINK_LIBRARIES, AddMLIRPython.cmake
---