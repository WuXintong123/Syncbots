# LLVM Changelog Analysis
**From:** 092b6e73e651
**To:** 3c709802d31b

## Breaking Changes

- **[llvm-ir]** BlockAddress operand layout changed from 2-operand to 1-operand with type parameter
  - Old: `BlockAddress(Function *F, BasicBlock *BB)`
  - New: `BlockAddress(Type *Ty, BasicBlock *BB)`
  - Grep patterns: BlockAddress::, Op<1>(), Op<0>()
- **[llvm-ir]** BlockAddress intrusive operand allocator marker changed from 2 to 1
  - Old: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{2}`
  - New: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{1}`
  - Grep patterns: AllocMarker, BlockAddress
- **[llvm-ir]** BlockAddress::getBasicBlock() now uses Op<0> instead of Op<1>
  - Old: `(BasicBlock *)Op<1>().get()`
  - New: `cast<BasicBlock>(Op<0>().get())`
  - Grep patterns: getBasicBlock
- **[llvm-ir]** DILocation constructor signature changed to include AtomGroup and AtomRank parameters
  - Old: `DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - New: `DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - Grep patterns: DILocation, AtomGroup, AtomRank
- **[llvm-ir]** DebugLoc now supports DebugLocKind enum for coverage tracking
  - Old: `DebugLoc(const MDNode *Loc)`
  - New: `DebugLoc(DebugLocKind Kind), DebugLoc(const MDNode *Loc)`
  - Grep patterns: DebugLocKind, DILocAndCoverageTracking, getKind
- **[llvm-ir]** BasicBlock removed getBasicBlockBits() and setBasicBlockBits() methods
  - Old: `BasicBlockBits getBasicBlockBits() const, void setBasicBlockBits(BasicBlockBits)`
  - New: `void setHasAddressTaken(bool B), void setValueSubclassData(unsigned short D)`
  - Grep patterns: getBasicBlockBits, setBasicBlockBits, HasAddressTaken
- **[llvm-ir]** BasicBlock removed BlockAddressRefCount bit field struct
  - Old: `struct BasicBlockBits { unsigned short BlockAddressRefCount : 15; unsigned short InstrOrderValid : 1; }`
  - New: `enum { HasAddressTaken = 1 << 0 }`
  - Grep patterns: BlockAddressRefCount, BasicBlockBits, BEGIN_TWO_BYTE_PACK
- **[llvm-ir]** GlobalValue::getGUID() renamed to getGUIDAssumingExternalLinkage()
  - Old: `static GUID getGUID(StringRef GlobalName)`
  - New: `static GUID getGUIDAssumingExternalLinkage(StringRef GlobalName)`
  - Grep patterns: getGUID, getGUIDAssumingExternalLinkage
- **[llvm-ir]** Intrinsic::getAttributes() now requires FunctionType parameter
  - Old: `AttributeList getAttributes(LLVMContext &C, ID id)`
  - New: `AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)`
  - Grep patterns: getAttributes, Intrinsic
- **[llvm-ir]** InstVisitor removed visitMemSetInlineInst and visitMemCpyInlineInst
  - Old: `RetTy visitMemSetInlineInst(MemSetInlineInst &I), RetTy visitMemCpyInlineInst(MemCpyInlineInst &I)`
  - New: `N/A (inline variants removed)`
  - Grep patterns: visitMemSetInlineInst, visitMemCpyInlineInst, MemSetInlineInst, MemCpyInlineInst
- **[llvm-ir]** IntrinsicInst removed AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst classes
  - Old: `class AtomicMemIntrinsic, class AtomicMemSetInst, class AtomicMemTransferInst, class AtomicMemCpyInst, class AtomicMemMoveInst`
  - New: `N/A (classes removed; use MemIntrinsic with isAtomic() check)`
  - Grep patterns: AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst
- **[llvm-ir]** IntrinsicInst removed MemSetInlineInst and MemCpyInlineInst classes
  - Old: `class MemSetInlineInst, class MemCpyInlineInst`
  - New: `N/A (inline variants removed; use MemSetInst/MemCpyInst with isForceInlined() check)`
  - Grep patterns: MemSetInlineInst, MemCpyInlineInst
- **[llvm-ir]** Type::isFirstClassType() changed from inline to declaration
  - Old: `bool isFirstClassType() const { ... }`
  - New: `bool isFirstClassType() const;`
  - Grep patterns: isFirstClassType
- **[llvm-ir]** Module::dropTriviallyDeadConstantArrays() removed
  - Old: `void dropTriviallyDeadConstantArrays()`
  - New: `N/A (removed)`
  - Grep patterns: dropTriviallyDeadConstantArrays
- **[llvm-ir]** PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new m_FMinimum/m_FMaximum variants
  - Old: `m_FMin, m_FMax`
  - New: `m_FMinNum, m_FMinimum, m_FMinimumNum, m_FMaxNum, m_FMaximum, m_FMaximumNum`
  - Grep patterns: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
- **[llvm-support]** Caching::CachedFileStream added commit() method and changed destructor
  - Old: `virtual ~CachedFileStream() = default`
  - New: `virtual Error commit(), virtual ~CachedFileStream() with Committed flag`
  - Grep patterns: CachedFileStream, commit
- **[llvm-support]** CommandLine setDefault() implementation simplified
  - Old: `template setDefaultImpl() with enable_if for assignability`
  - New: `void setDefault() override { ... }`
  - Grep patterns: setDefault, setDefaultImpl
- **[llvm-support]** InstructionCost::getValue() changed from optional to direct return
  - Old: `std::optional<CostType> getValue() const`
  - New: `CostType getValue() const`
  - Grep patterns: getValue, InstructionCost
- **[llvm-support]** UnicodeCharRanges::contains() implementation changed
  - Old: `bool contains(uint32_t C) const { ... }`
  - New: `bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }`
  - Grep patterns: UnicodeCharRanges, contains
- **[llvm-support]** YAMLTraits mapOptionalWithContext() return type changed to void
  - Old: `(implicit return type)`
  - New: `void mapOptionalWithContext(const char *Key, T &Val, Context &Ctx)`
  - Grep patterns: mapOptionalWithContext
- **[llvm-support]** YAMLTraits yamlizeMappingEnumInput() return type changed to bool
  - Old: `(implicit return type)`
  - New: `bool yamlizeMappingEnumInput(IO &io, T &Val)`
  - Grep patterns: yamlizeMappingEnumInput
- **[llvm-adt]** AddressRanges changed from std::partition_point to llvm::partition_point
  - Old: `std::partition_point(Ranges.begin(), Ranges.end(), ...)`
  - New: `llvm::partition_point(Ranges, ...)`
  - Grep patterns: partition_point, AddressRanges
- **[llvm-adt]** Metadata HasDereference detection simplified
  - Old: `template struct HasDereference with SFINAE`
  - New: `using check_has_dereference = decltype(...), static constexpr bool HasDereference`
  - Grep patterns: HasDereference, check_has_dereference
- **[llvm-adt]** ErrorOr compareThisIfSameType parameter names changed
  - Old: `static bool compareThisIfSameType(const T1 &a, const T2 &b)`
  - New: `static bool compareThisIfSameType(const T1 &, const T2 &)`
  - Grep patterns: compareThisIfSameType
- **[llvm-adt]** GenericLoopInfoImpl removed PreOrderWorklist member
  - Old: `SmallVector<LoopT *, 4> PreOrderLoops, PreOrderWorklist`
  - New: `SmallVector<LoopT *, 4> PreOrderLoops`
  - Grep patterns: PreOrderWorklist
- **[llvm-ir]** PassInstrumentation::isRequired() simplified
  - Old: `static std::enable_if_t<is_detected<has_required_t, PassT>::value, bool> isRequired(const PassT &Pass)`
  - New: `template<typename PassT> static bool isRequired(const PassT &Pass)`
  - Grep patterns: isRequired, PassInstrumentation
- **[llvm-ir]** PassManagerInternal::passIsRequiredImpl() simplified
  - Old: `static std::enable_if_t<is_detected<has_required_t, T>::value, bool> passIsRequiredImpl()`
  - New: `template<typename T> static bool passIsRequiredImpl()`
  - Grep patterns: passIsRequiredImpl
- **[llvm-ir]** ModuleSummaryIndex changed GlobalValue::getGUID() to getGUIDAssumingExternalLinkage()
  - Old: `GlobalValue::getGUID(ValueName)`
  - New: `GlobalValue::getGUIDAssumingExternalLinkage(ValueName)`
  - Grep patterns: getGUID, getGUIDAssumingExternalLinkage, ModuleSummaryIndex
- **[mlir-analysis]** DenseAnalysis getLatticeFor() changed to virtual
  - Old: `const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)`
  - New: `virtual const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)`
  - Grep patterns: getLatticeFor, DenseAnalysis
- **[mlir-conversion]** FuncToEmitC conversion signature changed
  - Old: `void populateFuncToEmitCPatterns(RewritePatternSet &patterns)`
  - New: `void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)`
  - Grep patterns: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface
- **[mlir-conversion]** MemRefToLLVM AllocLikeConversion header removed
  - Old: `#include "mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h"`
  - New: `N/A (header removed; use LLVMCommon/Pattern.h)`
  - Grep patterns: AllocLikeConversion, AllocationOpLLVMLowering
- **[mlir-dialect-arith]** ArithBuilder constructor signature changed
  - Old: `ArithBuilder(OpBuilder &b, Location loc)`
  - New: `ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf)`
  - Grep patterns: ArithBuilder, IntegerOverflowFlags
- **[mlir-dialect-async]** Async passes moved to .td file definitions
  - Old: `std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)`
  - New: `def AsyncParallelForPass : Pass<"async-parallel-for", "ModuleOp">`
  - Grep patterns: AsyncParallelForPass, Async/Passes.td
- **[mlir-dialect-emitc]** EmitC.td removed Operation *def = operand.getDefiningOp() line
  - Old: `Operation *def = operand.getDefiningOp()`
  - New: `N/A (removed)`
  - Grep patterns: EmitC.td, getDefiningOp
- **[mlir-dialect-func]** OneToNFuncConversions header removed
  - Old: `#include "mlir/Dialect/Func/Transforms/OneToNFuncConversions.h"`
  - New: `N/A (header removed; use DialectConversion.h)`
  - Grep patterns: OneToNFuncConversions
- **[mlir-dialect-llvmir]** LLVMIR FunctionCallUtils signatures changed to require OpBuilder parameter
  - Old: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - New: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreateMallocFn, lookupOrCreateFreeFn

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BlockAddress operand layout changed from 2-operand to 1-operand with type parameter
OLD_API: BlockAddress(Function *F, BasicBlock *BB)
NEW_API: BlockAddress(Type *Ty, BasicBlock *BB)
GREP_PATTERNS: BlockAddress::, Op<1>(), Op<0>()
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BlockAddress intrusive operand allocator marker changed from 2 to 1
OLD_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{2}
NEW_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{1}
GREP_PATTERNS: AllocMarker, BlockAddress
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BlockAddress::getBasicBlock() now uses Op<0> instead of Op<1>
OLD_API: (BasicBlock *)Op<1>().get()
NEW_API: cast<BasicBlock>(Op<0>().get())
GREP_PATTERNS: getBasicBlock, Op<1>, Op<0>
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DILocation constructor signature changed to include AtomGroup and AtomRank parameters
OLD_API: DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)
NEW_API: DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)
GREP_PATTERNS: DILocation, AtomGroup, AtomRank
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DILocation added getAtomGroup() and getAtomRank() accessors
OLD_API: N/A
NEW_API: uint64_t getAtomGroup() const, uint8_t getAtomRank() const
GREP_PATTERNS: getAtomGroup, getAtomRank
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugLoc now supports DebugLocKind enum for coverage tracking
OLD_API: DebugLoc(const MDNode *Loc)
NEW_API: DebugLoc(DebugLocKind Kind), DebugLoc(const MDNode *Loc)
GREP_PATTERNS: DebugLocKind, DILocAndCoverageTracking, getKind
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugLoc added static factory methods for special kinds
OLD_API: N/A
NEW_API: static DebugLoc getTemporary(), getUnknown(), getCompilerGenerated(), getDropped()
GREP_PATTERNS: getTemporary, getUnknown, getCompilerGenerated, getDropped
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugLoc added isSameSourceLocation() method
OLD_API: N/A
NEW_API: bool isSameSourceLocation(const DebugLoc &Other) const
GREP_PATTERNS: isSameSourceLocation
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock removed getBasicBlockBits() and setBasicBlockBits() methods
OLD_API: BasicBlockBits getBasicBlockBits() const, void setBasicBlockBits(BasicBlockBits)
NEW_API: void setHasAddressTaken(bool B), void setValueSubclassData(unsigned short D)
GREP_PATTERNS: getBasicBlockBits, setBasicBlockBits, HasAddressTaken
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock removed BlockAddressRefCount bit field struct
OLD_API: struct BasicBlockBits { unsigned short BlockAddressRefCount : 15; unsigned short InstrOrderValid : 1; }
NEW_API: enum { HasAddressTaken = 1 << 0 }
GREP_PATTERNS: BlockAddressRefCount, BasicBlockBits, BEGIN_TWO_BYTE_PACK
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalValue::getGUID() renamed to getGUIDAssumingExternalLinkage()
OLD_API: static GUID getGUID(StringRef GlobalName)
NEW_API: static GUID getGUIDAssumingExternalLinkage(StringRef GlobalName)
GREP_PATTERNS: getGUID, getGUIDAssumingExternalLinkage
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Intrinsic::getAttributes() now requires FunctionType parameter
OLD_API: AttributeList getAttributes(LLVMContext &C, ID id)
NEW_API: AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)
GREP_PATTERNS: getAttributes, Intrinsic
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder added CreateExtractVector and CreateInsertVector methods
OLD_API: N/A
NEW_API: CallInst *CreateExtractVector(Type *DstType, Value *SrcVec, uint64_t Idx), CallInst *CreateInsertVector(Type *DstType, Value *SrcVec, Value *SubVec)
GREP_PATTERNS: CreateExtractVector, CreateInsertVector
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: InstVisitor removed visitMemSetInlineInst and visitMemCpyInlineInst
OLD_API: RetTy visitMemSetInlineInst(MemSetInlineInst &I), RetTy visitMemCpyInlineInst(MemCpyInlineInst &I)
NEW_API: N/A (inline variants removed)
GREP_PATTERNS: visitMemSetInlineInst, visitMemCpyInlineInst, MemSetInlineInst, MemCpyInlineInst
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicInst removed AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst classes
OLD_API: class AtomicMemIntrinsic, class AtomicMemSetInst, class AtomicMemTransferInst, class AtomicMemCpyInst, class AtomicMemMoveInst
NEW_API: N/A (classes removed; use MemIntrinsic with isAtomic() check)
GREP_PATTERNS: AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicInst removed MemSetInlineInst and MemCpyInlineInst classes
OLD_API: class MemSetInlineInst, class MemCpyInlineInst
NEW_API: N/A (inline variants removed; use MemSetInst/MemCpyInst with isForceInlined() check)
GREP_PATTERNS: MemSetInlineInst, MemCpyInlineInst
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: MemIntrinsic added isAtomic() and isForceInlined() methods
OLD_API: N/A
NEW_API: bool isAtomic() const, bool isForceInlined() const
GREP_PATTERNS: isAtomic, isForceInlined
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instruction added hasUBImplyingAttrs() method
OLD_API: N/A
NEW_API: bool hasUBImplyingAttrs() const LLVM_READONLY
GREP_PATTERNS: hasUBImplyingAttrs
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Type::isFirstClassType() changed from inline to declaration
OLD_API: bool isFirstClassType() const { ... }
NEW_API: bool isFirstClassType() const;
GREP_PATTERNS: isFirstClassType
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Module::dropTriviallyDeadConstantArrays() removed
OLD_API: void dropTriviallyDeadConstantArrays()
NEW_API: N/A (removed)
GREP_PATTERNS: dropTriviallyDeadConstantArrays
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new m_FMinimum/m_FMaximum variants
OLD_API: m_FMin, m_FMax
NEW_API: m_FMinNum, m_FMinimum, m_FMinimumNum, m_FMaxNum, m_FMaximum, m_FMaximumNum
GREP_PATTERNS: m_FMin, m_FMax, m_FMinNum, m_FMaxNum, m_FMinimum, m_FMaximum
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: RuntimeLibcalls added CTPOP intrinsic libcalls
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(CTPOP_I32, "__popcountsi2"), HANDLE_LIBCALL(CTPOP_I64, "__popcountdi2"), HANDLE_LIBCALL(CTPOP_I128, "__popcountti2")
GREP_PATTERNS: CTPOP_I32, CTPOP_I64, CTPOP_I128
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CrashRecoveryContext::RunSafelyOnNewStack() added RequestedStackSize parameter
OLD_API: bool RunSafelyOnNewStack(function_ref<void()>)
NEW_API: bool RunSafelyOnNewStack(function_ref<void()>, unsigned RequestedStackSize = 0)
GREP_PATTERNS: RunSafelyOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Error handling added reportFatalInternalError and reportFatalUsageError functions
OLD_API: N/A
NEW_API: [[noreturn]] void reportFatalInternalError(Error Err), [[noreturn]] void reportFatalUsageError(Error Err)
GREP_PATTERNS: reportFatalInternalError, reportFatalUsageError
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ErrorHandling added reportFatalInternalError and reportFatalUsageError overloads
OLD_API: N/A
NEW_API: [[noreturn]] void reportFatalInternalError(const char *reason), [[noreturn]] void reportFatalUsageError(const char *reason)
GREP_PATTERNS: reportFatalInternalError, reportFatalUsageError
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Caching::CachedFileStream added commit() method and changed destructor
OLD_API: virtual ~CachedFileStream() = default
NEW_API: virtual Error commit(), virtual ~CachedFileStream() with Committed flag
GREP_PATTERNS: CachedFileStream, commit
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CommandLine setDefault() implementation simplified
OLD_API: template setDefaultImpl() with enable_if for assignability
NEW_API: void setDefault() override { ... }
GREP_PATTERNS: setDefault, setDefaultImpl
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Compiler.h added LLVM_ABI_FRIEND macro
OLD_API: N/A
NEW_API: #define LLVM_ABI_FRIEND (conditional on LLVM_ABI)
GREP_PATTERNS: LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: InstructionCost::getValue() changed from optional to direct return
OLD_API: std::optional<CostType> getValue() const
NEW_API: CostType getValue() const
GREP_PATTERNS: getValue, InstructionCost
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: InterleavedRange new utility class added
OLD_API: N/A
NEW_API: template<typename Range> class InterleavedRange, interleaved() function
GREP_PATTERNS: InterleavedRange, interleaved
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ProgramStack new header with stack manipulation utilities
OLD_API: N/A
NEW_API: uintptr_t getStackPointer(), unsigned getDefaultStackSize(), void runOnNewStack(unsigned StackSize, function_ref<void()> Fn)
GREP_PATTERNS: ProgramStack, getStackPointer, getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: UnicodeCharRanges::contains() implementation changed
OLD_API: bool contains(uint32_t C) const { ... }
NEW_API: bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }
GREP_PATTERNS: UnicodeCharRanges, contains
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: YAMLTraits mapOptionalWithContext() return type changed to void
OLD_API: (implicit return type)
NEW_API: void mapOptionalWithContext(const char *Key, T &Val, Context &Ctx)
GREP_PATTERNS: mapOptionalWithContext
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: YAMLTraits yamlizeMappingEnumInput() return type changed to bool
OLD_API: (implicit return type)
NEW_API: bool yamlizeMappingEnumInput(IO &io, T &Val)
GREP_PATTERNS: yamlizeMappingEnumInput
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: thread.h now includes ErrorHandling.h
OLD_API: N/A
NEW_API: #include "llvm/Support/ErrorHandling.h"
GREP_PATTERNS: thread.h, ErrorHandling.h
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: AddressRanges changed from std::partition_point to llvm::partition_point
OLD_API: std::partition_point(Ranges.begin(), Ranges.end(), ...)
NEW_API: llvm::partition_point(Ranges, ...)
GREP_PATTERNS: partition_point, AddressRanges
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: ArrayRef added constructor from iterator_range
OLD_API: N/A
NEW_API: ArrayRef(const iterator_range<U *> &Range)
GREP_PATTERNS: ArrayRef, iterator_range
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Hashing added hash_combine_range template function
OLD_API: N/A
NEW_API: template<typename RangeT> hash_code hash_combine_range(RangeT &&R)
GREP_PATTERNS: hash_combine_range
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: MapVector added getArrayRef() method
OLD_API: N/A
NEW_API: ArrayRef<value_type> getArrayRef() const
GREP_PATTERNS: getArrayRef, MapVector
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Metadata HasDereference detection simplified
OLD_API: template struct HasDereference with SFINAE
NEW_API: using check_has_dereference = decltype(...), static constexpr bool HasDereference
GREP_PATTERNS: HasDereference, check_has_dereference
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: BranchProbability added normalizeProbabilities template function
OLD_API: N/A
NEW_API: template<class ProbabilityContainer> static void normalizeProbabilities(ProbabilityContainer &&R)
GREP_PATTERNS: normalizeProbabilities
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: ErrorOr compareThisIfSameType parameter names changed
OLD_API: static bool compareThisIfSameType(const T1 &a, const T2 &b)
NEW_API: static bool compareThisIfSameType(const T1 &, const T2 &)
GREP_PATTERNS: compareThisIfSameType
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: GenericLoopInfoImpl removed PreOrderWorklist member
OLD_API: SmallVector<LoopT *, 4> PreOrderLoops, PreOrderWorklist
NEW_API: SmallVector<LoopT *, 4> PreOrderLoops
GREP_PATTERNS: PreOrderWorklist
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: ValueMap added DMAtomT type alias for metadata atom mapping
OLD_API: N/A
NEW_API: using DMAtomT = SmallDenseMap<std::pair<Metadata *, uint64_t>, uint64_t>
GREP_PATTERNS: DMAtomT, ValueMap
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PassInstrumentation::isRequired() simplified
OLD_API: static std::enable_if_t<is_detected<has_required_t, PassT>::value, bool> isRequired(const PassT &Pass)
NEW_API: template<typename PassT> static bool isRequired(const PassT &Pass)
GREP_PATTERNS: isRequired, PassInstrumentation
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PassManagerInternal::passIsRequiredImpl() simplified
OLD_API: static std::enable_if_t<is_detected<has_required_t, T>::value, bool> passIsRequiredImpl()
NEW_API: template<typename T> static bool passIsRequiredImpl()
GREP_PATTERNS: passIsRequiredImpl
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVMContext added updateDILocationAtomGroupWaterline() and incNextDILocationAtomGroup()
OLD_API: N/A
NEW_API: void updateDILocationAtomGroupWaterline(uint64_t G), uint64_t incNextDILocationAtomGroup()
GREP_PATTERNS: updateDILocationAtomGroupWaterline, incNextDILocationAtomGroup
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex changed GlobalValue::getGUID() to getGUIDAssumingExternalLinkage()
OLD_API: GlobalValue::getGUID(ValueName)
NEW_API: GlobalValue::getGUIDAssumingExternalLinkage(ValueName)
GREP_PATTERNS: getGUID, getGUIDAssumingExternalLinkage, ModuleSummaryIndex
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: DataFlowFramework added equivalence class support for lattice anchors
OLD_API: DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>, DenseMapInfo<LatticeAnchor::ParentTy>>
NEW_API: DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>>, DenseMap<TypeID, llvm::EquivalenceClasses<LatticeAnchor>> equivalentAnchorMap
GREP_PATTERNS: equivalentAnchorMap, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: DataFlowFramework added initializeEquivalentLatticeAnchor() virtual method
OLD_API: N/A
NEW_API: virtual void initializeEquivalentLatticeAnchor(Operation *top)
GREP_PATTERNS: initializeEquivalentLatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: DenseAnalysis added buildOperationEquivalentLatticeAnchor() virtual method
OLD_API: N/A
NEW_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op)
GREP_PATTERNS: buildOperationEquivalentLatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: DenseAnalysis getLatticeFor() changed to virtual
OLD_API: const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)
NEW_API: virtual const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)
GREP_PATTERNS: getLatticeFor, DenseAnalysis
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: ArithToEmitC conversion interface registration added
OLD_API: N/A
NEW_API: void registerConvertArithToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertArithToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: ConvertToEmitC pass and interface headers added
OLD_API: N/A
NEW_API: ConvertToEmitCPass.h, ToEmitCInterface.h with ConvertToEmitCPatternInterface
GREP_PATTERNS: ConvertToEmitC, ToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: FuncToEmitC conversion signature changed
OLD_API: void populateFuncToEmitCPatterns(RewritePatternSet &patterns)
NEW_API: void populateFuncToEmitCPatterns(const TypeConverter &typeConverter, RewritePatternSet &patterns), void registerConvertFuncToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: populateFuncToEmitCPatterns, registerConvertFuncToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: MemRefToEmitC conversion interface registration added
OLD_API: N/A
NEW_API: void registerConvertMemRefToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertMemRefToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: SCFToEmitC conversion interface registration added
OLD_API: N/A
NEW_API: void registerConvertSCFToEmitCInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertSCFToEmitCInterface
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: MemRefToLLVM AllocLikeConversion header removed
OLD_API: #include "mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h"
NEW_API: N/A (header removed; use LLVMCommon/Pattern.h)
GREP_PATTERNS: AllocLikeConversion, AllocationOpLLVMLowering
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: LLVMCommon Pattern added decomposeValue and composeValue functions
OLD_API: N/A
NEW_API: SmallVector<Value> decomposeValue(OpBuilder &builder, Location loc, Value src, Type dstType), Value composeValue(OpBuilder &builder, Location loc, ValueRange src, Type dstType)
GREP_PATTERNS: decomposeValue, composeValue
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: VectorToLLVM ConvertVectorToLLVM added useVectorAlignment parameter
OLD_API: bool reassociateFPReductions = false, bool force32BitVectorIndices = false
NEW_API: bool reassociateFPReductions = false, bool force32BitVectorIndices = false, bool useVectorAlignment = false
GREP_PATTERNS: useVectorAlignment, ConvertVectorToLLVM
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: GPUToROCDL pass header now includes amdgpu Chipset
OLD_API: N/A
NEW_API: #include "mlir/Conversion/GPUToROCDL/GPUToROCDLPass.h" with amdgpu::Chipset
GREP_PATTERNS: GPUToROCDL, amdgpu::Chipset
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: AMDGPU DPPOp added Pure trait
OLD_API: def AMDGPU_DPPOp : AMDGPU_Op<"dpp", [SameTypeOperands, ...]>
NEW_API: def AMDGPU_DPPOp : AMDGPU_Op<"dpp", [Pure, SameTypeOperands, ...]>
GREP_PATTERNS: AMDGPU_DPPOp, Pure
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: AMDGPU added AnyIntegerOrFloat and AnyIntegerOrFloatOr1DVector type constraints
OLD_API: N/A
NEW_API: def AnyIntegerOrFloat, def AnyIntegerOrFloatOr1DVector
GREP_PATTERNS: AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: Affine Passes header added memref namespace forward declarations
OLD_API: N/A
NEW_API: namespace memref { class MemRefDialect; }
GREP_PATTERNS: MemRefDialect, Affine/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: Affine Utils added normalizeMemRef function
OLD_API: N/A
NEW_API: LogicalResult normalizeMemRef(memref::ReinterpretCastOp op)
GREP_PATTERNS: normalizeMemRef, ReinterpretCastOp
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arith
SUMMARY: ArithBuilder constructor signature changed
OLD_API: ArithBuilder(OpBuilder &b, Location loc)
NEW_API: ArithBuilder(OpBuilder &b, Location loc, arith::IntegerOverflowFlags ovf)
GREP_PATTERNS: ArithBuilder, IntegerOverflowFlags
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arith
SUMMARY: ArithIndexingBuilder added as subclass of ArithBuilder
OLD_API: N/A
NEW_API: struct ArithIndexingBuilder : public ArithBuilder
GREP_PATTERNS: ArithIndexingBuilder
---

CATEGORY: breaking
COMPONENT: mlir-dialect-async
SUMMARY: Async passes moved to .td file definitions
OLD_API: std::unique_ptr<Pass> createAsyncParallelForPass(bool asyncDispatch, ...)
NEW_API: def AsyncParallelForPass : Pass<"async-parallel-for", "ModuleOp">
GREP_PATTERNS: AsyncParallelForPass, Async/Passes.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-bufferization
SUMMARY: BufferizationTypeInterfaces added
OLD_API: N/A
NEW_API: BufferizationTypeInterfaces.h, BufferizationTypeInterfaces.td with IsTensorType and IsBufferType interfaces
GREP_PATTERNS: BufferizationTypeInterfaces, IsTensorType, IsBufferType
---

CATEGORY: breaking
COMPONENT: mlir-dialect-emitc
SUMMARY: EmitC.td removed Operation *def = operand.getDefiningOp() line
OLD_API: Operation *def = operand.getDefiningOp()
NEW_API: N/A (removed)
GREP_PATTERNS: EmitC.td, getDefiningOp
---

CATEGORY: breaking
COMPONENT: mlir-dialect-func
SUMMARY: OneToNFuncConversions header removed
OLD_API: #include "mlir/Dialect/Func/Transforms/OneToNFuncConversions.h"
NEW_API: N/A (header removed; use DialectConversion.h)
GREP_PATTERNS: OneToNFuncConversions
---

CATEGORY: breaking
COMPONENT: mlir-dialect-gpu
SUMMARY: GPU Transforms added subgroup patterns
OLD_API: N/A
NEW_API: void populateGpuSubgroupIdPatterns(RewritePatternSet &patterns), void populateGpuLowerSubgroupReduceToDPPPatterns(RewritePatternSet &patterns, unsigned subgroupSize, ...), void populateGpuLowerClusteredSubgroupReduceToDPPPatterns(RewritePatternSet &patterns, unsigned subgroupSize, amdgpu::Chipset chipset, ...)
GREP_PATTERNS: populateGpuSubgroupIdPatterns, populateGpuLowerSubgroupReduceToDPPPatterns
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR FunctionCallUtils signatures changed to require OpBuilder parameter
OLD_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(Operation *moduleOp)
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreateMallocFn, lookupOrCreateFreeFn
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR LLVMOps added GEP nowrap flags support
OLD_API: "ArrayRef<GEPArg>":$indices, CArg<"bool", "false">:$inbounds
NEW_API: "ArrayRef<GEPArg>":$indices, llvm::GEPNoWrapFlags::fromRaw(...), CArg<"bool", "false">:$inbounds
GREP_PATTERNS: GEPNoWrapFlags, inbounds
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR LLVMOps added successor operands support
OLD_API: N/A
NEW_API: CArg<"ArrayRef<ValueRange>", "{}">:$succOperands
GREP_PATTERNS: succOperands
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR LLVMOps added instrument_function_entry/exit attributes
OLD_API: N/A
NEW_API: OptionalAttr<StrAttr>:$instrument_function_entry, OptionalAttr<StrAttr>:$instrument_function_exit
GREP_PATTERNS: instrument_function_entry, instrument_function_exit
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR LLVMOps added uwtable_kind attribute
OLD_API: OptionalAttr<I32Attr>:$intel_reqd_sub_group_size
NEW_API: OptionalAttr<I32Attr>:$intel_reqd_sub_group_size, OptionalAttr<UWTableKindAttr>:$uwtable_kind
GREP_PATTERNS: uwtable_kind, UWTableKindAttr
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR LLVMAttrDefs added CGProfile and ProfileSummary module flags
OLD_API: N/A
NEW_API: ModuleFlagCGProfileEntry, ModuleFlagProfileSummary with detailed_summary
GREP_PATTERNS: ModuleFlagCGProfileEntry, ModuleFlagProfileSummary, getModuleFlagKeyCGProfileName, getModuleFlagKeyProfileSummaryName
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMIR LLVMDialect added module flag key accessors
OLD_API: N/A
NEW_API: static StringRef