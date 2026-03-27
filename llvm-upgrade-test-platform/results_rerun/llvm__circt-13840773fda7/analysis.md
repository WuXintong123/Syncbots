# LLVM Changelog Analysis
**From:** 3c53adec68b3
**To:** f767f231e8ba

## Breaking Changes

- **[llvm/adt]** APFloatBase semantic accessors changed from functions to static const members
  - Old: `APFloatBase::IEEEhalf()`
  - New: `APFloatBase::semIEEEhalf`
  - Grep patterns: IEEEhalf(), BFloat(), IEEEsingle(), IEEEdouble(), IEEEquad(), PPCDoubleDouble(), Float8E5M2(), Float8E4M3(), x87DoubleExtended(), Bogus()
- **[llvm/adt]** BitVector iterator changed from forward to bidirectional with value_type change
  - Old: `BitVector::reference_iterator with value_type=int`
  - New: `BitVector::reference_iterator with value_type=unsigned`
  - Grep patterns: BitVector.*iterator_category, BitVector.*value_type
- **[llvm/adt]** Bitfields implementation simplified, removed Compressor template
  - Old: `BitPatterns, Compressor template classes`
  - New: `Direct bit manipulation with LowMask`
  - Grep patterns: BitPatterns, Compressor, pack\(, unpack\(
- **[llvm/adt]** BitmaskEnum now uses llvm::bit_width_constexpr instead of custom bitWidth
  - Old: `BitmaskEnumDetail::bitWidth()`
  - New: `llvm::bit_width_constexpr()`
  - Grep patterns: bitWidth\(, bit_width_constexpr
- **[llvm/adt]** Bitset constructor signature changed
  - Old: `Bitset(const StorageType &B)`
  - New: `Bitset(const std::array<uint64_t, (NumBits + 63) / 64> &B)`
  - Grep patterns: Bitset.*constructor, Bitset.*StorageType
- **[llvm/adt]** DenseMap copyFrom signature changed to accept DerivedT only
  - Old: `copyFrom(const DenseMapBase<OtherBaseT, ...> &other)`
  - New: `copyFrom(const DerivedT &other)`
  - Grep patterns: copyFrom\(
- **[llvm/adt]** DenseMap hash function calls changed to use KeyInfoT::getHashValue
  - Old: `getHashValue(Val)`
  - New: `KeyInfoT::getHashValue(Val)`
  - Grep patterns: getHashValue\(Val\), BucketNo.*getHashValue
- **[llvm/adt]** DenseMapIterator comparison operators now marked [[nodiscard]]
  - Old: `operator==(const DenseMapIterator &LHS, const DenseMapIterator &RHS)`
  - New: `[[nodiscard]] operator==(const DenseMapIterator &LHS, const DenseMapIterator &RHS)`
  - Grep patterns: DenseMapIterator.*operator==, DenseMapIterator.*operator!=
- **[llvm/adt]** FoldingSet AddInteger methods refactored to use AddIntegerImpl template
  - Old: `void AddInteger(long long I) { AddInteger((unsigned long long)I); }`
  - New: `void AddInteger(long long I) { AddIntegerImpl(I); }`
  - Grep patterns: AddInteger\(, AddIntegerImpl
- **[llvm/adt]** FunctionExtras IsSizeLessThanThreshold changed from type alias to constexpr bool
  - Old: `using IsSizeLessThanThresholdT = std::bool_constant<...>`
  - New: `static constexpr bool IsSizeLessThanThreshold = ...`
  - Grep patterns: IsSizeLessThanThresholdT, IsSizeLessThanThreshold
- **[llvm/adt]** GenericSSAContext ValueRefNull changed from pointer to value
  - Old: `static constexpr ValueRefT *ValueRefNull = {}`
  - New: `static constexpr ValueRefT ValueRefNull = {}`
  - Grep patterns: ValueRefNull
- **[llvm/adt]** ImmutableMap/ImmutableMapRef methods marked [[nodiscard]]
  - Old: `bool contains(key_type_ref K) const`
  - New: `[[nodiscard]] bool contains(key_type_ref K) const`
  - Grep patterns: ImmutableMap.*contains, ImmutableMap.*operator==, ImmutableMap.*isEmpty
- **[llvm/adt]** ImmutableSet ImutContainerInfo inheritance changed from public to template specialization
  - Old: `struct ImutContainerInfo : public ImutProfileInfo<T>`
  - New: `template <typename T> struct ImutContainerInfo : ImutProfileInfo<T>`
  - Grep patterns: ImutContainerInfo.*public ImutProfileInfo
- **[llvm/adt]** IndexedMap refactored with detail::IdentityIndex and renamed members
  - Old: `IndexedMap with toIndex_, storage_, nullVal_`
  - New: `IndexedMap with ToIndex, Storage, NullVal`
  - Grep patterns: toIndex_, storage_, nullVal_, ToIndex, Storage, NullVal
- **[llvm/adt]** IntervalTree PointTypeIsValid changed from bool_constant to is_fundamental
  - Old: `using PointTypeIsValid = std::bool_constant<std::is_fundamental<T>::value>`
  - New: `template <typename T> using PointTypeIsValid = std::is_fundamental<T>`
  - Grep patterns: PointTypeIsValid
- **[llvm/adt]** MapVector methods marked [[nodiscard]]
  - Old: `VectorType takeVector()`
  - New: `[[nodiscard]] VectorType takeVector()`
  - Grep patterns: MapVector.*takeVector, MapVector.*getArrayRef, MapVector.*empty
- **[llvm/adt]** PackedVector simplified, removed PackedVectorBase specializations
  - Old: `class PackedVector : public PackedVectorBase<T, BitNum, BitVectorTy, isSigned>`
  - New: `class PackedVector with inline getValue/setValue`
  - Grep patterns: PackedVectorBase, PackedVector.*public PackedVectorBase
- **[llvm/adt]** PointerUnion DenseMapInfo uses TypeAtIndex instead of GetFirstType
  - Old: `using FirstInfo = DenseMapInfo<typename pointer_union_detail::GetFirstType<PTs...>::type>`
  - New: `using FirstInfo = DenseMapInfo<TypeAtIndex<0, PTs...>>`
  - Grep patterns: GetFirstType, TypeAtIndex
- **[llvm/adt]** Sequence include changed to use STLForwardCompat for to_underlying
  - Old: `std::underlying_type_t<Enum>`
  - New: `llvm::to_underlying`
  - Grep patterns: to_underlying
- **[llvm/adt]** SetVector methods marked [[nodiscard]]
  - Old: `ArrayRef<value_type> getArrayRef() const`
  - New: `[[nodiscard]] ArrayRef<value_type> getArrayRef() const`
  - Grep patterns: SetVector.*getArrayRef, SetVector.*takeVector, SetVector.*empty
- **[llvm/adt]** SmallPtrSet iterator refactored with DebugEpochBase integration
  - Old: `class SmallPtrSetIteratorImpl with Bucket, End members`
  - New: `class SmallPtrSetIteratorImpl with DebugEpochBase::HandleBase`
  - Grep patterns: SmallPtrSetIteratorImpl, SmallPtrSetIterator.*DebugEpochBase
- **[llvm/adt]** SmallPtrSet RoundUpToPowerOfTwo replaced with bit_ceil_constexpr
  - Old: `static constexpr size_t RoundUpToPowerOfTwo(size_t X)`
  - New: `static constexpr size_t SmallSizePowTwo = llvm::bit_ceil_constexpr(SmallSize)`
  - Grep patterns: RoundUpToPowerOfTwo, bit_ceil_constexpr
- **[llvm/adt]** SmallSet contains method marked [[nodiscard]]
  - Old: `bool contains(const T &V) const`
  - New: `[[nodiscard]] bool contains(const T &V) const`
  - Grep patterns: SmallSet.*contains, SmallSet.*operator==
- **[llvm/adt]** SmallVector assertSafeToReferenceAfterClear signature changed
  - Old: `void assertSafeToReferenceAfterClear(const T *From, const T *To)`
  - New: `template <class ItTy> void assertSafeToReferenceAfterClear(ItTy From, ItTy To)`
  - Grep patterns: assertSafeToReferenceAfterClear
- **[llvm/adt]** SparseMultiSet include changed from identity.h to STLForwardCompat.h
  - Old: `#include "llvm/ADT/identity.h"`
  - New: `#include "llvm/ADT/STLForwardCompat.h"`
  - Grep patterns: SparseMultiSet.*identity.h, SparseMultiSet.*STLForwardCompat.h
- **[llvm/adt]** SparseSet include changed from identity.h to STLForwardCompat.h
  - Old: `#include "llvm/ADT/identity.h"`
  - New: `#include "llvm/ADT/STLForwardCompat.h"`
  - Grep patterns: SparseSet.*identity.h, SparseSet.*STLForwardCompat.h
- **[llvm/adt]** SparseSet contains method marked [[nodiscard]]
  - Old: `bool contains(const KeyT &Key) const`
  - New: `[[nodiscard]] bool contains(const KeyT &Key) const`
  - Grep patterns: SparseSet.*contains
- **[llvm/adt]** StringMap methods marked [[nodiscard]]
  - Old: `unsigned getNumBuckets() const`
  - New: `[[nodiscard]] unsigned getNumBuckets() const`
  - Grep patterns: StringMap.*getNumBuckets, StringMap.*getNumItems, StringMap.*empty, StringMap.*size, StringMap.*find, StringMap.*lookup, StringMap.*contains
- **[llvm/adt]** StringSet contains method marked [[nodiscard]]
  - Old: `bool contains(StringRef key) const`
  - New: `[[nodiscard]] bool contains(StringRef key) const`
  - Grep patterns: StringSet.*contains
- **[llvm/adt]** StringSwitch refactored with deprecated Case methods and initializer_list support
  - Old: `Case(StringLiteral S, T &Value)`
  - New: `[[deprecated]] Case(StringLiteral S, T &Value) with initializer_list support`
  - Grep patterns: StringSwitch.*Case\(, StringSwitch.*CaseLower\(, StringSwitch.*deprecated
- **[llvm/adt]** Twine operator+ parameter changed from const StringRef & to StringRef
  - Old: `inline Twine operator+(const char *LHS, const StringRef &RHS)`
  - New: `inline Twine operator+(const char *LHS, StringRef RHS)`
  - Grep patterns: Twine.*operator\+.*StringRef
- **[llvm/adt]** bit.h popcount made constexpr
  - Old: `template <typename T> [[nodiscard]] inline int popcount(T Value) noexcept`
  - New: `template <typename T> [[nodiscard]] constexpr int popcount(T Value) noexcept`
  - Grep patterns: popcount.*constexpr
- **[llvm/adt]** identity.h header removed, functionality moved to STLForwardCompat.h
  - Old: `#include "llvm/ADT/identity.h"`
  - New: `#include "llvm/ADT/STLForwardCompat.h"`
  - Grep patterns: identity.h, llvm::identity
- **[llvm/ir]** CFG iterator value_type and pointer changed
  - Old: `using value_type = Ptr; using pointer = Ptr`
  - New: `using value_type = Ptr *; using pointer = Ptr`
  - Grep patterns: CFG.*value_type, CFG.*pointer
- **[llvm/ir]** DIBuilder createCompileUnit signature changed to use DISourceLanguageName
  - Old: `createCompileUnit(unsigned Lang, DIFile *File, ...)`
  - New: `createCompileUnit(DISourceLanguageName Lang, DIFile *File, ...)`
  - Grep patterns: createCompileUnit.*DISourceLanguageName
- **[llvm/ir]** DebugInfo compile_units, subprograms, types, scopes methods removed
  - Old: `iterator_range<compile_unit_iterator> compile_units() const`
  - New: `N/A (methods removed)`
  - Grep patterns: compile_units\(\), subprograms\(\), types\(\), scopes\(\)
- **[llvm/ir]** IRBuilder CreateLogicalAnd/Or signatures changed
  - Old: `Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "")`
  - New: `Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "", MDNode *BranchWeights = nullptr)`
  - Grep patterns: CreateLogicalAnd, CreateLogicalOr, CreateSelectWithUnknownProfile
- **[llvm/ir]** InstrTypes CastInst parameters changed from SrcIntPtrTy/MidIntPtrTy/DstIntPtrTy to DataLayout
  - Old: `Type *SrcIntPtrTy, Type *MidIntPtrTy, Type *DstIntPtrTy`
  - New: `const DataLayout *DL`
  - Grep patterns: SrcIntPtrTy, MidIntPtrTy, DstIntPtrTy, DataLayout.*DL
- **[llvm/ir]** PatternMatch m_MaskedLoad/Store/Gather signatures changed
  - Old: `m_MaskedLoad(const Opnd0 &Op0, const Opnd1 &Op1, const Opnd2 &Op2, const Opnd3 &Op3)`
  - New: `m_MaskedLoad(const Opnd0 &Op0, const Opnd1 &Op1, const Opnd2 &Op2)`
  - Grep patterns: m_MaskedLoad, m_MaskedStore, m_MaskedGather, m_VectorInsert
- **[llvm/ir]** RuntimeLibcalls.td LibmLongDoubleLibCall macro changed
  - Old: `multiclass LibmLongDoubleLibCall<string libcall_basename = !toupper(NAME), ...>`
  - New: `multiclass LibmLongDoubleLibCall<string libcall_basename = !toupper(!substr(NAME, 0, !sub(!size(NAME), 1))), ...>`
  - Grep patterns: LibmLongDoubleLibCall, nearbyint, llrint
- **[llvm/ir]** ValueMap refactored with ValueMapIteratorImpl template
  - Old: `class ValueMapIterator; class ValueMapConstIterator`
  - New: `template <typename DenseMapT, typename KeyT, bool IsConst> class ValueMapIteratorImpl`
  - Grep patterns: ValueMapIterator, ValueMapConstIterator, ValueMapIteratorImpl
- **[llvm/support]** BinaryStreamWriter include changed to use STLForwardCompat
  - Old: `std::underlying_type_t<T>`
  - New: `llvm::to_underlying`
  - Grep patterns: BinaryStreamWriter.*to_underlying
- **[llvm/support]** Caching include changed to include MemoryBuffer.h
  - Old: `class MemoryBuffer; (forward declaration)`
  - New: `#include "llvm/Support/MemoryBuffer.h"`
  - Grep patterns: Caching.*MemoryBuffer.h
- **[llvm/support]** Casting struct inheritance changed from public to direct
  - Old: `struct UniquePtrCast : public CastIsPossible<To, From *>`
  - New: `struct UniquePtrCast : CastIsPossible<To, From *>`
  - Grep patterns: Casting.*public CastIsPossible, Casting.*public OptionalValueCast
- **[llvm/support]** CrashRecoveryContext RunSafely methods removed
  - Old: `bool RunSafely(void (*Fn)(void*), void *UserData)`
  - New: `N/A (methods removed)`
  - Grep patterns: RunSafely, RunSafelyOnThread
- **[llvm/support]** DOTGraphTraits made template class
  - Old: `struct DOTGraphTraits : public DefaultDOTGraphTraits`
  - New: `template <typename Ty> struct DOTGraphTraits : DefaultDOTGraphTraits`
  - Grep patterns: DOTGraphTraits.*template, DOTGraphTraits.*public DefaultDOTGraphTraits
- **[llvm/support]** DataExtractor Uint24 constructors changed to member initializers
  - Old: `Uint24(uint8_t U) { ... }`
  - New: `Uint24(uint8_t U) : Bytes{U, U, U} {}`
  - Grep patterns: Uint24.*Bytes
- **[llvm/support]** DebugLog LLVM_ATTRIBUTE_UNUSED replaced with [[maybe_unused]]
  - Old: `static LLVM_ATTRIBUTE_UNUSED bool ldbgIsCurrentDebugType(...)`
  - New: `[[maybe_unused]] static bool ldbgIsCurrentDebugType(...)`
  - Grep patterns: DebugLog.*LLVM_ATTRIBUTE_UNUSED, DebugLog.*maybe_unused
- **[llvm/support]** ELFAttrParser destructors changed from virtual to override
  - Old: `virtual ~ELFCompactAttrParser()`
  - New: `~ELFCompactAttrParser() override`
  - Grep patterns: ELFAttrParser.*virtual.*~, ELFAttrParser.*override
- **[llvm/support]** ELFAttributes SubsectionAndTagToTagName constructor changed
  - Old: `SubsectionAndTagToTagName(StringRef SN, unsigned Tg, StringRef TN) : ...`
  - New: `SubsectionAndTagToTagName(StringRef SN, unsigned Tg, StringRef TN) : SubsectionName(SN), Tag(Tg), TagName(TN) {}`
  - Grep patterns: SubsectionAndTagToTagName.*constructor
- **[llvm/support]** Endian byte_swap and read methods marked deprecated
  - Old: `[[nodiscard]] inline value_type byte_swap(value_type value)`
  - New: `[[nodiscard]] LLVM_DEPRECATED(...) inline value_type byte_swap(value_type value)`
  - Grep patterns: Endian.*byte_swap.*LLVM_DEPRECATED, Endian.*read.*LLVM_DEPRECATED
- **[llvm/support]** FileSystem make_absolute moved to Path.h
  - Old: `#include "llvm/Support/FileSystem.h"`
  - New: `#include "llvm/Support/Path.h"`
  - Grep patterns: make_absolute, FileSystem.h, Path.h
- **[llvm/support]** Format validate_format_parameters replaced with detail::decay_if_c_char_array
  - Old: `struct validate_format_parameters`
  - New: `namespace detail with decay_if_c_char_array`
  - Grep patterns: validate_format_parameters, decay_if_c_char_array
- **[llvm/support]** FormatAdapters ErrorAdapter destructor changed from virtual to override
  - Old: `virtual ~ErrorAdapter()`
  - New: `~ErrorAdapter() override`
  - Grep patterns: ErrorAdapter.*virtual.*~, ErrorAdapter.*override
- **[llvm/support]** FormatProviders type traits changed from bool_constant to is_* types
  - Old: `struct use_char_formatter : public std::bool_constant<std::is_same_v<T, char>>`
  - New: `struct use_char_formatter : public std::is_same<T, char>`
  - Grep patterns: FormatProviders.*bool_constant, FormatProviders.*is_same, FormatProviders.*is_convertible

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: APFloatBase semantic accessors changed from functions to static const members
OLD_API: APFloatBase::IEEEhalf()
NEW_API: APFloatBase::semIEEEhalf
GREP_PATTERNS: IEEEhalf(), BFloat(), IEEEsingle(), IEEEdouble(), IEEEquad(), PPCDoubleDouble(), Float8E5M2(), Float8E4M3(), x87DoubleExtended(), Bogus()
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: BitVector iterator changed from forward to bidirectional with value_type change
OLD_API: BitVector::reference_iterator with value_type=int
NEW_API: BitVector::reference_iterator with value_type=unsigned
GREP_PATTERNS: BitVector.*iterator_category, BitVector.*value_type
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: Bitfields implementation simplified, removed Compressor template
OLD_API: BitPatterns, Compressor template classes
NEW_API: Direct bit manipulation with LowMask
GREP_PATTERNS: BitPatterns, Compressor, pack\(, unpack\(
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: BitmaskEnum now uses llvm::bit_width_constexpr instead of custom bitWidth
OLD_API: BitmaskEnumDetail::bitWidth()
NEW_API: llvm::bit_width_constexpr()
GREP_PATTERNS: bitWidth\(, bit_width_constexpr
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: Bitset constructor signature changed
OLD_API: Bitset(const StorageType &B)
NEW_API: Bitset(const std::array<uint64_t, (NumBits + 63) / 64> &B)
GREP_PATTERNS: Bitset.*constructor, Bitset.*StorageType
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: DenseMap added shrink_and_clear method and planShrinkAndClear
OLD_API: shrink_and_clear() implementation in derived class
NEW_API: planShrinkAndClear() returns pair<bool, unsigned>
GREP_PATTERNS: shrink_and_clear, planShrinkAndClear
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: DenseMap copyFrom signature changed to accept DerivedT only
OLD_API: copyFrom(const DenseMapBase<OtherBaseT, ...> &other)
NEW_API: copyFrom(const DerivedT &other)
GREP_PATTERNS: copyFrom\(
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: DenseMap hash function calls changed to use KeyInfoT::getHashValue
OLD_API: getHashValue(Val)
NEW_API: KeyInfoT::getHashValue(Val)
GREP_PATTERNS: getHashValue\(Val\), BucketNo.*getHashValue
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: DenseMapIterator comparison operators now marked [[nodiscard]]
OLD_API: operator==(const DenseMapIterator &LHS, const DenseMapIterator &RHS)
NEW_API: [[nodiscard]] operator==(const DenseMapIterator &LHS, const DenseMapIterator &RHS)
GREP_PATTERNS: DenseMapIterator.*operator==, DenseMapIterator.*operator!=
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: FoldingSet AddInteger methods refactored to use AddIntegerImpl template
OLD_API: void AddInteger(long long I) { AddInteger((unsigned long long)I); }
NEW_API: void AddInteger(long long I) { AddIntegerImpl(I); }
GREP_PATTERNS: AddInteger\(, AddIntegerImpl
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: FunctionExtras IsSizeLessThanThreshold changed from type alias to constexpr bool
OLD_API: using IsSizeLessThanThresholdT = std::bool_constant<...>
NEW_API: static constexpr bool IsSizeLessThanThreshold = ...
GREP_PATTERNS: IsSizeLessThanThresholdT, IsSizeLessThanThreshold
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: GenericSSAContext ValueRefNull changed from pointer to value
OLD_API: static constexpr ValueRefT *ValueRefNull = {}
NEW_API: static constexpr ValueRefT ValueRefNull = {}
GREP_PATTERNS: ValueRefNull
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: ImmutableMap/ImmutableMapRef methods marked [[nodiscard]]
OLD_API: bool contains(key_type_ref K) const
NEW_API: [[nodiscard]] bool contains(key_type_ref K) const
GREP_PATTERNS: ImmutableMap.*contains, ImmutableMap.*operator==, ImmutableMap.*isEmpty
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: ImmutableSet ImutContainerInfo inheritance changed from public to template specialization
OLD_API: struct ImutContainerInfo : public ImutProfileInfo<T>
NEW_API: template <typename T> struct ImutContainerInfo : ImutProfileInfo<T>
GREP_PATTERNS: ImutContainerInfo.*public ImutProfileInfo
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: IndexedMap refactored with detail::IdentityIndex and renamed members
OLD_API: IndexedMap with toIndex_, storage_, nullVal_
NEW_API: IndexedMap with ToIndex, Storage, NullVal
GREP_PATTERNS: toIndex_, storage_, nullVal_, ToIndex, Storage, NullVal
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: IntervalTree PointTypeIsValid changed from bool_constant to is_fundamental
OLD_API: using PointTypeIsValid = std::bool_constant<std::is_fundamental<T>::value>
NEW_API: template <typename T> using PointTypeIsValid = std::is_fundamental<T>
GREP_PATTERNS: PointTypeIsValid
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: MapVector methods marked [[nodiscard]]
OLD_API: VectorType takeVector()
NEW_API: [[nodiscard]] VectorType takeVector()
GREP_PATTERNS: MapVector.*takeVector, MapVector.*getArrayRef, MapVector.*empty
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: PackedVector simplified, removed PackedVectorBase specializations
OLD_API: class PackedVector : public PackedVectorBase<T, BitNum, BitVectorTy, isSigned>
NEW_API: class PackedVector with inline getValue/setValue
GREP_PATTERNS: PackedVectorBase, PackedVector.*public PackedVectorBase
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: PointerUnion DenseMapInfo uses TypeAtIndex instead of GetFirstType
OLD_API: using FirstInfo = DenseMapInfo<typename pointer_union_detail::GetFirstType<PTs...>::type>
NEW_API: using FirstInfo = DenseMapInfo<TypeAtIndex<0, PTs...>>
GREP_PATTERNS: GetFirstType, TypeAtIndex
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: RadixTree new container added to ADT
OLD_API: N/A
NEW_API: template <typename KeyType, typename T> class RadixTree
GREP_PATTERNS: RadixTree, RadixTree.*emplace, RadixTree.*find_prefixes
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: STLExtras added accumulate, sum_of, product_of functions
OLD_API: N/A
NEW_API: auto accumulate(R &&Range, E &&Init, BinaryOp &&Op)
GREP_PATTERNS: accumulate\(, sum_of\(, product_of\(
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: STLForwardCompat added mathematical constants in numbers namespace
OLD_API: N/A
NEW_API: namespace numbers with e_v, pi_v, sqrt2_v, etc.
GREP_PATTERNS: numbers::e, numbers::pi, numbers::sqrt2
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: Sequence include changed to use STLForwardCompat for to_underlying
OLD_API: std::underlying_type_t<Enum>
NEW_API: llvm::to_underlying
GREP_PATTERNS: to_underlying
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SetVector methods marked [[nodiscard]]
OLD_API: ArrayRef<value_type> getArrayRef() const
NEW_API: [[nodiscard]] ArrayRef<value_type> getArrayRef() const
GREP_PATTERNS: SetVector.*getArrayRef, SetVector.*takeVector, SetVector.*empty
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallPtrSet iterator refactored with DebugEpochBase integration
OLD_API: class SmallPtrSetIteratorImpl with Bucket, End members
NEW_API: class SmallPtrSetIteratorImpl with DebugEpochBase::HandleBase
GREP_PATTERNS: SmallPtrSetIteratorImpl, SmallPtrSetIterator.*DebugEpochBase
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallPtrSet RoundUpToPowerOfTwo replaced with bit_ceil_constexpr
OLD_API: static constexpr size_t RoundUpToPowerOfTwo(size_t X)
NEW_API: static constexpr size_t SmallSizePowTwo = llvm::bit_ceil_constexpr(SmallSize)
GREP_PATTERNS: RoundUpToPowerOfTwo, bit_ceil_constexpr
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallSet contains method marked [[nodiscard]]
OLD_API: bool contains(const T &V) const
NEW_API: [[nodiscard]] bool contains(const T &V) const
GREP_PATTERNS: SmallSet.*contains, SmallSet.*operator==
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallVector assertSafeToReferenceAfterClear signature changed
OLD_API: void assertSafeToReferenceAfterClear(const T *From, const T *To)
NEW_API: template <class ItTy> void assertSafeToReferenceAfterClear(ItTy From, ItTy To)
GREP_PATTERNS: assertSafeToReferenceAfterClear
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallVector added assign(ArrayRef<U> AR) method
OLD_API: N/A
NEW_API: void assign(ArrayRef<U> AR)
GREP_PATTERNS: SmallVector.*assign\(ArrayRef
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SparseMultiSet include changed from identity.h to STLForwardCompat.h
OLD_API: #include "llvm/ADT/identity.h"
NEW_API: #include "llvm/ADT/STLForwardCompat.h"
GREP_PATTERNS: SparseMultiSet.*identity.h, SparseMultiSet.*STLForwardCompat.h
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SparseSet include changed from identity.h to STLForwardCompat.h
OLD_API: #include "llvm/ADT/identity.h"
NEW_API: #include "llvm/ADT/STLForwardCompat.h"
GREP_PATTERNS: SparseSet.*identity.h, SparseSet.*STLForwardCompat.h
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SparseSet contains method marked [[nodiscard]]
OLD_API: bool contains(const KeyT &Key) const
NEW_API: [[nodiscard]] bool contains(const KeyT &Key) const
GREP_PATTERNS: SparseSet.*contains
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: StringExtras ListSeparator added Prefix parameter
OLD_API: ListSeparator(StringRef Separator = ", ")
NEW_API: ListSeparator(StringRef Separator = ", ", StringRef Prefix = "")
GREP_PATTERNS: ListSeparator.*Prefix
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: StringMap methods marked [[nodiscard]]
OLD_API: unsigned getNumBuckets() const
NEW_API: [[nodiscard]] unsigned getNumBuckets() const
GREP_PATTERNS: StringMap.*getNumBuckets, StringMap.*getNumItems, StringMap.*empty, StringMap.*size, StringMap.*find, StringMap.*lookup, StringMap.*contains
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: StringSet contains method marked [[nodiscard]]
OLD_API: bool contains(StringRef key) const
NEW_API: [[nodiscard]] bool contains(StringRef key) const
GREP_PATTERNS: StringSet.*contains
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: StringSwitch refactored with deprecated Case methods and initializer_list support
OLD_API: Case(StringLiteral S, T &Value)
NEW_API: [[deprecated]] Case(StringLiteral S, T &Value) with initializer_list support
GREP_PATTERNS: StringSwitch.*Case\(, StringSwitch.*CaseLower\(, StringSwitch.*deprecated
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: StringTable Iterator assignment operators added
OLD_API: N/A
NEW_API: constexpr Iterator &operator=(const Iterator &RHS) = default
GREP_PATTERNS: StringTable.*Iterator.*operator=
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: Twine operator+ parameter changed from const StringRef & to StringRef
OLD_API: inline Twine operator+(const char *LHS, const StringRef &RHS)
NEW_API: inline Twine operator+(const char *LHS, StringRef RHS)
GREP_PATTERNS: Twine.*operator\+.*StringRef
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: TypeSwitch include added for ErrorHandling
OLD_API: N/A
NEW_API: #include "llvm/Support/ErrorHandling.h"
GREP_PATTERNS: TypeSwitch.*ErrorHandling
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: bit.h popcount made constexpr
OLD_API: template <typename T> [[nodiscard]] inline int popcount(T Value) noexcept
NEW_API: template <typename T> [[nodiscard]] constexpr int popcount(T Value) noexcept
GREP_PATTERNS: popcount.*constexpr
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: bit.h added countr_zero_constexpr, bit_width_constexpr, bit_ceil_constexpr
OLD_API: N/A
NEW_API: countr_zero_constexpr, bit_width_constexpr, bit_ceil_constexpr
GREP_PATTERNS: countr_zero_constexpr, bit_width_constexpr, bit_ceil_constexpr
---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: identity.h header removed, functionality moved to STLForwardCompat.h
OLD_API: #include "llvm/ADT/identity.h"
NEW_API: #include "llvm/ADT/STLForwardCompat.h"
GREP_PATTERNS: identity.h, llvm::identity
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: AutoUpgrade added copyModuleAttrToFunctions function
OLD_API: N/A
NEW_API: void copyModuleAttrToFunctions(Module &M)
GREP_PATTERNS: copyModuleAttrToFunctions
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: CFG iterator value_type and pointer changed
OLD_API: using value_type = Ptr; using pointer = Ptr *
NEW_API: using value_type = Ptr *; using pointer = Ptr **
GREP_PATTERNS: CFG.*value_type, CFG.*pointer
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: ConstantFPRange added getWithoutNaN, cast, flushDenormals methods
OLD_API: N/A
NEW_API: ConstantFPRange getWithoutNaN() const
GREP_PATTERNS: ConstantFPRange.*getWithoutNaN, ConstantFPRange.*cast, ConstantFPRange.*flushDenormals
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DIBuilder createCompileUnit signature changed to use DISourceLanguageName
OLD_API: createCompileUnit(unsigned Lang, DIFile *File, ...)
NEW_API: createCompileUnit(DISourceLanguageName Lang, DIFile *File, ...)
GREP_PATTERNS: createCompileUnit.*DISourceLanguageName
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DebugInfo compile_units, subprograms, types, scopes methods removed
OLD_API: iterator_range<compile_unit_iterator> compile_units() const
NEW_API: N/A (methods removed)
GREP_PATTERNS: compile_units\(\), subprograms\(\), types\(\), scopes\(\)
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DebugInfoMetadata added DISourceLanguageName class
OLD_API: unsigned SourceLanguage
NEW_API: DISourceLanguageName SourceLanguage
GREP_PATTERNS: DISourceLanguageName, getSourceLanguage\(\)
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DiagnosticInfo added BranchProbability argument support
OLD_API: N/A
NEW_API: LLVM_ABI Argument(StringRef Key, BranchProbability P)
GREP_PATTERNS: DiagnosticInfo.*BranchProbability
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: FixedMetadataKinds added MD_captures and MD_alloc_token
OLD_API: N/A
NEW_API: LLVM_FIXED_MD_KIND(MD_captures, "captures", 44)
GREP_PATTERNS: MD_captures, MD_alloc_token
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: IRBuilder CreateLogicalAnd/Or signatures changed
OLD_API: Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "")
NEW_API: Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "", MDNode *BranchWeights = nullptr)
GREP_PATTERNS: CreateLogicalAnd, CreateLogicalOr, CreateSelectWithUnknownProfile
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: InstrTypes CastInst parameters changed from SrcIntPtrTy/MidIntPtrTy/DstIntPtrTy to DataLayout
OLD_API: Type *SrcIntPtrTy, Type *MidIntPtrTy, Type *DstIntPtrTy
NEW_API: const DataLayout *DL
GREP_PATTERNS: SrcIntPtrTy, MidIntPtrTy, DstIntPtrTy, DataLayout.*DL
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: Instructions include ProfDataUtils.h
OLD_API: N/A
NEW_API: #include "llvm/IR/ProfDataUtils.h"
GREP_PATTERNS: Instructions.*ProfDataUtils
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: IntrinsicInst added isMin, isMax methods
OLD_API: N/A
NEW_API: static bool isMin(Intrinsic::ID ID)
GREP_PATTERNS: IntrinsicInst.*isMin, IntrinsicInst.*isMax
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: Metadata added CaptureComponents and capture-related functions
OLD_API: N/A
NEW_API: enum class CaptureComponents; toCaptureComponents; fromCaptureComponents
GREP_PATTERNS: CaptureComponents, toCaptureComponents, fromCaptureComponents
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: ModuleSummaryIndex added GlobalValueSummaryInfo::HasLocal and related methods
OLD_API: N/A
NEW_API: bool HasLocal; void addSummary; void verifyLocal
GREP_PATTERNS: GlobalValueSummaryInfo.*HasLocal, GlobalValueSummaryInfo.*addSummary, GlobalValueSummaryInfo.*verifyLocal
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: ModuleSummaryIndex added WithInternalizeAndPromote flag
OLD_API: N/A
NEW_API: bool WithInternalizeAndPromote; bool withInternalizeAndPromote(); void setWithInternalizeAndPromote()
GREP_PATTERNS: WithInternalizeAndPromote, withInternalizeAndPromote
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: NVVMIntrinsicUtils added FPToIntegerIntrinsicNaNZero function
OLD_API: N/A
NEW_API: inline bool FPToIntegerIntrinsicNaNZero(Intrinsic::ID IntrinsicID)
GREP_PATTERNS: FPToIntegerIntrinsicNaNZero
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: PatternMatch added Splat_match, m_ConstantSplat, m_PtrToAddr, m_PtrToIntOrAddr
OLD_API: N/A
NEW_API: template <typename SubPattern_t> struct Splat_match
GREP_PATTERNS: Splat_match, m_ConstantSplat, m_PtrToAddr, m_PtrToIntOrAddr
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: PatternMatch m_MaskedLoad/Store/Gather signatures changed
OLD_API: m_MaskedLoad(const Opnd0 &Op0, const Opnd1 &Op1, const Opnd2 &Op2, const Opnd3 &Op3)
NEW_API: m_MaskedLoad(const Opnd0 &Op0, const Opnd1 &Op1, const Opnd2 &Op2)
GREP_PATTERNS: m_MaskedLoad, m_MaskedStore, m_MaskedGather, m_VectorInsert
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: ProfDataUtils added setFittedBranchWeights and setExplicitlyUnknownBranchWeightsIfProfiled
OLD_API: void setBranchWeights(Instruction &I, ArrayRef<uint64_t> Weights, bool IsExpected)
NEW_API: void setFittedBranchWeights(Instruction &I, ArrayRef<uint64_t> Weights, bool IsExpected, bool ElideAllZero = false)
GREP_PATTERNS: setFittedBranchWeights, setExplicitlyUnknownBranchWeightsIfProfiled, ElideAllZero
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: RuntimeLibcalls added LibcallImplBitset class
OLD_API: N/A
NEW_API: class LibcallImplBitset : public Bitset<RTLIB::NumLibcallImpls>
GREP_PATTERNS: LibcallImplBitset, isAvailable, setAvailable
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: RuntimeLibcalls.td LibmLongDoubleLibCall macro changed
OLD_API: multiclass LibmLongDoubleLibCall<string libcall_basename = !toupper(NAME), ...>
NEW_API: multiclass LibmLongDoubleLibCall<string libcall_basename = !toupper(!substr(NAME, 0, !sub(!size(NAME), 1))), ...>
GREP_PATTERNS: LibmLongDoubleLibCall, rint, nearbyint, lrint, llrint
---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: ValueMap refactored with ValueMapIteratorImpl template
OLD_API: class ValueMapIterator; class ValueMapConstIterator
NEW_API: template <typename DenseMapT, typename KeyT, bool IsConst> class ValueMapIteratorImpl
GREP_PATTERNS: ValueMapIterator, ValueMapConstIterator, ValueMapIteratorImpl
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Alignment added FromShiftValue constructor and constexpr assignment operators
OLD_API: constexpr Align(LogValue CA)
NEW_API: constexpr Align(FromShiftValue, uint8_t Shift)
GREP_PATTERNS: Alignment.*FromShiftValue, Alignment.*LogValue
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: AllocToken new header added for allocation token support
OLD_API: N/A
NEW_API: #include "llvm/Support/AllocToken.h"
GREP_PATTERNS: AllocToken, AllocTokenMode, AllocTokenMetadata, getAllocToken
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: AllocatorBase include added
OLD_API: N/A
NEW_API: #include <utility>
GREP_PATTERNS: AllocatorBase.*utility
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: BinaryStreamWriter include changed to use STLForwardCompat
OLD_API: std::underlying_type_t<T>
NEW_API: llvm::to_underlying
GREP_PATTERNS: BinaryStreamWriter.*to_underlying
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Caching include changed to include MemoryBuffer.h
OLD_API: class MemoryBuffer; (forward declaration)
NEW_API: #include "llvm/Support/MemoryBuffer.h"
GREP_PATTERNS: Caching.*MemoryBuffer.h
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Casting struct inheritance changed from public to direct
OLD_API: struct UniquePtrCast : public CastIsPossible<To, From *>
NEW_API: struct UniquePtrCast : CastIsPossible<To, From *>
GREP_PATTERNS: Casting.*public CastIsPossible, Casting.*public OptionalValueCast
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: CommandLine added parser<std::optional<std::string>> specialization
OLD_API: N/A
NEW_API: class LLVM_ABI parser<std::optional<std::string>>
GREP_PATTERNS: parser.*optional.*string, printOptionDiff.*optional
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: CrashRecoveryContext RunSafely methods removed
OLD_API: bool RunSafely(void (*Fn)(void*), void *UserData)
NEW_API: N/A (methods removed)
GREP_PATTERNS: RunSafely, RunSafelyOnThread
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: DOTGraphTraits made template class
OLD_API: struct DOTGraphTraits : public DefaultDOTGraphTraits
NEW_API: template <typename Ty> struct DOTGraphTraits : DefaultDOTGraphTraits
GREP_PATTERNS: DOTGraphTraits.*template, DOTGraphTraits.*public DefaultDOTGraphTraits
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: DataExtractor Uint24 constructors changed to member initializers
OLD_API: Uint24(uint8_t U) { ... }
NEW_API: Uint24(uint8_t U) : Bytes{U, U, U} {}
GREP_PATTERNS: Uint24.*Bytes
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: DebugCounter added handleCounterIncrement and ShouldPrintCounterQueries
OLD_API: N/A
NEW_API: bool handleCounterIncrement(CounterInfo &Info)
GREP_PATTERNS: handleCounterIncrement, ShouldPrintCounterQueries
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: DebugLog LLVM_ATTRIBUTE_UNUSED replaced with [[maybe_unused]]
OLD_API: static LLVM_ATTRIBUTE_UNUSED bool ldbgIsCurrentDebugType(...)
NEW_API: [[maybe_unused]] static bool ldbgIsCurrentDebugType(...)
GREP_PATTERNS: DebugLog.*LLVM_ATTRIBUTE_UNUSED, DebugLog.*maybe_unused
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: ELFAttrParser destructors changed from virtual to override
OLD_API: virtual ~ELFCompactAttrParser()
NEW_API: ~ELFCompactAttrParser() override
GREP_PATTERNS: ELFAttrParser.*virtual.*~, ELFAttrParser.*override
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: ELFAttributes SubsectionAndTagToTagName constructor changed
OLD_API: SubsectionAndTagToTagName(StringRef SN, unsigned Tg, StringRef TN) : ...
NEW_API: SubsectionAndTagToTagName(StringRef SN, unsigned Tg, StringRef TN) : SubsectionName(SN), Tag(Tg), TagName(TN) {}
GREP_PATTERNS: SubsectionAndTagToTagName.*constructor
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Endian byte_swap and read methods marked deprecated
OLD_API: [[nodiscard]] inline value_type byte_swap(value_type value)
NEW_API: [[nodiscard]] LLVM_DEPRECATED(...) inline value_type byte_swap(value_type value)
GREP_PATTERNS: Endian.*byte_swap.*LLVM_DEPRECATED, Endian.*read.*LLVM_DEPRECATED
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: FileCollector PathCanonicalizer constructor added
OLD_API: N/A
NEW_API: explicit PathCanonicalizer(IntrusiveRefCntPtr<vfs::FileSystem> VFS)
GREP_PATTERNS: PathCanonicalizer.*constructor, FileCollector.*constructor
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: FileSystem make_absolute moved to Path.h
OLD_API: #include "llvm/Support/FileSystem.h"
NEW_API: #include "llvm/Support/Path.h"
GREP_PATTERNS: make_absolute, FileSystem.h, Path.h
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Format validate_format_parameters replaced with detail::decay_if_c_char_array
OLD_API: struct validate_format_parameters
NEW_API: namespace detail with decay_if_c_char_array
GREP_PATTERNS: validate_format_parameters, decay_if_c_char_array
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: FormatAdapters ErrorAdapter destructor changed from virtual to override
OLD_API: virtual ~ErrorAdapter()
NEW_API: ~ErrorAdapter() override
GREP_PATTERNS: ErrorAdapter.*virtual.*~, ErrorAdapter.*override
---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: FormatProviders type traits changed from bool_constant to is_* types
OLD_API: struct use_char_formatter : public std::bool_constant<std::is_same_v<T, char>>
NEW_API: struct use_char_formatter : public std::is_same<T, char>
GREP_PATTERNS: FormatProviders.*bool_constant, FormatProviders.*is_same, FormatProviders.*is_convertible
---
CATEGORY: breaking