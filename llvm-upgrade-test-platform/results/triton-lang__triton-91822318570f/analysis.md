# LLVM Changelog Analysis
**From:** 8957e64a20fc
**To:** 570885128351

## Breaking Changes

- **[llvm-ir]** Removed ScopedDbgInfoFormatSetter template class from DebugProgramInstruction.h
  - Old: `llvm::ScopedDbgInfoFormatSetter<T>`
  - New: `(removed - use direct setIsNewDbgInfoFormat calls)`
  - Grep patterns: ScopedDbgInfoFormatSetter, setIsNewDbgInfoFormat
- **[llvm-ir]** Changed Instruction::applyMergedLocation signature from DILocation* to DebugLoc
  - Old: `void applyMergedLocation(DILocation *LocA, DILocation *LocB)`
  - New: `void applyMergedLocation(DebugLoc LocA, DebugLoc LocB)`
  - Grep patterns: applyMergedLocation, DILocation
- **[llvm-ir]** Removed const_cast from IntrinsicInst getLHS/getRHS/getArgList/getDest/getSrc accessors
  - Old: `Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }`
  - New: `Value *getLHS() const { return getArgOperand(0); }`
  - Grep patterns: getLHS, getRHS, getArgList, getDest, getSrc, const_cast
- **[llvm-ir]** Changed RuntimeLibcalls.def null entries to LIBCALL_NO_NAME constant
  - Old: `HANDLE_LIBCALL(SDIVREM_I8, nullptr)`
  - New: `HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)`
  - Grep patterns: HANDLE_LIBCALL, LIBCALL_NO_NAME, SDIVREM, SINCOS
- **[llvm-ir]** Refactored RuntimeLibcallsInfo constructor and initLibcalls signature
  - Old: `explicit RuntimeLibcallsInfo(const Triple &TT); void initLibcalls(const Triple &TT);`
  - New: `explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, ...); void initLibcalls(const Triple &TT, ExceptionHandling ExceptionModel, FloatABI::ABIType FloatABI, EABI ABIType);`
  - Grep patterns: RuntimeLibcallsInfo, initLibcalls, FloatABI, ExceptionHandling
- **[llvm-ir]** Removed VectorBuilder class from IR/VectorBuilder.h
  - Old: `class VectorBuilder`
  - New: `(removed - use IRBuilder directly or alternative)`
  - Grep patterns: VectorBuilder, createVectorInstruction, createSimpleReduction
- **[llvm-support]** Renamed z/OS auto-conversion functions in AutoConvert.h
  - Old: `disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion`
  - New: `disableAutoConversion, enableAutoConversion, restoreStdHandleAutoConversion`
  - Grep patterns: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion, setFileTag, needConversion
- **[llvm-cmake]** Removed PURE_WINDOWS CMake variable, replaced with WIN32 check
  - Old: `if(PURE_WINDOWS)`
  - New: `if(WIN32)`
  - Grep patterns: PURE_WINDOWS, CYGWIN
- **[mlir-core]** Migrated ArrayRef default parameters from std::nullopt to empty braces
  - Old: `ArrayRef<Type> types = std::nullopt`
  - New: `ArrayRef<Type> types = {}`
  - Grep patterns: ArrayRef.*std::nullopt, TypeRange.*std::nullopt, ValueRange.*std::nullopt, BlockRange.*std::nullopt, RegionRange.*std::nullopt
- **[mlir-bufferization]** Renamed getBufferType return type from BaseMemRefType to BufferLikeType
  - Old: `FailureOr<BaseMemRefType> getBufferType(Value value, ...)`
  - New: `FailureOr<BufferLikeType> getBufferType(Value value, ...)`
  - Grep patterns: getBufferType, BufferLikeType, BaseMemRefType
- **[mlir-emitc]** Replaced EmitCTraits.h with EmitCInterfaces.h and interface-based side effects
  - Old: `#include "mlir/Dialect/EmitC/IR/EmitCTraits.h"; class CExpression : public TraitBase`
  - New: `#include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"; bool hasSideEffects() interface method`
  - Grep patterns: EmitCTraits.h, EmitCInterfaces.h, CExpression, hasSideEffects
- **[mlir-linalg]** Renamed tileSize parameter to tileSizes in TileUsingInterface
  - Old: `ArrayRef<OpFoldResult> tileSize`
  - New: `ArrayRef<OpFoldResult> tileSizes`
  - Grep patterns: tileSize, tileSizes, TileUsingInterface
- **[mlir-vector]** Deprecated getRes() method in vector operations, use getResult() instead
  - Old: `Value getRes()`
  - New: `[[deprecated("Use getResult instead!")]] Value getRes(); Value getResult()`
  - Grep patterns: getRes, getResult, vector operations
- **[mlir-builtin]** Changed BaseMemRefType to implement PtrLikeTypeInterface
  - Old: `class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>`
  - New: `class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>, implements PtrLikeTypeInterface`
  - Grep patterns: BaseMemRefType, PtrLikeTypeInterface, clonePtrWith, hasPtrMetadata
- **[mlir-pdl]** Changed PDL OpBuilder default parameter from std::nullopt to empty braces
  - Old: `CArg<"ArrayRef<StringRef>", "std::nullopt">:$attrNames`
  - New: `CArg<"ArrayRef<StringRef>", "{}">:$attrNames`
  - Grep patterns: PDLOps.td, attrNames, std::nullopt
- **[mlir-tensor]** Removed dynOutDims parameter from tensor utility function
  - Old: `SmallVector<Value> dynOutDims = {}`
  - New: `(parameter removed)`
  - Grep patterns: dynOutDims, Tensor/Utils/Utils.h
- **[mlir-scf]** Renamed tileSize to tileSizes in SCF TileUsingInterface
  - Old: `ArrayRef<OpFoldResult> tileSize`
  - New: `ArrayRef<OpFoldResult> tileSizes`
  - Grep patterns: tileSize, tileSizes, TileUsingInterface.h
- **[mlir-utils]** Fixed variable name in ReshapeOpsUtils from srcSubShape to resultSubShape
  - Old: `llvm::count_if(srcSubShape, ShapedType::isDynamic)`
  - New: `llvm::count_if(resultSubShape, ShapedType::isDynamic)`
  - Grep patterns: srcSubShape, resultSubShape, ReshapeOpsUtils.h
- **[mlir-linalg]** Changed pad parameter name to padding in linalg utility function
  - Old: `Value source, Value pad, bool nofold`
  - New: `Value source, Value padding, bool nofold, ...`
  - Grep patterns: padding, Linalg/Utils/Utils.h
- **[mlir-llvm]** Removed branch_weights from LLVM call operation, added no_inline attribute
  - Old: `OptionalAttr<DenseI32ArrayAttr>:$branch_weights`
  - New: `UnitAttr:$no_inline`
  - Grep patterns: branch_weights, no_inline, LLVMOps.td
- **[mlir-linalg]** Fixed indexing map order in LinalgInterfaces
  - Old: `auto range = $_op.getIndexingMaps(); auto indexingMaps = ...`
  - New: `auto indexingMaps = ...; auto range = $_op.getIndexingMaps()`
  - Grep patterns: getIndexingMaps, LinalgInterfaces.td
- **[mlir-transform]** Updated Transform dialect pass options documentation
  - Old: `pass options specified as space-separated string attributes`
  - New: `pass options specified via DictionaryAttr or Transform Dialect params`
  - Grep patterns: TransformOps.td, DictionaryAttr, pass options
- **[mlir-amdgpu]** Updated AMDGPU transform pass signatures to include RewritePatternSet parameter
  - Old: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)`
  - New: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, ...)`
  - Grep patterns: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns
- **[mlir-llvm]** Updated FunctionCallUtils signatures to include SymbolTableCollection parameter
  - Old: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - New: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, SymbolTableCollection
- **[mlir-printcallhelper]** Updated PrintCallHelper signature to include SymbolTableCollection parameter
  - Old: `bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}`
  - New: `bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr`
  - Grep patterns: PrintCallHelper.h, SymbolTableCollection, runtimeFunctionName
- **[mlir-frozenrewritepatternset]** Changed FrozenRewritePatternSet default parameters from std::nullopt to empty braces
  - Old: `ArrayRef<std::string> disabledPatternLabels = std::nullopt`
  - New: `ArrayRef<std::string> disabledPatternLabels = {}`
  - Grep patterns: FrozenRewritePatternSet, disabledPatternLabels, enabledPatternLabels, std::nullopt
- **[mlir-transforms]** Changed createGreedyRewriteDriver default parameters from std::nullopt to empty braces
  - Old: `ArrayRef<std::string> disabledPatterns = std::nullopt`
  - New: `ArrayRef<std::string> disabledPatterns = {}`
  - Grep patterns: createGreedyRewriteDriver, disabledPatterns, enabledPatterns, std::nullopt
- **[mlir-pdll]** Changed TupleType::get default parameter from std::nullopt to empty braces
  - Old: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)`
  - New: `static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})`
  - Grep patterns: TupleType, elementTypes, std::nullopt
- **[mlir-patternmatch]** Changed mergeBlocks default parameter from std::nullopt to empty braces
  - Old: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues = std::nullopt)`
  - New: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})`
  - Grep patterns: mergeBlocks, argValues, std::nullopt
- **[mlir-builders]** Changed createBlock default parameters from std::nullopt to empty braces
  - Old: `Block *createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)`
  - New: `Block *createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {})`
  - Grep patterns: createBlock, argTypes, std::nullopt
- **[mlir-builtinattributes]** Changed NamedAttribute builder default parameter from std::nullopt to empty braces
  - Old: `AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "std::nullopt">:$value)>`
  - New: `AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "{}">:$value)>`
  - Grep patterns: NamedAttribute, std::nullopt, BuiltinAttributes.td
- **[mlir-builtintypes]** Changed UnrankedMemRefType and UnrankedTensorType getShape default from std::nullopt to empty braces
  - Old: `ArrayRef<int64_t> getShape() const { return std::nullopt; }`
  - New: `ArrayRef<int64_t> getShape() const { return {}; }`
  - Grep patterns: getShape, std::nullopt, BuiltinTypes.td
- **[mlir-symboltable]** Changed SymbolTable default return from std::nullopt to empty ArrayRef
  - Old: `: ArrayRef<Operation *>() (implicit std::nullopt)`
  - New: `: ArrayRef<Operation *>() (explicit empty)`
  - Grep patterns: SymbolTable.h, ArrayRef<Operation
- **[mlir-typerange]** Changed TypeRange default parameter from std::nullopt to empty braces
  - Old: `TypeRange(ArrayRef<Type> types = std::nullopt)`
  - New: `TypeRange(ArrayRef<Type> types = {})`
  - Grep patterns: TypeRange, std::nullopt
- **[mlir-valuerange]** Changed ValueRange default parameters from std::nullopt to empty braces
  - Old: `ValueRange(ArrayRef<Value> values = std::nullopt); ArrayRef<OperandSegment> operandSegments = std::nullopt`
  - New: `ValueRange(ArrayRef<Value> values = {}); ArrayRef<OperandSegment> operandSegments = {}`
  - Grep patterns: ValueRange, operandSegments, std::nullopt
- **[mlir-regionrange]** Changed RegionRange default parameter from std::nullopt to empty braces
  - Old: `RegionRange(MutableArrayRef<Region> regions = std::nullopt)`
  - New: `RegionRange(MutableArrayRef<Region> regions = {})`
  - Grep patterns: RegionRange, regions, std::nullopt
- **[mlir-blocksupport]** Changed BlockRange default parameter from std::nullopt to empty braces
  - Old: `BlockRange(ArrayRef<Block *> blocks = std::nullopt)`
  - New: `BlockRange(ArrayRef<Block *> blocks = {})`
  - Grep patterns: BlockRange, blocks, std::nullopt

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed ScopedDbgInfoFormatSetter template class from DebugProgramInstruction.h
OLD_API: llvm::ScopedDbgInfoFormatSetter<T>
NEW_API: (removed - use direct setIsNewDbgInfoFormat calls)
GREP_PATTERNS: ScopedDbgInfoFormatSetter, setIsNewDbgInfoFormat
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Changed Instruction::applyMergedLocation signature from DILocation* to DebugLoc
OLD_API: void applyMergedLocation(DILocation *LocA, DILocation *LocB)
NEW_API: void applyMergedLocation(DebugLoc LocA, DebugLoc LocB)
GREP_PATTERNS: applyMergedLocation, DILocation
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed const_cast from IntrinsicInst getLHS/getRHS/getArgList/getDest/getSrc accessors
OLD_API: Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }
NEW_API: Value *getLHS() const { return getArgOperand(0); }
GREP_PATTERNS: getLHS, getRHS, getArgList, getDest, getSrc, const_cast
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Changed RuntimeLibcalls.def null entries to LIBCALL_NO_NAME constant
OLD_API: HANDLE_LIBCALL(SDIVREM_I8, nullptr)
NEW_API: HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)
GREP_PATTERNS: HANDLE_LIBCALL, LIBCALL_NO_NAME, SDIVREM, SINCOS, BZERO
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Refactored RuntimeLibcallsInfo constructor and initLibcalls signature
OLD_API: explicit RuntimeLibcallsInfo(const Triple &TT); void initLibcalls(const Triple &TT);
NEW_API: explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, ...); void initLibcalls(const Triple &TT, ExceptionHandling ExceptionModel, FloatABI::ABIType FloatABI, EABI ABIType);
GREP_PATTERNS: RuntimeLibcallsInfo, initLibcalls, FloatABI, ExceptionHandling, EABI
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed VectorBuilder class from IR/VectorBuilder.h
OLD_API: class VectorBuilder
NEW_API: (removed - use IRBuilder directly or alternative)
GREP_PATTERNS: VectorBuilder, createVectorInstruction, createSimpleReduction
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Renamed z/OS auto-conversion functions in AutoConvert.h
OLD_API: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion
NEW_API: disableAutoConversion, enableAutoConversion, restoreStdHandleAutoConversion
GREP_PATTERNS: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion, setFileTag, needConversion
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Added new enums to CodeGen.h for exception handling, float ABI, and EABI
OLD_API: (no prior enums)
NEW_API: enum class ExceptionHandling, namespace FloatABI with enum ABIType, enum class EABI, enum class WinX64EHUnwindV2Mode
GREP_PATTERNS: ExceptionHandling, FloatABI, EABI, WinX64EHUnwindV2Mode
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: Removed PURE_WINDOWS CMake variable, replaced with WIN32 check
OLD_API: if(PURE_WINDOWS)
NEW_API: if(WIN32)
GREP_PATTERNS: PURE_WINDOWS, WIN32, CYGWIN
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: Added HAVE_SYS_IOCTL_H CMake configuration check
OLD_API: (no prior check)
NEW_API: set(HAVE_SYS_IOCTL_H 1) or check_include_file(sys/ioctl.h HAVE_SYS_IOCTL_H)
GREP_PATTERNS: HAVE_SYS_IOCTL_H, sys/ioctl.h
---

CATEGORY: breaking
COMPONENT: mlir-core
SUMMARY: Migrated ArrayRef default parameters from std::nullopt to empty braces
OLD_API: ArrayRef<Type> types = std::nullopt
NEW_API: ArrayRef<Type> types = {}
GREP_PATTERNS: ArrayRef.*std::nullopt, TypeRange.*std::nullopt, ValueRange.*std::nullopt, BlockRange.*std::nullopt, RegionRange.*std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Renamed getBufferType return type from BaseMemRefType to BufferLikeType
OLD_API: FailureOr<BaseMemRefType> getBufferType(Value value, ...)
NEW_API: FailureOr<BufferLikeType> getBufferType(Value value, ...)
GREP_PATTERNS: getBufferType, BufferLikeType, BaseMemRefType
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Added new BufferizationTypeInterfaces header and BufferLikeType class
OLD_API: (no prior BufferLikeType)
NEW_API: #include "mlir/Dialect/Bufferization/IR/BufferizationTypeInterfaces.h"; class BufferLikeType
GREP_PATTERNS: BufferizationTypeInterfaces.h, BufferLikeType, asMemRefType, typesMatchAfterBufferization
---

CATEGORY: breaking
COMPONENT: mlir-controlflow
SUMMARY: Added branch_weights attribute to cf.cond_br operation
OLD_API: cf.cond_br %cond, ^bb1, ^bb2
NEW_API: cf.cond_br %cond, ^bb1, ^bb2 {branch_weights = array<i32: ...>}
GREP_PATTERNS: cond_br, branch_weights, DenseI32ArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir-emitc
SUMMARY: Replaced EmitCTraits.h with EmitCInterfaces.h and interface-based side effects
OLD_API: #include "mlir/Dialect/EmitC/IR/EmitCTraits.h"; class CExpression : public TraitBase
NEW_API: #include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h"; bool hasSideEffects() interface method
GREP_PATTERNS: EmitCTraits.h, EmitCInterfaces.h, CExpression, hasSideEffects
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Added SymbolTableCollection parameter to LLVM conversion pattern functions
OLD_API: void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)
NEW_API: void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: populateAssertToLLVMConversionPattern, SymbolTableCollection, lookupOrCreatePrintI64Fn, lookupOrCreateMallocFn
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Added ConvertOpInterfaceToLLVMPattern class for interface-based op conversion
OLD_API: (no prior interface-based pattern)
NEW_API: class ConvertOpInterfaceToLLVMPattern : public ConvertToLLVMPattern
GREP_PATTERNS: ConvertOpInterfaceToLLVMPattern, ConvertToLLVMPattern, MatchInterfaceOpTypeTag
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Added PadTilingInterface transformation and padding options
OLD_API: (no prior PadTilingInterface)
NEW_API: struct PadTilingInterfaceOptions, FailureOr<TilingInterface> rewriteAsPaddedOp(...)
GREP_PATTERNS: PadTilingInterfaceOptions, rewriteAsPaddedOp, computePaddedShape, computeIndexingMapOpInterfacePaddedShape
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Renamed tileSize parameter to tileSizes in TileUsingInterface
OLD_API: ArrayRef<OpFoldResult> tileSize
NEW_API: ArrayRef<OpFoldResult> tileSizes
GREP_PATTERNS: tileSize, tileSizes, TileUsingInterface
---

CATEGORY: breaking
COMPONENT: mlir-mesh
SUMMARY: Added TraversalOrder enum to mesh transforms
OLD_API: (no prior TraversalOrder)
NEW_API: enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }
GREP_PATTERNS: TraversalOrder, Forward, Backward, ForwardBackward, BackwardForward
---

CATEGORY: breaking
COMPONENT: mlir-ptr
SUMMARY: Added PtrLikeTypeInterface and ptr_metadata type support
OLD_API: (no prior PtrLikeTypeInterface)
NEW_API: class PtrLikeTypeInterface, type ptr_metadata, clonePtrWith method
GREP_PATTERNS: PtrLikeTypeInterface, ptr_metadata, clonePtrWith, hasPtrMetadata
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Added TransformAttrs.h with attribute definitions for Transform dialect
OLD_API: (no prior TransformAttrs.h)
NEW_API: #include "mlir/Dialect/Transform/IR/TransformAttrs.h"; class Transform_Attr
GREP_PATTERNS: TransformAttrs.h, TransformAttrs.h.inc, Transform_Attr
---

CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: Deprecated getRes() method in vector operations, use getResult() instead
OLD_API: Value getRes()
NEW_API: [[deprecated("Use getResult instead!")]] Value getRes(); Value getResult()
GREP_PATTERNS: getRes, getResult, vector operations
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: Added XeGPU target info utilities and layout propagation analysis
OLD_API: subgroup map propagation analysis
NEW_API: layout propagation analysis, namespace targetinfo with subgroupSize and packedSizeInBits constants
GREP_PATTERNS: targetinfo, subgroupSize, packedSizeInBitsForDefault, packedSizeInBitsForDpasB, flattenValues
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: Added branch weight verification to ControlFlowInterfaces
OLD_API: (no prior branch weight verification)
NEW_API: LogicalResult verifyBranchWeights(Operation *op), LogicalResult verifyRegionBranchWeights(Operation *op)
GREP_PATTERNS: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces
---

CATEGORY: breaking
COMPONENT: mlir-builtin
SUMMARY: Changed BaseMemRefType to implement PtrLikeTypeInterface
OLD_API: class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>
NEW_API: class BaseMemRefType : public Type, public ShapedType::Trait<BaseMemRefType>, implements PtrLikeTypeInterface
GREP_PATTERNS: BaseMemRefType, PtrLikeTypeInterface, clonePtrWith, hasPtrMetadata
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: Added AMDGPU_ScaledExtPackedOp and AMDGPU_PackedScaledTrunc2xFp8Op operations
OLD_API: (no prior scaled operations)
NEW_API: def AMDGPU_ScaledExtPackedOp, def AMDGPU_PackedScaledTrunc2xFp8Op
GREP_PATTERNS: ScaledExtPackedOp, PackedScaledTrunc2xFp8Op, F4E2M1FN
---

CATEGORY: breaking
COMPONENT: mlir-arith
SUMMARY: Added expandF4E2M1 patterns for F4E2M1FN float type support
OLD_API: (no prior F4E2M1FN patterns)
NEW_API: void populateExpandF4E2M1Patterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateExpandF4E2M1Patterns, F4E2M1FN, expandF4E2M1
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: Added DataFlow Utils helper for loading baseline analyses
OLD_API: (no prior helper)
NEW_API: #include "mlir/Analysis/DataFlow/Utils.h"; void loadBaselineAnalyses(DataFlowSolver &solver)
GREP_PATTERNS: DataFlow/Utils.h, loadBaselineAnalyses, ConstantPropagationAnalysis, DeadCodeAnalysis
---

CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Added affine delinearize and linearize index lowering functions
OLD_API: (no prior delinearize/linearize lowering)
NEW_API: LogicalResult lowerAffineDelinearizeIndexOp(...), LogicalResult lowerAffineLinearizeIndexOp(...)
GREP_PATTERNS: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp, AffineDelinearizeIndexOp, AffineLinearizeIndexOp
---

CATEGORY: breaking
COMPONENT: mlir-openmp
SUMMARY: Added hasParallelismFlag and hasDefaultGangWorkerVector methods to OpenACC
OLD_API: (no prior methods)
NEW_API: bool hasParallelismFlag(DeviceType), bool hasDefaultGangWorkerVector()
GREP_PATTERNS: hasParallelismFlag, hasDefaultGangWorkerVector, DeviceType
---

CATEGORY: breaking
COMPONENT: mlir-pdl
SUMMARY: Changed PDL OpBuilder default parameter from std::nullopt to empty braces
OLD_API: CArg<"ArrayRef<StringRef>", "std::nullopt">:$attrNames
NEW_API: CArg<"ArrayRef<StringRef>", "{}">:$attrNames
GREP_PATTERNS: PDLOps.td, attrNames, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-tensor
SUMMARY: Removed dynOutDims parameter from tensor utility function
OLD_API: SmallVector<Value> dynOutDims = {}
NEW_API: (parameter removed)
GREP_PATTERNS: dynOutDims, Tensor/Utils/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: Added hasUniqueConstantScatterIndices utility function
OLD_API: (no prior function)
NEW_API: bool hasUniqueConstantScatterIndices(ShapedType indicesType, ...)
GREP_PATTERNS: hasUniqueConstantScatterIndices, ConversionUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: Renamed tileSize to tileSizes in SCF TileUsingInterface
OLD_API: ArrayRef<OpFoldResult> tileSize
NEW_API: ArrayRef<OpFoldResult> tileSizes
GREP_PATTERNS: tileSize, tileSizes, TileUsingInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-utils
SUMMARY: Fixed variable name in ReshapeOpsUtils from srcSubShape to resultSubShape
OLD_API: llvm::count_if(srcSubShape, ShapedType::isDynamic)
NEW_API: llvm::count_if(resultSubShape, ShapedType::isDynamic)
GREP_PATTERNS: srcSubShape, resultSubShape, ReshapeOpsUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Changed pad parameter name to padding in linalg utility function
OLD_API: Value source, Value pad, bool nofold
NEW_API: Value source, Value padding, bool nofold, ...
GREP_PATTERNS: pad, padding, Linalg/Utils/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir-openacc
SUMMARY: Added getEnclosingComputeOp utility function
OLD_API: (no prior function)
NEW_API: mlir::Operation *getEnclosingComputeOp(mlir::Region &region)
GREP_PATTERNS: getEnclosingComputeOp, OpenACC.h
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Removed branch_weights from LLVM call operation, added no_inline attribute
OLD_API: OptionalAttr<DenseI32ArrayAttr>:$branch_weights
NEW_API: UnitAttr:$no_inline
GREP_PATTERNS: branch_weights, no_inline, LLVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Fixed indexing map order in LinalgInterfaces
OLD_API: auto range = $_op.getIndexingMaps(); auto indexingMaps = ...
NEW_API: auto indexingMaps = ...; auto range = $_op.getIndexingMaps()
GREP_PATTERNS: getIndexingMaps, LinalgInterfaces.td
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added documentation and attributes to SPIRV GL and Image operations
OLD_API: (minimal documentation)
NEW_API: Enhanced documentation for exp2, msb, lsb, packHalf2x16, unpackHalf2x16, image operations
GREP_PATTERNS: SPIRVGLOps.td, SPIRVImageOps.td, image_operands
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Updated Transform dialect pass options documentation
OLD_API: pass options specified as space-separated string attributes
NEW_API: pass options specified via DictionaryAttr or Transform Dialect params
GREP_PATTERNS: TransformOps.td, DictionaryAttr, pass options
---

CATEGORY: breaking
COMPONENT: mlir-amx
SUMMARY: Added registerConvertAMXToLLVMInterface function
OLD_API: (no prior registration function)
NEW_API: void registerConvertAMXToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertAMXToLLVMInterface, AMX/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: Updated AMDGPU transform pass signatures to include RewritePatternSet parameter
OLD_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)
NEW_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns
---

CATEGORY: breaking
COMPONENT: mlir-memref
SUMMARY: Added SymbolTableCollection parameter to MemRefToLLVM conversion
OLD_API: (no prior SymbolTableCollection)
NEW_API: class SymbolTableCollection forward declaration in MemRefToLLVM.h
GREP_PATTERNS: MemRefToLLVM.h, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir-func
SUMMARY: Added SymbolTableCollection parameter to FuncToLLVM conversion
OLD_API: (no prior SymbolTableCollection)
NEW_API: class SymbolTableCollection forward declaration in ConvertFuncToLLVM.h
GREP_PATTERNS: ConvertFuncToLLVM.h, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir-cf
SUMMARY: Added SymbolTableCollection parameter to ControlFlowToLLVM conversion
OLD_API: (no prior SymbolTableCollection)
NEW_API: class SymbolTableCollection forward declaration in ControlFlowToLLVM.h
GREP_PATTERNS: ControlFlowToLLVM.h, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Updated FunctionCallUtils signatures to include SymbolTableCollection parameter
OLD_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir-printcallhelper
SUMMARY: Updated PrintCallHelper signature to include SymbolTableCollection parameter
OLD_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}
NEW_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr
GREP_PATTERNS: PrintCallHelper.h, SymbolTableCollection, runtimeFunctionName
---

CATEGORY: breaking
COMPONENT: mlir-frozenrewritepatternset
SUMMARY: Changed FrozenRewritePatternSet default parameters from std::nullopt to empty braces
OLD_API: ArrayRef<std::string> disabledPatternLabels = std::nullopt
NEW_API: ArrayRef<std::string> disabledPatternLabels = {}
GREP_PATTERNS: FrozenRewritePatternSet, disabledPatternLabels, enabledPatternLabels, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-transforms
SUMMARY: Changed createGreedyRewriteDriver default parameters from std::nullopt to empty braces
OLD_API: ArrayRef<std::string> disabledPatterns = std::nullopt
NEW_API: ArrayRef<std::string> disabledPatterns = {}
GREP_PATTERNS: createGreedyRewriteDriver, disabledPatterns, enabledPatterns, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-pdll
SUMMARY: Changed TupleType::get default parameter from std::nullopt to empty braces
OLD_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = std::nullopt)
NEW_API: static TupleType get(Context &context, ArrayRef<Type> elementTypes = {})
GREP_PATTERNS: TupleType, elementTypes, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-patternmatch
SUMMARY: Changed mergeBlocks default parameter from std::nullopt to empty braces
OLD_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues = std::nullopt)
NEW_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})
GREP_PATTERNS: mergeBlocks, argValues, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-builders
SUMMARY: Changed createBlock default parameters from std::nullopt to empty braces
OLD_API: Block *createBlock(Block *insertBefore, TypeRange argTypes = std::nullopt, ArrayRef<Location> locs = std::nullopt)
NEW_API: Block *createBlock(Block *insertBefore, TypeRange argTypes = {}, ArrayRef<Location> locs = {})
GREP_PATTERNS: createBlock, argTypes, locs, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-builtinattributes
SUMMARY: Changed NamedAttribute builder default parameter from std::nullopt to empty braces
OLD_API: AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "std::nullopt">:$value)>
NEW_API: AttrBuilder<(ins CArg<"ArrayRef<NamedAttribute>", "{}">:$value)>
GREP_PATTERNS: NamedAttribute, std::nullopt, BuiltinAttributes.td
---

CATEGORY: breaking
COMPONENT: mlir-builtintypes
SUMMARY: Changed UnrankedMemRefType and UnrankedTensorType getShape default from std::nullopt to empty braces
OLD_API: ArrayRef<int64_t> getShape() const { return std::nullopt; }
NEW_API: ArrayRef<int64_t> getShape() const { return {}; }
GREP_PATTERNS: getShape, std::nullopt, BuiltinTypes.td
---

CATEGORY: breaking
COMPONENT: mlir-constraints
SUMMARY: Added AttrTypeConstraint class to Constraints.td
OLD_API: (no prior AttrTypeConstraint)
NEW_API: class AttrTypeConstraint<Pred pred, string summary = "", ...>
GREP_PATTERNS: AttrTypeConstraint, Constraints.td
---

CATEGORY: breaking
COMPONENT: mlir-opbase
SUMMARY: Added ShapedTypeMatchesElementCountAndTypes constraint to OpBase.td
OLD_API: (no prior constraint)
NEW_API: class ShapedTypeMatchesElementCountAndTypes<string shapedArg, ...>
GREP_PATTERNS: ShapedTypeMatchesElementCountAndTypes, OpBase.td
---

CATEGORY: breaking
COMPONENT: mlir-symboltable
SUMMARY: Changed SymbolTable default return from std::nullopt to empty ArrayRef
OLD_API: : ArrayRef<Operation *>() (implicit std::nullopt)
NEW_API: : ArrayRef<Operation *>() (explicit empty)
GREP_PATTERNS: SymbolTable.h, ArrayRef<Operation
---

CATEGORY: breaking
COMPONENT: mlir-typerange
SUMMARY: Changed TypeRange default parameter from std::nullopt to empty braces
OLD_API: TypeRange(ArrayRef<Type> types = std::nullopt)
NEW_API: TypeRange(ArrayRef<Type> types = {})
GREP_PATTERNS: TypeRange, types, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-valuerange
SUMMARY: Changed ValueRange default parameters from std::nullopt to empty braces
OLD_API: ValueRange(ArrayRef<Value> values = std::nullopt); ArrayRef<OperandSegment> operandSegments = std::nullopt
NEW_API: ValueRange(ArrayRef<Value> values = {}); ArrayRef<OperandSegment> operandSegments = {}
GREP_PATTERNS: ValueRange, values, operandSegments, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-regionrange
SUMMARY: Changed RegionRange default parameter from std::nullopt to empty braces
OLD_API: RegionRange(MutableArrayRef<Region> regions = std::nullopt)
NEW_API: RegionRange(MutableArrayRef<Region> regions = {})
GREP_PATTERNS: RegionRange, regions, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-blocksupport
SUMMARY: Changed BlockRange default parameter from std::nullopt to empty braces
OLD_API: BlockRange(ArrayRef<Block *> blocks = std::nullopt)
NEW_API: BlockRange(ArrayRef<Block *> blocks = {})
GREP_PATTERNS: BlockRange, blocks, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir-linalg-transformops
SUMMARY: Added padding options and pad tiling interface to LinalgTransformOps
OLD_API: (no prior padding options)
NEW_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$paddingDimensions, CArg<"ArrayRef<int64_t>", "{}">:$staticPaddingSizes, SmallVector<OpFoldResult> getMixedPaddingSizes(), apply method
GREP_PATTERNS: paddingDimensions, staticPaddingSizes, getMixedPaddingSizes, LinalgTransformOps.td
---