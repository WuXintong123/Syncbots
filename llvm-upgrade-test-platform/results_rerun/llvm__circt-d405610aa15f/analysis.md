# LLVM Changelog Analysis
**From:** 4913aee483b6
**To:** 580860e8b734

## Breaking Changes

- **[llvm-adt]** DenseMap iterator construction API refactored to use factory methods
  - Old: `DenseMapIterator(pointer Pos, pointer E, const DebugEpochBase &Epoch, bool NoAdvance)`
  - New: `DenseMapIterator::makeBegin, DenseMapIterator::makeEnd, DenseMapIterator::makeIterator`
  - Grep patterns: DenseMapIterator, makeBegin, makeEnd, makeIterator
- **[llvm-adt]** DenseMap::end() signature changed to return iterator with bucket range
  - Old: `inline iterator end()`
  - New: `inline iterator end() { return iterator::makeEnd(buckets(), *this); }`
  - Grep patterns: DenseMap::end, makeEnd
- **[llvm-adt]** DenseMap::find() refactored to use find_as internally
  - Old: `iterator find(const_arg_type_t<KeyT> Val)`
  - New: `iterator find(const_arg_type_t<KeyT> Val) { return find_as(Val); }`
  - Grep patterns: DenseMap::find, find_as
- **[llvm-adt]** DenseMap constructor parameter renamed from InitialReserve to NumElementsToReserve
  - Old: `explicit DenseMap(unsigned InitialReserve = 0)`
  - New: `explicit DenseMap(unsigned NumElementsToReserve = 0)`
  - Grep patterns: InitialReserve, NumElementsToReserve
- **[llvm-adt]** SmallDenseMap constructor parameter renamed from NumInitBuckets to NumElementsToReserve
  - Old: `explicit SmallDenseMap(unsigned NumInitBuckets = 0)`
  - New: `explicit SmallDenseMap(unsigned NumElementsToReserve = 0)`
  - Grep patterns: NumInitBuckets, NumElementsToReserve
- **[llvm-adt]** EnumeratedArray refactored to use std::array internally
  - Old: `ValueType Underlying[Size]`
  - New: `std::array<ValueType, Size> Underlying`
  - Grep patterns: EnumeratedArray, Underlying, std::array
- **[llvm-adt]** BitVector::find_prev_unset made const
  - Old: `int find_prev_unset(unsigned PriorTo)`
  - New: `int find_prev_unset(unsigned PriorTo) const`
  - Grep patterns: find_prev_unset
- **[llvm-adt]** StringMap iterator refactored to use single template class with IsConst parameter
  - Old: `StringMapConstIterator, StringMapIterator (separate classes)`
  - New: `StringMapIterBase<ValueTy, IsConst> (unified template)`
  - Grep patterns: StringMapConstIterator, StringMapIterator, StringMapIterBase
- **[llvm-adt]** StringMap::begin() signature changed for consistency
  - Old: `iterator begin() { return iterator(TheTable, NumBuckets == 0); }`
  - New: `iterator begin() { return iterator(TheTable, NumBuckets != 0); }`
  - Grep patterns: StringMap::begin
- **[llvm-adt]** Twine numeric constructors changed to store values directly instead of pointers
  - Old: `const unsigned long *decUL; const unsigned long long *decULL;`
  - New: `unsigned long decUL; unsigned long long decULL;`
  - Grep patterns: decULL
- **[llvm-adt]** Twine::utohexstr parameter changed from const reference to value
  - Old: `static Twine utohexstr(const uint64_t &Val)`
  - New: `static Twine utohexstr(uint64_t Val)`
  - Grep patterns: utohexstr
- **[llvm-support]** MathExtras::CTLog2 renamed to ConstantLog2 with deprecation wrapper
  - Old: `template <size_t kValue> constexpr size_t CTLog2()`
  - New: `template <size_t kValue> constexpr size_t ConstantLog2()`
  - Grep patterns: CTLog2, ConstantLog2
- **[llvm-support]** PointerLikeTypeTraits now uses ConstantLog2 instead of local ConstantLog2 struct
  - Old: `struct ConstantLog2 { ... }`
  - New: `ConstantLog2<alignof(T)>() (from MathExtras)`
  - Grep patterns: PointerLikeTypeTraits, ConstantLog2
- **[llvm-support]** ReverseIteration::shouldReverseIterate made constexpr
  - Old: `template<class T = void *> bool shouldReverseIterate()`
  - New: `template <class T = void *> constexpr bool shouldReverseIterate()`
  - Grep patterns: shouldReverseIterate
- **[llvm-support]** Debug.h isCurrentDebugType function signature changed
  - Old: `LLVM_ABI inline bool isCurrentDebugType(int Level, const char *Type)`
  - New: `(moved/refactored in DebugLog.h)`
  - Grep patterns: isCurrentDebugType
- **[llvm-support]** DebugLog.h macro system completely refactored
  - Old: `LDBG_LOG_LEVEL, LDBG_LOG_LEVEL_WITH_TYPE macros`
  - New: `LDBG_OS macro with new implementation`
  - Grep patterns: LDBG_LOG_LEVEL, LDBG_OS, LDBG_STREAM
- **[llvm-support]** raw_ldbg_ostream constructor signature changed
  - Old: `raw_ldbg_ostream(bool ShouldPrefixNextString = true)`
  - New: `raw_ldbg_ostream(bool ShouldPrefixNextString = true, bool ShouldEmitNewLineOnDestruction = false)`
  - Grep patterns: raw_ldbg_ostream
- **[llvm-support]** raw_ldbg_ostream::computePrefix signature changed to use StringRef
  - Old: `computePrefix(const char *DebugType, const char *File, int Line, int Level)`
  - New: `computePrefix(StringRef DebugType, const char *File, int Line, int Level)`
  - Grep patterns: computePrefix
- **[llvm-support]** LSP support moved from mlir/Tools to llvm/Support
  - Old: `mlir/Tools/lsp-server-support/Logging.h`
  - New: `llvm/Support/LSP/Logging.h`
  - Grep patterns: lsp-server-support, LSP/Logging
- **[llvm-support]** LSP Protocol moved from mlir/Tools to llvm/Support
  - Old: `mlir/Tools/lsp-server-support/Protocol.h`
  - New: `llvm/Support/LSP/Protocol.h`
  - Grep patterns: lsp-server-support, LSP/Protocol
- **[llvm-support]** LSP Transport moved from mlir/Tools to llvm/Support
  - Old: `mlir/Tools/lsp-server-support/Transport.h`
  - New: `llvm/Support/LSP/Transport.h`
  - Grep patterns: lsp-server-support, LSP/Transport
- **[llvm-ir]** DataLayout::getTypeAllocSize changed from inline to out-of-line
  - Old: `TypeSize getTypeAllocSize(Type *Ty) const { ... }`
  - New: `TypeSize getTypeAllocSize(Type *Ty) const; (declaration only)`
  - Grep patterns: getTypeAllocSize
- **[llvm-ir]** GlobalObject::setSectionPrefix return type changed to bool
  - Old: `LLVM_ABI void setSectionPrefix(StringRef Prefix)`
  - New: `LLVM_ABI bool setSectionPrefix(StringRef Prefix)`
  - Grep patterns: setSectionPrefix
- **[llvm-ir]** ProfDataUtils API extended with setExplicitlyUnknownFunctionEntryCount
  - Old: `void setExplicitlyUnknownBranchWeights(Instruction &I)`
  - New: `void setExplicitlyUnknownBranchWeights(Instruction &I, StringRef PassName), void setExplicitlyUnknownFunctionEntryCount(Function &F, StringRef PassName)`
  - Grep patterns: setExplicitlyUnknownBranchWeights, setExplicitlyUnknownFunctionEntryCount
- **[llvm-ir]** ProfDataUtils function renamed isExplicitlyUnknownBranchWeightsMetadata
  - Old: `bool isExplicitlyUnknownBranchWeightsMetadata(const MDNode &MD)`
  - New: `bool isExplicitlyUnknownProfileMetadata(const MDNode &MD)`
  - Grep patterns: isExplicitlyUnknownBranchWeightsMetadata, isExplicitlyUnknownProfileMetadata
- **[llvm-support]** AMDHSAKernelDescriptor KERNEL_CODE_PROPERTY changed
  - Old: `KERNEL_CODE_PROPERTY(RESERVED0, 7, 2), KERNEL_CODE_PROPERTY(USES_CU_STORES, 9, 1)`
  - New: `KERNEL_CODE_PROPERTY(RESERVED0, 7, 3)`
  - Grep patterns: KERNEL_CODE_PROPERTY, RESERVED0, USES_CU_STORES
- **[llvm-support]** CFGDiff reverse_if_helper changed to use std::bool_constant
  - Old: `auto reverse_if_helper(Range &&R, std::integral_constant<bool, false>)`
  - New: `auto reverse_if_helper(Range &&R, std::bool_constant<false>)`
  - Grep patterns: reverse_if_helper, std::bool_constant
- **[llvm-support]** CommandLine::ExpansionContext constructor signature extended
  - Old: `LLVM_ABI ExpansionContext(BumpPtrAllocator &A, TokenizerCallback T)`
  - New: `LLVM_ABI ExpansionContext(BumpPtrAllocator &A, TokenizerCallback T, ...)`
  - Grep patterns: ExpansionContext
- **[llvm-support]** Endian.h deprecated endian::write function
  - Old: `endian::write<value_type, alignment>(...)`
  - New: `LLVM_DEPRECATED("Pass endian as a function argument instead", "write")`
  - Grep patterns: endian::write
- **[llvm-support]** FormatProviders use_char_formatter changed to std::bool_constant
  - Old: `struct use_char_formatter : public std::integral_constant<bool, ...>`
  - New: `struct use_char_formatter : public std::bool_constant<std::is_same_v<T, char>>`
  - Grep patterns: use_char_formatter, std::bool_constant
- **[llvm-support]** FormatVariadicDetails trait detection refactored
  - Old: `static char test(SameType<Signature_format, &U::format> *)`
  - New: `template <typename U> using check = SameType<Signature_format, &U::format>`
  - Grep patterns: FormatVariadicDetails, has_format_method
- **[llvm-support]** HashBuilder IsHashableData changed to std::bool_constant
  - Old: `struct IsHashableData : std::integral_constant<bool, ...>`
  - New: `struct IsHashableData : std::bool_constant<is_integral_or_enum<U>::value>`
  - Grep patterns: IsHashableData, std::bool_constant
- **[llvm-support]** YAMLTraits trait detection refactored to use is_detected
  - Old: `static char test(SameType<Signature_enumeration, &U::enumeration>*)`
  - New: `template <class U> using check = SameType<SignatureEnumeration, &U::enumeration>`
  - Grep patterns: has_ScalarEnumerationTraits, has_ScalarBitSetTraits, has_ScalarTraits
- **[mlir-ir]** BuiltinTypes FunctionType methods refactored
  - Old: `FunctionType clone(TypeRange inputs, TypeRange results) const`
  - New: `(moved to Builtin_FunctionLike base class)`
  - Grep patterns: FunctionType::clone, getWithArgsAndResults
- **[mlir-ir]** PatternMatch replaceAllUsesWith made virtual
  - Old: `void replaceAllUsesWith(Value from, Value to)`
  - New: `virtual void replaceAllUsesWith(Value from, Value to)`
  - Grep patterns: replaceAllUsesWith
- **[mlir-ir]** DialectImplementation FieldParser signature changed
  - Old: `struct FieldParser<IntT, ...>`
  - New: `struct FieldParser<IntT, std::enable_if_t<(std::is_integral<IntT>::value || ...)>>`
  - Grep patterns: FieldParser
- **[mlir-interfaces]** CopyOpInterface removed
  - Old: `mlir/Interfaces/CopyOpInterface.h, mlir/Interfaces/CopyOpInterface.td`
  - New: `(interface removed entirely)`
  - Grep patterns: CopyOpInterface
- **[mlir-interfaces]** ParallelCombiningOpInterface renamed to InParallelOpInterface
  - Old: `ParallelCombiningOpInterface, verifyParallelCombiningOpInterface`
  - New: `InParallelOpInterface, verifyInParallelOpInterface`
  - Grep patterns: ParallelCombiningOpInterface, InParallelOpInterface, verifyParallelCombiningOpInterface
- **[mlir-interfaces]** ValueBoundsOpInterface signature changed for slice operations
  - Old: `static FailureOr<bool> areOverlappingSlices(MLIRContext *ctx, ...)`
  - New: `static FailureOr<bool> areOverlappingSlices(MLIRContext *ctx, const HyperrectangularSlice &slice1, ...)`
  - Grep patterns: areOverlappingSlices, areEquivalentSlices
- **[mlir-interfaces]** ValueBoundsConstraintSet constructor signature changed
  - Old: `ValueBoundsConstraintSet(MLIRContext *ctx, StopConditionFn stopCondition, ...)`
  - New: `ValueBoundsConstraintSet(MLIRContext *ctx, ...)`
  - Grep patterns: ValueBoundsConstraintSet
- **[mlir-interfaces]** ValueBoundsConstraintSet::insert signature changed
  - Old: `int64_t insert(AffineMap map, ValueDimList operands, bool isSymbol = true)`
  - New: `int64_t insert(AffineMap map, const ValueDimList &operands, bool isSymbol = true)`
  - Grep patterns: ValueBoundsConstraintSet::insert
- **[mlir-conversion]** ArithToAMDGPU conversion extended with supportsScaledExtTrunc parameter
  - Old: `void populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz)`
  - New: `void populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz, bool supportsScaledExtTrunc)`
  - Grep patterns: populateArithToAMDGPUConversionPatterns
- **[mlir-conversion]** GPUToROCDL pass factory signature changed
  - Old: `createLowerGpuOpsToROCDLOpsPass(unsigned indexBitwidth = kDeriveIndexBitwidthFromDataLayout, bool useBarePtrCallConv = false)`
  - New: `(signature extended with additional parameters)`
  - Grep patterns: createLowerGpuOpsToROCDLOpsPass
- **[mlir-conversion]** XeVMToLLVM conversion signature changed
  - Old: `void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, RewritePatternSet &patterns)`
  - Grep patterns: populateXeVMToLLVMConversionPatterns
- **[mlir-dialect-affine]** AffineAnalysisUtils::init signature changed
  - Old: `bool init()`
  - New: `bool init(bool fullAffineDependences = true)`
  - Grep patterns: AffineAnalysisUtils::init
- **[mlir-dialect-bufferization]** Bufferization.h no longer includes CopyOpInterface
  - Old: `#include "mlir/Interfaces/CopyOpInterface.h"`
  - New: `(include removed)`
  - Grep patterns: CopyOpInterface
- **[mlir-dialect-irdl]** IRDL CMakeLists.txt documentation generation changed
  - Old: `add_mlir_doc(IRDLOps IRDL Dialects/ -gen-dialect-doc -dialect=irdl)`
  - New: `add_mlir_doc(IRDLOps IRDLOps Dialects/ -gen-op-doc -dialect=irdl)`
  - Grep patterns: add_mlir_doc, IRDLOps
- **[mlir-dialect-llvmir]** BasicPtxBuilderInterface insertValue return type changed
  - Old: `void insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read)`
  - New: `LogicalResult insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read)`
  - Grep patterns: insertValue
- **[mlir-dialect-llvmir]** NVVMMemorySpace enum changed to class with comparison operators
  - Old: `enum NVVMMemorySpace { ... }`
  - New: `class NVVMMemorySpace with operator== and operator!=`
  - Grep patterns: NVVMMemorySpace, kSharedMemorySpace
- **[mlir-dialect-llvmir]** NVVM ops extended with getIntrinsicIDAndArgs
  - Old: `static llvm::Intrinsic::ID getIntrinsicID(NVVM::PrefetchOp &op)`
  - New: `static NVVM::IDArgPair getIntrinsicIDAndArgs(NVVM::PrefetchOp &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: getIntrinsicIDAndArgs, IDArgPair
- **[mlir-dialect-llvmir]** NVVM Tcgen05GroupKind renamed to CTAGroupKind
  - Old: `NVVM::Tcgen05GroupKind::CTA_1`
  - New: `NVVM::CTAGroupKind::CTA_1`
  - Grep patterns: Tcgen05GroupKind, CTAGroupKind

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap iterator construction API refactored to use factory methods
OLD_API: DenseMapIterator(pointer Pos, pointer E, const DebugEpochBase &Epoch, bool NoAdvance)
NEW_API: DenseMapIterator::makeBegin, DenseMapIterator::makeEnd, DenseMapIterator::makeIterator
GREP_PATTERNS: DenseMapIterator, makeBegin, makeEnd, makeIterator
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap::end() signature changed to return iterator with bucket range
OLD_API: inline iterator end()
NEW_API: inline iterator end() { return iterator::makeEnd(buckets(), *this); }
GREP_PATTERNS: DenseMap::end, makeEnd
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap::find() refactored to use find_as internally
OLD_API: iterator find(const_arg_type_t<KeyT> Val)
NEW_API: iterator find(const_arg_type_t<KeyT> Val) { return find_as(Val); }
GREP_PATTERNS: DenseMap::find, find_as
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap constructor parameter renamed from InitialReserve to NumElementsToReserve
OLD_API: explicit DenseMap(unsigned InitialReserve = 0)
NEW_API: explicit DenseMap(unsigned NumElementsToReserve = 0)
GREP_PATTERNS: InitialReserve, NumElementsToReserve
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallDenseMap constructor parameter renamed from NumInitBuckets to NumElementsToReserve
OLD_API: explicit SmallDenseMap(unsigned NumInitBuckets = 0)
NEW_API: explicit SmallDenseMap(unsigned NumElementsToReserve = 0)
GREP_PATTERNS: NumInitBuckets, NumElementsToReserve
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: EnumeratedArray refactored to use std::array internally
OLD_API: ValueType Underlying[Size]
NEW_API: std::array<ValueType, Size> Underlying
GREP_PATTERNS: EnumeratedArray, Underlying, std::array
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: BitVector::find_prev_unset made const
OLD_API: int find_prev_unset(unsigned PriorTo)
NEW_API: int find_prev_unset(unsigned PriorTo) const
GREP_PATTERNS: find_prev_unset
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringMap iterator refactored to use single template class with IsConst parameter
OLD_API: StringMapConstIterator, StringMapIterator (separate classes)
NEW_API: StringMapIterBase<ValueTy, IsConst> (unified template)
GREP_PATTERNS: StringMapConstIterator, StringMapIterator, StringMapIterBase
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringMap::begin() signature changed for consistency
OLD_API: iterator begin() { return iterator(TheTable, NumBuckets == 0); }
NEW_API: iterator begin() { return iterator(TheTable, NumBuckets != 0); }
GREP_PATTERNS: StringMap::begin
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Twine numeric constructors changed to store values directly instead of pointers
OLD_API: const unsigned long *decUL; const unsigned long long *decULL;
NEW_API: unsigned long decUL; unsigned long long decULL;
GREP_PATTERNS: Twine, decUL, decULL, decL
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Twine::utohexstr parameter changed from const reference to value
OLD_API: static Twine utohexstr(const uint64_t &Val)
NEW_API: static Twine utohexstr(uint64_t Val)
GREP_PATTERNS: utohexstr
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: MathExtras::CTLog2 renamed to ConstantLog2 with deprecation wrapper
OLD_API: template <size_t kValue> constexpr size_t CTLog2()
NEW_API: template <size_t kValue> constexpr size_t ConstantLog2()
GREP_PATTERNS: CTLog2, ConstantLog2
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: PointerLikeTypeTraits now uses ConstantLog2 instead of local ConstantLog2 struct
OLD_API: struct ConstantLog2 { ... }
NEW_API: ConstantLog2<alignof(T)>() (from MathExtras)
GREP_PATTERNS: PointerLikeTypeTraits, ConstantLog2
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ReverseIteration::shouldReverseIterate made constexpr
OLD_API: template<class T = void *> bool shouldReverseIterate()
NEW_API: template <class T = void *> constexpr bool shouldReverseIterate()
GREP_PATTERNS: shouldReverseIterate
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Debug.h isCurrentDebugType function signature changed
OLD_API: LLVM_ABI inline bool isCurrentDebugType(int Level, const char *Type)
NEW_API: (moved/refactored in DebugLog.h)
GREP_PATTERNS: isCurrentDebugType
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: DebugLog.h macro system completely refactored
OLD_API: LDBG_LOG_LEVEL, LDBG_LOG_LEVEL_WITH_TYPE macros
NEW_API: LDBG_OS macro with new implementation
GREP_PATTERNS: LDBG_LOG_LEVEL, LDBG_OS, LDBG_STREAM
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: raw_ldbg_ostream constructor signature changed
OLD_API: raw_ldbg_ostream(bool ShouldPrefixNextString = true)
NEW_API: raw_ldbg_ostream(bool ShouldPrefixNextString = true, bool ShouldEmitNewLineOnDestruction = false)
GREP_PATTERNS: raw_ldbg_ostream
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: raw_ldbg_ostream::computePrefix signature changed to use StringRef
OLD_API: computePrefix(const char *DebugType, const char *File, int Line, int Level)
NEW_API: computePrefix(StringRef DebugType, const char *File, int Line, int Level)
GREP_PATTERNS: computePrefix
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LSP support moved from mlir/Tools to llvm/Support
OLD_API: mlir/Tools/lsp-server-support/Logging.h
NEW_API: llvm/Support/LSP/Logging.h
GREP_PATTERNS: lsp-server-support, LSP/Logging
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LSP Protocol moved from mlir/Tools to llvm/Support
OLD_API: mlir/Tools/lsp-server-support/Protocol.h
NEW_API: llvm/Support/LSP/Protocol.h
GREP_PATTERNS: lsp-server-support, LSP/Protocol
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LSP Transport moved from mlir/Tools to llvm/Support
OLD_API: mlir/Tools/lsp-server-support/Transport.h
NEW_API: llvm/Support/LSP/Transport.h
GREP_PATTERNS: lsp-server-support, LSP/Transport
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: New VirtualOutputBackend infrastructure added
OLD_API: (no prior API)
NEW_API: llvm/Support/VirtualOutputBackend.h, VirtualOutputFile.h, VirtualOutputConfig.h
GREP_PATTERNS: VirtualOutputBackend, OutputFile, OutputConfig
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: New HashingOutputBackend infrastructure added
OLD_API: (no prior API)
NEW_API: llvm/Support/HashingOutputBackend.h
GREP_PATTERNS: HashingOutputBackend, HashingStream
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: FileSystem API extended with resize_file_sparse
OLD_API: (no prior API)
NEW_API: std::error_code resize_file_sparse(int FD, uint64_t Size)
GREP_PATTERNS: resize_file_sparse
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LEB128 API extended with overwriteULEB128
OLD_API: (no prior API)
NEW_API: inline uint64_t overwriteULEB128(uint8_t *bufLoc, uint64_t val)
GREP_PATTERNS: overwriteULEB128
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: KnownBits operators added for shift operations
OLD_API: (no prior API)
NEW_API: KnownBits &operator<<=(unsigned ShAmt), KnownBits &operator>>=(unsigned ShAmt)
GREP_PATTERNS: KnownBits, operator<<=, operator>>=
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DataLayout::getTypeAllocSize changed from inline to out-of-line
OLD_API: TypeSize getTypeAllocSize(Type *Ty) const { ... }
NEW_API: TypeSize getTypeAllocSize(Type *Ty) const; (declaration only)
GREP_PATTERNS: getTypeAllocSize
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalObject::setSectionPrefix return type changed to bool
OLD_API: LLVM_ABI void setSectionPrefix(StringRef Prefix)
NEW_API: LLVM_ABI bool setSectionPrefix(StringRef Prefix)
GREP_PATTERNS: setSectionPrefix
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalVariable::addAttributes method added
OLD_API: (no prior API)
NEW_API: void addAttributes(const AttrBuilder &AttrBuilder)
GREP_PATTERNS: GlobalVariable::addAttributes
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes::addAttributes method added
OLD_API: (no prior API)
NEW_API: AttributeSet addAttributes(LLVMContext &C, const AttrBuilder &B) const
GREP_PATTERNS: Attributes::addAttributes
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Type::isTokenLikeTy method added
OLD_API: (no prior API)
NEW_API: bool isTokenLikeTy() const
GREP_PATTERNS: isTokenLikeTy
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: FixedMetadataKinds.def extended with MD_nofree
OLD_API: (no prior API)
NEW_API: LLVM_FIXED_MD_KIND(MD_nofree, "nofree", 43)
GREP_PATTERNS: MD_nofree
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GEPNoWrapFlags::intersectForReassociate method added
OLD_API: (no prior API)
NEW_API: GEPNoWrapFlags intersectForReassociate(GEPNoWrapFlags Other) const
GREP_PATTERNS: intersectForReassociate
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ProfDataUtils API extended with setExplicitlyUnknownFunctionEntryCount
OLD_API: void setExplicitlyUnknownBranchWeights(Instruction &I)
NEW_API: void setExplicitlyUnknownBranchWeights(Instruction &I, StringRef PassName), void setExplicitlyUnknownFunctionEntryCount(Function &F, StringRef PassName)
GREP_PATTERNS: setExplicitlyUnknownBranchWeights, setExplicitlyUnknownFunctionEntryCount
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ProfDataUtils function renamed isExplicitlyUnknownBranchWeightsMetadata
OLD_API: bool isExplicitlyUnknownBranchWeightsMetadata(const MDNode &MD)
NEW_API: bool isExplicitlyUnknownProfileMetadata(const MDNode &MD)
GREP_PATTERNS: isExplicitlyUnknownBranchWeightsMetadata, isExplicitlyUnknownProfileMetadata
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ProfDataUtils API extended with getDisjunctionWeights
OLD_API: (no prior API)
NEW_API: inline SmallVector<uint64_t, 2> getDisjunctionWeights(const SmallVector<uint32_t, 2> &B1, const SmallVector<uint32_t, 2> &B2)
GREP_PATTERNS: getDisjunctionWeights
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PatternMatch API extended with match_fn and m_ZExtOrTruncOrSelf
OLD_API: (no prior API)
NEW_API: template <typename Val, typename Pattern> struct MatchFunctor, match_fn, m_ZExtOrTruncOrSelf
GREP_PATTERNS: MatchFunctor, match_fn, m_ZExtOrTruncOrSelf
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDGPUAddrSpace extended with DWARFAS namespace
OLD_API: (no prior API)
NEW_API: namespace DWARFAS, mapToDWARFAddrSpace function
GREP_PATTERNS: DWARFAS, mapToDWARFAddrSpace
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDHSAKernelDescriptor KERNEL_CODE_PROPERTY changed
OLD_API: KERNEL_CODE_PROPERTY(RESERVED0, 7, 2), KERNEL_CODE_PROPERTY(USES_CU_STORES, 9, 1)
NEW_API: KERNEL_CODE_PROPERTY(RESERVED0, 7, 3)
GREP_PATTERNS: KERNEL_CODE_PROPERTY, RESERVED0, USES_CU_STORES
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CFGDiff reverse_if_helper changed to use std::bool_constant
OLD_API: auto reverse_if_helper(Range &&R, std::integral_constant<bool, false>)
NEW_API: auto reverse_if_helper(Range &&R, std::bool_constant<false>)
GREP_PATTERNS: reverse_if_helper, std::bool_constant
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CommandLine::ExpansionContext constructor signature extended
OLD_API: LLVM_ABI ExpansionContext(BumpPtrAllocator &A, TokenizerCallback T)
NEW_API: LLVM_ABI ExpansionContext(BumpPtrAllocator &A, TokenizerCallback T, ...)
GREP_PATTERNS: ExpansionContext
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Compiler.h extended with LLVM_MOVABLE_POLYMORPHIC_TYPE macro
OLD_API: (no prior API)
NEW_API: #define LLVM_MOVABLE_POLYMORPHIC_TYPE
GREP_PATTERNS: LLVM_MOVABLE_POLYMORPHIC_TYPE
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Endian.h deprecated endian::write function
OLD_API: endian::write<value_type, alignment>(...)
NEW_API: LLVM_DEPRECATED("Pass endian as a function argument instead", "write")
GREP_PATTERNS: endian::write
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: FormatProviders use_char_formatter changed to std::bool_constant
OLD_API: struct use_char_formatter : public std::integral_constant<bool, ...>
NEW_API: struct use_char_formatter : public std::bool_constant<std::is_same_v<T, char>>
GREP_PATTERNS: use_char_formatter, std::bool_constant
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: FormatVariadicDetails trait detection refactored
OLD_API: static char test(SameType<Signature_format, &U::format> *)
NEW_API: template <typename U> using check = SameType<Signature_format, &U::format>
GREP_PATTERNS: FormatVariadicDetails, has_format_method
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: HashBuilder IsHashableData changed to std::bool_constant
OLD_API: struct IsHashableData : std::integral_constant<bool, ...>
NEW_API: struct IsHashableData : std::bool_constant<is_integral_or_enum<U>::value>
GREP_PATTERNS: IsHashableData, std::bool_constant
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: YAMLTraits trait detection refactored to use is_detected
OLD_API: static char test(SameType<Signature_enumeration, &U::enumeration>*)
NEW_API: template <class U> using check = SameType<SignatureEnumeration, &U::enumeration>
GREP_PATTERNS: has_ScalarEnumerationTraits, has_ScalarBitSetTraits, has_ScalarTraits
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: GraphType added to IR
OLD_API: (no prior API)
NEW_API: class GraphType, getGraphType(TypeRange inputs, TypeRange results)
GREP_PATTERNS: GraphType, getGraphType
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: BuiltinTypes FunctionType methods refactored
OLD_API: FunctionType clone(TypeRange inputs, TypeRange results) const
NEW_API: (moved to Builtin_FunctionLike base class)
GREP_PATTERNS: FunctionType::clone, getWithArgsAndResults
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: CommonTypeConstraints extended with GraphType
OLD_API: (no prior API)
NEW_API: def GraphType : Type<CPred<"::llvm::isa<::mlir::GraphType>($_self)">>
GREP_PATTERNS: GraphType
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: OpBase.td extended with AllTypeIDsMatch constraint
OLD_API: (no prior API)
NEW_API: class AllTypeIDsMatch<list<string> names>
GREP_PATTERNS: AllTypeIDsMatch
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: PatternMatch replaceAllUsesWith made virtual
OLD_API: void replaceAllUsesWith(Value from, Value to)
NEW_API: virtual void replaceAllUsesWith(Value from, Value to)
GREP_PATTERNS: replaceAllUsesWith
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: DialectImplementation FieldParser signature changed
OLD_API: struct FieldParser<IntT, ...>
NEW_API: struct FieldParser<IntT, std::enable_if_t<(std::is_integral<IntT>::value || ...)>>
GREP_PATTERNS: FieldParser
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: CopyOpInterface removed
OLD_API: mlir/Interfaces/CopyOpInterface.h, mlir/Interfaces/CopyOpInterface.td
NEW_API: (interface removed entirely)
GREP_PATTERNS: CopyOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: ParallelCombiningOpInterface renamed to InParallelOpInterface
OLD_API: ParallelCombiningOpInterface, verifyParallelCombiningOpInterface
NEW_API: InParallelOpInterface, verifyInParallelOpInterface
GREP_PATTERNS: ParallelCombiningOpInterface, InParallelOpInterface, verifyParallelCombiningOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: LoopLikeInterface extended with trip count computation
OLD_API: (no prior API)
NEW_API: Compute the static trip count if possible (interface documentation)
GREP_PATTERNS: LoopLikeInterface
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: ValueBoundsOpInterface signature changed for slice operations
OLD_API: static FailureOr<bool> areOverlappingSlices(MLIRContext *ctx, ...)
NEW_API: static FailureOr<bool> areOverlappingSlices(MLIRContext *ctx, const HyperrectangularSlice &slice1, ...)
GREP_PATTERNS: areOverlappingSlices, areEquivalentSlices
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: ValueBoundsConstraintSet constructor signature changed
OLD_API: ValueBoundsConstraintSet(MLIRContext *ctx, StopConditionFn stopCondition, ...)
NEW_API: ValueBoundsConstraintSet(MLIRContext *ctx, ...)
GREP_PATTERNS: ValueBoundsConstraintSet
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: ValueBoundsConstraintSet::insert signature changed
OLD_API: int64_t insert(AffineMap map, ValueDimList operands, bool isSymbol = true)
NEW_API: int64_t insert(AffineMap map, const ValueDimList &operands, bool isSymbol = true)
GREP_PATTERNS: ValueBoundsConstraintSet::insert
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: VectorInterfaces getSource method added
OLD_API: (no prior API)
NEW_API: ::mlir::Value getSource()
GREP_PATTERNS: VectorInterfaces, getSource
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: DeadCodeAnalysis extended with visitRegionBranchEdges
OLD_API: (no prior API)
NEW_API: void visitRegionBranchEdges(RegionBranchOpInterface regionBranchOp, Operation *predecessorOp, const SmallVector<RegionSuccessor> &successors)
GREP_PATTERNS: DeadCodeAnalysis, visitRegionBranchEdges
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: ArithToAMDGPU conversion extended with supportsScaledExtTrunc parameter
OLD_API: void populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz)
NEW_API: void populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz, bool supportsScaledExtTrunc)
GREP_PATTERNS: populateArithToAMDGPUConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: GPUToROCDL pass factory signature changed
OLD_API: createLowerGpuOpsToROCDLOpsPass(unsigned indexBitwidth = kDeriveIndexBitwidthFromDataLayout, bool useBarePtrCallConv = false)
NEW_API: (signature extended with additional parameters)
GREP_PATTERNS: createLowerGpuOpsToROCDLOpsPass
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: PtrToLLVM conversion patterns added
OLD_API: (no prior API)
NEW_API: mlir/Conversion/PtrToLLVM/PtrToLLVM.h, populatePtrToLLVMConversionPatterns
GREP_PATTERNS: PtrToLLVM, populatePtrToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: XeVMToLLVM conversion signature changed
OLD_API: void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, RewritePatternSet &patterns)
GREP_PATTERNS: populateXeVMToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: AffineAnalysisUtils::init signature changed
OLD_API: bool init()
NEW_API: bool init(bool fullAffineDependences = true)
GREP_PATTERNS: AffineAnalysisUtils::init
---

CATEGORY: breaking
COMPONENT: mlir-dialect-armsme
SUMMARY: ArmSME Utils extended with getSizeInBytes
OLD_API: (no prior API)
NEW_API: unsigned getSizeInBytes(TypeSize type)
GREP_PATTERNS: getSizeInBytes
---

CATEGORY: breaking
COMPONENT: mlir-dialect-bufferization
SUMMARY: Bufferization.h no longer includes CopyOpInterface
OLD_API: #include "mlir/Interfaces/CopyOpInterface.h"
NEW_API: (include removed)
GREP_PATTERNS: CopyOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-dialect-complex
SUMMARY: Complex ops extended with fastmath attribute
OLD_API: (no prior API)
NEW_API: OptionalAttr<Arith_FastMathAttr>:$fastmath
GREP_PATTERNS: Complex, fastmath
---

CATEGORY: breaking
COMPONENT: mlir-dialect-emitc
SUMMARY: EmitC extended with isFundamentalType function
OLD_API: (no prior API)
NEW_API: bool isFundamentalType(mlir::Type type)
GREP_PATTERNS: isFundamentalType
---

CATEGORY: breaking
COMPONENT: mlir-dialect-emitc
SUMMARY: EmitC ops extended with hasSideEffects and createBody
OLD_API: (no prior API)
NEW_API: bool hasSideEffects(), Block &createBody()
GREP_PATTERNS: hasSideEffects, createBody
---

CATEGORY: breaking
COMPONENT: mlir-dialect-func
SUMMARY: Func Utils API refactored with new mapping-based functions
OLD_API: FailureOr<FuncOp> replaceFuncWithNewOrder(RewriterBase &rewriter, FuncOp funcOp, llvm::ArrayRef<unsigned> newArgsOrder, llvm::ArrayRef<unsigned> newResultsOrder)
NEW_API: mlir::FailureOr<mlir::func::FuncOp> replaceFuncWithNewMapping(ArrayRef<int> oldArgIdxToNewArgIdx, ArrayRef<int> oldResIdxToNewResIdx)
GREP_PATTERNS: replaceFuncWithNewOrder, replaceFuncWithNewMapping, deduplicateArgsOfFuncOp
---

CATEGORY: breaking
COMPONENT: mlir-dialect-gpu
SUMMARY: GPU dialect extended with BroadcastType enum
OLD_API: (no prior API)
NEW_API: def GPU_BroadcastType : I32EnumAttr<"BroadcastType", ...>
GREP_PATTERNS: GPU_BroadcastType
---

CATEGORY: breaking
COMPONENT: mlir-dialect-irdl
SUMMARY: IRDL CMakeLists.txt documentation generation changed
OLD_API: add_mlir_doc(IRDLOps IRDL Dialects/ -gen-dialect-doc -dialect=irdl)
NEW_API: add_mlir_doc(IRDLOps IRDLOps Dialects/ -gen-op-doc -dialect=irdl)
GREP_PATTERNS: add_mlir_doc, IRDLOps
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: BasicPtxBuilderInterface insertValue return type changed
OLD_API: void insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read)
NEW_API: LogicalResult insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read)
GREP_PATTERNS: insertValue
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMAttrDefs extended with MMRA support
OLD_API: (no prior API)
NEW_API: Defines a single memory model relaxation annotation (MMRA) entry
GREP_PATTERNS: MMRA, mmra
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMAttrs extended with MemorySpaceInterfaces
OLD_API: (no prior API)
NEW_API: #include "mlir/Dialect/Ptr/IR/MemorySpaceInterfaces.h"
GREP_PATTERNS: MemorySpaceInterfaces
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMDialect extended with getMmraAttrName
OLD_API: (no prior API)
NEW_API: static StringRef getMmraAttrName() { return "llvm.mmra"; }
GREP_PATTERNS: getMmraAttrName
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: LLVMTypes extended with isLoadableType and isTypeCompatibleWithAtomicOp
OLD_API: (no prior API)
NEW_API: bool isLoadableType(Type type), bool isTypeCompatibleWithAtomicOp(Type type, const DataLayout &dataLayout)
GREP_PATTERNS: isLoadableType, isTypeCompatibleWithAtomicOp
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVMDialect extended with MemorySpaceInterfaces
OLD_API: (no prior API)
NEW_API: #include "mlir/Dialect/Ptr/IR/MemorySpaceInterfaces.h"
GREP_PATTERNS: NVVMMemorySpace, MemorySpaceInterfaces
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVMMemorySpace enum changed to class with comparison operators
OLD_API: enum NVVMMemorySpace { ... }
NEW_API: class NVVMMemorySpace with operator== and operator!=
GREP_PATTERNS: NVVMMemorySpace, kSharedMemorySpace
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM ops extended with getIntrinsicIDAndArgs
OLD_API: static llvm::Intrinsic::ID getIntrinsicID(NVVM::PrefetchOp &op)
NEW_API: static NVVM::IDArgPair getIntrinsicIDAndArgs(NVVM::PrefetchOp &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: getIntrinsicIDAndArgs, IDArgPair
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM Tcgen05GroupKind renamed to CTAGroupKind
OLD_API: NVVM::Tcgen05GroupKind::CTA_1
NEW_API: NVVM::CTAGroupKind::CTA_1
GREP_PATTERNS: Tcgen05GroupKind, CTAGroupKind
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM ops extended with cluster launch control operations
OLD_API: (no prior API)
NEW_API: ClusterLaunchControlTryCancelOp, ClusterLaunchControlQueryCancelOp with getIntrinsicIDAndArgs
GREP_