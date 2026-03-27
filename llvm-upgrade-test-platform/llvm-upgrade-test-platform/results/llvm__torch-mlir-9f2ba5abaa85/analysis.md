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
  - Grep patterns: operator AddressRange, explicit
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
- **[llvm-adt]** EquivalenceClasses insert returns const ECValue reference instead of iterator
  - Old: `iterator insert(const ElemTy &Data)`
  - New: `const ECValue &insert(const ElemTy &Data)`
  - Grep patterns: insert, EquivalenceClasses, ECValue
- **[llvm-adt]** EquivalenceClasses findLeader signature changed
  - Old: `member_iterator findLeader(iterator I) const`
  - New: `member_iterator findLeader(const ECValue &ECV) const`
  - Grep patterns: findLeader, EquivalenceClasses
- **[llvm-adt]** EquivalenceClasses unionSets uses ECValue references
  - Old: `unionSets(iterator I1, iterator I2)`
  - New: `unionSets uses const ECValue &V1I and const ECValue &V2I from insert()`
  - Grep patterns: unionSets, EquivalenceClasses, ECValue
- **[llvm-adt]** STLExtras uses ADL for range iteration
  - Old: `std::begin(std::forward<RangeT>(Range))`
  - New: `adl_begin(Range)`
  - Grep patterns: adl_begin, adl_end, STLExtras
- **[llvm-adt]** STLExtras concat_iterator uses ADL
  - Old: `std::begin(Ranges), std::end(Ranges)`
  - New: `adl_begin(Ranges), adl_end(Ranges)`
  - Grep patterns: concat_iterator, adl_begin, adl_end
- **[llvm-adt]** SetVector adds from_range_t constructor and insert_range method
  - Old: `SetVector(iterator, iterator)`
  - New: `SetVector(llvm::from_range_t, Range &&R) and insert_range`
  - Grep patterns: from_range_t, insert_range, SetVector
- **[llvm-adt]** SmallPtrSet adds from_range_t constructor and insert_range method
  - Old: `SmallPtrSet(iterator, iterator)`
  - New: `SmallPtrSet(llvm::from_range_t, Range &&R) and insert_range`
  - Grep patterns: from_range_t, insert_range, SmallPtrSet
- **[llvm-adt]** SmallSet replaces iterator_range constructor with from_range_t
  - Old: `explicit SmallSet(const iterator_range<RangeT> &R)`
  - New: `SmallSet(llvm::from_range_t, Range &&R) and insert_range`
  - Grep patterns: from_range_t, insert_range, SmallSet
- **[llvm-adt]** StringSet replaces template constructor with from_range_t
  - Old: `template <typename Container> explicit StringSet(Container &&C)`
  - New: `template <typename Range> StringSet(llvm::from_range_t, Range &&R) and insert_range`
  - Grep patterns: from_range_t, insert_range, StringSet
- **[llvm-adt]** ilist_node isSentinel made conditional on is_sentinel_tracking_explicit
  - Old: `bool isSentinel() const`
  - New: `std::enable_if_t<T::is_sentinel_tracking_explicit, bool> isSentinel() const`
  - Grep patterns: isSentinel, is_sentinel_tracking_explicit, ilist_node
- **[llvm-ir]** Constants changes element accessor index type from unsigned to uint64_t
  - Old: `uint64_t getElementAsInteger(unsigned i) const`
  - New: `uint64_t getElementAsInteger(uint64_t i) const`
  - Grep patterns: getElementAsInteger, getElementAsAPInt, getElementAsAPFloat, getElementAsFloat, getElementAsDouble, getElementAsConstant, getNumElements, getElementPointer
- **[llvm-ir]** Constants getNumElements returns uint64_t instead of unsigned
  - Old: `unsigned getNumElements() const`
  - New: `uint64_t getNumElements() const`
  - Grep patterns: getNumElements, Constants
- **[llvm-ir]** DiagnosticInfo uses decltype(auto) for remark accessors
  - Old: `StringRef getMsg() const`
  - New: `decltype(auto) getMsg() const`
  - Grep patterns: decltype, DiagnosticInfo
- **[llvm-ir]** FMF FastMathFlags constructor initializes Flags member
  - Old: `FastMathFlags(unsigned F) { }`
  - New: `FastMathFlags(unsigned F) : Flags(F) {}`
  - Grep patterns: FastMathFlags
- **[llvm-ir]** FMF uses AllFlagsMask constant instead of ~0U
  - Old: `bool all() const { return Flags == ~0U; }`
  - New: `bool all() const { return Flags == AllFlagsMask; }`
  - Grep patterns: AllFlagsMask, FlagEnd, FastMathFlags
- **[llvm-ir]** Instructions renames defaultDestUndefined to defaultDestUnreachable
  - Old: `bool defaultDestUndefined() const`
  - New: `bool defaultDestUnreachable() const`
  - Grep patterns: defaultDestUndefined, defaultDestUnreachable, Instructions
- **[llvm-ir]** IntrinsicsAMDGPU refactors AMDGPURawPtrBufferLoadLDS
  - Old: `class AMDGPURawPtrBufferLoadLDS : Intrinsic <`
  - New: `class AMDGPURawPtrBufferLoadLDS : (refactored)`
  - Grep patterns: AMDGPURawPtrBufferLoadLDS, IntDSBVHStackRtn, IntrinsicsAMDGPU
- **[llvm-ir]** IntrinsicsNVVM NVVM_LDMATRIX_SUPPORTED adds trans parameter
  - Old: `class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag>`
  - New: `class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag, bit trans>`
  - Grep patterns: NVVM_LDMATRIX_SUPPORTED, IntrinsicsNVVM
- **[llvm-ir]** ModuleSummaryIndex refactors CfiFunctionIndex to use DenseMap
  - Old: `std::set<std::string, std::less<>> Index`
  - New: `DenseMap<GlobalValue::GUID, std::set<std::string, std::less<>>> Index`
  - Grep patterns: CfiFunctionIndex, GUIDIterator, ModuleSummaryIndex
- **[llvm-ir]** ModuleSummaryIndex CfiFunctionIndex uses hash_value for ValueInfo
  - Old: `static unsigned getHashValue(ValueInfo I) { return (uintptr_t)I.getRef(); }`
  - New: `static unsigned getHashValue(ValueInfo I) { return hash_value(I.getRef()); }`
  - Grep patterns: getHashValue, ValueInfo, ModuleSummaryIndex
- **[llvm-ir]** PatternMatch refactors m_ImmConstant matchers
  - Old: `inline match_combine_and<class_match<Constant>, ...> m_ImmConstant()`
  - New: `struct immconstant_ty, match_immconstant_ty, bind_immconstant_ty`
  - Grep patterns: m_ImmConstant, immconstant_ty, PatternMatch
- **[llvm-support]** Compiler.h refactors LLVM_DUMP_METHOD macro
  - Old: `#define LLVM_DUMP_METHOD LLVM_ATTRIBUTE_NOINLINE LLVM_ATTRIBUTE_USED`
  - New: `(multiline definition)`
  - Grep patterns: LLVM_DUMP_METHOD, Compiler.h
- **[llvm-support]** LockFileManager refactored to inherit from AdvisoryLock
  - Old: `class LockFileManager with LFS_Error enum and getState() method`
  - New: `class LockFileManager : public AdvisoryLock with tryLock() and unsafeMaybeUnlock()`
  - Grep patterns: LockFileManager, AdvisoryLock, tryLock, unsafeMaybeUnlock
- **[llvm-support]** LockFileManager uses variant for lock state
  - Old: `enum LockFileState { LFS_Error, ... }`
  - New: `struct OwnerUnknown, OwnedByUs, OwnedByAnother with variant`
  - Grep patterns: OwnerUnknown, OwnedByUs, OwnedByAnother, LockFileManager
- **[llvm-support]** LockFileManager readLockFile returns optional OwnedByAnother
  - Old: `static std::optional<std::pair<std::string, int>> readLockFile(StringRef LockFileName)`
  - New: `static std::optional<OwnedByAnother> readLockFile(StringRef LockFileName)`
  - Grep patterns: readLockFile, OwnedByAnother, LockFileManager
- **[mlir-conversion]** LLVMCommon Pattern refactors SplitMatchAndRewrite
  - Old: `using SplitMatchAndRewrite = detail::ConversionSplitMatchAndRewriteImpl<SourceOp>`
  - New: `(refactored implementation)`
  - Grep patterns: SplitMatchAndRewrite, LLVMCommon, Pattern
- **[mlir-affine]** Affine Utils normalizeMemRef takes AllocLikeOp by value
  - Old: `LogicalResult normalizeMemRef(AllocLikeOp *op)`
  - New: `LogicalResult normalizeMemRef(AllocLikeOp op)`
  - Grep patterns: normalizeMemRef, AllocLikeOp
- **[mlir-bufferization]** BufferizableOpInterface removes enforceAliasingInvariants field
  - Old: `bool enforceAliasingInvariants = true`
  - New: `(field removed)`
  - Grep patterns: enforceAliasingInvariants, BufferizableOpInterface
- **[mlir-bufferization]** OneShotAnalysis refactors EquivalenceClassRangeType
  - Old: `using EquivalenceClassRangeType = llvm::iterator_range<...>`
  - New: `(simplified type)`
  - Grep patterns: EquivalenceClassRangeType, OneShotAnalysis
- **[mlir-llvmir]** LLVMIR LLVMOps adds dereferenceable attribute to load/store
  - Old: `OptionalAttr<StrAttr>:$syncscope`
  - New: `OptionalAttr`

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
GREP_PATTERNS: operator AddressRange, explicit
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
GREP_PATTERNS: members, EquivalenceClasses, iterator_range
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses adds contains() method
OLD_API: (no contains method)
NEW_API: bool contains(const ElemTy &V) const
GREP_PATTERNS: contains, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses insert returns const ECValue reference instead of iterator
OLD_API: iterator insert(const ElemTy &Data)
NEW_API: const ECValue &insert(const ElemTy &Data)
GREP_PATTERNS: insert, EquivalenceClasses, ECValue
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses adds erase method
OLD_API: (no erase method)
NEW_API: bool erase(const ElemTy &V)
GREP_PATTERNS: erase, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses findLeader signature changed
OLD_API: member_iterator findLeader(iterator I) const
NEW_API: member_iterator findLeader(const ECValue &ECV) const
GREP_PATTERNS: findLeader, EquivalenceClasses
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EquivalenceClasses unionSets uses ECValue references
OLD_API: unionSets(iterator I1, iterator I2)
NEW_API: unionSets uses const ECValue &V1I and const ECValue &V2I from insert()
GREP_PATTERNS: unionSets, EquivalenceClasses, ECValue
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: GenericUniformityImpl adds temporal divergence tracking
OLD_API: (no temporal divergence tracking)
NEW_API: recordTemporalDivergence method and TemporalDivergenceList
GREP_PATTERNS: recordTemporalDivergence, TemporalDivergenceTuple, GenericUniformityImpl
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
SUMMARY: STLExtras concat_iterator uses ADL
OLD_API: std::begin(Ranges), std::end(Ranges)
NEW_API: adl_begin(Ranges), adl_end(Ranges)
GREP_PATTERNS: concat_iterator, adl_begin, adl_end
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: STLForwardCompat adds from_range_t tag
OLD_API: (no from_range_t)
NEW_API: struct from_range_t and inline constexpr from_range_t from_range
GREP_PATTERNS: from_range_t, from_range, STLForwardCompat
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SetVector adds from_range_t constructor and insert_range method
OLD_API: SetVector(iterator, iterator)
NEW_API: SetVector(llvm::from_range_t, Range &&R) and insert_range
GREP_PATTERNS: from_range_t, insert_range, SetVector
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallPtrSet adds from_range_t constructor and insert_range method
OLD_API: SmallPtrSet(iterator, iterator)
NEW_API: SmallPtrSet(llvm::from_range_t, Range &&R) and insert_range
GREP_PATTERNS: from_range_t, insert_range, SmallPtrSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallSet replaces iterator_range constructor with from_range_t
OLD_API: explicit SmallSet(const iterator_range<RangeT> &R)
NEW_API: SmallSet(llvm::from_range_t, Range &&R) and insert_range
GREP_PATTERNS: from_range_t, insert_range, SmallSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringSet replaces template constructor with from_range_t
OLD_API: template <typename Container> explicit StringSet(Container &&C)
NEW_API: template <typename Range> StringSet(llvm::from_range_t, Range &&R) and insert_range
GREP_PATTERNS: from_range_t, insert_range, StringSet
---

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: ilist_node isSentinel made conditional on is_sentinel_tracking_explicit
OLD_API: bool isSentinel() const
NEW_API: std::enable_if_t<T::is_sentinel_tracking_explicit, bool> isSentinel() const
GREP_PATTERNS: isSentinel, is_sentinel_tracking_explicit, ilist_node
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes adds getNoFPClass method
OLD_API: (no getNoFPClass)
NEW_API: FPClassTest getNoFPClass() const
GREP_PATTERNS: getNoFPClass, Attributes
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: CallingConv adds isCallableCC constexpr function
OLD_API: (no isCallableCC)
NEW_API: constexpr bool isCallableCC(CallingConv::ID CC)
GREP_PATTERNS: isCallableCC, CallingConv
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: CmpPredicate adds dropSameSign method
OLD_API: (no dropSameSign)
NEW_API: CmpInst::Predicate dropSameSign() const
GREP_PATTERNS: dropSameSign, CmpPredicate
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants changes element accessor index type from unsigned to uint64_t
OLD_API: uint64_t getElementAsInteger(unsigned i) const
NEW_API: uint64_t getElementAsInteger(uint64_t i) const
GREP_PATTERNS: getElementAsInteger, getElementAsAPInt, getElementAsAPFloat, getElementAsFloat, getElementAsDouble, getElementAsConstant, getNumElements, getElementPointer
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants getNumElements returns uint64_t instead of unsigned
OLD_API: unsigned getNumElements() const
NEW_API: uint64_t getNumElements() const
GREP_PATTERNS: getNumElements, Constants
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DIBuilder adds fixed-point type creation methods
OLD_API: (no fixed-point type methods)
NEW_API: createBinaryFixedPointType, createDecimalFixedPointType, createRationalFixedPointType
GREP_PATTERNS: createBinaryFixedPointType, createDecimalFixedPointType, createRationalFixedPointType, DIBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugInfoMetadata adds DIFixedPointType class
OLD_API: (no DIFixedPointType)
NEW_API: class DIFixedPointType : public DIBasicType with FixedPointKind enum
GREP_PATTERNS: DIFixedPointType, FixedPointKind, FixedPointBinary, FixedPointDecimal, FixedPointRational
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DiagnosticInfo uses decltype(auto) for remark accessors
OLD_API: StringRef getMsg() const
NEW_API: decltype(auto) getMsg() const
GREP_PATTERNS: decltype, auto, DiagnosticInfo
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
SUMMARY: FMF uses AllFlagsMask constant instead of ~0U
OLD_API: bool all() const { return Flags == ~0U; }
NEW_API: bool all() const { return Flags == AllFlagsMask; }
GREP_PATTERNS: AllFlagsMask, FlagEnd, FastMathFlags
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalVariable adds clearCodeModel method
OLD_API: (no clearCodeModel)
NEW_API: void clearCodeModel()
GREP_PATTERNS: clearCodeModel, GlobalVariable
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreateIntrinsic overload with Value args
OLD_API: (no CreateIntrinsic with Value args)
NEW_API: CallInst *CreateIntrinsic(Intrinsic::ID ID, ArrayRef<Value *> Args, ...)
GREP_PATTERNS: CreateIntrinsic, IRBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreateFMA method
OLD_API: (no CreateFMA)
NEW_API: Value *CreateFMA(Value *Factor1, Value *Factor2, Value *Summand, ...)
GREP_PATTERNS: CreateFMA, IRBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreateAggregateCast method
OLD_API: (no CreateAggregateCast)
NEW_API: Value *CreateAggregateCast(Value *V, Type *DestTy)
GREP_PATTERNS: CreateAggregateCast, IRBuilder
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instructions renames defaultDestUndefined to defaultDestUnreachable
OLD_API: bool defaultDestUndefined() const
NEW_API: bool defaultDestUnreachable() const
GREP_PATTERNS: defaultDestUndefined, defaultDestUnreachable, Instructions
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instructions adds shouldLowerToTrap method
OLD_API: (no shouldLowerToTrap)
NEW_API: bool shouldLowerToTrap(bool TrapUnreachable, bool NoTrapAfterNoreturn) const
GREP_PATTERNS: shouldLowerToTrap, Instructions
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Intrinsics adds getFnAttributes function
OLD_API: (no getFnAttributes)
NEW_API: AttributeSet getFnAttributes(LLVMContext &C, ID id)
GREP_PATTERNS: getFnAttributes, Intrinsics
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsAArch64 adds SME outer product quarter tile intrinsics
OLD_API: (no SME_OuterProduct_QuarterTile classes)
NEW_API: SME_OuterProduct_QuarterTile_Single_Single, SME_OuterProduct_QuarterTile_Single_Multi, SME_OuterProduct_QuarterTile_Multi_Multi
GREP_PATTERNS: SME_OuterProduct_QuarterTile, IntrinsicsAArch64
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsAMDGPU refactors AMDGPURawPtrBufferLoadLDS
OLD_API: class AMDGPURawPtrBufferLoadLDS : Intrinsic <
NEW_API: class AMDGPURawPtrBufferLoadLDS : (refactored)
GREP_PATTERNS: AMDGPURawPtrBufferLoadLDS, IntDSBVHStackRtn, IntrinsicsAMDGPU
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicsNVVM NVVM_LDMATRIX_SUPPORTED adds trans parameter
OLD_API: class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag>
NEW_API: class NVVM_LDMATRIX_SUPPORTED<WMMA_REGS frag, bit trans>
GREP_PATTERNS: NVVM_LDMATRIX_SUPPORTED, trans, IntrinsicsNVVM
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
OLD_API: (no DIFixedPointType in Metadata.def)
NEW_API: HANDLE_SPECIALIZED_MDNODE_LEAF_UNIQUABLE(DIFixedPointType)
GREP_PATTERNS: DIFixedPointType, Metadata.def
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex refactors CfiFunctionIndex to use DenseMap
OLD_API: std::set<std::string, std::less<>> Index
NEW_API: DenseMap<GlobalValue::GUID, std::set<std::string, std::less<>>> Index
GREP_PATTERNS: CfiFunctionIndex, GUIDIterator, ModuleSummaryIndex
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex CfiFunctionIndex uses hash_value for ValueInfo
OLD_API: static unsigned getHashValue(ValueInfo I) { return (uintptr_t)I.getRef(); }
NEW_API: static unsigned getHashValue(ValueInfo I) { return hash_value(I.getRef()); }
GREP_PATTERNS: getHashValue, ValueInfo, ModuleSummaryIndex
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex CfiFunctionIndex adds forGuid method
OLD_API: (no forGuid method)
NEW_API: iterator_range<NestedIterator> forGuid(GlobalValue::GUID GUID) const
GREP_PATTERNS: forGuid, CfiFunctionIndex, ModuleSummaryIndex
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
NEW_API: struct immconstant_ty, match_immconstant_ty, bind_immconstant_ty
GREP_PATTERNS: m_ImmConstant, immconstant_ty, PatternMatch
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AdvisoryLock header added with lock interface
OLD_API: (no AdvisoryLock.h)
NEW_API: class AdvisoryLock with tryLock, waitForUnlock, unsafeMaybeUnlock methods
GREP_PATTERNS: AdvisoryLock, WaitForUnlockResult, tryLock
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
SUMMARY: Compiler.h refactors LLVM_DUMP_METHOD macro
OLD_API: #define LLVM_DUMP_METHOD LLVM_ATTRIBUTE_NOINLINE LLVM_ATTRIBUTE_USED
NEW_API: (multiline definition)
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
SUMMARY: JSON adds print and dump methods
OLD_API: (no print/dump methods)
NEW_API: void print(llvm::raw_ostream &OS) const and LLVM_DUMP_METHOD void dump() const
GREP_PATTERNS: print, dump, JSON
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: KnownFPClass header added with floating-point class tracking
OLD_API: (no KnownFPClass.h)
NEW_API: struct KnownFPClass with isKnownNever, isKnownAlways, and related methods
GREP_PATTERNS: KnownFPClass, isKnownNever, isKnownAlways, fcNan, fcInf
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager refactored to inherit from AdvisoryLock
OLD_API: class LockFileManager with LFS_Error enum and getState() method
NEW_API: class LockFileManager : public AdvisoryLock with tryLock() and unsafeMaybeUnlock()
GREP_PATTERNS: LockFileManager, AdvisoryLock, tryLock, unsafeMaybeUnlock
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager uses variant for lock state
OLD_API: enum LockFileState { LFS_Error, ... }
NEW_API: struct OwnerUnknown, OwnedByUs, OwnedByAnother with variant
GREP_PATTERNS: OwnerUnknown, OwnedByUs, OwnedByAnother, LockFileManager
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager readLockFile returns optional OwnedByAnother
OLD_API: static std::optional<std::pair<std::string, int>> readLockFile(StringRef LockFileName)
NEW_API: static std::optional<OwnedByAnother> readLockFile(StringRef LockFileName)
GREP_PATTERNS: readLockFile, OwnedByAnother, LockFileManager
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: MathExtras adds AbsoluteValue constexpr template
OLD_API: (no AbsoluteValue)
NEW_API: constexpr U AbsoluteValue(T X)
GREP_PATTERNS: AbsoluteValue, MathExtras
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ModRef adds argumentOrErrnoMemOnly function
OLD_API: (no argumentOrErrnoMemOnly)
NEW_API: static MemoryEffectsBase argumentOrErrnoMemOnly(ModRefInfo ArgMR = ModRefInfo::ModRef, ...)
GREP_PATTERNS: argumentOrErrnoMemOnly, ModRef
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ModRef adds capturesAnyProvenance function
OLD_API: (no capturesAnyProvenance)
NEW_API: inline bool capturesAnyProvenance(CaptureComponents CC)
GREP_PATTERNS: capturesAnyProvenance, ModRef
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Mustache header added with template rendering support
OLD_API: (no Mustache.h)
NEW_API: class Template with render, registerPartial, registerLambda methods
GREP_PATTERNS: Mustache, Template, render, registerPartial
---

---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Timer adds getNamedTimerGroup function
OLD_API: (no getNamedTimerGroup)
NEW_API: static TimerGroup &getNamedTimerGroup(StringRef GroupName, StringRef GroupDescription)
GREP_PATTERNS: getNamedTimerGroup, Timer
---

---
CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: IntegerRangeAnalysis adds maybeReplaceWithConstant function
OLD_API: (no maybeReplaceWithConstant)
NEW_API: LogicalResult maybeReplaceWithConstant(DataFlowSolver &solver, RewriterBase &rewriter, Value value)
GREP_PATTERNS: maybeReplaceWithConstant, IntegerRangeAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: LLVMCommon Pattern refactors SplitMatchAndRewrite
OLD_API: using SplitMatchAndRewrite = detail::ConversionSplitMatchAndRewriteImpl<SourceOp>
NEW_API: (refactored implementation)
GREP_PATTERNS: SplitMatchAndRewrite, LLVMCommon, Pattern
---

---
CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: AMDGPU dialect adds transfer read to load pass
OLD_API: (no AmdgpuTransferReadToLoadPass)
NEW_API: def AmdgpuTransferReadToLoadPass and populateAmdgpuTransferReadToLoadPatterns
GREP_PATTERNS: AmdgpuTransferReadToLoadPass, populateAmdgpuTransferReadToLoadPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Affine IR adds computeProduct function
OLD_API: (no computeProduct)
NEW_API: OpFoldResult computeProduct(Location loc, OpBuilder &builder, ArrayRef<OpFoldResult> terms)
GREP_PATTERNS: computeProduct, Affine
---

---
CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Affine Utils normalizeMemRef takes AllocLikeOp by value
OLD_API: LogicalResult normalizeMemRef(AllocLikeOp *op)
NEW_API: LogicalResult normalizeMemRef(AllocLikeOp op)
GREP_PATTERNS: normalizeMemRef, AllocLikeOp
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: BufferizableOpInterface removes enforceAliasingInvariants field
OLD_API: bool enforceAliasingInvariants = true
NEW_API: (field removed)
GREP_PATTERNS: enforceAliasingInvariants, BufferizableOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: OneShotAnalysis refactors EquivalenceClassRangeType
OLD_API: using EquivalenceClassRangeType = llvm::iterator_range<...>
NEW_API: (simplified type)
GREP_PATTERNS: EquivalenceClassRangeType, OneShotAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Bufferization Passes includes BufferizableOpInterface
OLD_API: (no explicit include)
NEW_API: #include "mlir/Dialect/Bufferization/IR/BufferizableOpInterface.h"
GREP_PATTERNS: BufferizableOpInterface, Passes.h
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Bufferization Passes.td adds layout map options
OLD_API: (no layout map options)
NEW_API: clEnumValN(LayoutMapOption::InferLayoutMap, ...), IdentityLayoutMap, FullyDynamicLayoutMap
GREP_PATTERNS: LayoutMapOption, InferLayoutMap, IdentityLayoutMap, FullyDynamicLayoutMap
---

---
CATEGORY: breaking
COMPONENT: mlir-dlti
SUMMARY: DLTI adds getDefaultMemorySpaceIdentifier method
OLD_API: (no getDefaultMemorySpaceIdentifier)
NEW_API: StringAttr getDefaultMemorySpaceIdentifier(MLIRContext *context) const
GREP_PATTERNS: getDefaultMemorySpaceIdentifier, DLTI
---

---
CATEGORY: breaking
COMPONENT: mlir-emitc
SUMMARY: EmitC adds FormExpressionsPass
OLD_API: (no FormExpressionsPass)
NEW_API: def FormExpressionsPass : Pass<"form-expressions">
GREP_PATTERNS: FormExpressionsPass, EmitC
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMAttrDefs adds libs parameter
OLD_API: (no libs parameter)
NEW_API: let parameters = (ins OptionalArrayRefParameter<"StringAttr">:$libs)
GREP_PATTERNS: libs, LLVMAttrDefs
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMDialect adds module flags and dependent libraries accessors
OLD_API: (no getModuleFlags, getDependentLibrariesAttrName)
NEW_API: static StringRef getModuleFlags() and getDependentLibrariesAttrName()
GREP_PATTERNS: getModuleFlags, getDependentLibrariesAttrName, LLVMDialect
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMEnums adds ModFlagBehavior enum
OLD_API: (no ModFlagBehavior)
NEW_API: def ModFlagBehaviorError, ModFlagBehaviorWarning, ModFlagBehaviorRequire, etc.
GREP_PATTERNS: ModFlagBehavior, LLVMEnums
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMInterfaces adds verifyDereferenceableOpInterface
OLD_API: (no verifyDereferenceableOpInterface)
NEW_API: LogicalResult verifyDereferenceableOpInterface(Operation *op)
GREP_PATTERNS: verifyDereferenceableOpInterface, LLVMInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMIntrinsicOps adds LLVM_PowFI class
OLD_API: (no LLVM_PowFI)
NEW_API: class LLVM_PowFI<string func> : ...
GREP_PATTERNS: LLVM_PowFI, LLVMIntrinsicOps
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMOpBase adds LLVM_TwoResultIntrOp class
OLD_API: (no LLVM_TwoResultIntrOp)
NEW_API: class LLVM_TwoResultIntrOp<string mnem, list<int> overloadedResults = [], ...>
GREP_PATTERNS: LLVM_TwoResultIntrOp, LLVMOpBase
---

---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVMIR LLVMOps adds dereferenceable attribute to load/store
OLD_API: OptionalAttr<StrAttr>:$syncscope
NEW_API: OptionalAttr