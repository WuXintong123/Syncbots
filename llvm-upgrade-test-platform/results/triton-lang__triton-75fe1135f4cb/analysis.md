# LLVM Changelog Analysis
**From:** 3c709802d31b
**To:** e12cbd8339b8

## Breaking Changes

- **[llvm]** APFloat and APInt now require LLVM_ABI annotations for ABI stability
  - Old: `void print(raw_ostream &OS) const;`
  - New: `LLVM_ABI void print(raw_ostream &OS) const;`
  - Grep patterns: APFloat::, APInt::, IEEEFloat::, DoubleAPFloat::
- **[llvm]** APFixedPoint API now requires LLVM_ABI annotations
  - Old: `APFixedPoint convert(const FixedPointSemantics &DstSema, bool *Overflow = nullptr) const;`
  - New: `LLVM_ABI APFixedPoint convert(const FixedPointSemantics &DstSema, bool *Overflow = nullptr) const;`
  - Grep patterns: APFixedPoint::convert, APFixedPoint::add, APFixedPoint::sub, APFixedPoint::mul, APFixedPoint::div
- **[llvm]** APSInt constructor signature changed to require FixedPointSemantics parameter
  - Old: `static APFixedPoint getFromIntValue(const APSInt &Value, bool *Overflow = nullptr);`
  - New: `LLVM_ABI static APFixedPoint getFromIntValue(const APSInt &Value, const FixedPointSemantics &DstFXSema, bool *Overflow = nullptr);`
  - Grep patterns: getFromIntValue, getFromFloatValue
- **[llvm]** IEEEFloat arithmetic operations removed from public API
  - Old: `opStatus add(const IEEEFloat &, roundingMode);`
  - New: `(removed - use APFloat wrapper instead)`
  - Grep patterns: IEEEFloat::add, IEEEFloat::subtract, IEEEFloat::multiply, IEEEFloat::divide
- **[llvm]** IEEEFloat conversion methods now require LLVM_ABI
  - Old: `opStatus convert(const fltSemantics &, roundingMode, bool *);`
  - New: `LLVM_ABI opStatus convert(const fltSemantics &, roundingMode, bool *);`
  - Grep patterns: IEEEFloat::convert, IEEEFloat::convertToInteger, IEEEFloat::convertFromAPInt
- **[llvm]** APInt constructors now require LLVM_ABI annotations
  - Old: `APInt(unsigned numBits, ArrayRef<uint64_t> bigVal);`
  - New: `LLVM_ABI APInt(unsigned numBits, ArrayRef<uint64_t> bigVal);`
  - Grep patterns: APInt::APInt, APInt(unsigned numBits
- **[llvm]** APInt arithmetic operations now require LLVM_ABI
  - Old: `APInt udiv(const APInt &RHS) const;`
  - New: `LLVM_ABI APInt udiv(const APInt &RHS) const;`
  - Grep patterns: APInt::udiv, APInt::sdiv, APInt::urem, APInt::srem, APInt::udivrem, APInt::sdivrem
- **[llvm]** APInt bit manipulation methods now require LLVM_ABI
  - Old: `void flipBit(unsigned bitPosition);`
  - New: `LLVM_ABI void flipBit(unsigned bitPosition);`
  - Grep patterns: APInt::flipBit, APInt::insertBits, APInt::extractBits, APInt::clearBits
- **[llvm]** APInt slow-case helper methods now require LLVM_ABI
  - Old: `void shlSlowCase(unsigned ShiftAmt);`
  - New: `LLVM_ABI void shlSlowCase(unsigned ShiftAmt);`
  - Grep patterns: SlowCase, initSlowCase, assignSlowCase, equalSlowCase
- **[llvm]** APInt static helper methods now require LLVM_ABI
  - Old: `static void tcSet(WordType *, WordType, unsigned);`
  - New: `LLVM_ABI static void tcSet(WordType *, WordType, unsigned);`
  - Grep patterns: APInt::tc, tcAssign, tcIsZero, tcExtractBit, tcMultiply, tcDivide
- **[llvm]** APInt utility functions now require LLVM_ABI
  - Old: `APInt RoundDoubleToAPInt(double Double, unsigned width);`
  - New: `LLVM_ABI APInt RoundDoubleToAPInt(double Double, unsigned width);`
  - Grep patterns: RoundDoubleToAPInt, RoundingSDiv, RoundingUDiv, SolveQuadraticEquationWrap, GetMostSignificantDifferentBit, ScaleBitMask
- **[llvm]** APInt comparison methods now require LLVM_ABI
  - Old: `int compare(const APInt &RHS) const LLVM_READONLY;`
  - New: `LLVM_ABI int compare(const APInt &RHS) const LLVM_READONLY;`
  - Grep patterns: APInt::compare, APInt::compareSigned
- **[llvm]** APInt abds/abdu functions return type changed from const to non-const
  - Old: `inline const APInt abds(const APInt &A, const APInt &B)`
  - New: `inline APInt abds(const APInt &A, const APInt &B)`
- **[llvm]** APInt saturation arithmetic methods now require LLVM_ABI
  - Old: `APInt sadd_sat(const APInt &RHS) const;`
  - New: `LLVM_ABI APInt sadd_sat(const APInt &RHS) const;`
  - Grep patterns: sadd_sat, uadd_sat, ssub_sat, usub_sat, smul_sat, umul_sat, sshl_sat, ushl_sat
- **[llvm]** APInt concatSlowCase method removed
  - Old: `APInt concatSlowCase(const APInt &NewLSB) const;`
  - New: `(removed)`
  - Grep patterns: concatSlowCase
- **[llvm]** APSInt constructor now requires LLVM_ABI
  - Old: `explicit APSInt(StringRef Str);`
  - New: `LLVM_ABI explicit APSInt(StringRef Str);`
  - Grep patterns: APSInt::APSInt, APSInt(StringRef
- **[llvm]** APSInt Profile method now requires LLVM_ABI
  - Old: `void Profile(FoldingSetNodeID &ID) const;`
  - New: `LLVM_ABI void Profile(FoldingSetNodeID &ID) const;`
  - Grep patterns: APSInt::Profile
- **[llvm]** DeltaAlgorithm and DAGDeltaAlgorithm classes now require LLVM_ABI
  - Old: `class DeltaAlgorithm`
  - New: `class LLVM_ABI DeltaAlgorithm`
  - Grep patterns: class DeltaAlgorithm, class DAGDeltaAlgorithm
- **[llvm]** DeltaTree constructors and methods now require LLVM_ABI
  - Old: `DeltaTree();`
  - New: `LLVM_ABI DeltaTree();`
  - Grep patterns: DeltaTree::DeltaTree, DeltaTree::AddDelta, DeltaTree::getDeltaAt
- **[llvm]** DenseMap now has keys() and values() methods
  - Old: `(methods did not exist)`
  - New: `inline auto keys(), inline auto values()`
  - Grep patterns: DenseMap::keys, DenseMap::values, lookup_or, emplace_or_assign
- **[llvm]** DynamicAPInt now requires LLVM_ABI
  - Old: `void static_assert_layout();`
  - New: `LLVM_ABI void static_assert_layout();`
  - Grep patterns: DynamicAPInt::static_assert_layout, hash_value(const DynamicAPInt
- **[llvm]** FloatingPointMode functions removed or changed
  - Old: `FPClassTest fneg(FPClassTest Mask);`
  - New: `(removed)`
  - Grep patterns: inverse_fabs, unknown_sign
- **[llvm]** FoldingSetBase now requires LLVM_ABI and has move constructor
  - Old: `explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - New: `LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6); LLVM_ABI FoldingSetBase(FoldingSetBase &&Arg);`
  - Grep patterns: FoldingSetBase::FoldingSetBase, FoldingSetBase::clear, FoldingSetBase::reserve, FoldingSetBase::RemoveNode
- **[llvm]** FoldingSetNodeID methods now require LLVM_ABI
  - Old: `void AddString(StringRef String);`
  - New: `LLVM_ABI void AddString(StringRef String);`
  - Grep patterns: FoldingSetNodeID::AddString, FoldingSetNodeID::AddNodeID, FoldingSetNodeID::operator==, FoldingSetNodeID::operator<
- **[llvm]** ImmutableSet bitfield types changed to LLVM_PREFERRED_TYPE
  - Old: `bool IsMutable : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1;`
  - Grep patterns: IsMutable, IsDigestCached, IsCanonicalized
- **[llvm]** IntEqClasses methods now require LLVM_ABI
  - Old: `void grow(unsigned N);`
  - New: `LLVM_ABI void grow(unsigned N);`
  - Grep patterns: IntEqClasses::grow, IntEqClasses::join, IntEqClasses::findLeader, IntEqClasses::compress, IntEqClasses::uncompress
- **[llvm]** IntervalMap methods now require LLVM_ABI
  - Old: `IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);`
  - New: `LLVM_ABI IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);`
  - Grep patterns: IntervalMap::distribute, IntervalMap::replaceRoot, IntervalMap::getLeftSibling, IntervalMap::moveLeft, IntervalMap::getRightSibling, IntervalMap::moveRight
- **[llvm]** RewriteBuffer methods now require LLVM_ABI
  - Old: `void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);`
  - New: `LLVM_ABI void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);`
  - Grep patterns: RewriteBuffer::RemoveText, RewriteBuffer::InsertText, RewriteBuffer::ReplaceText
- **[llvm]** RewriteRope methods now require LLVM_ABI
  - Old: `RopePieceBTreeIterator(const void /*RopePieceBTreeNode*/ *N);`
  - New: `LLVM_ABI RopePieceBTreeIterator(const void /*RopePieceBTreeNode*/ *N);`
  - Grep patterns: RopePieceBTreeIterator::RopePieceBTreeIterator, RopePieceBTreeIterator::MoveToNextPiece, RopePieceBTree::RopePieceBTree, RopePieceBTree::size, RopePieceBTree::clear, RopePieceBTree::insert, RopePieceBTree::erase
- **[llvm]** SlowDynamicAPInt now requires LLVM_ABI
  - Old: `explicit SlowDynamicAPInt(int64_t Val);`
  - New: `LLVM_ABI explicit SlowDynamicAPInt(int64_t Val);`
  - Grep patterns: SlowDynamicAPInt::SlowDynamicAPInt, SlowDynamicAPInt::operator==, SlowDynamicAPInt::operator!=, SlowDynamicAPInt::operator>, SlowDynamicAPInt::operator<, SlowDynamicAPInt::ceilDiv, SlowDynamicAPInt::floorDiv, SlowDynamicAPInt::gcd
- **[llvm]** SmallPtrSetImplBase now requires LLVM_ABI
  - Old: `SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);`
  - New: `LLVM_ABI SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);`
  - Grep patterns: SmallPtrSetImplBase::SmallPtrSetImplBase, SmallPtrSetImplBase::insert_imp_big, SmallPtrSetImplBase::doFind, SmallPtrSetImplBase::shrink_and_clear, SmallPtrSetImplBase::Grow, SmallPtrSetImplBase::swap, SmallPtrSetImplBase::copyFrom, SmallPtrSetImplBase::moveFrom
- **[llvm]** SmallVector now has DenseMapInfo specialization
  - Old: `(specialization did not exist)`
  - New: `template <typename T, unsigned N> struct DenseMapInfo<llvm::SmallVector<T, N>>`
  - Grep patterns: DenseMapInfo<SmallVector>, SmallVector as DenseMap key
- **[llvm]** SmallVector grow functions now require LLVM_ABI
  - Old: `void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);`
  - New: `LLVM_ABI void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);`
  - Grep patterns: SmallVectorBase::mallocForGrow, SmallVectorBase::grow_pod
- **[llvm]** Statistic functions now require LLVM_ABI
  - Old: `void EnableStatistics(bool DoPrintOnExit = true);`
  - New: `LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);`
  - Grep patterns: EnableStatistics, AreStatisticsEnabled, PrintStatistics, PrintStatisticsJSON, GetStatistics, ResetStatistics, RegisterStatistic
- **[llvm]** StringExtras functions now require LLVM_ABI
  - Old: `StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);`
  - New: `LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);`
  - Grep patterns: StrInStrNoCase, getToken, SplitString, printEscapedString, printHTMLEscaped, printLowerCase, convertToSnakeFromCamelCase, convertToCamelFromSnakeCase
- **[llvm]** StringMap methods now require LLVM_ABI
  - Old: `StringMapImpl(unsigned InitSize, unsigned ItemSize);`
  - New: `LLVM_ABI StringMapImpl(unsigned InitSize, unsigned ItemSize);`
  - Grep patterns: StringMapImpl::StringMapImpl, StringMapImpl::RehashTable, StringMapImpl::LookupBucketFor, StringMapImpl::FindKey, StringMapImpl::RemoveKey, StringMapImpl::init, StringMapImpl::hash
- **[llvm]** StringRef methods now require LLVM_ABI
  - Old: `bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);`
  - New: `LLVM_ABI bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);`
  - Grep patterns: getAsUnsignedInteger, getAsSignedInteger, consumeUnsignedInteger, consumeSignedInteger, compare_insensitive, compare_numeric, edit_distance, starts_with_insensitive, ends_with_insensitive, find_insensitive, rfind_insensitive, find_first_of, find_first_not_of, find_last_of, find_last_not_of, getAsInteger, consumeInteger, getAsDouble
- **[llvm]** TrieRawHashMap methods now require LLVM_ABI
  - Old: `void print(raw_ostream &OS) const;`
  - New: `LLVM_ABI void print(raw_ostream &OS) const;`
  - Grep patterns: TrieRawHashMap::print, TrieRawHashMap::find, ThreadSafeTrieRawHashMapBase::ThreadSafeTrieRawHashMapBase, ThreadSafeTrieRawHashMapBase::destroyImpl, ThreadSafeTrieRawHashMapBase::getStartBit, ThreadSafeTrieRawHashMapBase::getNumBits, ThreadSafeTrieRawHashMapBase::getNumSlotUsed, ThreadSafeTrieRawHashMapBase::getNumTries
- **[llvm]** Twine methods now require LLVM_ABI
  - Old: `std::string str() const;`
  - New: `(removed - use toVector or toNullTerminatedStringRef)`
  - Grep patterns: Twine::str, Twine::toVector, Twine::toNullTerminatedStringRef, Twine::print, Twine::dump, Twine::printRepr, Twine::dumpRepr
- **[llvm]** bit.h now includes __managarm__ in platform checks
  - Old: `defined(__OpenBSD__) || defined(__DragonFly__)`
  - New: `defined(__OpenBSD__) || defined(__DragonFly__) || defined(__managarm__)`
  - Grep patterns: __managarm__
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects
  - Old: `class StructLayout final : public TrailingObjects<StructLayout, TypeSize>`
  - New: `class StructLayout final : private TrailingObjects<StructLayout, TypeSize>`
  - Grep patterns: StructLayout, TrailingObjects
- **[llvm]** DebugInfo processVariable signature changed
  - Old: `void processVariable(const Module &M, const DILocalVariable *DVI);`
  - New: `void processVariable(DILocalVariable *DVI);`
  - Grep patterns: processVariable, processImportedEntity
- **[llvm]** GCStrategy now declares CollectorMetadataAnalysis as friend
  - Old: `(friend declaration did not exist)`
  - New: `friend class CollectorMetadataAnalysis;`
  - Grep patterns: friend class CollectorMetadataAnalysis
- **[llvm]** IRBuilder removed TBAATag parameters from memory intrinsic methods
  - Old: `CallInst *CreateElementUnorderedAtomicMemSet(Value *Ptr, Value *Val, Align(Alignment), ElementSize, uint32_t ElementByteWidth, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)`
  - New: `CallInst *CreateElementUnorderedAtomicMemSet(Value *Ptr, Value *Val, uint64_t Size, Align Alignment, uint32_t ElementByteWidth, bool isVolatile = false, ...)`
  - Grep patterns: CreateElementUnorderedAtomicMemSet, CreateMemTransferInst, CreateMemCpyInline, TBAATag
- **[llvm]** IntrinsicInst MemSetPatternIntrinsic renamed to MemSetPatternInst
  - Old: `class MemSetPatternIntrinsic : public MemIntrinsicBase<MemIntrinsic>`
  - New: `class MemSetPatternInst : public MemSetBase<MemIntrinsic>`
  - Grep patterns: MemSetPatternIntrinsic, MemSetPatternInst
- **[llvm]** Intrinsics.td reordered objc intrinsic definitions
  - Old: `int_objc_unsafeClaimAutoreleasedReturnValue defined after int_objc_claimAutoreleasedReturnValue`
  - New: `int_objc_unsafeClaimAutoreleasedReturnValue defined before int_objc_claimAutoreleasedReturnValue`
  - Grep patterns: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
- **[llvm]** IntrinsicsNVVM.td significantly refactored intrinsic definitions
  - Old: `class CP_ASYNC_BULK_TENSOR_G2S_INTR, class CP_ASYNC_BULK_TENSOR_S2G_INTR, class CP_ASYNC_BULK_TENSOR_PREFETCH_INTR, class CP_ASYNC_BULK_TENSOR_REDUCE_INTR, class NVVM_TCGEN05_LDST_NAME, class CVT_FF_TO_I16, class CVT_I16_TO_F16X2, class CVT_BF16X2_TO_I16, multiclass CP_ASYNC_SHARED_GLOBAL, class PTXReadSRegIntrinsic_r32, multiclass PTXReadSRegIntrinsic_v4i32, class PTXReadSRegIntrinsic_r64, class PTXReadNCSRegIntrinsic_r32, class PTXReadNCSRegIntrinsic_r64, class NVVM_WMMA_MMA, class NVVM_MMA`
  - New: `class TexVector, class NVVMBuiltin, multiclass CP_ASYNC_SHARED_GLOBAL (simplified), multiclass SurfaceStoreIntrinsics, class PTXReadSRegIntrinsic_r32 (simplified), multiclass PTXReadSRegIntrinsic_v4i32 (simplified), class PTXReadSRegIntrinsic_r64 (simplified), class PTXReadNCSRegIntrinsic_r32 (simplified), class PTXReadNCSRegIntrinsic_r64 (simplified), class NVVM_MMA (simplified), class DefaultAttrsIntrinsicFlags`
  - Grep patterns: CP_ASYNC_BULK_TENSOR, NVVM_TCGEN05_LDST_NAME, CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16, PTXReadSRegIntrinsic, PTXReadNCSRegIntrinsic, NVVM_WMMA_MMA, NVVM_MMA, TexVector, NVVMBuiltin, DefaultAttrsIntrinsicFlags
- **[llvm]** Metadata bitfield types changed to LLVM_PREFERRED_TYPE
  - Old: `bool IsResizable : 1; bool IsLarge : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsLarge : 1;`
  - Grep patterns: IsResizable, IsLarge
- **[llvm]** ModuleSummaryIndex now includes MemProfCommon header
  - Old: `(header not included)`
  - New: `#include "llvm/ProfileData/MemProfCommon.h"`
  - Grep patterns: MemProfCommon, HasTailCall
- **[llvm]** PassManagerImpl changed AnalysisResults insertion to try_emplace
  - Old: `bool Inserted; std::tie(RI, Inserted) = AnalysisResults.insert(std::make_pair(std::make_pair(ID, &IR)));`
  - New: `auto [RI, Inserted] = AnalysisResults.try_emplace(std::make_pair(ID, &IR));`
  - Grep patterns: AnalysisResults.insert, AnalysisResults.try_emplace
- **[llvm]** PatternMatch match methods now const
  - Old: `template <typename OpTy> bool match(OpTy *V)`
  - New: `template <typename OpTy> bool match(OpTy *V) const`
  - Grep patterns: PatternMatch::match, isValue, isOpType
- **[llvm]** Use destructor removed
  - Old: `~Use()`
  - New: `(removed)`
  - Grep patterns: Use::~Use
- **[llvm]** User bitfield types changed to LLVM_PREFERRED_TYPE
  - Old: `const bool HasHungOffUses : 1; const bool HasDescriptor : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1; LLVM_PREFERRED_TYPE(bool) const unsigned HasDescriptor : 1;`
  - Grep patterns: HasHungOffUses, HasDescriptor
- **[llvm]** Value.def reordered constant definitions
  - Old: `HANDLE_GLOBAL_VALUE(Function), HANDLE_GLOBAL_VALUE(GlobalAlias), HANDLE_GLOBAL_VALUE(GlobalIFunc), HANDLE_GLOBAL_VALUE(GlobalVariable), HANDLE_CONSTANT(BlockAddress), ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function), HANDLE_CONSTANT_MARKER(ConstantLastVal, ConstantTokenNone)`
  - New: `HANDLE_CONSTANT(ConstantArray), HANDLE_CONSTANT(ConstantStruct), HANDLE_CONSTANT(ConstantVector), HANDLE_GLOBAL_VALUE(Function), ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue), HANDLE_CONSTANT_MARKER(ConstantLastVal, ConstantPtrAuth)`
  - Grep patterns: ConstantFirstVal, ConstantLastVal, ConstantDataFirstVal
- **[llvm]** Value added hasUseList method and changed use_empty behavior
  - Old: `bool materialized_use_empty() const { return UseList == nullptr; }`
  - New: `bool hasUseList() const { return !isa<ConstantData>(this); } bool materialized_use_empty() const { return UseList == nullptr; }`
  - Grep patterns: hasUseList, materialized_use_empty, materialized_use_begin, user_empty, materialized_user_begin, hasOneUse, addUse
- **[llvm]** Support headers now require LLVM_ABI annotations
  - Old: `static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();`
  - New: `LLVM_ABI static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();`
  - Grep patterns: AArch64AttributeParser, AMDGPUMetadata, ARMAttributeParser, ARMBuildAttributes, ARMWinEH, BalancedPartitioning, Base64, BinaryStreamError, BinaryStreamReader, BinaryStreamRef, BinaryStreamWriter, BlockFrequency, BranchProbability, BuryPointer, CSKYAttributeParser, CSKYAttributes, CachePruning, Caching, Chrono, CommandLine
- **[mlir]** LLVMCommon Pattern getStridedElementPtr signature changed
  - Old: `Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - New: `Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - Grep patterns: getStridedElementPtr

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat and APInt now require LLVM_ABI annotations for ABI stability
OLD_API: void print(raw_ostream &OS) const;
NEW_API: LLVM_ABI void print(raw_ostream &OS) const;
GREP_PATTERNS: APFloat::, APInt::, IEEEFloat::, DoubleAPFloat::
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFixedPoint API now requires LLVM_ABI annotations
OLD_API: APFixedPoint convert(const FixedPointSemantics &DstSema, bool *Overflow = nullptr) const;
NEW_API: LLVM_ABI APFixedPoint convert(const FixedPointSemantics &DstSema, bool *Overflow = nullptr) const;
GREP_PATTERNS: APFixedPoint::convert, APFixedPoint::add, APFixedPoint::sub, APFixedPoint::mul, APFixedPoint::div
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APSInt constructor signature changed to require FixedPointSemantics parameter
OLD_API: static APFixedPoint getFromIntValue(const APSInt &Value, bool *Overflow = nullptr);
NEW_API: LLVM_ABI static APFixedPoint getFromIntValue(const APSInt &Value, const FixedPointSemantics &DstFXSema, bool *Overflow = nullptr);
GREP_PATTERNS: getFromIntValue, getFromFloatValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IEEEFloat constructors now require LLVM_ABI and have new overloads
OLD_API: explicit IEEEFloat(double d);
NEW_API: LLVM_ABI explicit IEEEFloat(double d);
GREP_PATTERNS: IEEEFloat::IEEEFloat, IEEEFloat(const fltSemantics &, integerPart)
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IEEEFloat arithmetic operations removed from public API
OLD_API: opStatus add(const IEEEFloat &, roundingMode);
NEW_API: (removed - use APFloat wrapper instead)
GREP_PATTERNS: IEEEFloat::add, IEEEFloat::subtract, IEEEFloat::multiply, IEEEFloat::divide
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IEEEFloat conversion methods now require LLVM_ABI
OLD_API: opStatus convert(const fltSemantics &, roundingMode, bool *);
NEW_API: LLVM_ABI opStatus convert(const fltSemantics &, roundingMode, bool *);
GREP_PATTERNS: IEEEFloat::convert, IEEEFloat::convertToInteger, IEEEFloat::convertFromAPInt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt constructors now require LLVM_ABI annotations
OLD_API: APInt(unsigned numBits, ArrayRef<uint64_t> bigVal);
NEW_API: LLVM_ABI APInt(unsigned numBits, ArrayRef<uint64_t> bigVal);
GREP_PATTERNS: APInt::APInt, APInt(unsigned numBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt arithmetic operations now require LLVM_ABI
OLD_API: APInt udiv(const APInt &RHS) const;
NEW_API: LLVM_ABI APInt udiv(const APInt &RHS) const;
GREP_PATTERNS: APInt::udiv, APInt::sdiv, APInt::urem, APInt::srem, APInt::udivrem, APInt::sdivrem
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt bit manipulation methods now require LLVM_ABI
OLD_API: void flipBit(unsigned bitPosition);
NEW_API: LLVM_ABI void flipBit(unsigned bitPosition);
GREP_PATTERNS: APInt::flipBit, APInt::insertBits, APInt::extractBits, APInt::clearBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt slow-case helper methods now require LLVM_ABI
OLD_API: void shlSlowCase(unsigned ShiftAmt);
NEW_API: LLVM_ABI void shlSlowCase(unsigned ShiftAmt);
GREP_PATTERNS: SlowCase, initSlowCase, assignSlowCase, equalSlowCase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt static helper methods now require LLVM_ABI
OLD_API: static void tcSet(WordType *, WordType, unsigned);
NEW_API: LLVM_ABI static void tcSet(WordType *, WordType, unsigned);
GREP_PATTERNS: APInt::tc, tcSet, tcAssign, tcIsZero, tcExtractBit, tcMultiply, tcDivide
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt utility functions now require LLVM_ABI
OLD_API: APInt RoundDoubleToAPInt(double Double, unsigned width);
NEW_API: LLVM_ABI APInt RoundDoubleToAPInt(double Double, unsigned width);
GREP_PATTERNS: RoundDoubleToAPInt, RoundingSDiv, RoundingUDiv, SolveQuadraticEquationWrap, GetMostSignificantDifferentBit, ScaleBitMask
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt comparison methods now require LLVM_ABI
OLD_API: int compare(const APInt &RHS) const LLVM_READONLY;
NEW_API: LLVM_ABI int compare(const APInt &RHS) const LLVM_READONLY;
GREP_PATTERNS: APInt::compare, APInt::compareSigned
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt abds/abdu functions return type changed from const to non-const
OLD_API: inline const APInt abds(const APInt &A, const APInt &B)
NEW_API: inline APInt abds(const APInt &A, const APInt &B)
GREP_PATTERNS: abds, abdu
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt saturation arithmetic methods now require LLVM_ABI
OLD_API: APInt sadd_sat(const APInt &RHS) const;
NEW_API: LLVM_ABI APInt sadd_sat(const APInt &RHS) const;
GREP_PATTERNS: sadd_sat, uadd_sat, ssub_sat, usub_sat, smul_sat, umul_sat, sshl_sat, ushl_sat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt clearBits method added with LLVM_ABI
OLD_API: (method did not exist)
NEW_API: LLVM_ABI void clearBits(unsigned LoBit, unsigned HiBit)
GREP_PATTERNS: clearBits, clearBitsSlowCase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt concatSlowCase method removed
OLD_API: APInt concatSlowCase(const APInt &NewLSB) const;
NEW_API: (removed)
GREP_PATTERNS: concatSlowCase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APSInt constructor now requires LLVM_ABI
OLD_API: explicit APSInt(StringRef Str);
NEW_API: LLVM_ABI explicit APSInt(StringRef Str);
GREP_PATTERNS: APSInt::APSInt, APSInt(StringRef
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APSInt Profile method now requires LLVM_ABI
OLD_API: void Profile(FoldingSetNodeID &ID) const;
NEW_API: LLVM_ABI void Profile(FoldingSetNodeID &ID) const;
GREP_PATTERNS: APSInt::Profile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DeltaAlgorithm and DAGDeltaAlgorithm classes now require LLVM_ABI
OLD_API: class DeltaAlgorithm
NEW_API: class LLVM_ABI DeltaAlgorithm
GREP_PATTERNS: class DeltaAlgorithm, class DAGDeltaAlgorithm
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DeltaTree constructors and methods now require LLVM_ABI
OLD_API: DeltaTree();
NEW_API: LLVM_ABI DeltaTree();
GREP_PATTERNS: DeltaTree::DeltaTree, DeltaTree::AddDelta, DeltaTree::getDeltaAt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap now has keys() and values() methods
OLD_API: (methods did not exist)
NEW_API: inline auto keys(), inline auto values()
GREP_PATTERNS: DenseMap::keys, DenseMap::values, lookup_or, emplace_or_assign
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DynamicAPInt now requires LLVM_ABI
OLD_API: void static_assert_layout();
NEW_API: LLVM_ABI void static_assert_layout();
GREP_PATTERNS: DynamicAPInt::static_assert_layout, hash_value(const DynamicAPInt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FloatingPointMode functions removed or changed
OLD_API: FPClassTest fneg(FPClassTest Mask);
NEW_API: (removed)
GREP_PATTERNS: fneg, inverse_fabs, unknown_sign
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FoldingSetBase now requires LLVM_ABI and has move constructor
OLD_API: explicit FoldingSetBase(unsigned Log2InitSize = 6);
NEW_API: LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6); LLVM_ABI FoldingSetBase(FoldingSetBase &&Arg);
GREP_PATTERNS: FoldingSetBase::FoldingSetBase, FoldingSetBase::clear, FoldingSetBase::reserve, FoldingSetBase::RemoveNode
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FoldingSetNodeID methods now require LLVM_ABI
OLD_API: void AddString(StringRef String);
NEW_API: LLVM_ABI void AddString(StringRef String);
GREP_PATTERNS: FoldingSetNodeID::AddString, FoldingSetNodeID::AddNodeID, FoldingSetNodeID::operator==, FoldingSetNodeID::operator<
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ImmutableSet bitfield types changed to LLVM_PREFERRED_TYPE
OLD_API: bool IsMutable : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1;
GREP_PATTERNS: IsMutable, IsDigestCached, IsCanonicalized
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntEqClasses methods now require LLVM_ABI
OLD_API: void grow(unsigned N);
NEW_API: LLVM_ABI void grow(unsigned N);
GREP_PATTERNS: IntEqClasses::grow, IntEqClasses::join, IntEqClasses::findLeader, IntEqClasses::compress, IntEqClasses::uncompress
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntervalMap methods now require LLVM_ABI
OLD_API: IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);
NEW_API: LLVM_ABI IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);
GREP_PATTERNS: IntervalMap::distribute, IntervalMap::replaceRoot, IntervalMap::getLeftSibling, IntervalMap::moveLeft, IntervalMap::getRightSibling, IntervalMap::moveRight
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RewriteBuffer methods now require LLVM_ABI
OLD_API: void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);
NEW_API: LLVM_ABI void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);
GREP_PATTERNS: RewriteBuffer::RemoveText, RewriteBuffer::InsertText, RewriteBuffer::ReplaceText
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RewriteRope methods now require LLVM_ABI
OLD_API: RopePieceBTreeIterator(const void /*RopePieceBTreeNode*/ *N);
NEW_API: LLVM_ABI RopePieceBTreeIterator(const void /*RopePieceBTreeNode*/ *N);
GREP_PATTERNS: RopePieceBTreeIterator::RopePieceBTreeIterator, RopePieceBTreeIterator::MoveToNextPiece, RopePieceBTree::RopePieceBTree, RopePieceBTree::size, RopePieceBTree::clear, RopePieceBTree::insert, RopePieceBTree::erase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SlowDynamicAPInt now requires LLVM_ABI
OLD_API: explicit SlowDynamicAPInt(int64_t Val);
NEW_API: LLVM_ABI explicit SlowDynamicAPInt(int64_t Val);
GREP_PATTERNS: SlowDynamicAPInt::SlowDynamicAPInt, SlowDynamicAPInt::operator==, SlowDynamicAPInt::operator!=, SlowDynamicAPInt::operator>, SlowDynamicAPInt::operator<, SlowDynamicAPInt::ceilDiv, SlowDynamicAPInt::floorDiv, SlowDynamicAPInt::gcd
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallPtrSetImplBase now requires LLVM_ABI
OLD_API: SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);
NEW_API: LLVM_ABI SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);
GREP_PATTERNS: SmallPtrSetImplBase::SmallPtrSetImplBase, SmallPtrSetImplBase::insert_imp_big, SmallPtrSetImplBase::doFind, SmallPtrSetImplBase::shrink_and_clear, SmallPtrSetImplBase::Grow, SmallPtrSetImplBase::swap, SmallPtrSetImplBase::copyFrom, SmallPtrSetImplBase::moveFrom
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector now has DenseMapInfo specialization
OLD_API: (specialization did not exist)
NEW_API: template <typename T, unsigned N> struct DenseMapInfo<llvm::SmallVector<T, N>>
GREP_PATTERNS: DenseMapInfo<SmallVector>, SmallVector as DenseMap key
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector grow functions now require LLVM_ABI
OLD_API: void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);
NEW_API: LLVM_ABI void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);
GREP_PATTERNS: SmallVectorBase::mallocForGrow, SmallVectorBase::grow_pod
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Statistic functions now require LLVM_ABI
OLD_API: void EnableStatistics(bool DoPrintOnExit = true);
NEW_API: LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);
GREP_PATTERNS: EnableStatistics, AreStatisticsEnabled, PrintStatistics, PrintStatisticsJSON, GetStatistics, ResetStatistics, RegisterStatistic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringExtras functions now require LLVM_ABI
OLD_API: StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);
NEW_API: LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);
GREP_PATTERNS: StrInStrNoCase, getToken, SplitString, printEscapedString, printHTMLEscaped, printLowerCase, convertToSnakeFromCamelCase, convertToCamelFromSnakeCase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMap methods now require LLVM_ABI
OLD_API: StringMapImpl(unsigned InitSize, unsigned ItemSize);
NEW_API: LLVM_ABI StringMapImpl(unsigned InitSize, unsigned ItemSize);
GREP_PATTERNS: StringMapImpl::StringMapImpl, StringMapImpl::RehashTable, StringMapImpl::LookupBucketFor, StringMapImpl::FindKey, StringMapImpl::RemoveKey, StringMapImpl::init, StringMapImpl::hash
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef methods now require LLVM_ABI
OLD_API: bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);
NEW_API: LLVM_ABI bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);
GREP_PATTERNS: getAsUnsignedInteger, getAsSignedInteger, consumeUnsignedInteger, consumeSignedInteger, compare_insensitive, compare_numeric, edit_distance, starts_with_insensitive, ends_with_insensitive, find, find_insensitive, rfind, rfind_insensitive, find_first_of, find_first_not_of, find_last_of, find_last_not_of, count, getAsInteger, consumeInteger, getAsDouble, split
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TrieRawHashMap methods now require LLVM_ABI
OLD_API: void print(raw_ostream &OS) const;
NEW_API: LLVM_ABI void print(raw_ostream &OS) const;
GREP_PATTERNS: TrieRawHashMap::print, TrieRawHashMap::find, ThreadSafeTrieRawHashMapBase::ThreadSafeTrieRawHashMapBase, ThreadSafeTrieRawHashMapBase::destroyImpl, ThreadSafeTrieRawHashMapBase::getStartBit, ThreadSafeTrieRawHashMapBase::getNumBits, ThreadSafeTrieRawHashMapBase::getNumSlotUsed, ThreadSafeTrieRawHashMapBase::getNumTries
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Twine methods now require LLVM_ABI
OLD_API: std::string str() const;
NEW_API: (removed - use toVector or toNullTerminatedStringRef)
GREP_PATTERNS: Twine::str, Twine::toVector, Twine::toNullTerminatedStringRef, Twine::print, Twine::dump, Twine::printRepr, Twine::dumpRepr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: bit.h now includes __managarm__ in platform checks
OLD_API: defined(__OpenBSD__) || defined(__DragonFly__)
NEW_API: defined(__OpenBSD__) || defined(__DragonFly__) || defined(__managarm__)
GREP_PATTERNS: __managarm__
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout StructLayout changed from public to private TrailingObjects
OLD_API: class StructLayout final : public TrailingObjects<StructLayout, TypeSize>
NEW_API: class StructLayout final : private TrailingObjects<StructLayout, TypeSize>
GREP_PATTERNS: StructLayout, TrailingObjects
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout added address size helper methods
OLD_API: (methods did not exist)
NEW_API: unsigned getAddressSize(unsigned AS) const, unsigned getAddressSizeInBits(unsigned AS) const, IntegerType *getAddressType(LLVMContext &C, unsigned AddressSpace) const
GREP_PATTERNS: getAddressSize, getAddressSizeInBits, getAddressType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder added createVariantMemberType method
OLD_API: (method did not exist)
NEW_API: DIDerivedType *createVariantMemberType(DIScope *Scope, DINodeArray Elements, Constant *Discriminant, DIType *Ty);
GREP_PATTERNS: createVariantMemberType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfo processVariable signature changed
OLD_API: void processVariable(const Module &M, const DILocalVariable *DVI);
NEW_API: void processVariable(DILocalVariable *DVI);
GREP_PATTERNS: processVariable, processImportedEntity
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DerivedTypes added getWithSizeAndScalar method
OLD_API: (method did not exist)
NEW_API: static VectorType *getWithSizeAndScalar(VectorType *SizeTy, Type *EltTy)
GREP_PATTERNS: getWithSizeAndScalar
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GCStrategy now declares CollectorMetadataAnalysis as friend
OLD_API: (friend declaration did not exist)
NEW_API: friend class CollectorMetadataAnalysis;
GREP_PATTERNS: friend class CollectorMetadataAnalysis
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder removed TBAATag parameters from memory intrinsic methods
OLD_API: CallInst *CreateElementUnorderedAtomicMemSet(Value *Ptr, Value *Val, Align(Alignment), ElementSize, uint32_t ElementByteWidth, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)
NEW_API: CallInst *CreateElementUnorderedAtomicMemSet(Value *Ptr, Value *Val, uint64_t Size, Align Alignment, uint32_t ElementByteWidth, bool isVolatile = false, ...)
GREP_PATTERNS: CreateElementUnorderedAtomicMemSet, CreateMemTransferInst, CreateMemCpyInline, TBAATag
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InlineAsm added getAsmString and getConstraintString accessors
OLD_API: (methods did not exist)
NEW_API: StringRef getAsmString() const, StringRef getConstraintString() const
GREP_PATTERNS: getAsmString, getConstraintString
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst MemSetPatternIntrinsic renamed to MemSetPatternInst
OLD_API: class MemSetPatternIntrinsic : public MemIntrinsicBase<MemIntrinsic>
NEW_API: class MemSetPatternInst : public MemSetBase<MemIntrinsic>
GREP_PATTERNS: MemSetPatternIntrinsic, MemSetPatternInst
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td reordered objc intrinsic definitions
OLD_API: int_objc_unsafeClaimAutoreleasedReturnValue defined after int_objc_claimAutoreleasedReturnValue
NEW_API: int_objc_unsafeClaimAutoreleasedReturnValue defined before int_objc_claimAutoreleasedReturnValue
GREP_PATTERNS: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsAMDGPU.td added AMDGPULoadToLDS class
OLD_API: (class did not exist)
NEW_API: class AMDGPULoadToLDS
GREP_PATTERNS: AMDGPULoadToLDS
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsNVVM.td significantly refactored intrinsic definitions
OLD_API: class CP_ASYNC_BULK_TENSOR_G2S_INTR, class CP_ASYNC_BULK_TENSOR_S2G_INTR, class CP_ASYNC_BULK_TENSOR_PREFETCH_INTR, class CP_ASYNC_BULK_TENSOR_REDUCE_INTR, class NVVM_TCGEN05_LDST_NAME, class CVT_FF_TO_I16, class CVT_I16_TO_F16X2, class CVT_BF16X2_TO_I16, multiclass CP_ASYNC_SHARED_GLOBAL, class PTXReadSRegIntrinsic_r32, multiclass PTXReadSRegIntrinsic_v4i32, class PTXReadSRegIntrinsic_r64, class PTXReadNCSRegIntrinsic_r32, class PTXReadNCSRegIntrinsic_r64, class NVVM_WMMA_MMA, class NVVM_MMA
NEW_API: class TexVector, class NVVMBuiltin, multiclass CP_ASYNC_SHARED_GLOBAL (simplified), multiclass SurfaceStoreIntrinsics, class PTXReadSRegIntrinsic_r32 (simplified), multiclass PTXReadSRegIntrinsic_v4i32 (simplified), class PTXReadSRegIntrinsic_r64 (simplified), class PTXReadNCSRegIntrinsic_r32 (simplified), class PTXReadNCSRegIntrinsic_r64 (simplified), class NVVM_MMA (simplified), class DefaultAttrsIntrinsicFlags
GREP_PATTERNS: CP_ASYNC_BULK_TENSOR, NVVM_TCGEN05_LDST_NAME, CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16, PTXReadSRegIntrinsic, PTXReadNCSRegIntrinsic, NVVM_WMMA_MMA, NVVM_MMA, TexVector, NVVMBuiltin, DefaultAttrsIntrinsicFlags
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler added HybridPatchableTargetSuffix constant
OLD_API: (constant did not exist)
NEW_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target";
GREP_PATTERNS: HybridPatchableTargetSuffix
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata bitfield types changed to LLVM_PREFERRED_TYPE
OLD_API: bool IsResizable : 1; bool IsLarge : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsLarge : 1;
GREP_PATTERNS: IsResizable, IsLarge
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex now includes MemProfCommon header
OLD_API: (header not included)
NEW_API: #include "llvm/ProfileData/MemProfCommon.h"
GREP_PATTERNS: MemProfCommon, HasTailCall
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManagerImpl changed AnalysisResults insertion to try_emplace
OLD_API: bool Inserted; std::tie(RI, Inserted) = AnalysisResults.insert(std::make_pair(std::make_pair(ID, &IR)));
NEW_API: auto [RI, Inserted] = AnalysisResults.try_emplace(std::make_pair(ID, &IR));
GREP_PATTERNS: AnalysisResults.insert, AnalysisResults.try_emplace
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch match methods now const
OLD_API: template <typename OpTy> bool match(OpTy *V)
NEW_API: template <typename OpTy> bool match(OpTy *V) const
GREP_PATTERNS: PatternMatch::match, isValue, isOpType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Use destructor removed
OLD_API: ~Use()
NEW_API: (removed)
GREP_PATTERNS: Use::~Use
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: User bitfield types changed to LLVM_PREFERRED_TYPE
OLD_API: const bool HasHungOffUses : 1; const bool HasDescriptor : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1; LLVM_PREFERRED_TYPE(bool) const unsigned HasDescriptor : 1;
GREP_PATTERNS: HasHungOffUses, HasDescriptor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value.def reordered constant definitions
OLD_API: HANDLE_GLOBAL_VALUE(Function), HANDLE_GLOBAL_VALUE(GlobalAlias), HANDLE_GLOBAL_VALUE(GlobalIFunc), HANDLE_GLOBAL_VALUE(GlobalVariable), HANDLE_CONSTANT(BlockAddress), ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function), HANDLE_CONSTANT_MARKER(ConstantLastVal, ConstantTokenNone)
NEW_API: HANDLE_CONSTANT(ConstantArray), HANDLE_CONSTANT(ConstantStruct), HANDLE_CONSTANT(ConstantVector), HANDLE_GLOBAL_VALUE(Function), ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue), HANDLE_CONSTANT_MARKER(ConstantLastVal, ConstantPtrAuth)
GREP_PATTERNS: ConstantFirstVal, ConstantLastVal, ConstantDataFirstVal
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value added hasUseList method and changed use_empty behavior
OLD_API: bool materialized_use_empty() const { return UseList == nullptr; }
NEW_API: bool hasUseList() const { return !isa<ConstantData>(this); } bool materialized_use_empty() const { return UseList == nullptr; }
GREP_PATTERNS: hasUseList, materialized_use_empty, materialized_use_begin, user_empty, materialized_user_begin, hasOneUse, addUse
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support headers now require LLVM_ABI annotations
OLD_API: static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();
NEW_API: LLVM_ABI static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();
GREP_PATTERNS: AArch64AttributeParser, AMDGPUMetadata, ARMAttributeParser, ARMBuildAttributes, ARMWinEH, Allocator, BalancedPartitioning, Base64, BinaryStreamError, BinaryStreamReader, BinaryStreamRef, BinaryStreamWriter, BlockFrequency, BranchProbability, BuryPointer, COM, CRC, CSKYAttributeParser, CSKYAttributes, CachePruning, Caching, Chrono, CommandLine
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern getStridedElementPtr signature changed
OLD_API: Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)
NEW_API: Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)
GREP_PATTERNS: getStridedElementPtr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: