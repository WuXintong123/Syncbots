# LLVM Changelog Analysis
**From:** c60f24dca96d
**To:** 2d287f51eff2

## Breaking Changes

- **[llvm]** BlockAddress now stores only BasicBlock, not Function
  - Old: `BlockAddress(Function *F, BasicBlock *BB)`
  - New: `BlockAddress(Type *Ty, BasicBlock *BB)`
  - Grep patterns: BlockAddress, getBasicBlock
- **[llvm]** GlobalValue::getGUID renamed to getGUIDAssumingExternalLinkage
  - Old: `GlobalValue::getGUID(StringRef GlobalName)`
  - New: `GlobalValue::getGUIDAssumingExternalLinkage(StringRef GlobalName)`
  - Grep patterns: getGUID, GlobalValue::getGUID
- **[llvm]** BasicBlock address-taken tracking refactored from bit-packed struct to enum flags
  - Old: `BasicBlockBits struct with BlockAddressRefCount field`
  - New: `setHasAddressTaken(bool), getHasAddressTaken() methods`
  - Grep patterns: BasicBlockBits, BlockAddressRefCount, getBasicBlockBits, setBasicBlockBits
- **[llvm]** DILocation constructor signature changed to include AtomGroup and AtomRank parameters
  - Old: `DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - New: `DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - Grep patterns: DILocation, getAtomGroup, getAtomRank
- **[llvm]** DebugLoc now supports coverage tracking with DebugLocKind enum
  - Old: `DebugLoc(const MDNode *Loc)`
  - New: `DebugLoc(DebugLocKind Kind), getKind(), getTemporary(), getUnknown(), getCompilerGenerated(), getDropped()`
  - Grep patterns: DebugLoc, DebugLocKind, DILocAndCoverageTracking
- **[llvm]** Module::dropTriviallyDeadConstantArrays() removed
  - Old: `void dropTriviallyDeadConstantArrays()`
  - New: `N/A`
  - Grep patterns: dropTriviallyDeadConstantArrays
- **[llvm]** Type::isFirstClassType() changed from inline to out-of-line definition
  - Old: `inline bool isFirstClassType() const`
  - New: `bool isFirstClassType() const`
  - Grep patterns: isFirstClassType
- **[llvm]** PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new m_FMinimum/m_FMaximum variants
  - Old: `m_FMin, m_FMax`
  - New: `m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum, m_FMinimumNum, m_FMaximumNum`
  - Grep patterns: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
- **[llvm]** InstructionCost::getValue() no longer returns optional
  - Old: `std::optional<CostType> getValue() const`
  - New: `CostType getValue() const`
  - Grep patterns: InstructionCost, getValue
- **[llvm]** YAMLTraits mapOptionalWithContext and yamlizeMappingEnumInput return void/bool changes
  - Old: `void mapOptionalWithContext, bool yamlizeMappingEnumInput`
  - New: `void mapOptionalWithContext, bool yamlizeMappingEnumInput (signature clarified)`
  - Grep patterns: mapOptionalWithContext, yamlizeMappingEnumInput
- **[llvm]** PassInstrumentation::isRequired simplified template implementation
  - Old: `static std::enable_if_t<is_detected<has_required_t, PassT>::value, bool> isRequired(const PassT &Pass)`
  - New: `template <typename PassT> static bool isRequired(const PassT &Pass)`
  - Grep patterns: PassInstrumentation, isRequired
- **[llvm]** PassManagerInternal::passIsRequiredImpl simplified template implementation
  - Old: `static std::enable_if_t<is_detected<has_required_t, T>::value, bool> passIsRequiredImpl()`
  - New: `template <typename T> static bool passIsRequiredImpl()`
  - Grep patterns: passIsRequiredImpl
- **[llvm]** CommandLine setDefault simplified template implementation
  - Old: `template <class T, class = std::enable_if_t<std::is_assignable_v<T &, T>>> void setDefaultImpl()`
  - New: `void setDefault() override (simplified)`
  - Grep patterns: setDefault, setDefaultImpl
- **[llvm]** ADT/AddressRanges.h uses llvm::partition_point instead of std::partition_point
  - Old: `std::partition_point(Ranges.begin(), Ranges.end(), ...)`
  - New: `llvm::partition_point(Ranges, ...)`
  - Grep patterns: partition_point, AddressRanges
- **[mlir]** SliceAnalysis.h removes vector include
  - Old: `#include <vector>`
  - New: `N/A (removed)`
  - Grep patterns: SliceAnalysis
- **[mlir]** FuncToEmitC conversion signature changed to require TypeConverter
  - Old: `void populateFuncToEmitCPatterns(RewritePatternSet &patterns)`
  - New: `void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)`
  - Grep patterns: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface
- **[mlir]** GPUCommonPass.h removes vector include
  - Old: `#include <vector>`
  - New: `N/A (removed)`
  - Grep patterns: GPUCommonPass
- **[mlir]** VectorToLLVM conversion adds useVectorAlignment parameter
  - Old: `populateVectorToLLVMConversionPatterns(..., bool reassociateFPReductions = false, bool force32BitVectorIndices = false)`
  - New: `populateVectorToLLVMConversionPatterns(..., bool reassociateFPReductions = false, bool force32BitVectorIndices = false, bool useVectorAlignment = false)`
  - Grep patterns: populateVectorToLLVMConversionPatterns, useVectorAlignment
- **[mlir]** ArithBuilder constructor signature changed to include overflow flags
  - Old: `ArithBuilder(OpBuilder &b, Location loc)`
  - New: `ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf), ArithIndexingBuilder subclass`
  - Grep patterns: ArithBuilder, ArithIndexingBuilder, IntegerOverflowFlags
- **[mlir]** AsyncParallelForPass signature changed
  - Old: `std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)`
  - New: `Pass defined in Passes.td as AsyncParallelForPass`
  - Grep patterns: createAsyncParallelForPass, AsyncParallelForPass
- **[mlir]** Async passes moved to TableGen definitions
  - Old: `createAsyncParallelForPass, createAsyncToAsyncRuntimePass, createAsyncRuntimeRefCountingPass, createAsyncRuntimeRefCountingOptPass`
  - New: `AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass, AsyncRuntimeRefCountingOptPass (in Passes.td)`
  - Grep patterns: AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass, AsyncRuntimeRefCountingOptPass
- **[mlir]** LLVMIR LLVMOps.td GEP operation adds nusw/nuw wrap flags
  - Old: `"ArrayRef<GEPArg>":$indices, CArg<"bool", "false">:$inbounds`
  - New: `GEPNoWrapFlags attribute with nusw/nuw support`
  - Grep patterns: GEPNoWrapFlags
- **[mlir]** MemRef dialect passes moved to TableGen definitions
  - Old: `createExpandReallocPass(bool emitDeallocs = true)`
  - New: `ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass, ResolveShapedTypeResultDimsPass, ExpandStridedMetadataPass, ExpandReallocPass (in Passes.td)`
  - Grep patterns: ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass, ResolveShapedTypeResultDimsPass, ExpandStridedMetadataPass, ExpandReallocPass
- **[mlir]** OpenACC dialect adds device type and operand management methods
  - Old: `Optional<IntOrIndex>:$deviceNumOperand`
  - New: `Optional<IntOrIndex>:$deviceNum, void addDeviceType(MLIRContext *, mlir::acc::DeviceType)`
  - Grep patterns: deviceNum, addDeviceType, addNumWorkersOperand, addVectorLengthOperand, addAsyncOperand, addNumGangsOperands, addWaitOperands
- **[mlir]** ReshapeOpsUtils getReassociationIndicesAttribute parameter changed from OpBuilder to Builder
  - Old: `getReassociationIndicesAttribute(OpBuilder &b, ...)`
  - New: `getReassociationIndicesAttribute(Builder &b, ...)`
  - Grep patterns: getReassociationIndicesAttribute
- **[mlir]** VectorRewritePatterns adds sink patterns and refactors linearize patterns
  - Old: `populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeShuffleLikeOpsPatterns`
  - New: `populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns (with TypeConverter parameter)`
  - Grep patterns: populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns
- **[mlir]** X86Vector dialect operations add LLVMTypeConverter parameter
  - Old: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&)`
  - New: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&)`
  - Grep patterns: getIntrinsicOperands, X86Vector
- **[mlir]** XeGPU types getDistributedVectorType moved to utils
  - Old: `FailureOr<VectorType> getDistributedVectorType() (in XeGPUTypes.td)`
  - New: `FailureOr<VectorType> getDistributedVectorType(xegpu::TensorDescType tdescTy), FailureOr<VectorType> getDistributedVectorType(VectorType originalType, ...) (in XeGPUUtils.h)`
  - Grep patterns: getDistributedVectorType, XeGPUUtils
- **[mlir]** OpDefinition verifyTrait and verifyRegionTrait simplified template implementation
  - Old: `std::enable_if_t<detect_has_verify_trait<T>::value, LogicalResult> verifyTrait(Operation *op)`
  - New: `LogicalResult verifyTrait(Operation *op) (simplified)`
  - Grep patterns: verifyTrait, verifyRegionTrait
- **[mlir]** PatternMatch initializePattern simplified template implementation
  - Old: `static std::enable_if_t<detect_has_initialize<T>::value> initializePattern(T &pattern)`
  - New: `static void initializePattern(T &pattern) (simplified)`
  - Grep patterns: initializePattern
- **[mlir]** FunctionInterfaces insertArgument/insertArguments/insertResult/insertResults now return LogicalResult
  - Old: `void insertArgument(...), void insertArguments(...), void insertResult(...), void insertResults(...)`
  - New: `::llvm::LogicalResult insertArgument(...), ::llvm::LogicalResult insertArguments(...), ::llvm::LogicalResult insertResult(...), ::llvm::LogicalResult insertResults(...)`
  - Grep patterns: insertArgument, insertArguments, insertResult, insertResults
- **[mlir]** FunctionInterfaces eraseArgument/eraseArguments/eraseResult/eraseResults now return LogicalResult
  - Old: `void eraseArgument(...), void eraseArguments(...), void eraseResult(...), void eraseResults(...)`
  - New: `::llvm::LogicalResult eraseArgument(...), ::llvm::LogicalResult eraseArguments(...), LogicalResult eraseResult(...), ::llvm::LogicalResult eraseResults(...)`
  - Grep patterns: eraseArgument, eraseArguments, eraseResult, eraseResults
- **[mlir]** AnalysisManager isInvalidated return type clarified
  - Old: `(implicit return type)`
  - New: `bool isInvalidated(AnalysisT &analysis, const PreservedAnalyses &pa)`
  - Grep patterns: isInvalidated
- **[mlir]** Pass.h changes PassExecutionAction type ID declaration
  - Old: `MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID(PassExecutionAction)`
  - New: `MLIR_DECLARE_EXPLICIT_TYPE_ID(::mlir::PassExecutionAction)`
  - Grep patterns: PassExecutionAction, MLIR_DECLARE_EXPLICIT_TYPE_ID
- **[mlir]** PassManager.h removes vector include
  - Old: `#include <vector>`
  - New: `N/A (removed)`
  - Grep patterns: PassManager
- **[mlir]** PassOptions printOptionValue simplified template implementation
  - Old: `static std::enable_if_t<has_stream_operator<DataT>::value> printOptionValue(raw_ostream &os, const DataT &value)`
  - New: `static void printOptionValue(raw_ostream &os, const DataT &value) (simplified)`
  - Grep patterns: printOptionValue
- **[mlir]** GreedyPatternRewriteDriver config methods refactored to getters/setters
  - Old: `bool useTopDownTraversal = false, Region *scope = nullptr, bool fold = true (public members)`
  - New: `getUseTopDownTraversal(), setUseTopDownTraversal(bool), getRegionSimplificationLevel(), setRegionSimplificationLevel(...), getMaxIterations(), getMaxNumRewrites(), getScope(), setScope(Region *), getStrictness(), isFoldingEnabled(), enableFolding(bool), isConstantCSEEnabled(), enableConstantCSE(bool)`
  - Grep patterns: GreedyRewriteConfig, getUseTopDownTraversal, setUseTopDownTraversal, getScope, setScope, isFoldingEnabled, enableFolding, isConstantCSEEnabled, enableConstantCSE
- **[cmake]** CMakePolicy.cmake removes CMP0116 policy setting
  - Old: `cmake_policy(SET CMP0116 OLD)`
  - New: `N/A (removed)`
  - Grep patterns: CMP0116
- **[cmake]** config-ix.cmake extends _GNU_SOURCE to CYGWIN and refactors _FILE_OFFSET_BITS
  - Old: `if(LLVM_USING_GLIBC) ... add_compile_definitions(_GNU_SOURCE) ... if(CMAKE_SIZEOF_VOID_P EQUAL 4) ... _FILE_OFFSET_BITS=64`
  - New: `if(LLVM_USING_GLIBC OR CYGWIN) ... add_compile_definitions(_GNU_SOURCE) ... if(LLVM_USING_GLIBC AND CMAKE_SIZEOF_VOID_P EQUAL 4) ... _FILE_OFFSET_BITS=64`
  - Grep patterns: LLVM_USING_GLIBC, CYGWIN, _GNU_SOURCE, _FILE_OFFSET_BITS
- **[cmake]** AddLLVM.cmake excludes CYGWIN from Unix symlink installation
  - Old: `if(UNIX) ... llvm_install_library_symlink`
  - New: `if(UNIX AND NOT CYGWIN) ... llvm_install_library_symlink`
  - Grep patterns: llvm_install_library_symlink, CYGWIN
- **[cmake]** AddLLVM.cmake includes CYGWIN in shared library symlink installation
  - Old: `if(WIN32 AND "${type}" STREQUAL "SHARED")`
  - New: `if((WIN32 OR CYGWIN) AND "${type}" STREQUAL "SHARED")`
  - Grep patterns: llvm_install_library_symlink, CYGWIN
- **[cmake]** AddMLIR.cmake refactors depfile handling for Ninja with CMP0116 policy check
  - Old: `if(CMAKE_GENERATOR MATCHES "Ninja") ... file(RELATIVE_PATH ofn_rel ...) ... WORKING_DIRECTORY ${CMAKE_BINARY_DIR} ... DEPFILE`
  - New: `cmake_policy(GET CMP0116 cmp0116_state) ... if(CMAKE_GENERATOR MATCHES "Ninja" AND cmp0116_state STREQUAL NEW AND NOT (CMAKE_HOST_WIN32 AND CMAKE_VERSION VERSION_LESS 3.30) AND NOT (CMAKE_VERSION VERSION_LESS 3.23))`
  - Grep patterns: CMP0116, cmp0116_state, DEPFILE

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BlockAddress now stores only BasicBlock, not Function
OLD_API: BlockAddress(Function *F, BasicBlock *BB)
NEW_API: BlockAddress(Type *Ty, BasicBlock *BB)
GREP_PATTERNS: BlockAddress, getBasicBlock
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobalValue::getGUID renamed to getGUIDAssumingExternalLinkage
OLD_API: GlobalValue::getGUID(StringRef GlobalName)
NEW_API: GlobalValue::getGUIDAssumingExternalLinkage(StringRef GlobalName)
GREP_PATTERNS: getGUID, GlobalValue::getGUID
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock address-taken tracking refactored from bit-packed struct to enum flags
OLD_API: BasicBlockBits struct with BlockAddressRefCount field
NEW_API: setHasAddressTaken(bool), getHasAddressTaken() methods
GREP_PATTERNS: BasicBlockBits, BlockAddressRefCount, getBasicBlockBits, setBasicBlockBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DILocation constructor signature changed to include AtomGroup and AtomRank parameters
OLD_API: DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)
NEW_API: DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)
GREP_PATTERNS: DILocation, getAtomGroup, getAtomRank
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc now supports coverage tracking with DebugLocKind enum
OLD_API: DebugLoc(const MDNode *Loc)
NEW_API: DebugLoc(DebugLocKind Kind), getKind(), getTemporary(), getUnknown(), getCompilerGenerated(), getDropped()
GREP_PATTERNS: DebugLoc, DebugLocKind, DILocAndCoverageTracking
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder adds CreateExtractVector and CreateInsertVector methods
OLD_API: N/A
NEW_API: CreateExtractVector(Type *DstType, Value *SrcVec, uint64_t Idx), CreateInsertVector(Type *DstType, Value *SrcVec, Value *SubVec)
GREP_PATTERNS: CreateExtractVector, CreateInsertVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction adds hasUBImplyingAttrs() method
OLD_API: N/A
NEW_API: bool hasUBImplyingAttrs() const
GREP_PATTERNS: hasUBImplyingAttrs
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module::dropTriviallyDeadConstantArrays() removed
OLD_API: void dropTriviallyDeadConstantArrays()
NEW_API: N/A
GREP_PATTERNS: dropTriviallyDeadConstantArrays
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type::isFirstClassType() changed from inline to out-of-line definition
OLD_API: inline bool isFirstClassType() const
NEW_API: bool isFirstClassType() const
GREP_PATTERNS: isFirstClassType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new m_FMinimum/m_FMaximum variants
OLD_API: m_FMin, m_FMax
NEW_API: m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum, m_FMinimumNum, m_FMaximumNum
GREP_PATTERNS: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def adds CTPOP libcall definitions
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(CTPOP_I32, "__popcountsi2"), HANDLE_LIBCALL(CTPOP_I64, "__popcountdi2"), HANDLE_LIBCALL(CTPOP_I128, "__popcountti2")
GREP_PATTERNS: CTPOP_I32, CTPOP_I64, CTPOP_I128
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstructionCost::getValue() no longer returns optional
OLD_API: std::optional<CostType> getValue() const
NEW_API: CostType getValue() const
GREP_PATTERNS: InstructionCost, getValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CrashRecoveryContext::RunSafelyOnNewStack signature changed
OLD_API: N/A
NEW_API: bool RunSafelyOnNewStack(function_ref<void()>, unsigned RequestedStackSize = 0)
GREP_PATTERNS: RunSafelyOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New ProgramStack header with stack manipulation utilities
OLD_API: N/A
NEW_API: getStackPointer(), getDefaultStackSize(), runOnNewStack(unsigned StackSize, function_ref<void()> Fn)
GREP_PATTERNS: ProgramStack, getStackPointer, getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetOpcodes.def adds G_ATOMICRMW_FMAXIMUM and G_ATOMICRMW_FMINIMUM
OLD_API: N/A
NEW_API: HANDLE_TARGET_OPCODE(G_ATOMICRMW_FMAXIMUM), HANDLE_TARGET_OPCODE(G_ATOMICRMW_FMINIMUM)
GREP_PATTERNS: G_ATOMICRMW_FMAXIMUM, G_ATOMICRMW_FMINIMUM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits mapOptionalWithContext and yamlizeMappingEnumInput return void/bool changes
OLD_API: void mapOptionalWithContext, bool yamlizeMappingEnumInput
NEW_API: void mapOptionalWithContext, bool yamlizeMappingEnumInput (signature clarified)
GREP_PATTERNS: mapOptionalWithContext, yamlizeMappingEnumInput
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassInstrumentation::isRequired simplified template implementation
OLD_API: static std::enable_if_t<is_detected<has_required_t, PassT>::value, bool> isRequired(const PassT &Pass)
NEW_API: template <typename PassT> static bool isRequired(const PassT &Pass)
GREP_PATTERNS: PassInstrumentation, isRequired
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManagerInternal::passIsRequiredImpl simplified template implementation
OLD_API: static std::enable_if_t<is_detected<has_required_t, T>::value, bool> passIsRequiredImpl()
NEW_API: template <typename T> static bool passIsRequiredImpl()
GREP_PATTERNS: passIsRequiredImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine setDefault simplified template implementation
OLD_API: template <class T, class = std::enable_if_t<std::is_assignable_v<T &, T>>> void setDefaultImpl()
NEW_API: void setDefault() override (simplified)
GREP_PATTERNS: setDefault, setDefaultImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h adds LLVM_ABI_FRIEND macro
OLD_API: N/A
NEW_API: #define LLVM_ABI_FRIEND (conditional on LLVM_ABI)
GREP_PATTERNS: LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: thread.h now includes ErrorHandling.h
OLD_API: N/A
NEW_API: #include "llvm/Support/ErrorHandling.h"
GREP_PATTERNS: thread.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BranchProbability adds normalizeProbabilities template function
OLD_API: N/A
NEW_API: template <class ProbabilityContainer> static void normalizeProbabilities(ProbabilityContainer &&R)
GREP_PATTERNS: normalizeProbabilities
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT/AddressRanges.h uses llvm::partition_point instead of std::partition_point
OLD_API: std::partition_point(Ranges.begin(), Ranges.end(), ...)
NEW_API: llvm::partition_point(Ranges, ...)
GREP_PATTERNS: partition_point, AddressRanges
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructor added for iterator_range
OLD_API: N/A
NEW_API: ArrayRef(const iterator_range<U *> &Range)
GREP_PATTERNS: ArrayRef, iterator_range
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis.h removes vector include
OLD_API: #include <vector>
NEW_API: N/A (removed)
GREP_PATTERNS: SliceAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToEmitC conversion interface registration added
OLD_API: N/A
NEW_API: void registerConvertArithToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertArithToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New ConvertToEmitC pass and interface headers
OLD_API: N/A
NEW_API: ConvertToEmitCPass.h, ToEmitCInterface.h with ConvertToEmitCPatternInterface
GREP_PATTERNS: ConvertToEmitC, ConvertToEmitCPatternInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FuncToEmitC conversion signature changed to require TypeConverter
OLD_API: void populateFuncToEmitCPatterns(RewritePatternSet &patterns)
NEW_API: void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefToEmitC conversion interface registration added
OLD_API: N/A
NEW_API: void registerConvertMemRefToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertMemRefToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCFToEmitC conversion interface registration added
OLD_API: N/A
NEW_API: void registerConvertSCFToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertSCFToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUCommonPass.h removes vector include
OLD_API: #include <vector>
NEW_API: N/A (removed)
GREP_PATTERNS: GPUCommonPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToROCDLPass.h adds amdgpu::Chipset forward declaration
OLD_API: N/A
NEW_API: namespace amdgpu { struct Chipset; }
GREP_PATTERNS: GPUToROCDLPass, amdgpu::Chipset
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorToLLVM conversion adds useVectorAlignment parameter
OLD_API: populateVectorToLLVMConversionPatterns(..., bool reassociateFPReductions = false, bool force32BitVectorIndices = false)
NEW_API: populateVectorToLLVMConversionPatterns(..., bool reassociateFPReductions = false, bool force32BitVectorIndices = false, bool useVectorAlignment = false)
GREP_PATTERNS: populateVectorToLLVMConversionPatterns, useVectorAlignment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect adds ReinterpretCastOp and normalizeMemRef function
OLD_API: N/A
NEW_API: class ReinterpretCastOp, LogicalResult normalizeMemRef(memref::ReinterpretCastOp op)
GREP_PATTERNS: ReinterpretCastOp, normalizeMemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithBuilder constructor signature changed to include overflow flags
OLD_API: ArithBuilder(OpBuilder &b, Location loc)
NEW_API: ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf), ArithIndexingBuilder subclass
GREP_PATTERNS: ArithBuilder, ArithIndexingBuilder, IntegerOverflowFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AsyncParallelForPass signature changed
OLD_API: std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)
NEW_API: Pass defined in Passes.td as AsyncParallelForPass
GREP_PATTERNS: createAsyncParallelForPass, AsyncParallelForPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Async passes moved to TableGen definitions
OLD_API: createAsyncParallelForPass, createAsyncToAsyncRuntimePass, createAsyncRuntimeRefCountingPass, createAsyncRuntimeRefCountingOptPass
NEW_API: AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass, AsyncRuntimeRefCountingOptPass (in Passes.td)
GREP_PATTERNS: AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass, AsyncRuntimeRefCountingOptPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU transforms add subgroup reduction patterns
OLD_API: N/A
NEW_API: populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns, populateGpuLowerClusteredSubgroupReduceToDPPPatterns
GREP_PATTERNS: populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns, populateGpuLowerClusteredSubgroupReduceToDPPPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMAttrDefs.td adds CGProfileEntry attribute
OLD_API: N/A
NEW_API: CGProfileEntry with from/to FlatSymbolRefAttr and count
GREP_PATTERNS: CGProfileEntry, getModuleFlagKeyCGProfileName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMOps.td GEP operation adds nusw/nuw wrap flags
OLD_API: "ArrayRef<GEPArg>":$indices, CArg<"bool", "false">:$inbounds
NEW_API: GEPNoWrapFlags attribute with nusw/nuw support
GREP_PATTERNS: GEPNoWrapFlags, nusw, nuw
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMOps.td call operation adds instrument_function_entry/exit attributes
OLD_API: N/A
NEW_API: OptionalAttr<StrAttr>:$instrument_function_entry, OptionalAttr<StrAttr>:$instrument_function_exit
GREP_PATTERNS: instrument_function_entry, instrument_function_exit
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect adds CVTFP6Type enum and conversion operations
OLD_API: N/A
NEW_API: CVTFP6Type enum, CvtToF6x2Op with getIntrinsicID
GREP_PATTERNS: CVTFP6Type, CvtToF6x2Op, getIntrinsicID
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect passes moved to TableGen definitions
OLD_API: createExpandReallocPass(bool emitDeallocs = true)
NEW_API: ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass, ResolveShapedTypeResultDimsPass, ExpandStridedMetadataPass, ExpandReallocPass (in Passes.td)
GREP_PATTERNS: ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass, ResolveShapedTypeResultDimsPass, ExpandStridedMetadataPass, ExpandReallocPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect adds device type and operand management methods
OLD_API: Optional<IntOrIndex>:$deviceNumOperand
NEW_API: Optional<IntOrIndex>:$deviceNum, void addDeviceType(MLIRContext *, mlir::acc::DeviceType)
GREP_PATTERNS: deviceNum, addDeviceType, addNumWorkersOperand, addVectorLengthOperand, addAsyncOperand, addNumGangsOperands, addWaitOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect adds MemorySpaceInterfaces and new operations
OLD_API: N/A
NEW_API: MemorySpaceInterfaces.td, PtrAttrs.h, PtrOps.h with type_offset operation
GREP_PATTERNS: MemorySpaceInterfaces, type_offset, getTypeSize
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV ControlFlowOps.td documentation updated for merge operations
OLD_API: N/A
NEW_API: spirv.mlir.merge op documentation
GREP_PATTERNS: spirv.mlir.merge
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ReshapeOpsUtils getReassociationIndicesAttribute parameter changed from OpBuilder to Builder
OLD_API: getReassociationIndicesAttribute(OpBuilder &b, ...)
NEW_API: getReassociationIndicesAttribute(Builder &b, ...)
GREP_PATTERNS: getReassociationIndicesAttribute
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect reshape documentation clarified
OLD_API: N/A
NEW_API: Updated documentation for rank reduction/expansion in reshape operations
GREP_PATTERNS: vector.reshape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector TransformOps documentation updated
OLD_API: N/A
NEW_API: Patterns that replace redundant Vector Ops documentation
GREP_PATTERNS: VectorTransformOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorRewritePatterns adds sink patterns and refactors linearize patterns
OLD_API: populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeShuffleLikeOpsPatterns
NEW_API: populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns (with TypeConverter parameter)
GREP_PATTERNS: populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect operations add LLVMTypeConverter parameter
OLD_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&)
NEW_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&)
GREP_PATTERNS: getIntrinsicOperands, X86Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect adds BF16 conversion operations
OLD_API: N/A
NEW_API: BF16 to F32 conversion operations with getIntrinsicOperands(RewriterBase, LLVMTypeConverter)
GREP_PATTERNS: X86Vector, BF16
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86VectorDialect.h adds LLVMCommon and LLVMDialect includes
OLD_API: N/A
NEW_API: #include "mlir/Conversion/LLVMCommon/Pattern.h", #include "mlir/Dialect/LLVMIR/LLVMDialect.h"
GREP_PATTERNS: X86VectorDialect
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect adds isEvenlyDistributable static method
OLD_API: N/A
NEW_API: static bool isEvenlyDistributable(llvm::ArrayRef<int64_t> shape, xegpu::LayoutAttr attr)
GREP_PATTERNS: isEvenlyDistributable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU types getDistributedVectorType moved to utils
OLD_API: FailureOr<VectorType> getDistributedVectorType() (in XeGPUTypes.td)
NEW_API: FailureOr<VectorType> getDistributedVectorType(xegpu::TensorDescType tdescTy), FailureOr<VectorType> getDistributedVectorType(VectorType originalType, ...) (in XeGPUUtils.h)
GREP_PATTERNS: getDistributedVectorType, XeGPUUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU transforms add subgroup distribution patterns
OLD_API: N/A
NEW_API: void populateXeGPUSubgroupDistributePatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateXeGPUSubgroupDistributePatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributes adds flatSparseIndices method
OLD_API: N/A
NEW_API: const SmallVector<ptrdiff_t> flatSparseIndices(getFlattenedSparseIndices())
GREP_PATTERNS: flatSparseIndices, getFlattenedSparseIndices
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpDefinition verifyTrait and verifyRegionTrait simplified template implementation
OLD_API: std::enable_if_t<detect_has_verify_trait<T>::value, LogicalResult> verifyTrait(Operation *op)
NEW_API: LogicalResult verifyTrait(Operation *op) (simplified)
GREP_PATTERNS: verifyTrait, verifyRegionTrait
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch initializePattern simplified template implementation
OLD_API: static std::enable_if_t<detect_has_initialize<T>::value> initializePattern(T &pattern)
NEW_API: static void initializePattern(T &pattern) (simplified)
GREP_PATTERNS: initializePattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolTable adds invalidateSymbolTable function
OLD_API: N/A
NEW_API: void invalidateSymbolTable(Operation *op)
GREP_PATTERNS: invalidateSymbolTable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces insertArgument/insertArguments/insertResult/insertResults now return LogicalResult
OLD_API: void insertArgument(...), void insertArguments(...), void insertResult(...), void insertResults(...)
NEW_API: ::llvm::LogicalResult insertArgument(...), ::llvm::LogicalResult insertArguments(...), ::llvm::LogicalResult insertResult(...), ::llvm::LogicalResult insertResults(...)
GREP_PATTERNS: insertArgument, insertArguments, insertResult, insertResults
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces eraseArgument/eraseArguments/eraseResult/eraseResults now return LogicalResult
OLD_API: void eraseArgument(...), void eraseArguments(...), void eraseResult(...), void eraseResults(...)
NEW_API: ::llvm::LogicalResult eraseArgument(...), ::llvm::LogicalResult eraseArguments(...), LogicalResult eraseResult(...), ::llvm::LogicalResult eraseResults(...)
GREP_PATTERNS: eraseArgument, eraseArguments, eraseResult, eraseResults
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AnalysisManager isInvalidated return type clarified
OLD_API: (implicit return type)
NEW_API: bool isInvalidated(AnalysisT &analysis, const PreservedAnalyses &pa)
GREP_PATTERNS: isInvalidated
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pass.h changes PassExecutionAction type ID declaration
OLD_API: MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID(PassExecutionAction)
NEW_API: MLIR_DECLARE_EXPLICIT_TYPE_ID(::mlir::PassExecutionAction)
GREP_PATTERNS: PassExecutionAction, MLIR_DECLARE_EXPLICIT_TYPE_ID
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PassManager.h removes vector include
OLD_API: #include <vector>
NEW_API: N/A (removed)
GREP_PATTERNS: PassManager
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PassOptions printOptionValue simplified template implementation
OLD_API: static std::enable_if_t<has_stream_operator<DataT>::value> printOptionValue(raw_ostream &os, const DataT &value)
NEW_API: static void printOptionValue(raw_ostream &os, const DataT &value) (simplified)
GREP_PATTERNS: printOptionValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GreedyPatternRewriteDriver config methods refactored to getters/setters
OLD_API: bool useTopDownTraversal = false, Region *scope = nullptr, bool fold = true (public members)
NEW_API: getUseTopDownTraversal(), setUseTopDownTraversal(bool), getRegionSimplificationLevel(), setRegionSimplificationLevel(...), getMaxIterations(), getMaxNumRewrites(), getScope(), setScope(Region *), getStrictness(), isFoldingEnabled(), enableFolding(bool), isConstantCSEEnabled(), enableConstantCSE(bool)
GREP_PATTERNS: GreedyRewriteConfig, getUseTopDownTraversal, setUseTopDownTraversal, getScope, setScope, isFoldingEnabled, enableFolding, isConstantCSEEnabled, enableConstantCSE
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMakePolicy.cmake removes CMP0116 policy setting
OLD_API: cmake_policy(SET CMP0116 OLD)
NEW_API: N/A (removed)
GREP_PATTERNS: CMP0116
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: config-ix.cmake extends _GNU_SOURCE to CYGWIN and refactors _FILE_OFFSET_BITS
OLD_API: if(LLVM_USING_GLIBC) ... add_compile_definitions(_GNU_SOURCE) ... if(CMAKE_SIZEOF_VOID_P EQUAL 4) ... _FILE_OFFSET_BITS=64
NEW_API: if(LLVM_USING_GLIBC OR CYGWIN) ... add_compile_definitions(_GNU_SOURCE) ... if(LLVM_USING_GLIBC AND CMAKE_SIZEOF_VOID_P EQUAL 4) ... _FILE_OFFSET_BITS=64
GREP_PATTERNS: LLVM_USING_GLIBC, CYGWIN, _GNU_SOURCE, _FILE_OFFSET_BITS
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM.cmake excludes CYGWIN from Unix symlink installation
OLD_API: if(UNIX) ... llvm_install_library_symlink
NEW_API: if(UNIX AND NOT CYGWIN) ... llvm_install_library_symlink
GREP_PATTERNS: llvm_install_library_symlink, CYGWIN
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM.cmake includes CYGWIN in shared library symlink installation
OLD_API: if(WIN32 AND "${type}" STREQUAL "SHARED")
NEW_API: if((WIN32 OR CYGWIN) AND "${type}" STREQUAL "SHARED")
GREP_PATTERNS: llvm_install_library_symlink, CYGWIN
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddMLIR.cmake refactors depfile handling for Ninja with CMP0116 policy check
OLD_API: if(CMAKE_GENERATOR MATCHES "Ninja") ... file(RELATIVE_PATH ofn_rel ...) ... WORKING_DIRECTORY ${CMAKE_BINARY_DIR} ... DEPFILE
NEW_API: cmake_policy(GET CMP0116 cmp0116_state) ... if(CMAKE_GENERATOR MATCHES "Ninja" AND cmp0116_state STREQUAL NEW AND NOT (CMAKE_HOST_WIN32 AND CMAKE_VERSION VERSION_LESS 3.30) AND NOT (CMAKE_VERSION VERSION_LESS 3.23))
GREP_PATTERNS: CMP0116, cmp0116_state, DEPFILE, Ninja
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect adds ScaledMFMAOp and scaled_mfma instruction support
OLD_API: N/A
NEW_API: ScaledMFMAInTypes, ScaledMFMAOutTypes, AMDGPU_ScaledMFMAOp with m/n/k/sourceA/sourceB/destC/scalesA/scalesB parameters
GREP_PATTERNS: ScaledMFMAOp, scaled_mfma, ScaledMFMAInTypes, ScaledMFMAOutTypes
---