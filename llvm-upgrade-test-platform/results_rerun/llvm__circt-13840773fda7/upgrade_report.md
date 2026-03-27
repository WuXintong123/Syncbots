# LLVM Upgrade Report
**Date:** 2026-03-25 16:33 UTC
**Target LLVM:**  (f767f231e8ba)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/ImportVerilog/Expressions.cpp`
- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[llvm/adt]** APFloatBase semantic accessors changed from functions to static const members
- **[llvm/adt]** BitVector iterator changed from forward to bidirectional with value_type change
- **[llvm/adt]** Bitfields implementation simplified, removed Compressor template
- **[llvm/adt]** BitmaskEnum now uses llvm::bit_width_constexpr instead of custom bitWidth
- **[llvm/adt]** Bitset constructor signature changed
- **[llvm/adt]** DenseMap copyFrom signature changed to accept DerivedT only
- **[llvm/adt]** DenseMap hash function calls changed to use KeyInfoT::getHashValue
- **[llvm/adt]** DenseMapIterator comparison operators now marked [[nodiscard]]
- **[llvm/adt]** FoldingSet AddInteger methods refactored to use AddIntegerImpl template
- **[llvm/adt]** FunctionExtras IsSizeLessThanThreshold changed from type alias to constexpr bool
- **[llvm/adt]** GenericSSAContext ValueRefNull changed from pointer to value
- **[llvm/adt]** ImmutableMap/ImmutableMapRef methods marked [[nodiscard]]
- **[llvm/adt]** ImmutableSet ImutContainerInfo inheritance changed from public to template specialization
- **[llvm/adt]** IndexedMap refactored with detail::IdentityIndex and renamed members
- **[llvm/adt]** IntervalTree PointTypeIsValid changed from bool_constant to is_fundamental
- **[llvm/adt]** MapVector methods marked [[nodiscard]]
- **[llvm/adt]** PackedVector simplified, removed PackedVectorBase specializations
- **[llvm/adt]** PointerUnion DenseMapInfo uses TypeAtIndex instead of GetFirstType
- **[llvm/adt]** Sequence include changed to use STLForwardCompat for to_underlying
- **[llvm/adt]** SetVector methods marked [[nodiscard]]
- **[llvm/adt]** SmallPtrSet iterator refactored with DebugEpochBase integration
- **[llvm/adt]** SmallPtrSet RoundUpToPowerOfTwo replaced with bit_ceil_constexpr
- **[llvm/adt]** SmallSet contains method marked [[nodiscard]]
- **[llvm/adt]** SmallVector assertSafeToReferenceAfterClear signature changed
- **[llvm/adt]** SparseMultiSet include changed from identity.h to STLForwardCompat.h
- **[llvm/adt]** SparseSet include changed from identity.h to STLForwardCompat.h
- **[llvm/adt]** SparseSet contains method marked [[nodiscard]]
- **[llvm/adt]** StringMap methods marked [[nodiscard]]
- **[llvm/adt]** StringSet contains method marked [[nodiscard]]
- **[llvm/adt]** StringSwitch refactored with deprecated Case methods and initializer_list support
- **[llvm/adt]** Twine operator+ parameter changed from const StringRef & to StringRef
- **[llvm/adt]** bit.h popcount made constexpr
- **[llvm/adt]** identity.h header removed, functionality moved to STLForwardCompat.h
- **[llvm/ir]** CFG iterator value_type and pointer changed
- **[llvm/ir]** DIBuilder createCompileUnit signature changed to use DISourceLanguageName
- **[llvm/ir]** DebugInfo compile_units, subprograms, types, scopes methods removed
- **[llvm/ir]** IRBuilder CreateLogicalAnd/Or signatures changed
- **[llvm/ir]** InstrTypes CastInst parameters changed from SrcIntPtrTy/MidIntPtrTy/DstIntPtrTy to DataLayout
- **[llvm/ir]** PatternMatch m_MaskedLoad/Store/Gather signatures changed
- **[llvm/ir]** RuntimeLibcalls.td LibmLongDoubleLibCall macro changed
- **[llvm/ir]** ValueMap refactored with ValueMapIteratorImpl template
- **[llvm/support]** BinaryStreamWriter include changed to use STLForwardCompat
- **[llvm/support]** Caching include changed to include MemoryBuffer.h
- **[llvm/support]** Casting struct inheritance changed from public to direct
- **[llvm/support]** CrashRecoveryContext RunSafely methods removed
- **[llvm/support]** DOTGraphTraits made template class
- **[llvm/support]** DataExtractor Uint24 constructors changed to member initializers
- **[llvm/support]** DebugLog LLVM_ATTRIBUTE_UNUSED replaced with [[maybe_unused]]
- **[llvm/support]** ELFAttrParser destructors changed from virtual to override
- **[llvm/support]** ELFAttributes SubsectionAndTagToTagName constructor changed
- **[llvm/support]** Endian byte_swap and read methods marked deprecated
- **[llvm/support]** FileSystem make_absolute moved to Path.h
- **[llvm/support]** Format validate_format_parameters replaced with detail::decay_if_c_char_array
- **[llvm/support]** FormatAdapters ErrorAdapter destructor changed from virtual to override
- **[llvm/support]** FormatProviders type traits changed from bool_constant to is_* types

*Full analysis: see `analysis.md`*