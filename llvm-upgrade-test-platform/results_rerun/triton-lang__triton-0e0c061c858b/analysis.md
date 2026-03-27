# LLVM Changelog Analysis
**From:** 0a83e96f6616
**To:** 064f02dac0c8

## Breaking Changes

- **[llvm-adt]** APFloat::handleOverflow removed
  - Old: `APFloat::handleOverflow`
  - New: `(removed - use convertFromSignExtendedInteger/convertFromZeroExtendedInteger)`
  - Grep patterns: handleOverflow
- **[llvm-adt]** BitVector::find_prev_unset signature changed from const to non-const
  - Old: `int find_prev_unset(unsigned PriorTo) const`
  - New: `int find_prev_unset(unsigned PriorTo)`
  - Grep patterns: find_prev_unset
- **[llvm-adt]** DenseMapInfo specializations for integer types refactored
  - Old: `template<> struct DenseMapInfo<T> with std::numeric_limits`
  - New: `explicit specializations for unsigned char, unsigned short, unsigned, unsigned long, unsigned long long, short, int, long, long long`
  - Grep patterns: DenseMapInfo, getEmptyKey, getTombstoneKey
- **[llvm-adt]** DenseSet iterator classes renamed from DenseSetIterator<bool> to Iterator/ConstIterator
  - Old: `DenseSetIterator<false>, DenseSetIterator<true>`
  - New: `Iterator, ConstIterator`
  - Grep patterns: DenseSetIterator, Iterator, ConstIterator
- **[llvm-adt]** StringSet::contains implementation changed
  - Old: `bool contains(StringRef key) const { return Base::contains(key); }`
  - New: `bool contains(StringRef key) const { return Base::FindKey(key) != -1; }`
  - Grep patterns: StringSet, contains
- **[llvm-adt]** Twine class refactored with inline method implementations
  - Old: `Twine methods as declarations with separate implementations`
  - New: `Twine methods with inline implementations in header`
  - Grep patterns: isNull, isEmpty, isNullary
- **[llvm-support]** ReverseIteration::shouldReverseIterate changed from constexpr to runtime function
  - Old: `template <class T = void *> constexpr bool shouldReverseIterate()`
  - New: `template<class T = void *> bool shouldReverseIterate()`
  - Grep patterns: shouldReverseIterate
- **[llvm-support]** FileSystem::lockFile signature simplified
  - Old: `std::error_code lockFile(int FD, LockKind Kind = LockKind::Exclusive)`
  - New: `std::error_code lockFile(int FD)`
  - Grep patterns: lockFile, LockKind
- **[llvm-support]** Debug API LLVM_ABI annotations removed
  - Old: `LLVM_ABI bool isCurrentDebugType(const char *Type, int Level = 0)`
  - New: `bool isCurrentDebugType(const char *Type, int Level = 0)`
  - Grep patterns: isCurrentDebugType, setCurrentDebugType, setCurrentDebugTypes
- **[llvm-support]** raw_ldbg_ostream field renamed from ShouldPrefixNextString to HasPendingNewline
  - Old: `bool ShouldPrefixNextString`
  - New: `bool HasPendingNewline`
  - Grep patterns: ShouldPrefixNextString, HasPendingNewline
- **[llvm-ir]** Attributes::addAttributes removed from public API
  - Old: `AttributeSet addAttributes(LLVMContext &C, const AttrBuilder &B) const`
  - New: `(removed)`
  - Grep patterns: addAttributes
- **[llvm-ir]** DataLayout::getTypeAllocSize changed from declaration to inline implementation
  - Old: `TypeSize getTypeAllocSize(Type *Ty) const;`
  - New: `TypeSize getTypeAllocSize(Type *Ty) const { ... }`
  - Grep patterns: getTypeAllocSize
- **[llvm-ir]** FixedMetadataKinds removed MD_nofree
  - Old: `LLVM_FIXED_MD_KIND(MD_nofree, "nofree", 43)`
  - New: `(removed)`
  - Grep patterns: MD_nofree
- **[llvm-ir]** GlobalVariable::addAttributes removed
  - Old: `void addAttributes(const AttrBuilder &AttrBuilder)`
  - New: `(removed)`
  - Grep patterns: GlobalVariable.*addAttributes
- **[llvm-ir]** IntrinsicInst methods removed
  - Old: `std::optional<APInt> getLengthInBytes(), void setLength(uint64_t L)`
  - New: `(removed)`
  - Grep patterns: getLengthInBytes, setLength
- **[llvm-ir]** Type::isTokenLikeTy removed
  - Old: `bool isTokenLikeTy() const`
  - New: `(removed)`
  - Grep patterns: isTokenLikeTy
- **[llvm-ir]** ProfDataUtils API renamed
  - Old: `bool isExplicitlyUnknownProfileMetadata(const MDNode &MD)`
  - New: `bool isExplicitlyUnknownBranchWeightsMetadata(const MDNode &MD)`
  - Grep patterns: isExplicitlyUnknownProfileMetadata, isExplicitlyUnknownBranchWeightsMetadata
- **[llvm-ir]** RuntimeLibcalls function signature reformatted
  - Old: `void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)`
  - New: `void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)`
  - Grep patterns: setTargetRuntimeLibcallSets
- **[llvm-support]** AMDHSAKernelDescriptor macro formatting changed
  - Old: `#define COMPUTE_PGM_RSRC1(NAME, SHIFT, WIDTH) AMDHSA_BITS_ENUM_ENTRY(COMPUTE_PGM_RSRC1_##NAME, SHIFT, WIDTH)`
  - New: `#define COMPUTE_PGM_RSRC1(NAME, SHIFT, WIDTH) \ AMDHSA_BITS_ENUM_ENTRY(COMPUTE_PGM_RSRC1_ ## NAME, SHIFT, WIDTH)`
  - Grep patterns: COMPUTE_PGM_RSRC1, COMPUTE_PGM_RSRC2, COMPUTE_PGM_RSRC3
- **[llvm-support]** AMDHSAKernelDescriptor RESERVED fields consolidated
  - Old: `COMPUTE_PGM_RSRC1_GFX6_GFX120(RESERVED1, 27, 1), COMPUTE_PGM_RSRC1_GFX125(FLAT_SCRATCH_IS_NV, 27, 1), COMPUTE_PGM_RSRC1(RESERVED2, 28, 1)`
  - New: `COMPUTE_PGM_RSRC1(RESERVED1, 27, 2)`
  - Grep patterns: RESERVED1, RESERVED2, FLAT_SCRATCH_IS_NV
- **[llvm-support]** AMDHSAKernelDescriptor USER_SGPR_COUNT and DYNAMIC_VGPR fields changed
  - Old: `COMPUTE_PGM_RSRC2_GFX6_GFX120(USER_SGPR_COUNT, 1, 5), COMPUTE_PGM_RSRC2_GFX120(ENABLE_DYNAMIC_VGPR, 6, 1), COMPUTE_PGM_RSRC2_GFX125(USER_SGPR_COUNT, 1, 6)`
  - New: `COMPUTE_PGM_RSRC2(USER_SGPR_COUNT, 1, 5), COMPUTE_PGM_RSRC2_GFX12_PLUS(RESERVED1, 6, 1)`
  - Grep patterns: USER_SGPR_COUNT, ENABLE_DYNAMIC_VGPR, GFX12_PLUS
- **[llvm-support]** AMDHSAKernelDescriptor COMPUTE_PGM_RSRC3 fields consolidated
  - Old: `COMPUTE_PGM_RSRC3_GFX10_GFX120(RESERVED4, 14, 8), COMPUTE_PGM_RSRC3_GFX125(NAMED_BAR_CNT, 14, 3), COMPUTE_PGM_RSRC3_GFX125(ENABLE_DYNAMIC_VGPR, 17, 1), COMPUTE_PGM_RSRC3_GFX125(TCP_SPLIT, 18, 3), COMPUTE_PGM_RSRC3_GFX125(ENABLE_DIDT_THROTTLE, 21, 1), COMPUTE_PGM_RSRC3_GFX10_PLUS(RESERVED5, 22, 9), COMPUTE_PGM_RSRC3_GFX10(RESERVED6, 31, 1)`
  - New: `COMPUTE_PGM_RSRC3_GFX10_PLUS(RESERVED4, 14, 17), COMPUTE_PGM_RSRC3_GFX10(RESERVED5, 31, 1)`
  - Grep patterns: NAMED_BAR_CNT, TCP_SPLIT, ENABLE_DIDT_THROTTLE
- **[llvm-support]** AMDHSAKernelDescriptor KERNEL_CODE_PROPERTY RESERVED0 and USES_CU_STORES changed
  - Old: `KERNEL_CODE_PROPERTY(RESERVED0, 7, 3)`
  - New: `KERNEL_CODE_PROPERTY(RESERVED0, 7, 2), KERNEL_CODE_PROPERTY(USES_CU_STORES, 9, 1)`
  - Grep patterns: KERNEL_CODE_PROPERTY, USES_CU_STORES
- **[llvm-support]** Compiler.h LLVM_MOVABLE_POLYMORPHIC_TYPE macro removed
  - Old: `#define LLVM_MOVABLE_POLYMORPHIC_TYPE`
  - New: `(removed)`
  - Grep patterns: LLVM_MOVABLE_POLYMORPHIC_TYPE
- **[llvm-support]** TypeSize error reporting refactored
  - Old: `operator ScalarTy() const { reportFatalInternalError(...) }`
  - New: `LLVM_ABI void reportInvalidSizeRequest(const char *Msg)`
  - Grep patterns: reportInvalidSizeRequest, reportFatalInternalError
- **[llvm-support]** VirtualOutputBackend and related classes removed from public headers
  - Old: `class OutputBackend, class OutputFile, class OutputFileImpl, etc.`
  - New: `(removed from llvm/include/llvm/Support/VirtualOutputBackend.h)`
  - Grep patterns: OutputBackend, OutputFile, OutputFileImpl, VirtualOutputBackend
- **[llvm-support]** VirtualOutputConfig removed from public headers
  - Old: `struct OutputConfig, HANDLE_OUTPUT_CONFIG_FLAG macro`
  - New: `(removed from llvm/include/llvm/Support/VirtualOutputConfig.h)`
  - Grep patterns: OutputConfig, HANDLE_OUTPUT_CONFIG_FLAG
- **[llvm-support]** VirtualOutputError removed from public headers
  - Old: `enum OutputErrorCode, class OutputError, class OutputConfigError, class TempFileOutputError`
  - New: `(removed from llvm/include/llvm/Support/VirtualOutputError.h)`
  - Grep patterns: OutputErrorCode, OutputError, OutputConfigError, TempFileOutputError
- **[llvm-support]** VirtualOutputFile removed from public headers
  - Old: `class OutputFileImpl, class NullOutputFileImpl, class OutputFile`
  - New: `(removed from llvm/include/llvm/Support/VirtualOutputFile.h)`
  - Grep patterns: OutputFileImpl, NullOutputFileImpl, OutputFile
- **[llvm-support]** HashingOutputBackend removed from public headers
  - Old: `class HashingStream, class HashingOutputFile, class HashingOutputBackend`
  - New: `(removed from llvm/include/llvm/Support/HashingOutputBackend.h)`
  - Grep patterns: HashingStream, HashingOutputFile, HashingOutputBackend
- **[llvm-support]** YAMLTraits template specializations refactored
  - Old: `template <class T> struct MappingTraits, template <typename T> struct BlockScalarTraits, etc.`
  - New: `template<class T> struct MappingTraits, struct BlockScalarTraits, etc. (removed template parameters)`
  - Grep patterns: MappingTraits, BlockScalarTraits, SequenceTraits, SequenceElementTraits, DocumentListTraits, CustomMappingTraits
- **[llvm-support]** YAMLTraits trait detection refactored from is_detected to SFINAE
  - Old: `has_ScalarEnumerationTraits using is_detected<check, T>`
  - New: `has_ScalarEnumerationTraits using SameType and sizeof(test<...>(...))`
  - Grep patterns: has_ScalarEnumerationTraits, has_ScalarBitSetTraits, has_ScalarTraits, has_BlockScalarTraits, has_SequenceMethodTraits, has_CustomMappingTraits, has_FlowTraits, has_DocumentListTraits
- **[llvm-support]** YAMLTraits signature names changed from SignatureXxx to Signature_xxx
  - Old: `using SignatureEnumeration, using SignatureBitset, using SignatureInput, using SignatureOutput`
  - New: `using Signature_enumeration, using Signature_bitset, using Signature_input, using Signature_output`
  - Grep patterns: SignatureEnumeration, SignatureBitset, SignatureInput, SignatureOutput, SignatureMustQuote, SignatureMapping, SignatureValidate
- **[mlir-adt]** Hashing.h get_hashable_data function signature changed
  - Old: `template <typename T> auto get_hashable_data(const T &value)`
  - New: `get_hashable_data(const T &value) with overloads`
  - Grep patterns: get_hashable_data
- **[mlir-adt]** MapVector member order and try_emplace_impl refactored
  - Old: `MapType Map; VectorType Vector; std::pair<iterator, bool> try_emplace_impl(KeyArgT &&Key, Ts &&...Args)`
  - New: `MapType Map; VectorType Vector; (try_emplace_impl implementation changed)`
  - Grep patterns: MapVector, try_emplace_impl
- **[mlir-adt]** PointerSumType NumTagBits calculation refactored
  - Old: `static constexpr int NumTagBits = ...`
  - New: `struct Min with std::integral_constant, enum { NumTagBits = ... }`
  - Grep patterns: NumTagBits, PointerSumType
- **[mlir-adt]** PointerUnion CastInfo refactored
  - Old: `friend struct CastInfo<To, From, Enable>`
  - New: `friend struct CastInfoPointerUnionImpl<PTs...>, template struct CastInfoPointerUnionImpl`
  - Grep patterns: CastInfo, CastInfoPointerUnionImpl, PointerUnion
- **[mlir-adt]** STLExtras TypesAreDistinct and fwd_or_bidi_tag refactored
  - Old: `struct TypesAreDistinct<T, Us...>, using fwd_or_bidi_tag = std::conditional_t<...>`
  - New: `namespace detail, struct TypesAreDistinct, struct fwd_or_bidi_tag_impl, struct fwd_or_bidi_tag`
  - Grep patterns: TypesAreDistinct, fwd_or_bidi_tag, filter_iterator
- **[mlir-adt]** SetVector contains method [[nodiscard]] attribute removed
  - Old: `[[nodiscard]] bool contains(const key_type &key) const`
  - New: `bool contains(const key_type &key) const`
  - Grep patterns: SetVector, contains
- **[mlir-adt]** SmallSet pointer type formatting changed
  - Old: `class SmallSet<PointeeType *, N>`
  - New: `class SmallSet<PointeeType*, N>`
  - Grep patterns: SmallSet
- **[mlir-ir]** Builders GraphType method removed
  - Old: `GraphType getGraphType(TypeRange inputs, TypeRange results)`
  - New: `(removed)`
  - Grep patterns: getGraphType
- **[mlir-ir]** CommonTypeConstraints GraphType removed
  - Old: `def GraphType : Type<CPred<"::llvm::isa<::mlir::GraphType>($_self)">, ...>`
  - New: `(removed)`
  - Grep patterns: GraphType
- **[mlir-ir]** MLIRContext remark engine methods removed
  - Old: `void setRemarkEngine(std::unique_ptr<remark::detail::RemarkEngine> engine)`
  - New: `(removed)`
  - Grep patterns: setRemarkEngine, RemarkEngine
- **[mlir-ir]** OpBase AllTypeIDsMatch constraint removed
  - Old: `class AllTypeIDsMatch<list<string> names>`
  - New: `(removed)`
  - Grep patterns: AllTypeIDsMatch
- **[mlir-ir]** Operation operator<< signature changed
  - Old: `inline raw_ostream &operator<<(raw_ostream &os, OpWithFlags opWithFlags)`
  - New: `inline raw_ostream &operator<<(raw_ostream &os, ...)`
  - Grep patterns: operator<<, OpWithFlags
- **[mlir-ir]** PatternMatch replaceAllUsesWith changed from virtual to non-virtual
  - Old: `virtual void replaceAllUsesWith(Value from, Value to)`
  - New: `void replaceAllUsesWith(Value from, Value to)`
  - Grep patterns: replaceAllUsesWith
- **[mlir-ir]** Remarks.h header completely removed
  - Old: `#include "mlir/IR/Remarks.h", namespace mlir::remark, class Remark, class RemarkEngine, etc.`
  - New: `(removed)`
  - Grep patterns: mlir/IR/Remarks.h, RemarkEngine, OptRemarkAnalysis, OptRemarkPass
- **[mlir-analysis]** Presburger Matrix LLL method signature changed
  - Old: `void LLL(const Fraction &delta)`
  - New: `void LLL(Fraction delta)`
  - Grep patterns: Matrix
- **[mlir-analysis]** Presburger IntegerRelation operator<< removed
  - Old: `inline raw_ostream &operator<<(raw_ostream &os, const IntegerRelation &rel)`
  - New: `(removed)`
  - Grep patterns: IntegerRelation, operator<<
- **[mlir-cmake]** CMake tablegen target macros refactored
  - Old: `add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target`
  - New: `add_public_tablegen_target with add_dependencies`
  - Grep patterns: add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target, add_public_tablegen_target
- **[mlir-cmake]** CMake add_mlir_interface macro refactored
  - Old: `add_mlir_generic_tablegen_target(MLIR${interface}IncGen)`
  - New: `add_public_tablegen_target(MLIR${interface}IncGen), add_dependencies(mlir-generic-headers MLIR${interface}IncGen)`
  - Grep patterns: add_mlir_interface, add_public_tablegen_target
- **[mlir-conversion]** ConvertToLLVM CMakeLists refactored
  - Old: `add_mlir_generic_tablegen_target(MLIRConvertToLLVMInterfaceIncGen)`
  - New: `add_public_tablegen_target(MLIRConvertToLLVMInterfaceIncGen), add_dependencies(mlir-generic-headers MLIRConvertToLLVMInterfaceIncGen)`
  - Grep patterns: MLIRConvertToLLVMInterfaceIncGen
- **[mlir-conversion]** GPUToROCDL pass header refactored
  - Old: `class Pass; (forward declaration only)`
  - New: `createLowerGpuOpsToROCDLOpsPass function declaration with parameters`
  - Grep patterns: createLowerGpuOpsToROCDLOpsPass, GPUToROCDL
- **[mlir-conversion]** Conversion Passes.h XeGPUToXeVM include removed
  - Old: `#include "mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h"`
  - New: `(removed)`
  - Grep patterns: XeGPUToXeVM
- **[mlir-conversion]** Conversion Passes.td XeGPUToXeVM pass removed
  - Old: `def ConvertXeGPUToXeVMPass : Pass<"convert-xegpu-to-xevm">`
  - New: `(removed)`
  - Grep patterns: ConvertXeGPUToXeVMPass
- **[mlir-conversion]** PtrToLLVM header removed
  - Old: `#include "mlir/Conversion/PtrToLLVM/PtrToLLVM.h"`
  - New: `(removed)`
  - Grep patterns: PtrToLLVM
- **[mlir-conversion]** XeGPUToXeVM header removed
  - Old: `#include "mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h"`
  - New: `(removed)`
  - Grep patterns: XeGPUToXeVM
- **[mlir-conversion]** XeVMToLLVM populateXeVMToLLVMConversionPatterns signature changed
  - Old: `void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, ...)`
  - New: `void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateXeVMToLLVMConversionPatterns
- **[mlir-dialect-amdgpu]** AMDGPU permlane_swap operation removed
  - Old: `def AMDGPU_PermlaneSwapOp : AMDGPU_Op<"permlane_swap", ...>`
  - New: `(removed)`
  - Grep patterns: permlane_swap, PermlaneSwapOp
- **[mlir-dialect-amdgpu]** AMDGPU IR CMakeLists refactored
  - Old: `add_mlir_dialect_tablegen_target(MLIRAMDGPUEnumsGen)`
  - New: `add_public_tablegen_target(MLIRAMDGPUEnumsGen)`
  - Grep patterns: MLIRAMDGPUEnumsGen, MLIRAMDGPUAttributesIncGen
- **[mlir-dialect-amdgpu]** AMDGPU Transforms CMakeLists refactored
  - Old: `add_mlir_dialect_tablegen_target(MLIRAMDGPUTransformsIncGen)`
  - New: `add_public_tablegen_target(MLIRAMDGPUTransformsIncGen), add_dependencies(mlir-headers MLIRAMDGPUTransformsIncGen)`
  - Grep patterns: MLIRAMDGPUTransformsIncGen
- **[mlir-dialect-amx]** AMX dialect documentation changed
  - Old: `hint to use a separate tile register, operation serves as a compilation hint to use a separate tile register`
  - New: `(formatting change only)`
  - Grep patterns: tile register
- **[mlir-dialect-affine]** Affine Analysis Utils init method signature changed
  - Old: `bool init(bool fullAffineDependences = true)`
  - New: `bool init()`
  - Grep patterns: fullAffineDependences
- **[mlir-dialect-affine]** Affine CMakeLists refactored
  - Old: `add_mlir_dialect_tablegen_target(MLIRAffinePassIncGen)`
  - New: `add_public_tablegen_target(MLIRAffinePassIncGen)`
  - Grep patterns: MLIRAffinePassIncGen
- **[mlir-dialect-affine]** Affine TransformOps CMakeLists refactored
  - Old: `add_mlir_dialect_tablegen_target(MLIRAffineTransformOpsIncGen)`
  - New: `add_public_tablegen_target(MLIRAffineTransformOpsIncGen)`
  - Grep patterns: MLIRAffineTransformOpsIncGen
- **[mlir-dialect-arith]** Arith Transforms CMakeLists refactored
  - Old: `add_mlir_dialect_tablegen_target(MLIRArithTransformsIncGen)`
  - New: `add_public_tablegen_target(MLIRArithTransformsIncGen)`
  - Grep patterns: MLIRArithTransformsIncGen
- **[mlir-dialect-armneon]** ArmNeon CMakeLists refactored
  - Old: `add_mlir_dialect_tablegen_target(MLIRArmNeonConversionsIncGen)`

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: APFloat API refactored with new method names and LLVM_ABI annotations
OLD_API: APFloat::convertFromUnsignedParts
NEW_API: APFloat::convertFromZeroExtendedInteger
GREP_PATTERNS: convertFromUnsignedParts, convertFromSignExtendedInteger, convertFromZeroExtendedInteger
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: APFloat::handleOverflow removed
OLD_API: APFloat::handleOverflow
NEW_API: (removed - use convertFromSignExtendedInteger/convertFromZeroExtendedInteger)
GREP_PATTERNS: handleOverflow
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: BitVector::find_prev_unset signature changed from const to non-const
OLD_API: int find_prev_unset(unsigned PriorTo) const
NEW_API: int find_prev_unset(unsigned PriorTo)
GREP_PATTERNS: find_prev_unset
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap iterator implementation refactored with new constructor signatures
OLD_API: DenseMapIterator(BucketItTy Pos, BucketItTy E, const DebugEpochBase &Epoch)
NEW_API: DenseMapIterator(pointer Pos, pointer E, const DebugEpochBase &Epoch, bool NoAdvance = false)
GREP_PATTERNS: DenseMapIterator, makeBegin, makeEnd, makeIterator
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMapInfo specializations for integer types refactored
OLD_API: template<> struct DenseMapInfo<T> with std::numeric_limits
NEW_API: explicit specializations for unsigned char, unsigned short, unsigned, unsigned long, unsigned long long, short, int, long, long long
GREP_PATTERNS: DenseMapInfo, getEmptyKey, getTombstoneKey
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseSet iterator classes renamed from DenseSetIterator<bool> to Iterator/ConstIterator
OLD_API: DenseSetIterator<false>, DenseSetIterator<true>
NEW_API: Iterator, ConstIterator
GREP_PATTERNS: DenseSetIterator, Iterator, ConstIterator
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringMap iterator base class refactored with new template structure
OLD_API: StringMapIterBase<ValueTy, bool IsConst>
NEW_API: StringMapIterBase<DerivedTy, ValueTy>, StringMapIterator<ValueTy>, StringMapConstIterator<ValueTy>
GREP_PATTERNS: StringMapIterBase, StringMapIterator, StringMapConstIterator
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringSet::contains implementation changed
OLD_API: bool contains(StringRef key) const { return Base::contains(key); }
NEW_API: bool contains(StringRef key) const { return Base::FindKey(key) != -1; }
GREP_PATTERNS: StringSet, contains
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Twine class refactored with inline method implementations
OLD_API: Twine methods as declarations with separate implementations
NEW_API: Twine methods with inline implementations in header
GREP_PATTERNS: Twine, isNull, isEmpty, isNullary
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ReverseIteration::shouldReverseIterate changed from constexpr to runtime function
OLD_API: template <class T = void *> constexpr bool shouldReverseIterate()
NEW_API: template<class T = void *> bool shouldReverseIterate()
GREP_PATTERNS: shouldReverseIterate
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: FileSystem::lockFile signature simplified
OLD_API: std::error_code lockFile(int FD, LockKind Kind = LockKind::Exclusive)
NEW_API: std::error_code lockFile(int FD)
GREP_PATTERNS: lockFile, LockKind
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Debug API LLVM_ABI annotations removed
OLD_API: LLVM_ABI bool isCurrentDebugType(const char *Type, int Level = 0)
NEW_API: bool isCurrentDebugType(const char *Type, int Level = 0)
GREP_PATTERNS: isCurrentDebugType, setCurrentDebugType, setCurrentDebugTypes
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: DebugLog macro refactored with new argument handling
OLD_API: LDBG_FUNC_CHOOSER(_f1, _f2, _f3, ...), LDBG_NO_ARG_EXPANDER() , , LDBG_LOG_LEVEL_1
NEW_API: LDBG_FUNC_CHOOSER(_f1, _f2, ...), LDBG_NO_ARG_EXPANDER() , LDBG_LOG_LEVEL_1
GREP_PATTERNS: LDBG_FUNC_CHOOSER, LDBG_NO_ARG_EXPANDER, LDBG_LOG_LEVEL
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: raw_ldbg_ostream field renamed from ShouldPrefixNextString to HasPendingNewline
OLD_API: bool ShouldPrefixNextString
NEW_API: bool HasPendingNewline
GREP_PATTERNS: ShouldPrefixNextString, HasPendingNewline
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes::addAttributes removed from public API
OLD_API: AttributeSet addAttributes(LLVMContext &C, const AttrBuilder &B) const
NEW_API: (removed)
GREP_PATTERNS: addAttributes
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DataLayout::getTypeAllocSize changed from declaration to inline implementation
OLD_API: TypeSize getTypeAllocSize(Type *Ty) const;
NEW_API: TypeSize getTypeAllocSize(Type *Ty) const { ... }
GREP_PATTERNS: getTypeAllocSize
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: FixedMetadataKinds removed MD_nofree
OLD_API: LLVM_FIXED_MD_KIND(MD_nofree, "nofree", 43)
NEW_API: (removed)
GREP_PATTERNS: MD_nofree
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: GlobalVariable::addAttributes removed
OLD_API: void addAttributes(const AttrBuilder &AttrBuilder)
NEW_API: (removed)
GREP_PATTERNS: GlobalVariable.*addAttributes
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicInst methods removed
OLD_API: std::optional<APInt> getLengthInBytes(), void setLength(uint64_t L)
NEW_API: (removed)
GREP_PATTERNS: getLengthInBytes, setLength
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Type::isTokenLikeTy removed
OLD_API: bool isTokenLikeTy() const
NEW_API: (removed)
GREP_PATTERNS: isTokenLikeTy
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ProfDataUtils API renamed
OLD_API: bool isExplicitlyUnknownProfileMetadata(const MDNode &MD)
NEW_API: bool isExplicitlyUnknownBranchWeightsMetadata(const MDNode &MD)
GREP_PATTERNS: isExplicitlyUnknownProfileMetadata, isExplicitlyUnknownBranchWeightsMetadata
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: RuntimeLibcalls function signature reformatted
OLD_API: void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)
NEW_API: void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)
GREP_PATTERNS: setTargetRuntimeLibcallSets
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDHSAKernelDescriptor macro formatting changed
OLD_API: #define COMPUTE_PGM_RSRC1(NAME, SHIFT, WIDTH) AMDHSA_BITS_ENUM_ENTRY(COMPUTE_PGM_RSRC1_##NAME, SHIFT, WIDTH)
NEW_API: #define COMPUTE_PGM_RSRC1(NAME, SHIFT, WIDTH) \ AMDHSA_BITS_ENUM_ENTRY(COMPUTE_PGM_RSRC1_ ## NAME, SHIFT, WIDTH)
GREP_PATTERNS: COMPUTE_PGM_RSRC1, COMPUTE_PGM_RSRC2, COMPUTE_PGM_RSRC3
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDHSAKernelDescriptor RESERVED fields consolidated
OLD_API: COMPUTE_PGM_RSRC1_GFX6_GFX120(RESERVED1, 27, 1), COMPUTE_PGM_RSRC1_GFX125(FLAT_SCRATCH_IS_NV, 27, 1), COMPUTE_PGM_RSRC1(RESERVED2, 28, 1)
NEW_API: COMPUTE_PGM_RSRC1(RESERVED1, 27, 2)
GREP_PATTERNS: RESERVED1, RESERVED2, FLAT_SCRATCH_IS_NV
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDHSAKernelDescriptor USER_SGPR_COUNT and DYNAMIC_VGPR fields changed
OLD_API: COMPUTE_PGM_RSRC2_GFX6_GFX120(USER_SGPR_COUNT, 1, 5), COMPUTE_PGM_RSRC2_GFX120(ENABLE_DYNAMIC_VGPR, 6, 1), COMPUTE_PGM_RSRC2_GFX125(USER_SGPR_COUNT, 1, 6)
NEW_API: COMPUTE_PGM_RSRC2(USER_SGPR_COUNT, 1, 5), COMPUTE_PGM_RSRC2_GFX12_PLUS(RESERVED1, 6, 1)
GREP_PATTERNS: USER_SGPR_COUNT, ENABLE_DYNAMIC_VGPR, GFX12_PLUS
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDHSAKernelDescriptor COMPUTE_PGM_RSRC3 fields consolidated
OLD_API: COMPUTE_PGM_RSRC3_GFX10_GFX120(RESERVED4, 14, 8), COMPUTE_PGM_RSRC3_GFX125(NAMED_BAR_CNT, 14, 3), COMPUTE_PGM_RSRC3_GFX125(ENABLE_DYNAMIC_VGPR, 17, 1), COMPUTE_PGM_RSRC3_GFX125(TCP_SPLIT, 18, 3), COMPUTE_PGM_RSRC3_GFX125(ENABLE_DIDT_THROTTLE, 21, 1), COMPUTE_PGM_RSRC3_GFX10_PLUS(RESERVED5, 22, 9), COMPUTE_PGM_RSRC3_GFX10(RESERVED6, 31, 1)
NEW_API: COMPUTE_PGM_RSRC3_GFX10_PLUS(RESERVED4, 14, 17), COMPUTE_PGM_RSRC3_GFX10(RESERVED5, 31, 1)
GREP_PATTERNS: NAMED_BAR_CNT, TCP_SPLIT, ENABLE_DIDT_THROTTLE
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AMDHSAKernelDescriptor KERNEL_CODE_PROPERTY RESERVED0 and USES_CU_STORES changed
OLD_API: KERNEL_CODE_PROPERTY(RESERVED0, 7, 3)
NEW_API: KERNEL_CODE_PROPERTY(RESERVED0, 7, 2), KERNEL_CODE_PROPERTY(USES_CU_STORES, 9, 1)
GREP_PATTERNS: KERNEL_CODE_PROPERTY, USES_CU_STORES
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Compiler.h LLVM_MOVABLE_POLYMORPHIC_TYPE macro removed
OLD_API: #define LLVM_MOVABLE_POLYMORPHIC_TYPE
NEW_API: (removed)
GREP_PATTERNS: LLVM_MOVABLE_POLYMORPHIC_TYPE
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: TypeSize error reporting refactored
OLD_API: operator ScalarTy() const { reportFatalInternalError(...) }
NEW_API: LLVM_ABI void reportInvalidSizeRequest(const char *Msg)
GREP_PATTERNS: reportInvalidSizeRequest, reportFatalInternalError
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: VirtualOutputBackend and related classes removed from public headers
OLD_API: class OutputBackend, class OutputFile, class OutputFileImpl, etc.
NEW_API: (removed from llvm/include/llvm/Support/VirtualOutputBackend.h)
GREP_PATTERNS: OutputBackend, OutputFile, OutputFileImpl, VirtualOutputBackend
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: VirtualOutputConfig removed from public headers
OLD_API: struct OutputConfig, HANDLE_OUTPUT_CONFIG_FLAG macro
NEW_API: (removed from llvm/include/llvm/Support/VirtualOutputConfig.h)
GREP_PATTERNS: OutputConfig, HANDLE_OUTPUT_CONFIG_FLAG
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: VirtualOutputError removed from public headers
OLD_API: enum OutputErrorCode, class OutputError, class OutputConfigError, class TempFileOutputError
NEW_API: (removed from llvm/include/llvm/Support/VirtualOutputError.h)
GREP_PATTERNS: OutputErrorCode, OutputError, OutputConfigError, TempFileOutputError
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: VirtualOutputFile removed from public headers
OLD_API: class OutputFileImpl, class NullOutputFileImpl, class OutputFile
NEW_API: (removed from llvm/include/llvm/Support/VirtualOutputFile.h)
GREP_PATTERNS: OutputFileImpl, NullOutputFileImpl, OutputFile
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: HashingOutputBackend removed from public headers
OLD_API: class HashingStream, class HashingOutputFile, class HashingOutputBackend
NEW_API: (removed from llvm/include/llvm/Support/HashingOutputBackend.h)
GREP_PATTERNS: HashingStream, HashingOutputFile, HashingOutputBackend
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: YAMLTraits template specializations refactored
OLD_API: template <class T> struct MappingTraits, template <typename T> struct BlockScalarTraits, etc.
NEW_API: template<class T> struct MappingTraits, struct BlockScalarTraits, etc. (removed template parameters)
GREP_PATTERNS: MappingTraits, BlockScalarTraits, SequenceTraits, SequenceElementTraits, DocumentListTraits, CustomMappingTraits
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: YAMLTraits trait detection refactored from is_detected to SFINAE
OLD_API: has_ScalarEnumerationTraits using is_detected<check, T>
NEW_API: has_ScalarEnumerationTraits using SameType and sizeof(test<...>(...))
GREP_PATTERNS: has_ScalarEnumerationTraits, has_ScalarBitSetTraits, has_ScalarTraits, has_BlockScalarTraits, has_SequenceMethodTraits, has_CustomMappingTraits, has_FlowTraits, has_DocumentListTraits
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: YAMLTraits signature names changed from SignatureXxx to Signature_xxx
OLD_API: using SignatureEnumeration, using SignatureBitset, using SignatureInput, using SignatureOutput
NEW_API: using Signature_enumeration, using Signature_bitset, using Signature_input, using Signature_output
GREP_PATTERNS: SignatureEnumeration, SignatureBitset, SignatureInput, SignatureOutput, SignatureMustQuote, SignatureMapping, SignatureValidate
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: Hashing.h get_hashable_data function signature changed
OLD_API: template <typename T> auto get_hashable_data(const T &value)
NEW_API: get_hashable_data(const T &value) with overloads
GREP_PATTERNS: get_hashable_data
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: MapVector member order and try_emplace_impl refactored
OLD_API: MapType Map; VectorType Vector; std::pair<iterator, bool> try_emplace_impl(KeyArgT &&Key, Ts &&...Args)
NEW_API: MapType Map; VectorType Vector; (try_emplace_impl implementation changed)
GREP_PATTERNS: MapVector, try_emplace_impl
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: PointerSumType NumTagBits calculation refactored
OLD_API: static constexpr int NumTagBits = ...
NEW_API: struct Min with std::integral_constant, enum { NumTagBits = ... }
GREP_PATTERNS: NumTagBits, PointerSumType
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: PointerUnion CastInfo refactored
OLD_API: friend struct CastInfo<To, From, Enable>
NEW_API: friend struct CastInfoPointerUnionImpl<PTs...>, template struct CastInfoPointerUnionImpl
GREP_PATTERNS: CastInfo, CastInfoPointerUnionImpl, PointerUnion
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: PriorityWorklist TestAndEraseFromMap class added
OLD_API: (no TestAndEraseFromMap)
NEW_API: class TestAndEraseFromMap with operator()
GREP_PATTERNS: TestAndEraseFromMap, PriorityWorklist
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: STLExtras TypesAreDistinct and fwd_or_bidi_tag refactored
OLD_API: struct TypesAreDistinct<T, Us...>, using fwd_or_bidi_tag = std::conditional_t<...>
NEW_API: namespace detail, struct TypesAreDistinct, struct fwd_or_bidi_tag_impl, struct fwd_or_bidi_tag
GREP_PATTERNS: TypesAreDistinct, fwd_or_bidi_tag, filter_iterator
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: SetVector contains method [[nodiscard]] attribute removed
OLD_API: [[nodiscard]] bool contains(const key_type &key) const
NEW_API: bool contains(const key_type &key) const
GREP_PATTERNS: SetVector, contains
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: SetVector count method added
OLD_API: (no count method)
NEW_API: size_type count(const key_type &key) const
GREP_PATTERNS: SetVector, count
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: SetVector TestAndEraseFromSet class added
OLD_API: (no TestAndEraseFromSet)
NEW_API: class TestAndEraseFromSet with operator()
GREP_PATTERNS: TestAndEraseFromSet, SetVector
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: SmallSetVector constructors added
OLD_API: (no explicit constructors)
NEW_API: SmallSetVector() = default, SmallSetVector(It Start, It End), SmallSetVector(llvm::from_range_t, Range &&R)
GREP_PATTERNS: SmallSetVector
---

CATEGORY: breaking
COMPONENT: mlir-adt
SUMMARY: SmallSet pointer type formatting changed
OLD_API: class SmallSet<PointeeType *, N>
NEW_API: class SmallSet<PointeeType*, N>
GREP_PATTERNS: SmallSet
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Block iterator implementation changed
OLD_API: (no explicit endIt = --end())
NEW_API: auto endIt = --end()
GREP_PATTERNS: Block, endIt
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Builders GraphType method removed
OLD_API: GraphType getGraphType(TypeRange inputs, TypeRange results)
NEW_API: (removed)
GREP_PATTERNS: getGraphType
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: BuiltinTypes FunctionType methods added
OLD_API: (no clone, getWithArgsAndResults, getWithoutArgsAndResults)
NEW_API: FunctionType clone(TypeRange inputs, TypeRange results) const, FunctionType getWithArgsAndResults(...), FunctionType getWithoutArgsAndResults(...)
GREP_PATTERNS: FunctionType, clone, getWithArgsAndResults, getWithoutArgsAndResults
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: CommonTypeConstraints GraphType removed
OLD_API: def GraphType : Type<CPred<"::llvm::isa<::mlir::GraphType>($_self)">, ...>
NEW_API: (removed)
GREP_PATTERNS: GraphType
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: EnumAttr enumKeyword field added
OLD_API: (no enumKeyword field)
NEW_API: ::llvm::StringRef enumKeyword
GREP_PATTERNS: enumKeyword, EnumAttr
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIRContext remark engine methods removed
OLD_API: void setRemarkEngine(std::unique_ptr<remark::detail::RemarkEngine> engine)
NEW_API: (removed)
GREP_PATTERNS: setRemarkEngine, RemarkEngine
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: OpBase AllTypeIDsMatch constraint removed
OLD_API: class AllTypeIDsMatch<list<string> names>
NEW_API: (removed)
GREP_PATTERNS: AllTypeIDsMatch
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Operation operator<< signature changed
OLD_API: inline raw_ostream &operator<<(raw_ostream &os, OpWithFlags opWithFlags)
NEW_API: inline raw_ostream &operator<<(raw_ostream &os, ...)
GREP_PATTERNS: operator<<, OpWithFlags
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: PatternMatch replaceAllUsesWith changed from virtual to non-virtual
OLD_API: virtual void replaceAllUsesWith(Value from, Value to)
NEW_API: void replaceAllUsesWith(Value from, Value to)
GREP_PATTERNS: replaceAllUsesWith
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Remarks.h header completely removed
OLD_API: #include "mlir/IR/Remarks.h", namespace mlir::remark, class Remark, class RemarkEngine, etc.
NEW_API: (removed)
GREP_PATTERNS: mlir/IR/Remarks.h, RemarkEngine, OptRemarkAnalysis, OptRemarkPass
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: Presburger Matrix LLL method signature changed
OLD_API: void LLL(const Fraction &delta)
NEW_API: void LLL(Fraction delta)
GREP_PATTERNS: LLL, Matrix
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: Presburger IntegerRelation operator<< removed
OLD_API: inline raw_ostream &operator<<(raw_ostream &os, const IntegerRelation &rel)
NEW_API: (removed)
GREP_PATTERNS: IntegerRelation, operator<<
---

CATEGORY: breaking
COMPONENT: mlir-cmake
SUMMARY: CMake tablegen target macros refactored
OLD_API: add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target
NEW_API: add_public_tablegen_target with add_dependencies
GREP_PATTERNS: add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target, add_public_tablegen_target
---

CATEGORY: breaking
COMPONENT: mlir-cmake
SUMMARY: CMake add_mlir_interface macro refactored
OLD_API: add_mlir_generic_tablegen_target(MLIR${interface}IncGen)
NEW_API: add_public_tablegen_target(MLIR${interface}IncGen), add_dependencies(mlir-generic-headers MLIR${interface}IncGen)
GREP_PATTERNS: add_mlir_interface, add_public_tablegen_target
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: ConvertToLLVM CMakeLists refactored
OLD_API: add_mlir_generic_tablegen_target(MLIRConvertToLLVMInterfaceIncGen)
NEW_API: add_public_tablegen_target(MLIRConvertToLLVMInterfaceIncGen), add_dependencies(mlir-generic-headers MLIRConvertToLLVMInterfaceIncGen)
GREP_PATTERNS: MLIRConvertToLLVMInterfaceIncGen
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: GPUToROCDL pass header refactored
OLD_API: class Pass; (forward declaration only)
NEW_API: createLowerGpuOpsToROCDLOpsPass function declaration with parameters
GREP_PATTERNS: createLowerGpuOpsToROCDLOpsPass, GPUToROCDL
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: Conversion Passes.h XeGPUToXeVM include removed
OLD_API: #include "mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h"
NEW_API: (removed)
GREP_PATTERNS: XeGPUToXeVM
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: Conversion Passes.td XeGPUToXeVM pass removed
OLD_API: def ConvertXeGPUToXeVMPass : Pass<"convert-xegpu-to-xevm">
NEW_API: (removed)
GREP_PATTERNS: ConvertXeGPUToXeVMPass
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: PtrToLLVM header removed
OLD_API: #include "mlir/Conversion/PtrToLLVM/PtrToLLVM.h"
NEW_API: (removed)
GREP_PATTERNS: PtrToLLVM
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: XeGPUToXeVM header removed
OLD_API: #include "mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h"
NEW_API: (removed)
GREP_PATTERNS: XeGPUToXeVM
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: XeVMToLLVM populateXeVMToLLVMConversionPatterns signature changed
OLD_API: void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, ...)
NEW_API: void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateXeVMToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: AMDGPU permlane_swap operation removed
OLD_API: def AMDGPU_PermlaneSwapOp : AMDGPU_Op<"permlane_swap", ...>
NEW_API: (removed)
GREP_PATTERNS: permlane_swap, PermlaneSwapOp
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: AMDGPU IR CMakeLists refactored
OLD_API: add_mlir_dialect_tablegen_target(MLIRAMDGPUEnumsGen)
NEW_API: add_public_tablegen_target(MLIRAMDGPUEnumsGen)
GREP_PATTERNS: MLIRAMDGPUEnumsGen, MLIRAMDGPUAttributesIncGen
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amdgpu
SUMMARY: AMDGPU Transforms CMakeLists refactored
OLD_API: add_mlir_dialect_tablegen_target(MLIRAMDGPUTransformsIncGen)
NEW_API: add_public_tablegen_target(MLIRAMDGPUTransformsIncGen), add_dependencies(mlir-headers MLIRAMDGPUTransformsIncGen)
GREP_PATTERNS: MLIRAMDGPUTransformsIncGen
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amx
SUMMARY: AMX dialect documentation changed
OLD_API: hint to use a separate tile register, operation serves as a compilation hint to use a separate tile register
NEW_API: (formatting change only)
GREP_PATTERNS: AMX, tile register
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: Affine Analysis Utils init method signature changed
OLD_API: bool init(bool fullAffineDependences = true)
NEW_API: bool init()
GREP_PATTERNS: init, fullAffineDependences
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: Affine CMakeLists refactored
OLD_API: add_mlir_dialect_tablegen_target(MLIRAffinePassIncGen)
NEW_API: add_public_tablegen_target(MLIRAffinePassIncGen)
GREP_PATTERNS: MLIRAffinePassIncGen
---

CATEGORY: breaking
COMPONENT: mlir-dialect-affine
SUMMARY: Affine TransformOps CMakeLists refactored
OLD_API: add_mlir_dialect_tablegen_target(MLIRAffineTransformOpsIncGen)
NEW_API: add_public_tablegen_target(MLIRAffineTransformOpsIncGen)
GREP_PATTERNS: MLIRAffineTransformOpsIncGen
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arith
SUMMARY: Arith Transforms CMakeLists refactored
OLD_API: add_mlir_dialect_tablegen_target(MLIRArithTransformsIncGen)
NEW_API: add_public_tablegen_target(MLIRArithTransformsIncGen)
GREP_PATTERNS: MLIRArithTransformsIncGen
---

CATEGORY: breaking
COMPONENT: mlir-dialect-armneon
SUMMARY: ArmNeon CMakeLists refactored
OLD_API: add_mlir_dialect_tablegen_target(MLIRArmNeonConversionsIncGen)
NEW_API