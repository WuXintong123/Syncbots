# LLVM Changelog Analysis
**From:** af65cb68f553
**To:** 7a3356951053

## Breaking Changes

- **[mlir]** std::nullopt replaced with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
  - Old: `ArrayRef<T>(std::nullopt)`
  - New: `ArrayRef<T>({})`
  - Grep patterns: std::nullopt, ArrayRef, TypeRange, ValueRange, RegionRange, BlockRange
- **[mlir]** LLVM IR intrinsic accessor methods remove const_cast
  - Old: `Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }`
  - New: `Value *getLHS() const { return getArgOperand(0); }`
  - Grep patterns: getLHS, getRHS, getArgList, getDest, getSrc, const_cast, getArgOperand
- **[mlir]** Affine min/max operations add composeAffineMin parameter
  - Old: `makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)`
  - New: `makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)`
  - Grep patterns: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
- **[mlir]** AMDGPU pattern population functions add PatternBenefit parameter
  - Old: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)`
  - New: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, PatternBenefit benefit = 1)`
  - Grep patterns: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, populateAmdgpuEmulateAtomicsPatterns, PatternBenefit
- **[mlir]** Bufferization API changes BaseMemRefType to BufferLikeType
  - Old: `FailureOr<BaseMemRefType> getBufferType(Value value, const BufferizationOptions &options)`
  - New: `FailureOr<BufferLikeType> getBufferType(Value value, const BufferizationOptions &options)`
  - Grep patterns: getBufferType, BufferLikeType, BaseMemRefType, asMemRefType, typesMatchAfterBufferization
- **[mlir]** Control flow branch operations add branch_weights attribute
  - Old: `cf::BranchOp with no branch_weights`
  - New: `cf::BranchOp with OptionalAttr<DenseI32ArrayAttr>:$branch_weights`
  - Grep patterns: branch_weights, BranchOp, CondBranchOp, DenseI32ArrayAttr
- **[mlir]** EmitC dialect replaces traits with interfaces
  - Old: `#include "mlir/Dialect/EmitC/IR/EmitCTraits.h"`
  - New: `#include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"`
  - Grep patterns: EmitCTraits, EmitCInterfaces, hasSideEffects, CExpression
- **[mlir]** LLVM function call utilities add SymbolTableCollection parameter
  - Old: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - New: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreateMallocFn, lookupOrCreateFreeFn, SymbolTableCollection
- **[mlir]** Linalg padding adds PadTilingInterfaceOptions and padding configuration
  - Old: `Value source, Value pad, bool nofold`
  - New: `Value source, Value padding, bool nofold, const PadTilingInterfaceOptions &options = {}`
  - Grep patterns: PadTilingInterfaceOptions, paddingValues, paddingDimensions, paddingSizes, padToMultipleOf, computePaddedShape, rewriteAsPaddedOp
- **[mlir]** Mesh dialect adds TraversalOrder enum for simplification passes
  - Old: `No TraversalOrder enum`
  - New: `enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }`
  - Grep patterns: TraversalOrder, Forward, Backward, ForwardBackward, BackwardForward
- **[mlir]** Mesh dialect adds getMixedAsValues utility function
  - Old: `void maybeInsertTargetShardingAnnotation(MeshSharding sharding, ...)`
  - New: `SmallVector<Value> getMixedAsValues(OpBuilder b, const Location &loc, llvm::ArrayRef<int64_t> statics, ValueRange dynamics, Type type = Type())`
  - Grep patterns: getMixedAsValues, maybeInsertTargetShardingAnnotation
- **[mlir]** Ptr dialect adds PtrLikeTypeInterface and metadata support
  - Old: `No PtrLikeTypeInterface`
  - New: `Type getElementType() const, FailureOr<PtrLikeTypeInterface> clonePtrWith(Attribute memorySpace, ...), bool hasPtrMetadata() const`
  - Grep patterns: PtrLikeTypeInterface, getElementType, clonePtrWith, hasPtrMetadata, ptr_metadata
- **[mlir]** Vector dialect deprecates getRes() in favor of getResult()
  - Old: `[[deprecated]] ::mlir::Value getRes()`
  - New: `::mlir::Value getResult()`
  - Grep patterns: getRes, getResult, vector::CreateMaskOp, vector::ExtractOp
- **[mlir]** XeGPU dialect renames layout propagation analysis
  - Old: `subgroup map propagation analysis`
  - New: `layout propagation analysis`
  - Grep patterns: layout propagation, subgroup map, XeGPUUtils, subgroupSize, packedSizeInBitsForDefault
- **[mlir]** Affine dialect adds simplifyAffineMinOp and simplifyAffineMaxOp functions
  - Old: `No dedicated simplification functions`
  - New: `bool simplifyAffineMinOp(RewriterBase &rewriter, AffineMinOp op), bool simplifyAffineMaxOp(RewriterBase &rewriter, AffineMaxOp op), LogicalResult simplifyAffineMinMaxOps(...)`
  - Grep patterns: simplifyAffineMinOp, simplifyAffineMaxOp, simplifyAffineMinMaxOps
- **[mlir]** Arith dialect adds populateExpandF4E2M1Patterns
  - Old: `No F4E2M1 expansion patterns`
  - New: `void populateExpandF4E2M1Patterns(RewritePatternSet &patterns)`
  - Grep patterns: populateExpandF4E2M1Patterns, F4E2M1
- **[mlir]** ControlFlow to LLVM conversion changes populateAssertToLLVMConversionPattern signature
  - Old: `void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)`
  - New: `void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: populateAssertToLLVMConversionPattern, LLVMTypeConverter, SymbolTableCollection
- **[mlir]** Print call helper adds SymbolTableCollection parameter
  - Old: `bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}`
  - New: `bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr`
  - Grep patterns: PrintCallHelper, SymbolTableCollection, runtimeFunctionName
- **[mlir]** MemRef to LLVM conversion adds SymbolTableCollection forward declaration
  - Old: `No SymbolTableCollection forward declaration`
  - New: `class SymbolTableCollection; (forward declaration added)`
  - Grep patterns: MemRefToLLVM, SymbolTableCollection
- **[mlir]** Func to LLVM conversion adds SymbolTableCollection forward declaration
  - Old: `No SymbolTableCollection forward declaration`
  - New: `class SymbolTableCollection; (forward declaration added)`
  - Grep patterns: ConvertFuncToLLVM, SymbolTableCollection
- **[mlir]** PDL operations change default argument from std::nullopt to {}
  - Old: `CArg<"ArrayRef<StringRef>", "std::nullopt">:$attrNames`
  - New: `CArg<"ArrayRef<StringRef>", "{}">:$attrNames`
  - Grep patterns: PDLOps, attrNames, std::nullopt
- **[mlir]** ControlFlow interface adds branch weight verification
  - Old: `No verifyBranchWeights`
  - New: `namespace detail { LogicalResult verifyBranchWeights(Operation *op); LogicalResult verifyRegionBranchWeights(Operation *op); }`
  - Grep patterns: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces
- **[mlir]** ValueBoundsOpInterface adds strongCompare and strongComparePos methods
  - Old: `Variable(AffineMap map, ArrayRef<Value> mapOperands)`
  - New: `AffineMap getMap() const, static llvm::FailureOr<bool> strongCompare(...), llvm::FailureOr<bool> strongComparePos(...)`
  - Grep patterns: ValueBoundsOpInterface, strongCompare, strongComparePos, getMap
- **[mlir]** FrozenRewritePatternSet constructor changes default arguments
  - Old: `FrozenRewritePatternSet(ArrayRef<std::string> disabledPatternLabels = std::nullopt, ArrayRef<std::string> enabledPatternLabels = std::nullopt)`
  - New: `FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels = {}, ArrayRef<std::string> enabledPatternLabels = {})`
  - Grep patterns: FrozenRewritePatternSet, disabledPatternLabels, enabledPatternLabels
- **[mlir]** Dialect conversion replaceUsesOfBlockArgument changes to accept ValueRange
  - Old: `void replaceUsesOfBlockArgument(BlockArgument from, Value to)`
  - New: `void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)`
  - Grep patterns: replaceUsesOfBlockArgument, BlockArgument, ValueRange
- **[mlir]** Transform passes change default arguments from std::nullopt to {}
  - Old: `ArrayRef<std::string> disabledPatterns = std::nullopt, ArrayRef<std::string> enabledPatterns = std::nullopt`
  - New: `ArrayRef<std::string> disabledPatterns = {}, ArrayRef<std::string> enabledPatterns = {}`
  - Grep patterns: disabledPatterns, enabledPatterns, std::nullopt
- **[mlir]** PDLL TupleType get method changes default argument
  - Old: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)`
  - New: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})`
  - Grep patterns: TupleType, elementTypes, std::nullopt
- **[mlir]** IR builders change default arguments from std::nullopt to {}
  - Old: `createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)`
  - New: `createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {})`
  - Grep patterns: createBlock, argTypes, std::nullopt
- **[mlir]** BuiltinAttributes change default argument from std::nullopt to {}
  - Old: `AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "std::nullopt">:$value)>`
  - New: `AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "{}">:$value)>`
  - Grep patterns: BuiltinAttributes, NamedAttribute, std::nullopt
- **[mlir]** BuiltinTypes add PtrLikeTypeInterface to BaseMemRefType
  - Old: `class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>`
  - New: `class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>, implements PtrLikeTypeInterface`
  - Grep patterns: BaseMemRefType, PtrLikeTypeInterface, hasPtrMetadata, clonePtrWith
- **[mlir]** BuiltinTypes change getShape() return from std::nullopt to {}
  - Old: `ArrayRef<int64_t> getShape() const { return std::nullopt; }`
  - New: `ArrayRef<int64_t> getShape() const { return {}; }`
  - Grep patterns: getShape, std::nullopt, UnrankedMemRefType, UnrankedTensorType
- **[mlir]** BuiltinTypes add getNumContiguousTrailingDims and make getStridesAndOffset const
  - Old: `std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset()`
  - New: `int64_t getNumContiguousTrailingDims(), std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset() const`
  - Grep patterns: getStridesAndOffset, getNumContiguousTrailingDims, StridedLayoutAttr
- **[mlir]** DialectResourceBlobManager adds getBlobMap method
  - Old: `No getBlobMap method`
  - New: `void getBlobMap(llvm::function_ref<void(const llvm::StringMap<BlobEntry> &)> callback) const`
  - Grep patterns: DialectResourceBlobManager, getBlobMap, BlobEntry
- **[mlir]** ODSSupport adds int8_t and uint8_t conversion functions
  - Old: `No int8_t/uint8_t support`
  - New: `LogicalResult convertFromAttribute(int8_t &storage, Attribute attr, ...), Attribute convertToAttribute(MLIRContext *ctx, int8_t storage), same for uint8_t`
  - Grep patterns: convertFromAttribute, convertToAttribute, int8_t, uint8_t, ODSSupport
- **[mlir]** OpBase adds ShapedTypeMatchesElementCountAndTypes constraint
  - Old: `No ShapedTypeMatchesElementCountAndTypes`
  - New: `class ShapedTypeMatchesElementCountAndTypes<string shapedArg, string elementsArg>`
  - Grep patterns: ShapedTypeMatchesElementCountAndTypes, OpBase
- **[mlir]** OpImplementation adds printInteger method
  - Old: `No printInteger method`
  - New: `std::enable_if_t<std::is_integral_v<IntT>, void> printInteger(IntT value)`
  - Grep patterns: printInteger, OpImplementation, is_integral_v
- **[mlir]** PatternMatch mergeBlocks changes default argument
  - Old: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues)`
  - New: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})`
  - Grep patterns: mergeBlocks, ValueRange, argValues
- **[mlir]** PatternMatch adds m_c_NSWAdd matcher
  - Old: `No m_c_NSWAdd`
  - New: `inline OverflowingBinaryOp_match<LHS, RHS, Instruction::Add, OverflowingBinaryOperator::NoSignedWrap> m_c_NSWAdd(const LHS &L, const RHS &R)`
  - Grep patterns: m_c_NSWAdd, PatternMatch, OverflowingBinaryOp_match
- **[llvm]** RuntimeLibcalls API changes to include FloatABI and EABI parameters
  - Old: `explicit RuntimeLibcallsInfo(const Triple &TT), void initLibcalls(const Triple &TT)`
  - New: `explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, EABI EABIVersion = EABI::Default, StringRef ABIName = ""), void initLibcalls(const Triple &TT, ExceptionHandling ExceptionModel, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)`
  - Grep patterns: RuntimeLibcallsInfo, initLibcalls, FloatABI, ExceptionHandling
- **[llvm]** CodeGen header adds ExceptionHandling, FloatABI, and EABI enums
  - Old: `No ExceptionHandling/FloatABI/EABI enums in CodeGen.h`
  - New: `enum class ExceptionHandling, namespace FloatABI with enum ABIType, enum class EABI`
  - Grep patterns: ExceptionHandling, FloatABI, CodeGen.h
- **[mlir]** DataFlow analysis adds Utils.h with loadBaselineAnalyses helper
  - Old: `No DataFlow/Utils.h`
  - New: `#include "mlir/Analysis/DataFlow/Utils.h", inline void loadBaselineAnalyses(DataFlowSolver &solver)`
  - Grep patterns: DataFlow/Utils.h, loadBaselineAnalyses, DataFlowSolver
- **[mlir]** Linalg transform ops add padding configuration to pad_tiling_interface
  - Old: `No padding configuration in pad_tiling_interface`
  - New: `DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$staticPaddingSizes, CArg<"ArrayRef<int64_t>", "{}">:$staticPaddingSizes, SmallVector<OpFoldResult> getMixedPaddingSizes()`
  - Grep patterns: pad_tiling_interface, staticPaddingSizes, mixedPadPaddingSizes, getMixedPaddingSizes
- **[mlir]** Linalg transforms add LinalgPaddingOptions and PadTilingInterfaceOptions
  - Old: `No LinalgPaddingOptions or PadTilingInterfaceOptions`
  - New: `struct LinalgPaddingOptions with setSizeToPadTo/getSizeToPadTo, struct PadTilingInterfaceOptions with paddingValues/paddingDimensions/paddingSizes/padToMultipleOf`
  - Grep patterns: LinalgPaddingOptions, PadTilingInterfaceOptions, setSizeToPadTo, getSizeToPadTo, paddingValues, paddingDimensions, paddingSizes, padToMultipleOf
- **[mlir]** Linalg transforms add computePaddedShape and rewriteAsPaddedOp functions
  - Old: `No computePaddedShape or rewriteAsPaddedOp`
  - New: `SmallVector<OpFoldResult> computePaddedShape(...), FailureOr<TilingInterface> rewriteAsPaddedOp(RewriterBase &rewriter, TilingInterface opToPad, SmallVector<tensor::PadOp> &padOps, ...)`
  - Grep patterns: computePaddedShape, rewriteAsPaddedOp, PadSizeComputationFunction, computeIndexingMapOpInterfacePaddedShape
- **[mlir]** Linalg Utils changes pad parameter name to padding
  - Old: `Value source, Value pad, bool nofold`
  - New: `Value source, Value padding, bool nofold`
  - Grep patterns: LinalgUtils, padding
- **[mlir]** MPI dialect adds SideEffectInterfaces include
  - Old: `No SideEffectInterfaces include`
  - New: `#include "mlir/Interfaces/SideEffectInterfaces.h"`
  - Grep patterns: SideEffectInterfaces
- **[mlir]** Mesh dialect adds createProcessLinearIndex function
  - Old: `No createProcessLinearIndex`
  - New: `Value createProcessLinearIndex(StringRef mesh, ValueRange processInGroupMultiIndex, ArrayRef<MeshAxis> meshAxes, ...)`
  - Grep patterns: createProcessLinearIndex, MeshAxis
- **[mlir]** Mesh simplifications add cast operations for type safety
  - Old: `auto inType = allReduceOp.getInput().getType()`
  - New: `auto inType = cast<ShapedType>(allReduceOp.getInput().getType())`
  - Grep patterns: Mesh/Transforms/Simplifications.h, cast<ShapedType>, allReduceOp
- **[mlir]** LLVM ops add no_inline attribute to call operations
  - Old: `OptionalAttr<DictArrayAttr>:$res_attrs`
  - New: `OptionalAttr<DictArrayAttr>:$res_attrs, UnitAttr:$no_inline`
  - Grep patterns: LLVM/LLVMOps.td, no_inline
- **[mlir]** LLVM interfaces remove auto op cast statements
  - Old: `auto op = cast<ConcreteOp>(this->getOperation())`
  - New: `(removed or refactored)`
  - Grep patterns: LLVMInterfaces.td, cast<ConcreteOp>
- **[mlir]** Linalg interfaces reorder indexing maps access
  - Old: `auto indexingMaps = ..., auto range = $_op.getIndexingMaps()`
  - New: `auto range = $_op.getIndexingMaps(), auto indexingMaps = ...`
  - Grep patterns: LinalgInterfaces.td, getIndexingMaps, indexingMaps
- **[mlir]** Bufferization ops change TensorType to TensorLikeType
  - Old: `TensorType getType() { Type resultType = getResult().getType()`
  - New: `::mlir::bufferization::TensorLikeType getType()`
  - Grep patterns: BufferizationOps.td, TensorLikeType, TensorType
- **[mlir]** Bufferization type interfaces add BufferLikeType and verification
  - Old: `No BufferLikeType or verifyCompatibleBufferType`
  - New: `class BufferLikeType, verifyCompatibleBufferType() method, BufferizationTypeInterfaces.h`
  - Grep patterns: BufferizationTypeInterfaces, BufferLikeType, verifyCompatibleBufferType
- **[mlir]** Bufferization unstructured control flow uses BufferLikeType
  - Old: `FailureOr<BaseMemRefType> maybeCallerType = ..., callerType = *maybeCallerType`
  - New: `FailureOr<BufferLikeType> maybeCallerType = ..., callerType = cast<BaseMemRefType>(*maybeCallerType)`
  - Grep patterns: UnstructuredControlFlow.h, BufferLikeType, BaseMemRefType
- **[mlir]** ControlFlow ops add branch_weights builder and attribute
  - Old: `OpBuilder with trueOperands/falseOperands parameters`
  - New: `OpBuilder with branchWeights parameter, OptionalAttr<DenseI32ArrayAttr>:$branch_weights`
  - Grep patterns: ControlFlowOps.td, branch_weights, branchWeights, DenseI32ArrayAttr
- **[mlir]** EmitC CMakeLists adds interface generation
  - Old: `No EmitCInterfaces.td processing`
  - New: `set(LLVM_TARGET_DEFINITIONS EmitCInterfaces.td), mlir_tablegen(EmitCInterfaces.h.inc -gen-op-interface-decls), mlir_tablegen(EmitCInterfaces.cpp.inc -gen-op-interface-defs)`
  - Grep patterns: EmitC/CMakeLists.txt, EmitCInterfaces, mlir_tablegen
- **[mlir]** EmitC.td adds hasSideEffects interface methods
  - Old: `No hasSideEffects in EmitC.td`
  - New: `bool hasSideEffects() { ... } in multiple ops`
  - Grep patterns: EmitC.td, hasSideEffects, ApplyOp
- **[mlir]** Ptr dialect adds PtrLikeTypeInterface methods and metadata support
  - Old: `No PtrLikeTypeInterface in Ptr dialect`
  - New: `Type getElementType() const, FailureOr<PtrLikeTypeInterface> clonePtrWith(...), bool hasPtrMetadata() const, ptr_metadata type`
  - Grep patterns: PtrDialect.td, PtrLikeTypeInterface, getElementType, clonePtrWith, hasPtrMetadata, ptr_metadata
- **[mlir]** Ptr ops add metadata support to ptr type
  - Old: `Ptr_PtrType:$ptr only`
  - New: `Ptr_PtrType:$ptr, Optional<Ptr_PtrMetadata>:$metadata`
  - Grep patterns: PtrOps.td, ptr_metadata, Ptr_PtrMetadata
- **[cmake]** ASAN linker flags updated for Windows dynamic runtime
  - Old: `/wholearchive:clang_rt.asan-${arch}.lib /wholearchive:clang_rt.asan_cxx-${arch}.lib`
  - New: `clang_rt.asan_dynamic-${arch}.lib, /wholearchive:clang_rt.asan_static_runtime_thunk-${arch}.lib`
  - Grep patterns: HandleLLVMOptions.cmake, clang_rt.asan, wholearchive
- **[cmake]** Python extension nanobind target detection simplified
  - Old: `Manual iteration over BUILDSYSTEM_TARGETS to find nanobind target`
  - New: `get_property(NB_LIBRARY_TARGET_NAME TARGET ${libname} PROPERTY LINK_LIBRARIES)`
  - Grep patterns: AddMLIRPython.cmake, nanobind, NB_LIBRARY_TARGET_NAME, LINK_LIBRARIES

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
SUMMARY: LLVM IR intrinsic accessor methods remove const_cast
OLD_API: Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }
NEW_API: Value *getLHS() const { return getArgOperand(0); }
GREP_PATTERNS: getLHS, getRHS, getArgList, getDest, getSrc, const_cast, getArgOperand
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine min/max operations add composeAffineMin parameter
OLD_API: makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)
NEW_API: makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)
GREP_PATTERNS: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU pattern population functions add PatternBenefit parameter
OLD_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)
NEW_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, PatternBenefit benefit = 1)
GREP_PATTERNS: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, populateAmdgpuEmulateAtomicsPatterns, PatternBenefit
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization API changes BaseMemRefType to BufferLikeType
OLD_API: FailureOr<BaseMemRefType> getBufferType(Value value, const BufferizationOptions &options)
NEW_API: FailureOr<BufferLikeType> getBufferType(Value value, const BufferizationOptions &options)
GREP_PATTERNS: getBufferType, BufferLikeType, BaseMemRefType, asMemRefType, typesMatchAfterBufferization
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Control flow branch operations add branch_weights attribute
OLD_API: cf::BranchOp with no branch_weights
NEW_API: cf::BranchOp with OptionalAttr<DenseI32ArrayAttr>:$branch_weights
GREP_PATTERNS: branch_weights, BranchOp, CondBranchOp, DenseI32ArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect replaces traits with interfaces
OLD_API: #include "mlir/Dialect/EmitC/IR/EmitCTraits.h"
NEW_API: #include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"
GREP_PATTERNS: EmitCTraits, EmitCInterfaces, hasSideEffects, CExpression
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM function call utilities add SymbolTableCollection parameter
OLD_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreateMallocFn, lookupOrCreateFreeFn, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg padding adds PadTilingInterfaceOptions and padding configuration
OLD_API: Value source, Value pad, bool nofold
NEW_API: Value source, Value padding, bool nofold, const PadTilingInterfaceOptions &options = {}
GREP_PATTERNS: PadTilingInterfaceOptions, paddingValues, paddingDimensions, paddingSizes, padToMultipleOf, computePaddedShape, rewriteAsPaddedOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect adds TraversalOrder enum for simplification passes
OLD_API: No TraversalOrder enum
NEW_API: enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }
GREP_PATTERNS: TraversalOrder, Forward, Backward, ForwardBackward, BackwardForward
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect adds getMixedAsValues utility function
OLD_API: void maybeInsertTargetShardingAnnotation(MeshSharding sharding, ...)
NEW_API: SmallVector<Value> getMixedAsValues(OpBuilder b, const Location &loc, llvm::ArrayRef<int64_t> statics, ValueRange dynamics, Type type = Type())
GREP_PATTERNS: getMixedAsValues, maybeInsertTargetShardingAnnotation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect adds PtrLikeTypeInterface and metadata support
OLD_API: No PtrLikeTypeInterface
NEW_API: Type getElementType() const, FailureOr<PtrLikeTypeInterface> clonePtrWith(Attribute memorySpace, ...), bool hasPtrMetadata() const
GREP_PATTERNS: PtrLikeTypeInterface, getElementType, clonePtrWith, hasPtrMetadata, ptr_metadata
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect deprecates getRes() in favor of getResult()
OLD_API: [[deprecated]] ::mlir::Value getRes()
NEW_API: ::mlir::Value getResult()
GREP_PATTERNS: getRes, getResult, vector::CreateMaskOp, vector::ExtractOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect renames layout propagation analysis
OLD_API: subgroup map propagation analysis
NEW_API: layout propagation analysis
GREP_PATTERNS: layout propagation, subgroup map, XeGPUUtils, subgroupSize, packedSizeInBitsForDefault
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect adds simplifyAffineMinOp and simplifyAffineMaxOp functions
OLD_API: No dedicated simplification functions
NEW_API: bool simplifyAffineMinOp(RewriterBase &rewriter, AffineMinOp op), bool simplifyAffineMaxOp(RewriterBase &rewriter, AffineMaxOp op), LogicalResult simplifyAffineMinMaxOps(...)
GREP_PATTERNS: simplifyAffineMinOp, simplifyAffineMaxOp, simplifyAffineMinMaxOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect adds populateExpandF4E2M1Patterns
OLD_API: No F4E2M1 expansion patterns
NEW_API: void populateExpandF4E2M1Patterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateExpandF4E2M1Patterns, F4E2M1
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow to LLVM conversion changes populateAssertToLLVMConversionPattern signature
OLD_API: void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)
NEW_API: void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: populateAssertToLLVMConversionPattern, LLVMTypeConverter, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Print call helper adds SymbolTableCollection parameter
OLD_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}
NEW_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr
GREP_PATTERNS: PrintCallHelper, SymbolTableCollection, runtimeFunctionName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef to LLVM conversion adds SymbolTableCollection forward declaration
OLD_API: No SymbolTableCollection forward declaration
NEW_API: class SymbolTableCollection; (forward declaration added)
GREP_PATTERNS: MemRefToLLVM, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func to LLVM conversion adds SymbolTableCollection forward declaration
OLD_API: No SymbolTableCollection forward declaration
NEW_API: class SymbolTableCollection; (forward declaration added)
GREP_PATTERNS: ConvertFuncToLLVM, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDL operations change default argument from std::nullopt to {}
OLD_API: CArg<"ArrayRef<StringRef>", "std::nullopt">:$attrNames
NEW_API: CArg<"ArrayRef<StringRef>", "{}">:$attrNames
GREP_PATTERNS: PDLOps, attrNames, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow interface adds branch weight verification
OLD_API: No verifyBranchWeights
NEW_API: namespace detail { LogicalResult verifyBranchWeights(Operation *op); LogicalResult verifyRegionBranchWeights(Operation *op); }
GREP_PATTERNS: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ValueBoundsOpInterface adds strongCompare and strongComparePos methods
OLD_API: Variable(AffineMap map, ArrayRef<Value> mapOperands)
NEW_API: AffineMap getMap() const, static llvm::FailureOr<bool> strongCompare(...), llvm::FailureOr<bool> strongComparePos(...)
GREP_PATTERNS: ValueBoundsOpInterface, strongCompare, strongComparePos, getMap
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FrozenRewritePatternSet constructor changes default arguments
OLD_API: FrozenRewritePatternSet(ArrayRef<std::string> disabledPatternLabels = std::nullopt, ArrayRef<std::string> enabledPatternLabels = std::nullopt)
NEW_API: FrozenRewritePatternSet(RewritePatternSet &&patterns, ArrayRef<std::string> disabledPatternLabels = {}, ArrayRef<std::string> enabledPatternLabels = {})
GREP_PATTERNS: FrozenRewritePatternSet, disabledPatternLabels, enabledPatternLabels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect conversion replaceUsesOfBlockArgument changes to accept ValueRange
OLD_API: void replaceUsesOfBlockArgument(BlockArgument from, Value to)
NEW_API: void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)
GREP_PATTERNS: replaceUsesOfBlockArgument, BlockArgument, ValueRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform passes change default arguments from std::nullopt to {}
OLD_API: ArrayRef<std::string> disabledPatterns = std::nullopt, ArrayRef<std::string> enabledPatterns = std::nullopt
NEW_API: ArrayRef<std::string> disabledPatterns = {}, ArrayRef<std::string> enabledPatterns = {}
GREP_PATTERNS: disabledPatterns, enabledPatterns, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDLL TupleType get method changes default argument
OLD_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)
NEW_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})
GREP_PATTERNS: TupleType, elementTypes, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR builders change default arguments from std::nullopt to {}
OLD_API: createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)
NEW_API: createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {})
GREP_PATTERNS: createBlock, argTypes, locs, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributes change default argument from std::nullopt to {}
OLD_API: AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "std::nullopt">:$value)>
NEW_API: AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "{}">:$value)>
GREP_PATTERNS: BuiltinAttributes, NamedAttribute, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinTypes add PtrLikeTypeInterface to BaseMemRefType
OLD_API: class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>
NEW_API: class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>, implements PtrLikeTypeInterface
GREP_PATTERNS: BaseMemRefType, PtrLikeTypeInterface, hasPtrMetadata, clonePtrWith
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinTypes change getShape() return from std::nullopt to {}
OLD_API: ArrayRef<int64_t> getShape() const { return std::nullopt; }
NEW_API: ArrayRef<int64_t> getShape() const { return {}; }
GREP_PATTERNS: getShape, std::nullopt, UnrankedMemRefType, UnrankedTensorType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinTypes add getNumContiguousTrailingDims and make getStridesAndOffset const
OLD_API: std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset()
NEW_API: int64_t getNumContiguousTrailingDims(), std::pair<SmallVector<int64_t>, int64_t> getStridesAndOffset() const
GREP_PATTERNS: getStridesAndOffset, getNumContiguousTrailingDims, StridedLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectResourceBlobManager adds getBlobMap method
OLD_API: No getBlobMap method
NEW_API: void getBlobMap(llvm::function_ref<void(const llvm::StringMap<BlobEntry> &)> callback) const
GREP_PATTERNS: DialectResourceBlobManager, getBlobMap, BlobEntry
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ODSSupport adds int8_t and uint8_t conversion functions
OLD_API: No int8_t/uint8_t support
NEW_API: LogicalResult convertFromAttribute(int8_t &storage, Attribute attr, ...), Attribute convertToAttribute(MLIRContext *ctx, int8_t storage), same for uint8_t
GREP_PATTERNS: convertFromAttribute, convertToAttribute, int8_t, uint8_t, ODSSupport
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpBase adds ShapedTypeMatchesElementCountAndTypes constraint
OLD_API: No ShapedTypeMatchesElementCountAndTypes
NEW_API: class ShapedTypeMatchesElementCountAndTypes<string shapedArg, string elementsArg>
GREP_PATTERNS: ShapedTypeMatchesElementCountAndTypes, OpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpImplementation adds printInteger method
OLD_API: No printInteger method
NEW_API: std::enable_if_t<std::is_integral_v<IntT>, void> printInteger(IntT value)
GREP_PATTERNS: printInteger, OpImplementation, is_integral_v
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch mergeBlocks changes default argument
OLD_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues)
NEW_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})
GREP_PATTERNS: mergeBlocks, ValueRange, argValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch adds m_c_NSWAdd matcher
OLD_API: No m_c_NSWAdd
NEW_API: inline OverflowingBinaryOp_match<LHS, RHS, Instruction::Add, OverflowingBinaryOperator::NoSignedWrap> m_c_NSWAdd(const LHS &L, const RHS &R)
GREP_PATTERNS: m_c_NSWAdd, PatternMatch, OverflowingBinaryOp_match
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls API changes to include FloatABI and EABI parameters
OLD_API: explicit RuntimeLibcallsInfo(const Triple &TT), void initLibcalls(const Triple &TT)
NEW_API: explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, EABI EABIVersion = EABI::Default, StringRef ABIName = ""), void initLibcalls(const Triple &TT, ExceptionHandling ExceptionModel, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)
GREP_PATTERNS: RuntimeLibcallsInfo, initLibcalls, FloatABI, EABI, ExceptionHandling
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CodeGen header adds ExceptionHandling, FloatABI, and EABI enums
OLD_API: No ExceptionHandling/FloatABI/EABI enums in CodeGen.h
NEW_API: enum class ExceptionHandling, namespace FloatABI with enum ABIType, enum class EABI
GREP_PATTERNS: ExceptionHandling, FloatABI, EABI, CodeGen.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis adds Utils.h with loadBaselineAnalyses helper
OLD_API: No DataFlow/Utils.h
NEW_API: #include "mlir/Analysis/DataFlow/Utils.h", inline void loadBaselineAnalyses(DataFlowSolver &solver)
GREP_PATTERNS: DataFlow/Utils.h, loadBaselineAnalyses, DataFlowSolver
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform ops add padding configuration to pad_tiling_interface
OLD_API: No padding configuration in pad_tiling_interface
NEW_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$staticPaddingSizes, CArg<"ArrayRef<int64_t>", "{}">:$staticPaddingSizes, SmallVector<OpFoldResult> getMixedPaddingSizes()
GREP_PATTERNS: pad_tiling_interface, staticPaddingSizes, mixedPadPaddingSizes, getMixedPaddingSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transforms add LinalgPaddingOptions and PadTilingInterfaceOptions
OLD_API: No LinalgPaddingOptions or PadTilingInterfaceOptions
NEW_API: struct LinalgPaddingOptions with setSizeToPadTo/getSizeToPadTo, struct PadTilingInterfaceOptions with paddingValues/paddingDimensions/paddingSizes/padToMultipleOf
GREP_PATTERNS: LinalgPaddingOptions, PadTilingInterfaceOptions, setSizeToPadTo, getSizeToPadTo, paddingValues, paddingDimensions, paddingSizes, padToMultipleOf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transforms add computePaddedShape and rewriteAsPaddedOp functions
OLD_API: No computePaddedShape or rewriteAsPaddedOp
NEW_API: SmallVector<OpFoldResult> computePaddedShape(...), FailureOr<TilingInterface> rewriteAsPaddedOp(RewriterBase &rewriter, TilingInterface opToPad, SmallVector<tensor::PadOp> &padOps, ...)
GREP_PATTERNS: computePaddedShape, rewriteAsPaddedOp, PadSizeComputationFunction, computeIndexingMapOpInterfacePaddedShape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Utils changes pad parameter name to padding
OLD_API: Value source, Value pad, bool nofold
NEW_API: Value source, Value padding, bool nofold
GREP_PATTERNS: LinalgUtils, pad, padding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MPI dialect adds SideEffectInterfaces include
OLD_API: No SideEffectInterfaces include
NEW_API: #include "mlir/Interfaces/SideEffectInterfaces.h"
GREP_PATTERNS: MPI.h, SideEffectInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect adds createProcessLinearIndex function
OLD_API: No createProcessLinearIndex
NEW_API: Value createProcessLinearIndex(StringRef mesh, ValueRange processInGroupMultiIndex, ArrayRef<MeshAxis> meshAxes, ...)
GREP_PATTERNS: createProcessLinearIndex, Mesh, MeshAxis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh simplifications add cast operations for type safety
OLD_API: auto inType = allReduceOp.getInput().getType()
NEW_API: auto inType = cast<ShapedType>(allReduceOp.getInput().getType())
GREP_PATTERNS: Mesh/Transforms/Simplifications.h, cast<ShapedType>, allReduceOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM ops add no_inline attribute to call operations
OLD_API: OptionalAttr<DictArrayAttr>:$res_attrs
NEW_API: OptionalAttr<DictArrayAttr>:$res_attrs, UnitAttr:$no_inline
GREP_PATTERNS: LLVM/LLVMOps.td, no_inline, call
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM interfaces remove auto op cast statements
OLD_API: auto op = cast<ConcreteOp>(this->getOperation())
NEW_API: (removed or refactored)
GREP_PATTERNS: LLVMInterfaces.td, cast<ConcreteOp>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg interfaces reorder indexing maps access
OLD_API: auto indexingMaps = ..., auto range = $_op.getIndexingMaps()
NEW_API: auto range = $_op.getIndexingMaps(), auto indexingMaps = ...
GREP_PATTERNS: LinalgInterfaces.td, getIndexingMaps, indexingMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization ops change TensorType to TensorLikeType
OLD_API: TensorType getType() { Type resultType = getResult().getType()
NEW_API: ::mlir::bufferization::TensorLikeType getType()
GREP_PATTERNS: BufferizationOps.td, TensorLikeType, TensorType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization type interfaces add BufferLikeType and verification
OLD_API: No BufferLikeType or verifyCompatibleBufferType
NEW_API: class BufferLikeType, verifyCompatibleBufferType() method, BufferizationTypeInterfaces.h
GREP_PATTERNS: BufferizationTypeInterfaces, BufferLikeType, verifyCompatibleBufferType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization unstructured control flow uses BufferLikeType
OLD_API: FailureOr<BaseMemRefType> maybeCallerType = ..., callerType = *maybeCallerType
NEW_API: FailureOr<BufferLikeType> maybeCallerType = ..., callerType = cast<BaseMemRefType>(*maybeCallerType)
GREP_PATTERNS: UnstructuredControlFlow.h, BufferLikeType, BaseMemRefType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow ops add branch_weights builder and attribute
OLD_API: OpBuilder with trueOperands/falseOperands parameters
NEW_API: OpBuilder with branchWeights parameter, OptionalAttr<DenseI32ArrayAttr>:$branch_weights
GREP_PATTERNS: ControlFlowOps.td, branch_weights, branchWeights, DenseI32ArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC CMakeLists adds interface generation
OLD_API: No EmitCInterfaces.td processing
NEW_API: set(LLVM_TARGET_DEFINITIONS EmitCInterfaces.td), mlir_tablegen(EmitCInterfaces.h.inc -gen-op-interface-decls), mlir_tablegen(EmitCInterfaces.cpp.inc -gen-op-interface-defs)
GREP_PATTERNS: EmitC/CMakeLists.txt, EmitCInterfaces, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC.td adds hasSideEffects interface methods
OLD_API: No hasSideEffects in EmitC.td
NEW_API: bool hasSideEffects() { ... } in multiple ops
GREP_PATTERNS: EmitC.td, hasSideEffects, ApplyOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect adds PtrLikeTypeInterface methods and metadata support
OLD_API: No PtrLikeTypeInterface in Ptr dialect
NEW_API: Type getElementType() const, FailureOr<PtrLikeTypeInterface> clonePtrWith(...), bool hasPtrMetadata() const, ptr_metadata type
GREP_PATTERNS: PtrDialect.td, PtrLikeTypeInterface, getElementType, clonePtrWith, hasPtrMetadata, ptr_metadata
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr ops add metadata support to ptr type
OLD_API: Ptr_PtrType:$ptr only
NEW_API: Ptr_PtrType:$ptr, Optional<Ptr_PtrMetadata>:$metadata
GREP_PATTERNS: PtrOps.td, ptr_metadata, Ptr_PtrMetadata
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: ASAN linker flags updated for Windows dynamic runtime
OLD_API: /wholearchive:clang_rt.asan-${arch}.lib /wholearchive:clang_rt.asan_cxx-${arch}.lib
NEW_API: clang_rt.asan_dynamic-${arch}.lib, /wholearchive:clang_rt.asan_static_runtime_thunk-${arch}.lib
GREP_PATTERNS: HandleLLVMOptions.cmake, ASAN, clang_rt.asan, wholearchive
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Python extension nanobind target detection simplified
OLD_API: Manual iteration over BUILDSYSTEM_TARGETS to find nanobind target
NEW_API: get_property(NB_LIBRARY_TARGET_NAME TARGET ${libname} PROPERTY LINK_LIBRARIES)
GREP_PATTERNS: AddMLIRPython.cmake, nanobind, NB_LIBRARY_TARGET_NAME, LINK_LIBRARIES
---