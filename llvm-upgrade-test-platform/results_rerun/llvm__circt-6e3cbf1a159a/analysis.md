# LLVM Changelog Analysis
**From:** f87109f018fa
**To:** c6c2e21028ca

## Breaking Changes

- **[llvm-ir]** BlockAddress now stores only BasicBlock, not Function
  - Old: `BlockAddress(Function *F, BasicBlock *BB)`
  - New: `BlockAddress(Type *Ty, BasicBlock *BB)`
  - Grep patterns: BlockAddress, getBasicBlock
- **[llvm-ir]** BlockAddress operand allocation marker changed from 2 to 1
  - Old: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{2}`
  - New: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{1}`
  - Grep patterns: BlockAddress, AllocMarker, IntrusiveOperandsAllocMarker
- **[llvm-ir]** BasicBlock address taken tracking refactored from struct to bitfield
  - Old: `BasicBlockBits struct with BlockAddressRefCount and InstrOrderValid`
  - New: `setHasAddressTaken, setValueSubclassData methods`
  - Grep patterns: BasicBlockBits, BlockAddressRefCount, InstrOrderValid, getBasicBlockBits, setBasicBlockBits, AdjustBlockAddressRefCount
- **[llvm-ir]** DILocation constructor signature changed to include AtomGroup and AtomRank
  - Old: `DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - New: `DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - Grep patterns: DILocation, AtomGroup, AtomRank, getAtomGroup, getAtomRank
- **[llvm-ir]** DebugLoc now supports coverage tracking with DebugLocKind enum
  - Old: `DebugLoc with TrackingMDNodeRef`
  - New: `DebugLoc with DILocAndCoverageTracking and DebugLocKind enum`
  - Grep patterns: DebugLoc, DebugLocKind, DILocAndCoverageTracking, getKind, getTemporary, getUnknown, getCompilerGenerated, getDropped
- **[llvm-ir]** GlobalValue::getGUID renamed to getGUIDAssumingExternalLinkage
  - Old: `static GUID getGUID(StringRef GlobalName)`
  - New: `static GUID getGUIDAssumingExternalLinkage(StringRef GlobalName)`
  - Grep patterns: getGUID, getGUIDAssumingExternalLinkage, GlobalValue
- **[llvm-ir]** MemSetInlineInst and MemCpyInlineInst classes removed
  - Old: `class MemSetInlineInst, class MemCpyInlineInst`
  - New: `Use MemSetInst and MemCpyInst directly`
  - Grep patterns: MemSetInlineInst, MemCpyInlineInst, visitMemSetInlineInst, visitMemCpyInlineInst
- **[llvm-ir]** Pattern matching functions renamed for floating-point min/max
  - Old: `m_FMin, m_FMax`
  - New: `m_FMinNum, m_FMinimum, m_FMinimumNum, m_FMaxNum, m_FMaximum, m_FMaximumNum`
  - Grep patterns: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
- **[llvm-support]** CrashRecoveryContext::RunSafelyOnNewStack signature changed
  - Old: `RunSafelyOnNewStack(function_ref<void()>)`
  - New: `RunSafelyOnNewStack(function_ref<void()>, unsigned RequestedStackSize = 0)`
  - Grep patterns: RunSafelyOnNewStack, CrashRecoveryContext
- **[llvm-support]** InstructionCost::getValue now returns CostType directly instead of optional
  - Old: `std::optional<CostType> getValue() const`
  - New: `CostType getValue() const`
  - Grep patterns: InstructionCost, getValue
- **[llvm-cmake]** CMake policy CMP0116 handling removed from CMakePolicy.cmake
  - Old: `cmake_policy(SET CMP0116 OLD)`
  - New: `Policy handling removed; projects must set CMP0116 themselves`
  - Grep patterns: CMP0116, CMakePolicy.cmake
- **[llvm-cmake]** CYGWIN excluded from Unix library symlink installation
  - Old: `if(UNIX)`
  - New: `if(UNIX AND NOT CYGWIN)`
  - Grep patterns: CYGWIN, llvm_install_library_symlink, AddLLVM.cmake
- **[mlir-ir]** FunctionOpInterface methods now return LogicalResult for argument/result manipulation
  - Old: `void insertArgument, void insertResult, void eraseArgument, void eraseResult`
  - New: `LogicalResult insertArgument, LogicalResult insertResult, LogicalResult eraseArgument, LogicalResult eraseResult`
  - Grep patterns: insertArgument, insertResult, eraseArgument, eraseResult, FunctionOpInterface
- **[mlir-ir]** OpDefinition trait verification simplified with runtime dispatch
  - Old: `std::enable_if_t<detect_has_verify_trait<T>::value, LogicalResult> verifyTrait`
  - New: `template<typename T> static LogicalResult verifyTrait`
  - Grep patterns: verifyTrait, verifyRegionTrait, detect_has_verify_trait, OpDefinition.h
- **[mlir-ir]** PatternMatch initialization simplified with runtime dispatch
  - Old: `std::enable_if_t<detect_has_initialize<T>::value> initializePattern`
  - New: `template<typename T> static void initializePattern`
  - Grep patterns: initializePattern, detect_has_initialize, PatternMatch.h
- **[mlir-ir]** Builders::tryFold signature extended with materializedConstants parameter
  - Old: `LogicalResult tryFold(Operation *op, SmallVectorImpl<Value> &results)`
  - New: `LogicalResult tryFold(Operation *op, SmallVectorImpl<Value> &results, SmallVectorImpl<Operation *> *materializedConstants = nullptr)`
  - Grep patterns: tryFold, Builders.h
- **[mlir-pass]** PassExecutionAction type ID declaration changed
  - Old: `MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID(PassExecutionAction)`
  - New: `MLIR_DECLARE_EXPLICIT_TYPE_ID(::mlir::PassExecutionAction)`
  - Grep patterns: PassExecutionAction, MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID, MLIR_DECLARE_EXPLICIT_TYPE_ID, Pass.h
- **[mlir-pass]** PassOptions printOptionValue simplified with runtime dispatch
  - Old: `std::enable_if_t<has_stream_operator<DataT>::value> printOptionValue`
  - New: `template<typename DataT> static void printOptionValue`
  - Grep patterns: printOptionValue, has_stream_operator, PassOptions.h
- **[mlir-transforms]** GreedyRewriteConfig API refactored with getter/setter methods
  - Old: `Direct member access (useTopDownTraversal, fold, scope, etc.)`
  - New: `Getter/setter methods (getUseTopDownTraversal, setUseTopDownTraversal, isFoldingEnabled, enableFolding, etc.)`
  - Grep patterns: GreedyRewriteConfig, useTopDownTraversal, getUseTopDownTraversal, setUseTopDownTraversal, isFoldingEnabled, enableFolding, getScope, setScope, getStrictness, isConstantCSEEnabled, enableConstantCSE, getRegionSimplificationLevel, setRegionSimplificationLevel, getMaxIterations, getMaxNumRewrites
- **[mlir-conversion]** FuncToEmitC conversion API changed
  - Old: `void populateFuncToEmitCPatterns(RewritePatternSet &patterns)`
  - New: `void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)`
  - Grep patterns: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface, FuncToEmitC.h
- **[mlir-conversion]** GPUToROCDL pass now requires amdgpu::Chipset forward declaration
  - Old: `No Chipset dependency`
  - New: `#include or forward declare amdgpu::Chipset in GPUToROCDLPass.h`
  - Grep patterns: GPUToROCDLPass, amdgpu::Chipset, Chipset.h
- **[mlir-dialect-amdgpu]** AMDGPU GatherToLDSOp summary corrected
  - Old: `summary = "MLIR wrapper for CDNA mfma instructions"`
  - New: `summary = "MLIR wrapper for CDNA Gather to LDS instructions"`
  - Grep patterns: GatherToLDSOp, AMDGPU_GatherToLDSOp, AMDGPU.td
- **[mlir-dialect-arith]** ArithBuilder constructor signature changed
  - Old: `ArithBuilder(OpBuilder &b, Location loc)`
  - New: `ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf = arith::IntegerOverflowFlags::none)`
  - Grep patterns: ArithBuilder, IntegerOverflowFlags, ArithIndexingBuilder
- **[mlir-dialect-async]** Async pass declarations moved to .td file
  - Old: `std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)`
  - New: `Pass declarations in Async/Passes.td with def AsyncParallelForPass, def AsyncToAsyncRuntimePass, etc.`
  - Grep patterns: createAsyncParallelForPass, AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass, Passes.td
- **[mlir-dialect-memref]** MemRef pass declarations moved to .td file
  - Old: `std::unique_ptr<Pass> createExpandReallocPass(bool emitDeallocs = true)`
  - New: `Pass declarations in MemRef/Transforms/Passes.td with def ExpandOpsPass, def FoldMemRefAliasOpsPass, def NormalizeMemRefsPass, def ExpandReallocPass`
  - Grep patterns: createExpandReallocPass, ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass, ExpandReallocPass, Passes.td
- **[mlir-dialect-openacc]** OpenACC deviceNumOperand renamed to deviceNum
  - Old: `Optional<IntOrIndex>:$deviceNumOperand`
  - New: `Optional<IntOrIndex>:$deviceNum`
  - Grep patterns: deviceNumOperand, deviceNum, OpenACCOps.td
- **[mlir-dialect-spirv]** SPIRV control flow merge operation documentation updated
  - Old: `No spirv.mlir.merge documentation`
  - New: `spirv.mlir.merge op documentation added for loop result handling`
  - Grep patterns: spirv.mlir.merge, SPIRVControlFlowOps.td
- **[mlir-dialect-utils]** ReshapeOpsUtils getReassociationIndicesAttribute parameter changed
  - Old: `getReassociationIndicesAttribute(OpBuilder &b, ...)`
  - New: `getReassociationIndicesAttribute(Builder &b, ...)`
  - Grep patterns: getReassociationIndicesAttribute, ReshapeOpsUtils.h
- **[mlir-dialect-vector]** Vector linearization patterns refactored
  - Old: `populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeShuffleLikeOpsPatterns with ConversionTarget`
  - New: `populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns with TypeConverter`
  - Grep patterns: populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeBasePatterns, populateForVectorLinearize, VectorRewritePatterns.h
- **[mlir-dialect-x86vector]** X86Vector intrinsic operands method signature changed
  - Old: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&)`
  - New: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&)`
  - Grep patterns: getIntrinsicOperands, LLVMTypeConverter, X86Vector.td
- **[mlir-dialect-x86vector]** X86VectorDialect header includes LLVMCommon and LLVMDialect
  - Old: `No LLVMCommon or LLVMDialect includes`
  - New: `#include "mlir/Conversion/LLVMCommon/Pattern.h", #include "mlir/Dialect/LLVMIR/LLVMDialect.h"`
  - Grep patterns: X86VectorDialect.h, LLVMCommon, LLVMDialect
- **[mlir-dialect-xegpu]** XeGPU isEvenlyDistributable and getDistributedVectorType refactored
  - Old: `FailureOr<VectorType> getDistributedVectorType() on TensorDescType`
  - New: `static bool isEvenlyDistributable(llvm::ArrayRef<int64_t> shape, xegpu::LayoutAttr attr), FailureOr<VectorType> getDistributedVectorType(xegpu::TensorDescType tdescTy), FailureOr<VectorType> getDistributedVectorType(VectorType originalType, ...)`
  - Grep patterns: isEvenlyDistributable, getDistributedVectorType, XeGPUUtils.h, XeGPUDialect.td
- **[mlir-cmake]** MLIR TableGen depfile handling updated for CMake 3.20+ compatibility
  - Old: `Unconditional depfile usage with relative paths for Ninja`
  - New: `Conditional depfile usage based on CMake version and platform (CMP0116 policy, Windows 3.30+, other platforms 3.23+)`
  - Grep patterns: CMP0116, depfile, DEPFILE, AddMLIR.cmake
- **[mlir-analysis]** SliceAnalysis header no longer includes <vector>
  - Old: `#include <vector> in SliceAnalysis.h`
  - New: `<vector> include removed`
  - Grep patterns: SliceAnalysis.h, vector
- **[mlir-conversion-gpu]** GPUCommonPass header no longer includes <vector>
  - Old: `#include <vector> in GPUCommonPass.h`
  - New: `<vector> include removed`
  - Grep patterns: GPUCommonPass.h, vector
- **[mlir-pass]** PassManager header no longer includes <vector>
  - Old: `#include <vector> in PassManager.h`
  - New: `<vector> include removed`
  - Grep patterns: PassManager.h, vector
- **[mlir-dialect-vector]** Vector reshape documentation updated
  - Old: `Reshape rank reduction/expansion documentation`
  - New: `Updated documentation with clearer dimension product and ordering rules`
  - Grep patterns: reshape, dimension, VectorOps.td
- **[mlir-dialect-vector-transform]** Vector transform patterns documentation updated
  - Old: `No mention of redundant Vector Ops folding`
  - New: `Documentation mentions patterns that replace redundant Vector Ops`
  - Grep patterns: redundant, Vector Ops, VectorTransformOps.td
- **[mlir-dialect-emitc]** EmitC operation definition comment removed
  - Old: `Operation *def = operand.getDefiningOp() comment in EmitC.td`
  - New: `Comment removed`
  - Grep patterns: getDefiningOp, EmitC.td

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BlockAddress now stores only BasicBlock, not Function
OLD_API: BlockAddress(Function *F, BasicBlock *BB)
NEW_API: BlockAddress(Type *Ty, BasicBlock *BB)
GREP_PATTERNS: BlockAddress, getBasicBlock
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BlockAddress operand allocation marker changed from 2 to 1
OLD_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{2}
NEW_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{1}
GREP_PATTERNS: BlockAddress, AllocMarker, IntrusiveOperandsAllocMarker
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock address taken tracking refactored from struct to bitfield
OLD_API: BasicBlockBits struct with BlockAddressRefCount and InstrOrderValid
NEW_API: setHasAddressTaken, setValueSubclassData methods
GREP_PATTERNS: BasicBlockBits, BlockAddressRefCount, InstrOrderValid, getBasicBlockBits, setBasicBlockBits, AdjustBlockAddressRefCount
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DILocation constructor signature changed to include AtomGroup and AtomRank
OLD_API: DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)
NEW_API: DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)
GREP_PATTERNS: DILocation, AtomGroup, AtomRank, getAtomGroup, getAtomRank
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugLoc now supports coverage tracking with DebugLocKind enum
OLD_API: DebugLoc with TrackingMDNodeRef
NEW_API: DebugLoc with DILocAndCoverageTracking and DebugLocKind enum
GREP_PATTERNS: DebugLoc, DebugLocKind, DILocAndCoverageTracking, getKind, getTemporary, getUnknown, getCompilerGenerated, getDropped
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalValue::getGUID renamed to getGUIDAssumingExternalLinkage
OLD_API: static GUID getGUID(StringRef GlobalName)
NEW_API: static GUID getGUIDAssumingExternalLinkage(StringRef GlobalName)
GREP_PATTERNS: getGUID, getGUIDAssumingExternalLinkage, GlobalValue
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: MemSetInlineInst and MemCpyInlineInst classes removed
OLD_API: class MemSetInlineInst, class MemCpyInlineInst
NEW_API: Use MemSetInst and MemCpyInst directly
GREP_PATTERNS: MemSetInlineInst, MemCpyInlineInst, visitMemSetInlineInst, visitMemCpyInlineInst
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Pattern matching functions renamed for floating-point min/max
OLD_API: m_FMin, m_FMax
NEW_API: m_FMinNum, m_FMinimum, m_FMinimumNum, m_FMaxNum, m_FMaximum, m_FMaximumNum
GREP_PATTERNS: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: New error reporting functions added for fatal errors
OLD_API: report_fatal_error
NEW_API: reportFatalInternalError, reportFatalUsageError
GREP_PATTERNS: reportFatalInternalError, reportFatalUsageError, report_fatal_error
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CrashRecoveryContext::RunSafelyOnNewStack signature changed
OLD_API: RunSafelyOnNewStack(function_ref<void()>)
NEW_API: RunSafelyOnNewStack(function_ref<void()>, unsigned RequestedStackSize = 0)
GREP_PATTERNS: RunSafelyOnNewStack, CrashRecoveryContext
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: InstructionCost::getValue now returns CostType directly instead of optional
OLD_API: std::optional<CostType> getValue() const
NEW_API: CostType getValue() const
GREP_PATTERNS: InstructionCost, getValue
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: New ProgramStack header with stack manipulation utilities
OLD_API: No ProgramStack.h
NEW_API: llvm/Support/ProgramStack.h with getStackPointer, getDefaultStackSize, runOnNewStack
GREP_PATTERNS: ProgramStack, getStackPointer, getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: CMake policy CMP0116 handling removed from CMakePolicy.cmake
OLD_API: cmake_policy(SET CMP0116 OLD)
NEW_API: Policy handling removed; projects must set CMP0116 themselves
GREP_PATTERNS: CMP0116, CMakePolicy.cmake
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: CYGWIN added to _GNU_SOURCE and file offset handling
OLD_API: if(LLVM_USING_GLIBC)
NEW_API: if(LLVM_USING_GLIBC OR CYGWIN)
GREP_PATTERNS: CYGWIN, _GNU_SOURCE, _FILE_OFFSET_BITS, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: CYGWIN excluded from Unix library symlink installation
OLD_API: if(UNIX)
NEW_API: if(UNIX AND NOT CYGWIN)
GREP_PATTERNS: CYGWIN, llvm_install_library_symlink, AddLLVM.cmake
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: FunctionOpInterface methods now return LogicalResult for argument/result manipulation
OLD_API: void insertArgument, void insertResult, void eraseArgument, void eraseResult
NEW_API: LogicalResult insertArgument, LogicalResult insertResult, LogicalResult eraseArgument, LogicalResult eraseResult
GREP_PATTERNS: insertArgument, insertResult, eraseArgument, eraseResult, FunctionOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: OpDefinition trait verification simplified with runtime dispatch
OLD_API: std::enable_if_t<detect_has_verify_trait<T>::value, LogicalResult> verifyTrait
NEW_API: template<typename T> static LogicalResult verifyTrait
GREP_PATTERNS: verifyTrait, verifyRegionTrait, detect_has_verify_trait, OpDefinition.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: PatternMatch initialization simplified with runtime dispatch
OLD_API: std::enable_if_t<detect_has_initialize<T>::value> initializePattern
NEW_API: template<typename T> static void initializePattern
GREP_PATTERNS: initializePattern, detect_has_initialize, PatternMatch.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: SymbolTable invalidation function added
OLD_API: No invalidateSymbolTable function
NEW_API: void invalidateSymbolTable(Operation *op)
GREP_PATTERNS: invalidateSymbolTable, SymbolTable.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Builders::tryFold signature extended with materializedConstants parameter
OLD_API: LogicalResult tryFold(Operation *op, SmallVectorImpl<Value> &results)
NEW_API: LogicalResult tryFold(Operation *op, SmallVectorImpl<Value> &results, SmallVectorImpl<Operation *> *materializedConstants = nullptr)
GREP_PATTERNS: tryFold, Builders.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: BuiltinAttributes getStridesAndOffset interface added
OLD_API: No getStridesAndOffset on AffineMapAttr
NEW_API: LogicalResult getStridesAndOffset(ArrayRef<int64_t> shape, SmallVectorImpl<int64_t> &strides, int64_t &offset)
GREP_PATTERNS: getStridesAndOffset, BuiltinAttributeInterfaces, AffineMap
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: SparseElementsAttr getFlattenedSparseIndices method added
OLD_API: No getFlattenedSparseIndices
NEW_API: SmallVector<ptrdiff_t> getFlattenedSparseIndices() const
GREP_PATTERNS: getFlattenedSparseIndices, SparseElementsAttr, BuiltinAttributes
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: PassExecutionAction type ID declaration changed
OLD_API: MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID(PassExecutionAction)
NEW_API: MLIR_DECLARE_EXPLICIT_TYPE_ID(::mlir::PassExecutionAction)
GREP_PATTERNS: PassExecutionAction, MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID, MLIR_DECLARE_EXPLICIT_TYPE_ID, Pass.h
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: PassOptions printOptionValue simplified with runtime dispatch
OLD_API: std::enable_if_t<has_stream_operator<DataT>::value> printOptionValue
NEW_API: template<typename DataT> static void printOptionValue
GREP_PATTERNS: printOptionValue, has_stream_operator, PassOptions.h
---

CATEGORY: breaking
COMPONENT: mlir-transforms
SUMMARY: GreedyRewriteConfig API refactored with getter/setter methods
OLD_API: Direct member access (useTopDownTraversal, fold, scope, etc.)
NEW_API: Getter/setter methods (getUseTopDownTraversal, setUseTopDownTraversal, isFoldingEnabled, enableFolding, etc.)
GREP_PATTERNS: GreedyRewriteConfig, useTopDownTraversal, fold, scope, getUseTopDownTraversal, setUseTopDownTraversal, isFoldingEnabled, enableFolding, getScope, setScope, getStrictness, isConstantCSEEnabled, enableConstantCSE, getRegionSimplificationLevel, setRegionSimplificationLevel, getMaxIterations, getMaxNumRewrites
---

CATEGORY: breaking
COMPONENT: mlir-transforms
SUMMARY: DialectConversionRewriter allowPatternRollback option added
OLD_API: No allowPatternRollback option
NEW_API: bool allowPatternRollback = true in ConversionPatternRewriter
GREP_PATTERNS: allowPatternRollback, DialectConversion.h
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: ConvertToEmitC pass infrastructure added
OLD_API: No ConvertToEmitC pass
NEW_API: ConvertToEmitCPass, ConvertToEmitCPatternInterface, ToEmitCInterface
GREP_PATTERNS: ConvertToEmitC, ConvertToEmitCPass, ConvertToEmitCPatternInterface, ToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: FuncToEmitC conversion API changed
OLD_API: void populateFuncToEmitCPatterns(RewritePatternSet &patterns)
NEW_API: void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface, FuncToEmitC.h
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: ArithToEmitC and MemRefToEmitC registration functions added
OLD_API: No registerConvert*ToEmitCInterface functions
NEW_API: registerConvertArithToEmitCInterface, registerConvertMemRefToEmitCInterface, registerConvertSCFToEmitCInterface
GREP_PATTERNS: registerConvertArithToEmitCInterface, registerConvertMemRefToEmitCInterface, registerConvertSCFToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: VectorToLLVM conversion useVectorAlignment parameter added
OLD_API: populateVectorToLLVMConversionPatterns(..., bool force32BitVectorIndices = false)
NEW_API: populateVectorToLLVMConversionPatterns(..., bool force32BitVectorIndices = false, bool useVectorAlignment = false)
GREP_PATTERNS: populateVectorToLLVMConversionPatterns, useVectorAlignment, ConvertVectorToLLVM.h
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: GPUToROCDL pass now requires amdgpu::Chipset forward declaration
OLD_API: No Chipset dependency
NEW_API: #include or forward declare amdgpu::Chipset in GPUToROCDLPass.h
GREP_PATTERNS: GPUToROCDLPass, amdgpu::Chipset, Chipset.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: ScaledMFMAOp added to AMDGPU dialect
OLD_API: No scaled_mfma operation
NEW_API: amdgpu.scaled_mfma operation with ScaledMFMAInTypes and ScaledMFMAOutTypes
GREP_PATTERNS: scaled_mfma, ScaledMFMAOp, ScaledMFMAInTypes, ScaledMFMAOutTypes, AMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: AMDGPU GatherToLDSOp summary corrected
OLD_API: summary = "MLIR wrapper for CDNA mfma instructions"
NEW_API: summary = "MLIR wrapper for CDNA Gather to LDS instructions"
GREP_PATTERNS: GatherToLDSOp, AMDGPU_GatherToLDSOp, AMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: Affine Utils normalizeMemRef function added
OLD_API: No normalizeMemRef in Affine Utils
NEW_API: LogicalResult normalizeMemRef(memref::ReinterpretCastOp op)
GREP_PATTERNS: normalizeMemRef, Affine/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arith
SUMMARY: ArithBuilder constructor signature changed
OLD_API: ArithBuilder(OpBuilder &b, Location loc)
NEW_API: ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf = arith::IntegerOverflowFlags::none)
GREP_PATTERNS: ArithBuilder, IntegerOverflowFlags, ArithIndexingBuilder
---

CATEGORY: breaking
COMPONENT: mlir-dialect-async
SUMMARY: Async pass declarations moved to .td file
OLD_API: std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)
NEW_API: Pass declarations in Async/Passes.td with def AsyncParallelForPass, def AsyncToAsyncRuntimePass, etc.
GREP_PATTERNS: createAsyncParallelForPass, AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-gpu
SUMMARY: GPU transform patterns and subgroup utilities added
OLD_API: No populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns
NEW_API: void populateGpuSubgroupIdPatterns, void populateGpuLowerSubgroupReduceToDPPPatterns, void populateGpuLowerClusteredSubgroupReduceToDPPPatterns
GREP_PATTERNS: populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns, populateGpuLowerClusteredSubgroupReduceToDPPPatterns, GPU/Transforms/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVM module flag CGProfile and ProfileSummary attributes added
OLD_API: No ModuleFlagCGProfileAttr, ModuleFlagProfileSummaryAttr
NEW_API: ModuleFlagCGProfileAttr with from, to, is_partial_profile, partial_profile_ratio, detailed_summary
GREP_PATTERNS: ModuleFlagCGProfileAttr, ModuleFlagProfileSummaryAttr, CGProfile, ProfileSummary, LLVMAttrDefs.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVM dialect module flag key accessors added
OLD_API: No getModuleFlagKeyCGProfileName, getModuleFlagKeyProfileSummaryName
NEW_API: static StringRef getModuleFlagKeyCGProfileName(), static StringRef getModuleFlagKeyProfileSummaryName()
GREP_PATTERNS: getModuleFlagKeyCGProfileName, getModuleFlagKeyProfileSummaryName, LLVMDialect.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVM GEP operation nowrap flags and successor operands added
OLD_API: GEP with inbounds boolean
NEW_API: GEP with llvm::GEPNoWrapFlags, succOperands, instrument_function_entry, instrument_function_exit
GREP_PATTERNS: GEPNoWrapFlags, succOperands, instrument_function_entry, instrument_function_exit, LLVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-nvvm
SUMMARY: NVVM CVTFP6Type enum and intrinsic support added
OLD_API: No CVTFP6Type
NEW_API: CVTFP6Type enum with getIntrinsicID, CvtToF6x2Op
GREP_PATTERNS: CVTFP6Type, CvtToF6x2Op, getIntrinsicID, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-memref
SUMMARY: MemRef pass declarations moved to .td file
OLD_API: std::unique_ptr<Pass> createExpandReallocPass(bool emitDeallocs = true)
NEW_API: Pass declarations in MemRef/Transforms/Passes.td with def ExpandOpsPass, def FoldMemRefAliasOpsPass, def NormalizeMemRefsPass, def ExpandReallocPass
GREP_PATTERNS: createExpandReallocPass, ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass, ExpandReallocPass, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-openacc
SUMMARY: OpenACC operation builder methods added for device type handling
OLD_API: No addDeviceType, addNumWorkersOperand, addVectorLengthOperand, etc.
NEW_API: void addDeviceType(MLIRContext *, mlir::acc::DeviceType), void addNumWorkersOperand, void addVectorLengthOperand, void addAsyncOnly, void addAsyncOperand, void addNumGangsOperands, void addWaitOnly, void addWaitOperands, void addSeq, void addIndependent, void addAuto
GREP_PATTERNS: addDeviceType, addNumWorkersOperand, addVectorLengthOperand, addAsyncOnly, addAsyncOperand, addNumGangsOperands, addWaitOnly, addWaitOperands, addSeq, addIndependent, addAuto, OpenACCOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-openacc
SUMMARY: OpenACC deviceNumOperand renamed to deviceNum
OLD_API: Optional<IntOrIndex>:$deviceNumOperand
NEW_API: Optional<IntOrIndex>:$deviceNum
GREP_PATTERNS: deviceNumOperand, deviceNum, OpenACCOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-ptr
SUMMARY: Ptr dialect attributes and operations infrastructure added
OLD_API: No PtrAttrs.h, PtrOps.h, MemorySpaceInterfaces.td
NEW_API: PtrAttrs.h with BuiltinAttributeInterfaces, PtrOps.h with SideEffectInterfaces, MemorySpaceInterfaces.td with emitError parameter
GREP_PATTERNS: PtrAttrs, PtrOps, MemorySpaceInterfaces, type_offset, getTypeSize, getViewSource
---

CATEGORY: breaking
COMPONENT: mlir-dialect-spirv
SUMMARY: SPIRV control flow merge operation documentation updated
OLD_API: No spirv.mlir.merge documentation
NEW_API: spirv.mlir.merge op documentation added for loop result handling
GREP_PATTERNS: spirv.mlir.merge, SPIRVControlFlowOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-utils
SUMMARY: ReshapeOpsUtils getReassociationIndicesAttribute parameter changed
OLD_API: getReassociationIndicesAttribute(OpBuilder &b, ...)
NEW_API: getReassociationIndicesAttribute(Builder &b, ...)
GREP_PATTERNS: getReassociationIndicesAttribute, ReshapeOpsUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-vector
SUMMARY: Vector linearization patterns refactored
OLD_API: populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeShuffleLikeOpsPatterns with ConversionTarget
NEW_API: populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns with TypeConverter
GREP_PATTERNS: populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeBasePatterns, populateForVectorLinearize, VectorRewritePatterns.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-vector
SUMMARY: Vector sink memory operations pattern added
OLD_API: No populateSinkVectorMemOpsPatterns
NEW_API: void populateSinkVectorMemOpsPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateSinkVectorMemOpsPatterns, VectorRewritePatterns.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-x86vector
SUMMARY: X86Vector intrinsic operands method signature changed
OLD_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&)
NEW_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&)
GREP_PATTERNS: getIntrinsicOperands, LLVMTypeConverter, X86Vector.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-x86vector
SUMMARY: X86Vector broadcast and convert operations added
OLD_API: No broadcast F16/BF16 to F32 operations
NEW_API: X86Vector operations for converting/broadcasting F16/BF16 to F32 with element type and bit width handling
GREP_PATTERNS: broadcast, convert, F16, BF16, F32, elementType, vecType, elemBitWidth, opBitWidth, X86Vector.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-x86vector
SUMMARY: X86VectorDialect header includes LLVMCommon and LLVMDialect
OLD_API: No LLVMCommon or LLVMDialect includes
NEW_API: #include "mlir/Conversion/LLVMCommon/Pattern.h", #include "mlir/Dialect/LLVMIR/LLVMDialect.h"
GREP_PATTERNS: X86VectorDialect.h, LLVMCommon, LLVMDialect
---

CATEGORY: breaking
COMPONENT: mlir-dialect-xegpu
SUMMARY: XeGPU isEvenlyDistributable and getDistributedVectorType refactored
OLD_API: FailureOr<VectorType> getDistributedVectorType() on TensorDescType
NEW_API: static bool isEvenlyDistributable(llvm::ArrayRef<int64_t> shape, xegpu::LayoutAttr attr), FailureOr<VectorType> getDistributedVectorType(xegpu::TensorDescType tdescTy), FailureOr<VectorType> getDistributedVectorType(VectorType originalType, ...)
GREP_PATTERNS: isEvenlyDistributable, getDistributedVectorType, XeGPUUtils.h, XeGPUDialect.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-xegpu
SUMMARY: XeGPU subgroup distribute patterns added
OLD_API: No populateXeGPUSubgroupDistributePatterns
NEW_API: void populateXeGPUSubgroupDistributePatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateXeGPUSubgroupDistributePatterns, XeGPU/Transforms/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-cmake
SUMMARY: MLIR TableGen depfile handling updated for CMake 3.20+ compatibility
OLD_API: Unconditional depfile usage with relative paths for Ninja
NEW_API: Conditional depfile usage based on CMake version and platform (CMP0116 policy, Windows 3.30+, other platforms 3.23+)
GREP_PATTERNS: CMP0116, depfile, DEPFILE, Ninja, AddMLIR.cmake
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: SliceAnalysis header no longer includes <vector>
OLD_API: #include <vector> in SliceAnalysis.h
NEW_API: <vector> include removed
GREP_PATTERNS: SliceAnalysis.h, vector
---

CATEGORY: breaking
COMPONENT: mlir-conversion-gpu
SUMMARY: GPUCommonPass header no longer includes <vector>
OLD_API: #include <vector> in GPUCommonPass.h
NEW_API: <vector> include removed
GREP_PATTERNS: GPUCommonPass.h, vector
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: PassManager header no longer includes <vector>
OLD_API: #include <vector> in PassManager.h
NEW_API: <vector> include removed
GREP_PATTERNS: PassManager.h, vector
---

CATEGORY: breaking
COMPONENT: mlir-dialect-vector
SUMMARY: Vector reshape documentation updated
OLD_API: Reshape rank reduction/expansion documentation
NEW_API: Updated documentation with clearer dimension product and ordering rules
GREP_PATTERNS: reshape, rank, dimension, VectorOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-vector-transform
SUMMARY: Vector transform patterns documentation updated
OLD_API: No mention of redundant Vector Ops folding
NEW_API: Documentation mentions patterns that replace redundant Vector Ops
GREP_PATTERNS: redundant, Vector Ops, VectorTransformOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-emitc
SUMMARY: EmitC operation definition comment removed
OLD_API: Operation *def = operand.getDefiningOp() comment in EmitC.td
NEW_API: Comment removed
GREP_PATTERNS: getDefiningOp, EmitC.td
---