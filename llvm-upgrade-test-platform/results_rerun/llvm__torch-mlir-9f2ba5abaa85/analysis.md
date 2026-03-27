# LLVM Changelog Analysis
**From:** 8885b5c06260
**To:** 72144d119a72

## Breaking Changes

- **[llvm-adt]** AddressRangesBase operator== signature simplified
  - Old: `bool operator==(const AddressRangesBase<T> &RHS) const`
  - New: `bool operator==(const AddressRangesBase &RHS) const`
  - Grep patterns: operator==, AddressRangesBase
- **[llvm-adt]** AddressRangesBase uses ADL for upper_bound
  - Old: `llvm::upper_bound(Ranges, Range)`
  - New: `upper_bound(Ranges, Range)`
  - Grep patterns: upper_bound, AddressRangesBase
- **[llvm-adt]** AddressRange conversion operator made explicit
  - Old: `operator AddressRange() const`
  - New: `explicit operator AddressRange() const`
  - Grep patterns: operator AddressRange
- **[llvm-adt]** DenseSet adds from_range_t constructor and insert_range method
  - Old: `DenseSet(iterator, iterator)`
  - New: `DenseSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)`
  - Grep patterns: from_range_t, insert_range, DenseSet
- **[llvm-adt]** EquivalenceClasses refactored to use DenseMap instead of std::set
  - Old: `template <class ElemTy, class Compare = std::less<ElemTy>> class EquivalenceClasses`
  - New: `template <class ElemTy> class EquivalenceClasses with DenseMap<ElemTy, ECValue *> TheMapping`
  - Grep patterns: EquivalenceClasses, ECValueComparator, TheMapping
- **[llvm-adt]** EquivalenceClasses iterator type changed from map iterator to SmallVector iterator
  - Old: `using iterator = std::set<...>::const_iterator`
  - New: `using iterator = typename SmallVector<const ECValue *>::const_iterator`
  - Grep patterns: EquivalenceClasses, iterator, Members
- **[llvm-adt]** EquivalenceClasses member_begin signature changed
  - Old: `member_iterator member_begin(iterator I) const`
  - New: `member_iterator member_begin(const ECValue &ECV) const`
  - Grep patterns: member_begin, EquivalenceClasses
- **[llvm-adt]** EquivalenceClasses insert() return type changed
  - Old: `iterator insert(const ElemTy &Data)`
  - New: `const ECValue &insert(const ElemTy &Data)`
  - Grep patterns: insert, EquivalenceClasses
- **[llvm-adt]** EquivalenceClasses findLeader() signature changed
  - Old: `member_iterator findLeader(iterator I) const`
  - New: `member_iterator findLeader(const ECValue &ECV) const`
  - Grep patterns: findLeader, EquivalenceClasses
- **[llvm-adt]** STLExtras uses ADL for range iteration
  - Old: `std::begin(std::forward<RangeT>(Range))`
  - New: `adl_begin(Range)`
  - Grep patterns: adl_begin, adl_end, STLExtras
- **[llvm-adt]** SetVector adds from_range_t constructor and insert_range method
  - Old: `SetVector(iterator, iterator)`
  - New: `SetVector(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)`
  - Grep patterns: from_range_t, insert_range, SetVector
- **[llvm-adt]** SmallPtrSet adds from_range_t constructor and insert_range method
  - Old: `SmallPtrSet(iterator, iterator)`
  - New: `SmallPtrSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)`
  - Grep patterns: from_range_t, insert_range, SmallPtrSet
- **[llvm-adt]** SmallSet replaces iterator_range constructor with from_range_t
  - Old: `explicit SmallSet(const iterator_range<RangeT> &R)`
  - New: `SmallSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)`
  - Grep patterns: from_range_t, insert_range, SmallSet
- **[llvm-adt]** StringSet replaces generic constructor with from_range_t
  - Old: `template <typename Container> explicit StringSet(Container &&C)`
  - New: `template <typename Range> StringSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)`
  - Grep patterns: from_range_t, insert_range, StringSet
- **[llvm-adt]** ilist_node isSentinel() method now conditionally enabled
  - Old: `bool isSentinel() const`
  - New: `std::enable_if_t<T::is_sentinel_tracking_explicit, bool> isSentinel() const`
  - Grep patterns: isSentinel, ilist_node
- **[llvm-ir]** Constants element accessor methods change parameter type from unsigned to uint64_t
  - Old: `uint64_t getElementAsInteger(unsigned i) const`
  - New: `uint64_t getElementAsInteger(uint64_t i) const`
  - Grep patterns: getElementAsInteger, getElementAsAPInt, getElementAsAPFloat, getElementAsFloat, getElementAsDouble, getElementAsConstant, getNumElements, getElementPointer
- **[llvm-ir]** Constants getNumElements() return type changed to uint64_t
  - Old: `unsigned getNumElements() const`
  - New: `uint64_t getNumElements() const`
  - Grep patterns: getNumElements, Constants
- **[llvm-ir]** DiagnosticInfo remark methods return decltype(auto)
  - Old: `StringRef (return type)`
  - New: `decltype(auto) (return type)`
  - Grep patterns: DiagnosticInfo, decltype, remark
- **[llvm-ir]** FMF FastMathFlags constructor initializes Flags member
  - Old: `FastMathFlags(unsigned F) { }`
  - New: `FastMathFlags(unsigned F) : Flags(F) {}`
  - Grep patterns: FastMathFlags
- **[llvm-ir]** FMF all() and set() methods use AllFlagsMask
  - Old: `bool all() const { return Flags == ~0U; }`
  - New: `bool all() const { return Flags == AllFlagsMask; }`
  - Grep patterns: AllFlagsMask, FastMathFlags
- **[llvm-ir]** Instructions defaultDestUndefined() renamed to defaultDestUnreachable()
  - Old: `bool defaultDestUndefined() const`
  - New: `bool defaultDestUnreachable() const`
  - Grep patterns: defaultDestUndefined, defaultDestUnreachable
- **[llvm-ir]** IntrinsicsAMDGPU refactors AMDGPURawPtrBufferLoadLDS
  - Old: `class AMDGPURawPtrBufferLoadLDS : Intrinsic <`
  - New: `class AMDGPURawPtrBufferLoadLDS : (multiline format)`
  - Grep patterns: AMDGPURawPtrBufferLoadLDS, IntrinsicsAMDGPU
- **[llvm-ir]** IntrinsicsNVVM NVVM_LDMATRIX_SUPPORTED adds trans parameter
  - Old: `class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag>`
  - New: `class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag, bit trans>`
  - Grep patterns: NVVM_LDMATRIX_SUPPORTED, IntrinsicsNVVM
- **[llvm-ir]** ModuleSummaryIndex CfiFunctionIndex refactored
  - Old: `class GUIDIterator with std::set<std::string>::const_iterator`
  - New: `DenseMap<GlobalValue::GUID, std::set<std::string>> Index with GUIDIterator using IndexIterator`
  - Grep patterns: CfiFunctionIndex, GUIDIterator
- **[llvm-ir]** ModuleSummaryIndex CfiFunctionIndex getHashValue uses hash_value
  - Old: `static unsigned getHashValue(ValueInfo I) { return (uintptr_t)I.getRef(); }`
  - New: `static unsigned getHashValue(ValueInfo I) { return hash_value(I.getRef()); }`
  - Grep patterns: getHashValue, ValueInfo, ModuleSummaryIndex
- **[llvm-ir]** PatternMatch refactors m_ImmConstant matchers
  - Old: `inline match_combine_and<class_match<Constant>, ...> m_ImmConstant()`
  - New: `struct immconstant_ty, match_immconstant_ty, bind_immconstant_ty with template methods`
  - Grep patterns: m_ImmConstant, immconstant_ty, PatternMatch
- **[llvm-support]** Compiler.h LLVM_DUMP_METHOD macro reformatted
  - Old: `#define LLVM_DUMP_METHOD LLVM_ATTRIBUTE_NOINLINE LLVM_ATTRIBUTE_USED`
  - New: `#define LLVM_DUMP_METHOD (multiline with backslash continuation)`
  - Grep patterns: LLVM_DUMP_METHOD, Compiler.h
- **[llvm-support]** LockFileManager refactored to inherit from AdvisoryLock
  - Old: `class LockFileManager with LockFileState enum and getState() method`
  - New: `class LockFileManager : public AdvisoryLock with tryLock() and unsafeMaybeUnlock() overrides`
  - Grep patterns: LockFileManager, AdvisoryLock, tryLock
- **[llvm-support]** LockFileManager readLockFile() return type changed
  - Old: `static std::optional<std::pair<std::string, int>> readLockFile(StringRef LockFileName)`
  - New: `static std::optional<OwnedByAnother> readLockFile(StringRef LockFileName)`
  - Grep patterns: readLockFile, LockFileManager, OwnedByAnother
- **[llvm-support]** LockFileManager removes getState() and operator LockFileState()
  - Old: `LockFileState getState() const and operator LockFileState() const`
  - New: `(removed in favor of AdvisoryLock interface)`
  - Grep patterns: getState, LockFileManager
- **[llvm-support]** LockFileManager removes waitForUnlock() method
  - Old: `WaitForUnlockResult waitForUnlock(const unsigned MaxSeconds = 90)`
  - New: `(moved to AdvisoryLock base class)`
  - Grep patterns: waitForUnlock, LockFileManager
- **[mlir-conversion]** LLVMCommon Pattern removes SplitMatchAndRewrite typedef
  - Old: `using SplitMatchAndRewrite = detail::ConversionSplitMatchAndRewriteImpl<...>`
  - New: `(removed, use base class pattern)`
  - Grep patterns: SplitMatchAndRewrite, LLVMCommon
- **[mlir-affine]** AffineUtils normalizeMemRef() parameter changed from pointer to value
  - Old: `LogicalResult normalizeMemRef(AllocLikeOp *op)`
  - New: `LogicalResult normalizeMemRef(AllocLikeOp op)`
  - Grep patterns: normalizeMemRef, AffineUtils
- **[mlir-bufferization]** BufferizableOpInterface removes enforceAliasingInvariants field
  - Old: `bool enforceAliasingInvariants = true`
  - New: `(removed)`
  - Grep patterns: enforceAliasingInvariants, BufferizableOpInterface
- **[mlir-bufferization]** OneShotAnalysis removes ValueComparator struct
  - Old: `struct ValueComparator with operator()`
  - New: `(removed, use EquivalenceClasses directly)`
  - Grep patterns: ValueComparator, OneShotAnalysis
- **[mlir-bufferization]** OneShotAnalysis EquivalenceClassRangeType simplified
  - Old: `using EquivalenceClassRangeType = llvm::iterator_range<...>`
  - New: `using EquivalenceClassRangeType = (simplified, uses EquivalenceClasses iterator)`
  - Grep patterns: EquivalenceClassRangeType, OneShotAnalysis

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: AddressRangesBase operator== signature simplified
OLD_API: bool operator==(const AddressRangesBase<T> &RHS) const
NEW_API: bool operator==(const AddressRangesBase &RHS) const
GREP_PATTERNS: operator==, AddressRangesBase
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: AddressRangesBase uses ADL for upper_bound
OLD_API: llvm::upper_bound(Ranges, Range)
NEW_API: upper_bound(Ranges, Range)
GREP_PATTERNS: upper_bound, AddressRangesBase
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: AddressRange conversion operator made explicit
OLD_API: operator AddressRange() const
NEW_API: explicit operator AddressRange() const
GREP_PATTERNS: operator AddressRange
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap includes ADL header
OLD_API: (no explicit include)
NEW_API: #include "llvm/ADT/ADL.h"
GREP_PATTERNS: DenseMap, ADL.h
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap adds insert_range template method
OLD_API: (no insert_range method)
NEW_API: template <typename Range> void insert_range(Range &&R)
GREP_PATTERNS: insert_range, DenseMap
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseSet includes ADL and STLForwardCompat headers
OLD_API: (no explicit includes)
NEW_API: #include "llvm/ADT/ADL.h" and #include "llvm/ADT/STLForwardCompat.h"
GREP_PATTERNS: DenseSet, ADL.h, STLForwardCompat.h
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseSet adds from_range_t constructor and insert_range method
OLD_API: DenseSet(iterator, iterator)
NEW_API: DenseSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)
GREP_PATTERNS: from_range_t, insert_range, DenseSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses refactored to use DenseMap instead of std::set
OLD_API: template <class ElemTy, class Compare = std::less<ElemTy>> class EquivalenceClasses
NEW_API: template <class ElemTy> class EquivalenceClasses with DenseMap<ElemTy, ECValue *> TheMapping
GREP_PATTERNS: EquivalenceClasses, ECValueComparator, TheMapping
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses iterator type changed from map iterator to SmallVector iterator
OLD_API: using iterator = std::set<...>::const_iterator
NEW_API: using iterator = typename SmallVector<const ECValue *>::const_iterator
GREP_PATTERNS: EquivalenceClasses, iterator, Members
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses member_begin signature changed
OLD_API: member_iterator member_begin(iterator I) const
NEW_API: member_iterator member_begin(const ECValue &ECV) const
GREP_PATTERNS: member_begin, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses adds members() range method
OLD_API: (no members() method)
NEW_API: iterator_range<member_iterator> members(const ECValue &ECV) const and members(const ElemTy &V) const
GREP_PATTERNS: members, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses adds contains() method
OLD_API: (no contains() method)
NEW_API: bool contains(const ElemTy &V) const
GREP_PATTERNS: contains, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses insert() return type changed
OLD_API: iterator insert(const ElemTy &Data)
NEW_API: const ECValue &insert(const ElemTy &Data)
GREP_PATTERNS: insert, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses adds erase() method
OLD_API: (no erase() method)
NEW_API: bool erase(const ElemTy &V)
GREP_PATTERNS: erase, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses findLeader() signature changed
OLD_API: member_iterator findLeader(iterator I) const
NEW_API: member_iterator findLeader(const ECValue &ECV) const
GREP_PATTERNS: findLeader, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses unionSets() uses new insert/findLeader signatures
OLD_API: unionSets(iterator, iterator)
NEW_API: unionSets uses const ECValue &V1I = insert(V1), &V2I = insert(V2)
GREP_PATTERNS: unionSets, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: GenericUniformityImpl adds temporal divergence tracking
OLD_API: (no temporal divergence support)
NEW_API: TemporalDivergenceTuple, TemporalDivergenceList, recordTemporalDivergence()
GREP_PATTERNS: TemporalDivergence, GenericUniformityImpl
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: STLExtras uses ADL for range iteration
OLD_API: std::begin(std::forward<RangeT>(Range))
NEW_API: adl_begin(Range)
GREP_PATTERNS: adl_begin, adl_end, STLExtras
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: STLForwardCompat adds from_range_t tag
OLD_API: (no from_range_t)
NEW_API: struct from_range_t with inline constexpr from_range
GREP_PATTERNS: from_range_t, STLForwardCompat
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SetVector includes ADL and STLForwardCompat
OLD_API: (no explicit includes)
NEW_API: #include "llvm/ADT/ADL.h" and #include "llvm/ADT/STLForwardCompat.h"
GREP_PATTERNS: SetVector, ADL.h, STLForwardCompat.h
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SetVector adds from_range_t constructor and insert_range method
OLD_API: SetVector(iterator, iterator)
NEW_API: SetVector(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)
GREP_PATTERNS: from_range_t, insert_range, SetVector
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallPtrSet includes ADL and STLForwardCompat
OLD_API: (no explicit includes)
NEW_API: #include "llvm/ADT/ADL.h" and #include "llvm/ADT/STLForwardCompat.h"
GREP_PATTERNS: SmallPtrSet, ADL.h, STLForwardCompat.h
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallPtrSet adds from_range_t constructor and insert_range method
OLD_API: SmallPtrSet(iterator, iterator)
NEW_API: SmallPtrSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)
GREP_PATTERNS: from_range_t, insert_range, SmallPtrSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallSet replaces iterator_range constructor with from_range_t
OLD_API: explicit SmallSet(const iterator_range<RangeT> &R)
NEW_API: SmallSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)
GREP_PATTERNS: from_range_t, insert_range, SmallSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringSet replaces generic constructor with from_range_t
OLD_API: template <typename Container> explicit StringSet(Container &&C)
NEW_API: template <typename Range> StringSet(llvm::from_range_t, Range &&R) and template <typename Range> void insert_range(Range &&R)
GREP_PATTERNS: from_range_t, insert_range, StringSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: ilist_node isSentinel() method now conditionally enabled
OLD_API: bool isSentinel() const
NEW_API: std::enable_if_t<T::is_sentinel_tracking_explicit, bool> isSentinel() const
GREP_PATTERNS: isSentinel, ilist_node
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes adds getNoFPClass() method
OLD_API: (no getNoFPClass method)
NEW_API: FPClassTest getNoFPClass() const
GREP_PATTERNS: getNoFPClass, Attributes
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: CallingConv adds isCallableCC() function
OLD_API: (no isCallableCC function)
NEW_API: constexpr bool isCallableCC(CallingConv::ID CC)
GREP_PATTERNS: isCallableCC, CallingConv
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: CmpPredicate adds dropSameSign() method
OLD_API: (no dropSameSign method)
NEW_API: CmpInst::Predicate dropSameSign() const
GREP_PATTERNS: dropSameSign, CmpPredicate
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants element accessor methods change parameter type from unsigned to uint64_t
OLD_API: uint64_t getElementAsInteger(unsigned i) const
NEW_API: uint64_t getElementAsInteger(uint64_t i) const
GREP_PATTERNS: getElementAsInteger, getElementAsAPInt, getElementAsAPFloat, getElementAsFloat, getElementAsDouble, getElementAsConstant, getNumElements, getElementPointer
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants getNumElements() return type changed to uint64_t
OLD_API: unsigned getNumElements() const
NEW_API: uint64_t getNumElements() const
GREP_PATTERNS: getNumElements, Constants
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DIBuilder adds fixed-point type creation methods
OLD_API: (no fixed-point type methods)
NEW_API: DIFixedPointType *createBinaryFixedPointType(...), createDecimalFixedPointType(...), createRationalFixedPointType(...)
GREP_PATTERNS: createBinaryFixedPointType, createDecimalFixedPointType, createRationalFixedPointType, DIBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugInfoMetadata adds DIFixedPointType class
OLD_API: (no DIFixedPointType)
NEW_API: class DIFixedPointType : public DIBasicType with Kind, Factor, Numerator, Denominator fields
GREP_PATTERNS: DIFixedPointType, DebugInfoMetadata
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugInfoMetadata DIFixedPointType enum FixedPointKind
OLD_API: (no FixedPointKind enum)
NEW_API: enum FixedPointKind { FixedPointBinary, FixedPointDecimal, FixedPointRational }
GREP_PATTERNS: FixedPointKind, DIFixedPointType
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DiagnosticInfo remark methods return decltype(auto)
OLD_API: StringRef (return type)
NEW_API: decltype(auto) (return type)
GREP_PATTERNS: DiagnosticInfo, decltype, remark
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: FMF FastMathFlags constructor initializes Flags member
OLD_API: FastMathFlags(unsigned F) { }
NEW_API: FastMathFlags(unsigned F) : Flags(F) {}
GREP_PATTERNS: FastMathFlags, Flags
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: FMF adds AllFlagsMask constant
OLD_API: (no AllFlagsMask)
NEW_API: constexpr static unsigned AllFlagsMask = FlagEnd - 1
GREP_PATTERNS: AllFlagsMask, FastMathFlags
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: FMF all() and set() methods use AllFlagsMask
OLD_API: bool all() const { return Flags == ~0U; }
NEW_API: bool all() const { return Flags == AllFlagsMask; }
GREP_PATTERNS: all, set, AllFlagsMask, FastMathFlags
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalVariable adds clearCodeModel() method
OLD_API: (no clearCodeModel method)
NEW_API: void clearCodeModel()
GREP_PATTERNS: clearCodeModel, GlobalVariable
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreateIntrinsic overload
OLD_API: (no CreateIntrinsic with Intrinsic::ID)
NEW_API: CallInst *CreateIntrinsic(Intrinsic::ID ID, ArrayRef<Value *> Args, ...)
GREP_PATTERNS: CreateIntrinsic, IRBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreateFMA method
OLD_API: (no CreateFMA method)
NEW_API: Value *CreateFMA(Value *Factor1, Value *Factor2, Value *Summand, ...)
GREP_PATTERNS: CreateFMA, IRBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreateAggregateCast method
OLD_API: (no CreateAggregateCast method)
NEW_API: Value *CreateAggregateCast(Value *V, Type *DestTy)
GREP_PATTERNS: CreateAggregateCast, IRBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instructions defaultDestUndefined() renamed to defaultDestUnreachable()
OLD_API: bool defaultDestUndefined() const
NEW_API: bool defaultDestUnreachable() const
GREP_PATTERNS: defaultDestUndefined, defaultDestUnreachable
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instructions adds shouldLowerToTrap() method
OLD_API: (no shouldLowerToTrap method)
NEW_API: bool shouldLowerToTrap(bool TrapUnreachable, bool NoTrapAfterNoreturn) const
GREP_PATTERNS: shouldLowerToTrap, Instructions
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Intrinsics adds getFnAttributes() function
OLD_API: (no getFnAttributes function)
NEW_API: AttributeSet getFnAttributes(LLVMContext &C, ID id)
GREP_PATTERNS: getFnAttributes, Intrinsics
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsAArch64 adds SME outer product quarter tile classes
OLD_API: (no SME_OuterProduct_QuarterTile classes)
NEW_API: class SME_OuterProduct_QuarterTile_Single_Single, SME_OuterProduct_QuarterTile_Single_Multi, SME_OuterProduct_QuarterTile_Multi_Multi
GREP_PATTERNS: SME_OuterProduct_QuarterTile, IntrinsicsAArch64
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsAMDGPU refactors AMDGPURawPtrBufferLoadLDS
OLD_API: class AMDGPURawPtrBufferLoadLDS : Intrinsic <
NEW_API: class AMDGPURawPtrBufferLoadLDS : (multiline format)
GREP_PATTERNS: AMDGPURawPtrBufferLoadLDS, IntrinsicsAMDGPU
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsAMDGPU adds IntDSBVHStackRtn class
OLD_API: (no IntDSBVHStackRtn)
NEW_API: class IntDSBVHStackRtn<LLVMType vdst, LLVMType data1>
GREP_PATTERNS: IntDSBVHStackRtn, IntrinsicsAMDGPU
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsNVVM NVVM_LDMATRIX_SUPPORTED adds trans parameter
OLD_API: class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag>
NEW_API: class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag, bit trans>
GREP_PATTERNS: NVVM_LDMATRIX_SUPPORTED, IntrinsicsNVVM
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsPowerPC adds PowerPC_MMA_DMR_PP_Intrinsic multiclass
OLD_API: (no PowerPC_MMA_DMR_PP_Intrinsic)
NEW_API: multiclass PowerPC_MMA_DMR_PP_Intrinsic<list<LLVMType> args>
GREP_PATTERNS: PowerPC_MMA_DMR_PP_Intrinsic, IntrinsicsPowerPC
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Metadata.def adds DIFixedPointType handle
OLD_API: (no DIFixedPointType handle)
NEW_API: HANDLE_SPECIALIZED_MDNODE_LEAF_UNIQUABLE(DIFixedPointType)
GREP_PATTERNS: DIFixedPointType, Metadata.def
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex CfiFunctionIndex refactored
OLD_API: class GUIDIterator with std::set<std::string>::const_iterator
NEW_API: DenseMap<GlobalValue::GUID, std::set<std::string>> Index with GUIDIterator using IndexIterator
GREP_PATTERNS: CfiFunctionIndex, GUIDIterator, Index
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex CfiFunctionIndex getHashValue uses hash_value
OLD_API: static unsigned getHashValue(ValueInfo I) { return (uintptr_t)I.getRef(); }
NEW_API: static unsigned getHashValue(ValueInfo I) { return hash_value(I.getRef()); }
GREP_PATTERNS: getHashValue, ValueInfo, ModuleSummaryIndex
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex CfiFunctionIndex adds forGuid() method
OLD_API: (no forGuid method)
NEW_API: iterator_range<NestedIterator> forGuid(GlobalValue::GUID GUID) const
GREP_PATTERNS: forGuid, CfiFunctionIndex
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PassTimingInfo adds group name and description constants
OLD_API: (no PassGroupName, AnalysisGroupName constants)
NEW_API: static constexpr StringRef PassGroupName, AnalysisGroupName, PassGroupDesc, AnalysisGroupDesc
GREP_PATTERNS: PassGroupName, AnalysisGroupName, PassTimingInfo
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PatternMatch refactors m_ImmConstant matchers
OLD_API: inline match_combine_and<class_match<Constant>, ...> m_ImmConstant()
NEW_API: struct immconstant_ty, match_immconstant_ty, bind_immconstant_ty with template methods
GREP_PATTERNS: m_ImmConstant, immconstant_ty, PatternMatch
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AdvisoryLock header added with new interface
OLD_API: (no AdvisoryLock.h)
NEW_API: class AdvisoryLock with tryLock(), waitForUnlock(), unsafeMaybeUnlock() virtual methods
GREP_PATTERNS: AdvisoryLock, tryLock, waitForUnlock
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Compiler.h adds LLVM_ATTRIBUTE_RETAIN macro
OLD_API: (no LLVM_ATTRIBUTE_RETAIN)
NEW_API: #define LLVM_ATTRIBUTE_RETAIN __attribute__((__retain__))
GREP_PATTERNS: LLVM_ATTRIBUTE_RETAIN, Compiler.h
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Compiler.h LLVM_DUMP_METHOD macro reformatted
OLD_API: #define LLVM_DUMP_METHOD LLVM_ATTRIBUTE_NOINLINE LLVM_ATTRIBUTE_USED
NEW_API: #define LLVM_DUMP_METHOD (multiline with backslash continuation)
GREP_PATTERNS: LLVM_DUMP_METHOD, Compiler.h
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ELFAttrParserExtended adds virtual destructor
OLD_API: (no explicit destructor)
NEW_API: virtual ~ELFExtendedAttrParser() { static_cast<void>(!Cursor.takeError()); }
GREP_PATTERNS: ELFExtendedAttrParser, ELFAttrParserExtended
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: JSON adds print() and dump() methods
OLD_API: (no print or dump methods)
NEW_API: void print(llvm::raw_ostream &OS) const and LLVM_DUMP_METHOD void dump() const
GREP_PATTERNS: print, dump, JSON
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: KnownFPClass header added with new struct
OLD_API: (no KnownFPClass.h)
NEW_API: struct KnownFPClass with FPClassTest KnownFPClasses and std::optional<bool> SignBit
GREP_PATTERNS: KnownFPClass, isKnownNever, isKnownAlways
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager refactored to inherit from AdvisoryLock
OLD_API: class LockFileManager with LockFileState enum and getState() method
NEW_API: class LockFileManager : public AdvisoryLock with tryLock() and unsafeMaybeUnlock() overrides
GREP_PATTERNS: LockFileManager, AdvisoryLock, tryLock
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager readLockFile() return type changed
OLD_API: static std::optional<std::pair<std::string, int>> readLockFile(StringRef LockFileName)
NEW_API: static std::optional<OwnedByAnother> readLockFile(StringRef LockFileName)
GREP_PATTERNS: readLockFile, LockFileManager, OwnedByAnother
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager removes getState() and operator LockFileState()
OLD_API: LockFileState getState() const and operator LockFileState() const
NEW_API: (removed in favor of AdvisoryLock interface)
GREP_PATTERNS: getState, LockFileManager
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager removes waitForUnlock() method
OLD_API: WaitForUnlockResult waitForUnlock(const unsigned MaxSeconds = 90)
NEW_API: (moved to AdvisoryLock base class)
GREP_PATTERNS: waitForUnlock, LockFileManager
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: MathExtras adds AbsoluteValue() template function
OLD_API: (no AbsoluteValue function)
NEW_API: template <typename T, typename U = std::make_unsigned_t<T>> constexpr U AbsoluteValue(T X)
GREP_PATTERNS: AbsoluteValue, MathExtras
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ModRef adds argumentOrErrnoMemOnly() function
OLD_API: (no argumentOrErrnoMemOnly function)
NEW_API: static MemoryEffectsBase argumentOrErrnoMemOnly(ModRefInfo ArgMR = ModRefInfo::ModRef, ...)
GREP_PATTERNS: argumentOrErrnoMemOnly, ModRef
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ModRef adds capturesAnyProvenance() function
OLD_API: (no capturesAnyProvenance function)
NEW_API: inline bool capturesAnyProvenance(CaptureComponents CC)
GREP_PATTERNS: capturesAnyProvenance, ModRef
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Mustache header added with new template engine
OLD_API: (no Mustache.h)
NEW_API: class Template with render(), registerPartial(), registerLambda() methods
GREP_PATTERNS: Mustache, Template, render
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Timer adds getNamedTimerGroup() static method
OLD_API: (no getNamedTimerGroup method)
NEW_API: static TimerGroup &getNamedTimerGroup(StringRef GroupName, StringRef GroupDescription)
GREP_PATTERNS: getNamedTimerGroup, Timer
---

---
CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: IntegerRangeAnalysis adds maybeReplaceWithConstant() function
OLD_API: (no maybeReplaceWithConstant function)
NEW_API: LogicalResult maybeReplaceWithConstant(DataFlowSolver &solver, RewriterBase &rewriter, Value value)
GREP_PATTERNS: maybeReplaceWithConstant, IntegerRangeAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: LLVMCommon Pattern removes SplitMatchAndRewrite typedef
OLD_API: using SplitMatchAndRewrite = detail::ConversionSplitMatchAndRewriteImpl<...>
NEW_API: (removed, use base class pattern)
GREP_PATTERNS: SplitMatchAndRewrite, LLVMCommon
---

---
CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: AMDGPU dialect adds transfer read to load pass
OLD_API: (no AmdgpuTransferReadToLoadPass)
NEW_API: def AmdgpuTransferReadToLoadPass : Pass<"amdgpu-transfer-read-to-load">
GREP_PATTERNS: AmdgpuTransferReadToLoadPass, amdgpu-transfer-read-to-load
---

---
CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: AMDGPU adds populateAmdgpuTransferReadToLoadPatterns() function
OLD_API: (no populateAmdgpuTransferReadToLoadPatterns function)
NEW_API: void populateAmdgpuTransferReadToLoadPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateAmdgpuTransferReadToLoadPatterns, AMDGPU
---

---
CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: AffineOps adds computeProduct() function
OLD_API: (no computeProduct function)
NEW_API: OpFoldResult computeProduct(Location loc, OpBuilder &builder, ArrayRef<OpFoldResult> terms)
GREP_PATTERNS: computeProduct, AffineOps
---

---
CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: AffineUtils normalizeMemRef() parameter changed from pointer to value
OLD_API: LogicalResult normalizeMemRef(AllocLikeOp *op)
NEW_API: LogicalResult normalizeMemRef(AllocLikeOp op)
GREP_PATTERNS: normalizeMemRef, AffineUtils
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: BufferizableOpInterface removes enforceAliasingInvariants field
OLD_API: bool enforceAliasingInvariants = true
NEW_API: (removed)
GREP_PATTERNS: enforceAliasingInvariants, BufferizableOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: OneShotAnalysis removes ValueComparator struct
OLD_API: struct ValueComparator with operator()
NEW_API: (removed, use EquivalenceClasses directly)
GREP_PATTERNS: ValueComparator, OneShotAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: OneShotAnalysis EquivalenceClassRangeType simplified
OLD_API: using EquivalenceClassRangeType = llvm::iterator_range<...>
NEW_API: using EquivalenceClassRangeType = (simplified, uses EquivalenceClasses iterator)
GREP_PATTERNS: EquivalenceClassRangeType, OneShotAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Passes.h includes BufferizableOpInterface
OLD_API: (no explicit include)
NEW_API: #include "mlir/Dialect/Bufferization/IR/BufferizableOpInterface.h"
GREP_PATTERNS: BufferizableOpInterface, Passes.h
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Passes.td adds layout map options
OLD_API: (no layout map options)
NEW_API: clEnumValN(LayoutMapOption::InferLayoutMap, ...), IdentityLayoutMap, FullyDynamicLayoutMap
GREP_PATTERNS: LayoutMapOption, InferLayoutMap, Passes.td
---

---
CATEGORY: breaking
COMPONENT: mlir-dlti
SUMMARY: DLTIAttrs adds getDefaultMemorySpaceIdentifier() method
OLD_API: (no getDefaultMemorySpaceIdentifier method)
NEW_API: StringAttr getDefaultMemorySpaceIdentifier(MLIRContext *context) const
GREP_PATTERNS: getDefaultMemorySpaceIdentifier, DLTIAttrs
---

---
CATEGORY: breaking
COMPONENT: mlir-dlti
SUMMARY: DLTIBase adds constexpr StringLiteral
OLD_API: (no constexpr StringLiteral)
NEW_API: constexpr const static ::llvm::StringLiteral