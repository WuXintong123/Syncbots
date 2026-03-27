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
- **[llvm]** BasicBlock address-taken tracking refactored from bitfield to flags
  - Old: `BasicBlockBits struct with BlockAddressRefCount bitfield`
  - New: `setHasAddressTaken(bool), hasAddressTaken() methods`
  - Grep patterns: BlockAddressRefCount, BasicBlockBits, getBasicBlockBits, setBasicBlockBits
- **[llvm]** DILocation constructor signature changed to include AtomGroup and AtomRank
  - Old: `DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - New: `DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - Grep patterns: DILocation, getAtomGroup, getAtomRank
- **[llvm]** DebugLoc now supports coverage tracking with DebugLocKind enum
  - Old: `DebugLoc(const MDNode *Loc)`
  - New: `DebugLoc(DebugLocKind Kind), getKind(), getTemporary(), getUnknown(), getCompilerGenerated(), getDropped()`
  - Grep patterns: DebugLoc, DebugLocKind, DILocAndCoverageTracking
- **[llvm]** InstructionCost::getValue() no longer returns optional
  - Old: `std::optional<CostType> getValue() const`
  - New: `CostType getValue() const`
  - Grep patterns: InstructionCost, getValue
- **[llvm]** Module::dropTriviallyDeadConstantArrays() removed
  - Old: `void dropTriviallyDeadConstantArrays()`
  - New: `(removed)`
  - Grep patterns: dropTriviallyDeadConstantArrays
- **[llvm]** Type::isFirstClassType() changed from inline to declaration
  - Old: `bool isFirstClassType() const { ... }`
  - New: `bool isFirstClassType() const;`
  - Grep patterns: isFirstClassType
- **[llvm]** PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new variants
  - Old: `m_FMin, m_FMax`
  - New: `m_FMinNum, m_FMinimum, m_FMinimumNum, m_FMaxNum, m_FMaximum, m_FMaximumNum`
  - Grep patterns: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
- **[llvm]** CrashRecoveryContext::RunSafelyOnNewStack signature changed
  - Old: `(old signature)`
  - New: `bool RunSafelyOnNewStack(function_ref<void()>, unsigned RequestedStackSize = 0)`
  - Grep patterns: RunSafelyOnNewStack
- **[llvm]** PassInstrumentation and PassManagerInternal simplify isRequired/passIsRequiredImpl
  - Old: `static std::enable_if_t<is_detected<has_required_t, PassT>::value, bool> isRequired(const PassT &Pass)`
  - New: `template <typename PassT> static bool isRequired(const PassT &Pass)`
  - Grep patterns: isRequired, passIsRequiredImpl, has_required_t
- **[llvm]** CommandLine setDefault simplified
  - Old: `template <class T, class = std::enable_if_t<std::is_assignable_v<T &, T>>> void setDefaultImpl()`
  - New: `void setDefault() override`
  - Grep patterns: setDefault, setDefaultImpl
- **[mlir]** SliceAnalysis.h removes vector include
  - Old: `#include <vector>`
  - New: `(removed)`
  - Grep patterns: SliceAnalysis.h
- **[mlir]** FuncToEmitC conversion signature changed
  - Old: `void populateFuncToEmitCPatterns(RewritePatternSet &patterns)`
  - New: `void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)`
  - Grep patterns: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface
- **[mlir]** GPUCommonPass.h removes vector include
  - Old: `#include <vector>`
  - New: `(removed)`
  - Grep patterns: GPUCommonPass.h
- **[mlir]** ConvertVectorToLLVM adds useVectorAlignment parameter
  - Old: `populateVectorToLLVMConversionPatterns(..., bool force32BitVectorIndices = false)`
  - New: `populateVectorToLLVMConversionPatterns(..., bool force32BitVectorIndices = false, bool useVectorAlignment = false)`
  - Grep patterns: useVectorAlignment, ConvertVectorToLLVM
- **[mlir]** ArithBuilder constructor adds overflow flags parameter
  - Old: `ArithBuilder(OpBuilder &b, Location loc)`
  - New: `ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf), ArithIndexingBuilder subclass`
  - Grep patterns: ArithBuilder, ArithIndexingBuilder, IntegerOverflowFlags
- **[mlir]** AsyncParallelForPass signature changed
  - Old: `std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)`
  - New: `(moved to .td file definition)`
  - Grep patterns: createAsyncParallelForPass, AsyncParallelForPass
- **[mlir]** Async passes moved to .td file definitions
  - Old: `createAsyncParallelForPass, createAsyncToAsyncRuntimePass, etc. in .h`
  - New: `AsyncParallelForPass, AsyncToAsyncRuntimePass, etc. in .td`
  - Grep patterns: AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass
- **[mlir]** LLVMIR LLVMOps.td GEP operation adds nusw/nuw wrap flags
  - Old: `CArg<"bool", "false">:$inbounds`
  - New: `GEPNoWrapFlags with nusw/nuw support`
  - Grep patterns: GEPNoWrapFlags
- **[mlir]** MemRef dialect passes moved to .td file definitions
  - Old: `createExpandReallocPass in .h`
  - New: `ExpandReallocPass in .td`
  - Grep patterns: ExpandReallocPass, ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass
- **[mlir]** OpenACC dialect adds device type and operand management methods
  - Old: `deviceNumOperand parameter`
  - New: `deviceNum parameter with addDeviceType method`
  - Grep patterns: addDeviceType, deviceNum, addNumWorkersOperand, addVectorLengthOperand
- **[mlir]** SPIRV ControlFlowOps.td documentation updated for merge operations
  - Old: `(old documentation)`
  - New: `spirv.mlir.merge op documentation`
  - Grep patterns: spirv.mlir.merge
- **[mlir]** ReshapeOpsUtils getReassociationIndicesAttribute parameter changed
  - Old: `getReassociationIndicesAttribute(OpBuilder &b, ...)`
  - New: `getReassociationIndicesAttribute(Builder &b, ...)`
  - Grep patterns: getReassociationIndicesAttribute
- **[mlir]** Vector dialect reshape documentation updated
  - Old: `(old documentation)`
  - New: `(updated documentation for rank changes)`
  - Grep patterns: shape_cast
- **[mlir]** VectorRewritePatterns adds sink patterns and refactors linearize
  - Old: `populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeShuffleLikeOpsPatterns`
  - New: `populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns`
  - Grep patterns: populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns
- **[mlir]** X86Vector operations add LLVMTypeConverter parameter
  - Old: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&)`
  - New: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&)`
  - Grep patterns: getIntrinsicOperands, LLVMTypeConverter
- **[mlir]** XeGPU types moved getDistributedVectorType to utils
  - Old: `FailureOr<VectorType> getDistributedVectorType() in XeGPUTypes.td`
  - New: `FailureOr<VectorType> getDistributedVectorType(xegpu::TensorDescType tdescTy) in XeGPUUtils.h`
  - Grep patterns: getDistributedVectorType, XeGPUUtils
- **[mlir]** OpDefinition verifyTrait and verifyRegionTrait simplified
  - Old: `std::enable_if_t<detect_has_verify_trait<T>::value, LogicalResult> verifyTrait(Operation *op)`
  - New: `LogicalResult verifyTrait(Operation *op)`
  - Grep patterns: verifyTrait, verifyRegionTrait, detect_has_verify_trait
- **[mlir]** PatternMatch initializePattern simplified
  - Old: `std::enable_if_t<detect_has_initialize<T>::value> initializePattern(T &pattern)`
  - New: `static void initializePattern(T &pattern)`
  - Grep patterns: initializePattern, detect_has_initialize
- **[mlir]** FunctionInterfaces insert/erase methods now return LogicalResult
  - Old: `void insertArgument(unsigned argIndex, ...), void eraseArgument(unsigned argIndex)`
  - New: `::llvm::LogicalResult insertArgument(unsigned argIndex, ...), ::llvm::LogicalResult eraseArgument(unsigned argIndex)`
  - Grep patterns: insertArgument, insertArguments, insertResult, insertResults, eraseArgument, eraseArguments, eraseResult, eraseResults
- **[mlir]** AnalysisManager isInvalidated return type made explicit
  - Old: `(implicit return type)`
  - New: `bool isInvalidated(AnalysisT &analysis, const PreservedAnalyses &pa)`
  - Grep patterns: isInvalidated
- **[mlir]** Pass.h changes PassExecutionAction type ID declaration
  - Old: `MLIR_DEFINE_EXPLICIT_INTERNAL_INLINE_TYPE_ID(PassExecutionAction)`
  - New: `MLIR_DECLARE_EXPLICIT_TYPE_ID(::mlir::PassExecutionAction)`
  - Grep patterns: PassExecutionAction, MLIR_DECLARE_EXPLICIT_TYPE_ID
- **[mlir]** PassManager.h removes vector include
  - Old: `#include <vector>`
  - New: `(removed)`
  - Grep patterns: PassManager.h
- **[mlir]** PassOptions printOptionValue simplified
  - Old: `std::enable_if_t<has_stream_operator<DataT>::value> printOptionValue(raw_ostream &os, const DataT &value)`
  - New: `static void printOptionValue(raw_ostream &os, const DataT &value)`
  - Grep patterns: printOptionValue, has_stream_operator
- **[mlir]** GreedyPatternRewriteDriver config methods refactored
  - Old: `bool useTopDownTraversal, Region *scope, bool fold (public members)`
  - New: `getUseTopDownTraversal(), setUseTopDownTraversal(), getRegionSimplificationLevel(), setRegionSimplificationLevel(), getMaxIterations(), getMaxNumRewrites(), getScope(), setScope(), getStrictness(), isFoldingEnabled(), enableFolding(), isConstantCSEEnabled(), enableConstantCSE()`
  - Grep patterns: GreedyRewriteConfig, getUseTopDownTraversal, setUseTopDownTraversal, getScope, setScope, isFoldingEnabled, enableFolding
- **[cmake]** CMakePolicy.cmake removes CMP0116 policy setting
  - Old: `cmake_policy(SET CMP0116 OLD)`
  - New: `(removed)`
  - Grep patterns: CMP0116
- **[cmake]** config-ix.cmake extends _GNU_SOURCE to CYGWIN
  - Old: `if(LLVM_USING_GLIBC)`
  - New: `if(LLVM_USING_GLIBC OR CYGWIN)`
  - Grep patterns: LLVM_USING_GLIBC, CYGWIN, _GNU_SOURCE
- **[cmake]** config-ix.cmake refactors _FILE_OFFSET_BITS handling
  - Old: `_FILE_OFFSET_BITS inside LLVM_USING_GLIBC block`
  - New: `_FILE_OFFSET_BITS in separate block with LLVM_USING_GLIBC AND CMAKE_SIZEOF_VOID_P EQUAL 4`
  - Grep patterns: _FILE_OFFSET_BITS, CMAKE_SIZEOF_VOID_P
- **[cmake]** AddLLVM.cmake excludes CYGWIN from symlink installation
  - Old: `if(UNIX)`
  - New: `if(UNIX AND NOT CYGWIN)`
  - Grep patterns: CYGWIN, llvm_install_library_symlink
- **[cmake]** AddLLVM.cmake includes CYGWIN in shared library symlink handling
  - Old: `if(WIN32 AND "${type}" STREQUAL "SHARED")`
  - New: `if((WIN32 OR CYGWIN) AND "${type}" STREQUAL "SHARED")`
  - Grep patterns: CYGWIN, llvm_install_library_symlink
- **[cmake]** AddMLIR.cmake refactors depfile handling for Ninja with CMake version checks
  - Old: `if(CMAKE_GENERATOR MATCHES "Ninja")`
  - New: `if(CMAKE_GENERATOR MATCHES "Ninja" AND cmp0116_state STREQUAL NEW AND NOT (CMAKE_HOST_WIN32 AND CMAKE_VERSION VERSION_LESS 3.30) AND NOT (CMAKE_VERSION VERSION_LESS 3.23))`
  - Grep patterns: CMP0116, CMAKE_VERSION, CMAKE_HOST_WIN32, depfile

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
SUMMARY: BasicBlock address-taken tracking refactored from bitfield to flags
OLD_API: BasicBlockBits struct with BlockAddressRefCount bitfield
NEW_API: setHasAddressTaken(bool), hasAddressTaken() methods
GREP_PATTERNS: BlockAddressRefCount, BasicBlockBits, getBasicBlockBits, setBasicBlockBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DILocation constructor signature changed to include AtomGroup and AtomRank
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
SUMMARY: InstructionCost::getValue() no longer returns optional
OLD_API: std::optional<CostType> getValue() const
NEW_API: CostType getValue() const
GREP_PATTERNS: InstructionCost, getValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module::dropTriviallyDeadConstantArrays() removed
OLD_API: void dropTriviallyDeadConstantArrays()
NEW_API: (removed)
GREP_PATTERNS: dropTriviallyDeadConstantArrays
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type::isFirstClassType() changed from inline to declaration
OLD_API: bool isFirstClassType() const { ... }
NEW_API: bool isFirstClassType() const;
GREP_PATTERNS: isFirstClassType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder adds CreateExtractVector and CreateInsertVector methods
OLD_API: (no such methods)
NEW_API: CallInst *CreateExtractVector(Type *DstType, Value *SrcVec, uint64_t Idx), CallInst *CreateInsertVector(Type *DstType, Value *SrcVec, Value *SubVec)
GREP_PATTERNS: CreateExtractVector, CreateInsertVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction::hasUBImplyingAttrs() method added
OLD_API: (no such method)
NEW_API: bool hasUBImplyingAttrs() const LLVM_READONLY
GREP_PATTERNS: hasUBImplyingAttrs
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new variants
OLD_API: m_FMin, m_FMax
NEW_API: m_FMinNum, m_FMinimum, m_FMinimumNum, m_FMaxNum, m_FMaximum, m_FMaximumNum
GREP_PATTERNS: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def adds CTPOP libcall definitions
OLD_API: (no CTPOP entries)
NEW_API: HANDLE_LIBCALL(CTPOP_I32, "__popcountsi2"), HANDLE_LIBCALL(CTPOP_I64, "__popcountdi2"), HANDLE_LIBCALL(CTPOP_I128, "__popcountti2")
GREP_PATTERNS: CTPOP_I32, CTPOP_I64, CTPOP_I128
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructor added for iterator_range
OLD_API: (no iterator_range constructor)
NEW_API: ArrayRef(const iterator_range<U *> &Range)
GREP_PATTERNS: ArrayRef, iterator_range
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BranchProbability adds normalizeProbabilities template function
OLD_API: (no normalizeProbabilities)
NEW_API: template <class ProbabilityContainer> static void normalizeProbabilities(ProbabilityContainer &&R)
GREP_PATTERNS: normalizeProbabilities
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CrashRecoveryContext::RunSafelyOnNewStack signature changed
OLD_API: (old signature)
NEW_API: bool RunSafelyOnNewStack(function_ref<void()>, unsigned RequestedStackSize = 0)
GREP_PATTERNS: RunSafelyOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New ProgramStack.h header with stack manipulation utilities
OLD_API: (no ProgramStack.h)
NEW_API: getStackPointer(), getDefaultStackSize(), runOnNewStack()
GREP_PATTERNS: ProgramStack, getStackPointer, getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetOpcodes.def adds G_ATOMICRMW_FMAXIMUM and G_ATOMICRMW_FMINIMUM
OLD_API: (no such opcodes)
NEW_API: HANDLE_TARGET_OPCODE(G_ATOMICRMW_FMAXIMUM), HANDLE_TARGET_OPCODE(G_ATOMICRMW_FMINIMUM)
GREP_PATTERNS: G_ATOMICRMW_FMAXIMUM, G_ATOMICRMW_FMINIMUM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits mapOptionalWithContext and yamlizeMappingEnumInput return void/bool
OLD_API: (old signatures without explicit return types)
NEW_API: void mapOptionalWithContext(), bool yamlizeMappingEnumInput()
GREP_PATTERNS: mapOptionalWithContext, yamlizeMappingEnumInput
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassInstrumentation and PassManagerInternal simplify isRequired/passIsRequiredImpl
OLD_API: static std::enable_if_t<is_detected<has_required_t, PassT>::value, bool> isRequired(const PassT &Pass)
NEW_API: template <typename PassT> static bool isRequired(const PassT &Pass)
GREP_PATTERNS: isRequired, passIsRequiredImpl, has_required_t
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine setDefault simplified
OLD_API: template <class T, class = std::enable_if_t<std::is_assignable_v<T &, T>>> void setDefaultImpl()
NEW_API: void setDefault() override
GREP_PATTERNS: setDefault, setDefaultImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h adds LLVM_ABI_FRIEND macro
OLD_API: (no LLVM_ABI_FRIEND)
NEW_API: #define LLVM_ABI_FRIEND (conditional on LLVM_ABI)
GREP_PATTERNS: LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: thread.h now includes ErrorHandling.h
OLD_API: (no ErrorHandling.h include)
NEW_API: #include "llvm/Support/ErrorHandling.h"
GREP_PATTERNS: thread.h, ErrorHandling.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis.h removes vector include
OLD_API: #include <vector>
NEW_API: (removed)
GREP_PATTERNS: SliceAnalysis.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToEmitC conversion adds interface registration
OLD_API: (no registerConvertArithToEmitCInterface)
NEW_API: void registerConvertArithToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertArithToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New ConvertToEmitC pass and interface headers
OLD_API: (no ConvertToEmitC headers)
NEW_API: ConvertToEmitCPass.h, ToEmitCInterface.h with ConvertToEmitCPatternInterface
GREP_PATTERNS: ConvertToEmitC, ToEmitCInterface, ConvertToEmitCPatternInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FuncToEmitC conversion signature changed
OLD_API: void populateFuncToEmitCPatterns(RewritePatternSet &patterns)
NEW_API: void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUCommonPass.h removes vector include
OLD_API: #include <vector>
NEW_API: (removed)
GREP_PATTERNS: GPUCommonPass.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToROCDLPass.h adds amdgpu::Chipset forward declaration
OLD_API: (no amdgpu namespace)
NEW_API: namespace amdgpu { struct Chipset; }
GREP_PATTERNS: amdgpu::Chipset
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefToEmitC conversion adds interface registration
OLD_API: (no registerConvertMemRefToEmitCInterface)
NEW_API: void registerConvertMemRefToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertMemRefToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Passes.h includes ConvertToEmitCPass.h
OLD_API: (no ConvertToEmitCPass.h include)
NEW_API: #include "mlir/Conversion/ConvertToEmitC/ConvertToEmitCPass.h"
GREP_PATTERNS: ConvertToEmitCPass.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCFToEmitC conversion adds interface registration
OLD_API: (no registerConvertSCFToEmitCInterface)
NEW_API: void registerConvertSCFToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertSCFToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConvertVectorToLLVM adds useVectorAlignment parameter
OLD_API: populateVectorToLLVMConversionPatterns(..., bool force32BitVectorIndices = false)
NEW_API: populateVectorToLLVMConversionPatterns(..., bool force32BitVectorIndices = false, bool useVectorAlignment = false)
GREP_PATTERNS: useVectorAlignment, ConvertVectorToLLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect adds scaled_mfma operation and types
OLD_API: (no ScaledMFMAInTypes, ScaledMFMAOutTypes, scaled_mfma)
NEW_API: ScaledMFMAInTypes, ScaledMFMAOutTypes, AMDGPU_ScaledMFMAOp
GREP_PATTERNS: ScaledMFMAInTypes, ScaledMFMAOutTypes, scaled_mfma
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect adds ReinterpretCastOp and normalizeMemRef
OLD_API: (no normalizeMemRef)
NEW_API: LogicalResult normalizeMemRef(memref::ReinterpretCastOp op)
GREP_PATTERNS: normalizeMemRef, ReinterpretCastOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithBuilder constructor adds overflow flags parameter
OLD_API: ArithBuilder(OpBuilder &b, Location loc)
NEW_API: ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf), ArithIndexingBuilder subclass
GREP_PATTERNS: ArithBuilder, ArithIndexingBuilder, IntegerOverflowFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AsyncParallelForPass signature changed
OLD_API: std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)
NEW_API: (moved to .td file definition)
GREP_PATTERNS: createAsyncParallelForPass, AsyncParallelForPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Async passes moved to .td file definitions
OLD_API: createAsyncParallelForPass, createAsyncToAsyncRuntimePass, etc. in .h
NEW_API: AsyncParallelForPass, AsyncToAsyncRuntimePass, etc. in .td
GREP_PATTERNS: AsyncParallelForPass, AsyncToAsyncRuntimePass, AsyncRuntimeRefCountingPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU transforms add subgroup patterns and DPP lowering
OLD_API: (no populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns)
NEW_API: void populateGpuSubgroupIdPatterns(RewritePatternSet &patterns), void populateGpuLowerSubgroupReduceToDPPPatterns(RewritePatternSet &patterns, unsigned subgroupSize), void populateGpuLowerClusteredSubgroupReduceToDPPPatterns(RewritePatternSet &patterns, unsigned subgroupSize, amdgpu::Chipset chipset)
GREP_PATTERNS: populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns, populateGpuLowerClusteredSubgroupReduceToDPPPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMAttrDefs.td adds CGProfileEntry attribute
OLD_API: (no CGProfileEntry)
NEW_API: CGProfileEntry with from/to FlatSymbolRefAttr and count
GREP_PATTERNS: CGProfileEntry, getModuleFlagKeyCGProfileName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMOps.td GEP operation adds nusw/nuw wrap flags
OLD_API: CArg<"bool", "false">:$inbounds
NEW_API: GEPNoWrapFlags with nusw/nuw support
GREP_PATTERNS: GEPNoWrapFlags, nusw, nuw
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMOps.td adds instrument_function_entry/exit attributes
OLD_API: (no instrument_function_entry/exit)
NEW_API: OptionalAttr<StrAttr>:$instrument_function_entry, OptionalAttr<StrAttr>:$instrument_function_exit
GREP_PATTERNS: instrument_function_entry, instrument_function_exit
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect adds CVTFP6Type and related operations
OLD_API: (no CVTFP6Type)
NEW_API: CVTFP6Type enum, CvtToF6x2Op with getIntrinsicID
GREP_PATTERNS: CVTFP6Type, CvtToF6x2Op, getIntrinsicID
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect passes moved to .td file definitions
OLD_API: createExpandReallocPass in .h
NEW_API: ExpandReallocPass in .td
GREP_PATTERNS: ExpandReallocPass, ExpandOpsPass, FoldMemRefAliasOpsPass, NormalizeMemRefsPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect adds device type and operand management methods
OLD_API: deviceNumOperand parameter
NEW_API: deviceNum parameter with addDeviceType method
GREP_PATTERNS: addDeviceType, deviceNum, addNumWorkersOperand, addVectorLengthOperand
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect adds MemorySpaceInterfaces and new operations
OLD_API: (no Ptr dialect interfaces)
NEW_API: MemorySpaceInterfaces.td, PtrAttrs.h, PtrOps.h with type_offset operation
GREP_PATTERNS: MemorySpaceInterfaces, type_offset, getTypeSize
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV ControlFlowOps.td documentation updated for merge operations
OLD_API: (old documentation)
NEW_API: spirv.mlir.merge op documentation
GREP_PATTERNS: spirv.mlir.merge
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ReshapeOpsUtils getReassociationIndicesAttribute parameter changed
OLD_API: getReassociationIndicesAttribute(OpBuilder &b, ...)
NEW_API: getReassociationIndicesAttribute(Builder &b, ...)
GREP_PATTERNS: getReassociationIndicesAttribute
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect reshape documentation updated
OLD_API: (old documentation)
NEW_API: (updated documentation for rank changes)
GREP_PATTERNS: shape_cast
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorTransformOps.td adds redundant vector ops pattern documentation
OLD_API: (no redundant vector ops patterns)
NEW_API: Patterns that replace redundant Vector Ops
GREP_PATTERNS: VectorTransformOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorRewritePatterns adds sink patterns and refactors linearize
OLD_API: populateVectorLinearizeTypeConversionsAndLegality, populateVectorLinearizeShuffleLikeOpsPatterns
NEW_API: populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns, populateVectorLinearizeShuffleLikeOpsPatterns
GREP_PATTERNS: populateSinkVectorMemOpsPatterns, populateForVectorLinearize, populateVectorLinearizeBasePatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector operations add LLVMTypeConverter parameter
OLD_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&)
NEW_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&)
GREP_PATTERNS: getIntrinsicOperands, LLVMTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector adds BF16 conversion operations
OLD_API: (no BF16 conversion ops)
NEW_API: BF16 even/odd element conversion ops with getIntrinsicOperands
GREP_PATTERNS: BF16, getIntrinsicOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86VectorDialect.h adds LLVMCommon and LLVMDialect includes
OLD_API: (no LLVMCommon includes)
NEW_API: #include "mlir/Conversion/LLVMCommon/Pattern.h", #include "mlir/Dialect/LLVMIR/LLVMDialect.h"
GREP_PATTERNS: LLVMCommon, LLVMDialect
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect adds isEvenlyDistributable and subgroup distribution
OLD_API: (no isEvenlyDistributable)
NEW_API: static bool isEvenlyDistributable(llvm::ArrayRef<int64_t> shape, xegpu::LayoutAttr attr), populateXeGPUSubgroupDistributePatterns
GREP_PATTERNS: isEvenlyDistributable, populateXeGPUSubgroupDistributePatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU types moved getDistributedVectorType to utils
OLD_API: FailureOr<VectorType> getDistributedVectorType() in XeGPUTypes.td
NEW_API: FailureOr<VectorType> getDistributedVectorType(xegpu::TensorDescType tdescTy) in XeGPUUtils.h
GREP_PATTERNS: getDistributedVectorType, XeGPUUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributes adds flatSparseIndices method
OLD_API: (no flatSparseIndices)
NEW_API: const SmallVector<ptrdiff_t> flatSparseIndices(getFlattenedSparseIndices())
GREP_PATTERNS: flatSparseIndices, getFlattenedSparseIndices
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpDefinition verifyTrait and verifyRegionTrait simplified
OLD_API: std::enable_if_t<detect_has_verify_trait<T>::value, LogicalResult> verifyTrait(Operation *op)
NEW_API: LogicalResult verifyTrait(Operation *op)
GREP_PATTERNS: verifyTrait, verifyRegionTrait, detect_has_verify_trait
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch initializePattern simplified
OLD_API: std::enable_if_t<detect_has_initialize<T>::value> initializePattern(T &pattern)
NEW_API: static void initializePattern(T &pattern)
GREP_PATTERNS: initializePattern, detect_has_initialize
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolTable adds invalidateSymbolTable function
OLD_API: (no invalidateSymbolTable)
NEW_API: void invalidateSymbolTable(Operation *op)
GREP_PATTERNS: invalidateSymbolTable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces insert/erase methods now return LogicalResult
OLD_API: void insertArgument(unsigned argIndex, ...), void eraseArgument(unsigned argIndex)
NEW_API: ::llvm::LogicalResult insertArgument(unsigned argIndex, ...), ::llvm::LogicalResult eraseArgument(unsigned argIndex)
GREP_PATTERNS: insertArgument, insertArguments, insertResult, insertResults, eraseArgument, eraseArguments, eraseResult, eraseResults
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AnalysisManager isInvalidated return type made explicit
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
NEW_API: (removed)
GREP_PATTERNS: PassManager.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PassOptions printOptionValue simplified
OLD_API: std::enable_if_t<has_stream_operator<DataT>::value> printOptionValue(raw_ostream &os, const DataT &value)
NEW_API: static void printOptionValue(raw_ostream &os, const DataT &value)
GREP_PATTERNS: printOptionValue, has_stream_operator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GreedyPatternRewriteDriver config methods refactored
OLD_API: bool useTopDownTraversal, Region *scope, bool fold (public members)
NEW_API: getUseTopDownTraversal(), setUseTopDownTraversal(), getRegionSimplificationLevel(), setRegionSimplificationLevel(), getMaxIterations(), getMaxNumRewrites(), getScope(), setScope(), getStrictness(), isFoldingEnabled(), enableFolding(), isConstantCSEEnabled(), enableConstantCSE()
GREP_PATTERNS: GreedyRewriteConfig, getUseTopDownTraversal, setUseTopDownTraversal, getScope, setScope, isFoldingEnabled, enableFolding
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMakePolicy.cmake removes CMP0116 policy setting
OLD_API: cmake_policy(SET CMP0116 OLD)
NEW_API: (removed)
GREP_PATTERNS: CMP0116
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: config-ix.cmake extends _GNU_SOURCE to CYGWIN
OLD_API: if(LLVM_USING_GLIBC)
NEW_API: if(LLVM_USING_GLIBC OR CYGWIN)
GREP_PATTERNS: LLVM_USING_GLIBC, CYGWIN, _GNU_SOURCE
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: config-ix.cmake refactors _FILE_OFFSET_BITS handling
OLD_API: _FILE_OFFSET_BITS inside LLVM_USING_GLIBC block
NEW_API: _FILE_OFFSET_BITS in separate block with LLVM_USING_GLIBC AND CMAKE_SIZEOF_VOID_P EQUAL 4
GREP_PATTERNS: _FILE_OFFSET_BITS, CMAKE_SIZEOF_VOID_P
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM.cmake excludes CYGWIN from symlink installation
OLD_API: if(UNIX)
NEW_API: if(UNIX AND NOT CYGWIN)
GREP_PATTERNS: CYGWIN, llvm_install_library_symlink
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM.cmake includes CYGWIN in shared library symlink handling
OLD_API: if(WIN32 AND "${type}" STREQUAL "SHARED")
NEW_API: if((WIN32 OR CYGWIN) AND "${type}" STREQUAL "SHARED")
GREP_PATTERNS: CYGWIN, llvm_install_library_symlink
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddMLIR.cmake refactors depfile handling for Ninja with CMake version checks
OLD_API: if(CMAKE_GENERATOR MATCHES "Ninja")
NEW_API: if(CMAKE_GENERATOR MATCHES "Ninja" AND cmp0116_state STREQUAL NEW AND NOT (CMAKE_HOST_WIN32 AND CMAKE_VERSION VERSION_LESS 3.30) AND NOT (CMAKE_VERSION VERSION_LESS 3.23))
GREP_PATTERNS: CMP0116, CMAKE_VERSION, CMAKE_HOST_WIN32, depfile
---