# LLVM Changelog Analysis
**From:** 113f01aa82d0
**To:** 3a6b818132e3

## Breaking Changes

- **[llvm/adt]** BitVector iterator changed from forward to bidirectional
  - Old: `using iterator_category = std::forward_iterator_tag`
  - New: `using iterator_category = std::bidirectional_iterator_tag`
  - Grep patterns: BitVector::iterator, forward_iterator_tag
- **[llvm/adt]** BitVector reference type changed from int& to unsigned
  - Old: `using reference = value_type&`
  - New: `using reference = value_type`
  - Grep patterns: BitVector::reference, value_type
- **[llvm/adt]** DenseMap allocateBuckets return type changed
  - Old: `LargeRep allocateBuckets(unsigned Num)`
  - New: `void allocateBuckets(unsigned Num)`
  - Grep patterns: allocateBuckets, LargeRep
- **[llvm/adt]** PackedVector removed base class inheritance
  - Old: `class PackedVector : public PackedVectorBase<T, BitNum, BitVectorTy, isSigned>`
  - New: `class PackedVector`
  - Grep patterns: PackedVector, PackedVectorBase
- **[llvm/adt]** SmallPtrSet iterator now inherits from DebugEpochBase::HandleBase
  - Old: `class SmallPtrSetIteratorImpl`
  - New: `class LLVM_DEBUGEPOCHBASE_HANDLEBASE_EMPTYBASE SmallPtrSetIteratorImpl`
  - Grep patterns: SmallPtrSetIteratorImpl, SmallPtrSetIterator
- **[llvm/adt]** ValueMap iterator refactored to single template class
  - Old: `class ValueMapIterator<DenseMapT, KeyT>`
  - New: `template <typename DenseMapT, typename KeyT, bool IsConst> class ValueMapIteratorImpl`
  - Grep patterns: ValueMapIterator, ValueMapConstIterator, ValueMapIteratorImpl
- **[llvm/ir]** DIBuilder createCompileUnit signature changed to use DISourceLanguageName
  - Old: `createCompileUnit(unsigned Lang, DIFile *File, ...)`
  - New: `createCompileUnit(DISourceLanguageName Lang, DIFile *File, ...)`
  - Grep patterns: createCompileUnit, DISourceLanguageName
- **[llvm/ir]** DICompileUnit SourceLanguage field type changed to DISourceLanguageName
  - Old: `unsigned SourceLanguage`
  - New: `DISourceLanguageName SourceLanguage`
  - Grep patterns: getSourceLanguage, SourceLanguage, DISourceLanguageName
- **[llvm/ir]** DataLayout renamed IsNonIntegral to HasUnstableRepresentation
  - Old: `bool IsNonIntegral`
  - New: `bool HasUnstableRepresentation`
  - Grep patterns: IsNonIntegral, HasUnstableRepresentation, getNonIntegralAddressSpaces
- **[llvm/ir]** CastInst::isBitOrNoopPointerCastable signature changed
  - Old: `isBitOrNoopPointerCastable(Type *SrcTy, Type *DstTy, Type *MidTy, Type *DstTy, Type *SrcIntPtrTy, Type *MidIntPtrTy, Type *DstIntPtrTy)`
  - New: `isBitOrNoopPointerCastable(Type *SrcTy, Type *DstTy, Type *MidTy, Type *DstTy, const DataLayout *DL)`
  - Grep patterns: isBitOrNoopPointerCastable, SrcIntPtrTy, MidIntPtrTy, DstIntPtrTy
- **[llvm/ir]** IRBuilder CreateLogicalAnd/Or now take MDNode parameter
  - Old: `Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "")`
  - New: `Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "", MDNode *BranchWeights = nullptr)`
  - Grep patterns: CreateLogicalAnd, CreateLogicalOr
- **[llvm/ir]** Verifier TBAA methods now take const Instruction* instead of Instruction&
  - Old: `bool visitTBAAMetadata(Instruction &I, const MDNode *MD)`
  - New: `bool visitTBAAMetadata(const Instruction *I, const MDNode *MD)`
  - Grep patterns: visitTBAAMetadata, verifyTBAABaseNode, TBAAVerifier
- **[llvm/support]** Align constructor changed to use FromShiftValue tag
  - Old: `constexpr Align(LogValue CA)`
  - New: `constexpr Align(FromShiftValue, uint8_t Shift)`
  - Grep patterns: Align::Align, LogValue, FromShiftValue
- **[llvm/support]** Endian byte_swap and read methods deprecated
  - Old: `inline value_type byte_swap(value_type value)`
  - New: `LLVM_DEPRECATED inline value_type byte_swap(value_type value)`
  - Grep patterns: byte_swap, endian::read, endian::write
- **[llvm/support]** FileSystem make_absolute moved from FileSystem.h to Path.h
  - Old: `void make_absolute(const Twine &current_directory, SmallVectorImpl<char> &path) in FileSystem.h`
  - New: `void make_absolute(const Twine &current_directory, SmallVectorImpl<char> &path) in Path.h`
  - Grep patterns: make_absolute, FileSystem.h, Path.h
- **[llvm/support]** SpecialCaseList Matcher API refactored with RegexMatcher and GlobMatcher
  - Old: `class Matcher with insert(StringRef, unsigned, bool UseRegex)`
  - New: `class RegexMatcher, class GlobMatcher, class Matcher with match callback`
  - Grep patterns: SpecialCaseList::Matcher, RegexMatcher, GlobMatcher
- **[llvm/support]** Mustache template engine refactored to use intrusive list
  - Old: `using AstPtr = std::unique_ptr<ASTNode>`
  - New: `using AstPtr = ASTNode *, using ASTNodeList = iplist<ASTNode>`
  - Grep patterns: Mustache, AstPtr, ASTNode, MustacheContext
- **[llvm/support]** Registry static members now use inline initialization
  - Old: `static node *Head; static node *Tail;`
  - New: `static inline node *Head = nullptr; static inline node *Tail = nullptr;`
  - Grep patterns: Registry::Head, Registry::Tail
- **[llvm/support]** SMLoc comparison operators changed parameter type
  - Old: `constexpr bool operator==(const SMLoc &RHS) const`
  - New: `constexpr bool operator==(SMLoc RHS) const`
  - Grep patterns: SMLoc::operator==, SMLoc::operator!=
- **[llvm/support]** YAMLTraits methods changed from const char* to StringRef
  - Old: `virtual bool preflightKey(const char *, bool, bool, bool &, void *&)`
  - New: `virtual bool preflightKey(StringRef, bool, bool, bool &, void *&)`
  - Grep patterns: preflightKey, matchEnumScalar, bitSetMatch, enumCase, mapRequired, mapOptional
- **[llvm/support]** InstructionCost changed getMaxValue/getMinValue to static constexpr
  - Old: `static CostType getMaxValue()`
  - New: `static constexpr CostType MaxValue`
  - Grep patterns: InstructionCost::getMaxValue, InstructionCost::MaxValue
- **[llvm/cmake]** LLVM_BUILD_INSTRUMENTED now supports CSIR and CSSPGO modes
  - Old: `LLVM_BUILD_INSTRUMENTED supports IR or Frontend`
  - New: `LLVM_BUILD_INSTRUMENTED supports IR, Frontend, CSIR, CSSPGO`
  - Grep patterns: LLVM_BUILD_INSTRUMENTED, CSSPGO
- **[mlir/dialect]** TOSA TargetEnv refactored with Level enum
  - Old: `explicit TargetEnv(const SmallVectorImpl<Profile> &profiles, const SmallVectorImpl<Extension> &extensions)`
  - New: `explicit TargetEnv(Level level, const ArrayRef<Profile> &profiles, const ArrayRef<Extension> &extensions)`
  - Grep patterns: TargetEnv, TosaLevel, TOSA_LEVEL_EIGHTK
- **[mlir/dialect]** TOSA removed TosaLevelEnum in favor of Level enum
  - Old: `def TosaLevelType : I32EnumAttr<"TosaLevelEnum", ...>`
  - New: `enum class Level with eightK, none values`
  - Grep patterns: TosaLevelEnum, TosaLevel, Level::eightK
- **[mlir/dialect]** TOSA variable op renamed sym_name parameter
  - Old: `(ins "StringRef":$name, ...)`
  - New: `(ins "StringRef":$sym_name, ...)`
  - Grep patterns: tosa.variable, sym_name, variable_type
- **[mlir/dialect]** AMDGPU FatRawBufferCastOp validBytes changed from I32 to I64
  - Old: `Optional<I32>:$validBytes`
  - New: `Optional<I64>:$validBytes`
  - Grep patterns: FatRawBufferCastOp, validBytes
- **[mlir/dialect]** NVVM ConvertFP6Type and ConvertFP8Type ops refactored
  - Old: `def ConvertFP6Type : I32EnumAttr, getIntrinsicID(NVVM::ConvertFP6Type, ...)`
  - New: `getIntrinsicID(mlir::Type dstTy, ...)`
  - Grep patterns: ConvertFP6Type, ConvertFP8Type, ConvertF32x2ToF6x2Op
- **[mlir/dialect]** OpenMP refactored transform op base classes
  - Old: `class OpenMPTransform_Op<string mnemonic, list<Trait> traits = []>`
  - New: `class OpenMPTransformBase_Op<string mnemonic, ...>`
  - Grep patterns: OpenMPTransform_Op, OpenMPTransformBase_Op
- **[mlir/dialect]** SparseTensor populateSparseReinterpretMap signature changed
  - Old: `void populateSparseReinterpretMap(RewritePatternSet &patterns, ...)`
  - New: `void populateSparseReinterpretMap(RewritePatternSet &patterns, LoopOrderingStrategy, ...)`
  - Grep patterns: populateSparseReinterpretMap, createSparseReinterpretMapPass
- **[mlir/dialect]** XeGPU tile shape callback signature changed
  - Old: `ShapedType type, ArrayRef<int64_t> tileShape`
  - New: `ShapedType type, ArrayRef<int64_t> tileShape, bool returnSingleType`
  - Grep patterns: tileShape, returnSingleType
- **[mlir/interface]** RuntimeVerifiableOpInterface changed error message callback signature
  - Old: `static std::string generateErrorMessage(Operation *op, const std::string &msg)`
  - New: `function_ref<std::string(Operation *, StringRef)> generateErrorMessage`
  - Grep patterns: RuntimeVerifiableOpInterface, generateErrorMessage
- **[mlir/conversion]** Vector contract lowering changed Matmul to LLVMIntr
  - Old: `clEnumValN(::mlir::vector::VectorContractLowering::Matmul, "matmul", ...)`
  - New: `clEnumValN(::mlir::vector::VectorContractLowering::LLVMIntr, "llvmintr", ...)`
  - Grep patterns: VectorContractLowering::Matmul, VectorContractLowering::LLVMIntr
- **[mlir/conversion]** Vector transpose lowering changed Flat to LLVMIntr
  - Old: `clEnumValN(::mlir::vector::VectorTransposeLowering::Flat, "flat", ...)`
  - New: `clEnumValN(::mlir::vector::VectorTransposeLowering::LLVMIntr, "llvmintr", ...)`
  - Grep patterns: VectorTransposeLowering::Flat, VectorTransposeLowering::LLVMIntr
- **[mlir/bufferization]** Bufferization AllocationFn signature changed
  - Old: `using AllocationFn = std::function<FailureOr<Value>(OpBuilder &, Location, MemRefType)>`
  - New: `using AllocationFn = std::function<FailureOr<Value>(OpBuilder &, Location, MemRefType, ValueRange dynamicSizes)>`
  - Grep patterns: AllocationFn, hoistDynamicAllocs
- **[mlir/tosa]** TOSA Transforms removed PassesEnums generation
  - Old: `mlir_tablegen(PassesEnums.h.inc -gen-enum-decls), mlir_tablegen(PassesEnums.cpp.inc -gen-enum-defs)`
  - New: `(removed, enums now in Passes.td)`
  - Grep patterns: PassesEnums.h.inc, PassesEnums.cpp.inc, CMakeLists.txt
- **[mlir/tosa]** TOSA Transforms removed PassesEnums.h.inc include
  - Old: `#include "mlir/Dialect/Tosa/Transforms/PassesEnums.h.inc"`
  - New: `(removed, use Passes.h directly)`
  - Grep patterns: PassesEnums.h.inc, Passes.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: Added [[nodiscard]] attribute to container query methods
OLD_API: bool empty()
NEW_API: [[nodiscard]] bool empty()
GREP_PATTERNS: \.empty\(\), DenseMap::empty, SmallPtrSet::empty
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: Added [[nodiscard]] attribute to find/contains/lookup methods
OLD_API: iterator find(const KeyT &Val)
NEW_API: [[nodiscard]] iterator find(const KeyT &Val)
GREP_PATTERNS: \.find\(, \.contains\(, \.lookup\(
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: BitVector iterator changed from forward to bidirectional
OLD_API: using iterator_category = std::forward_iterator_tag
NEW_API: using iterator_category = std::bidirectional_iterator_tag
GREP_PATTERNS: BitVector::iterator, forward_iterator_tag
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: BitVector reference type changed from int& to unsigned
OLD_API: using reference = value_type&
NEW_API: using reference = value_type
GREP_PATTERNS: BitVector::reference, value_type
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: DenseMap allocateBuckets return type changed
OLD_API: LargeRep allocateBuckets(unsigned Num)
NEW_API: void allocateBuckets(unsigned Num)
GREP_PATTERNS: allocateBuckets, LargeRep
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: PackedVector removed base class inheritance
OLD_API: class PackedVector : public PackedVectorBase<T, BitNum, BitVectorTy, isSigned>
NEW_API: class PackedVector
GREP_PATTERNS: PackedVector, PackedVectorBase
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallPtrSet iterator now inherits from DebugEpochBase::HandleBase
OLD_API: class SmallPtrSetIteratorImpl
NEW_API: class LLVM_DEBUGEPOCHBASE_HANDLEBASE_EMPTYBASE SmallPtrSetIteratorImpl
GREP_PATTERNS: SmallPtrSetIteratorImpl, SmallPtrSetIterator
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: SmallPtrSet template parameter added for PtrType
OLD_API: class SmallPtrSetImpl : public SmallPtrSetImplBase
NEW_API: template <typename PtrType> class SmallPtrSetImpl : public SmallPtrSetImplBase
GREP_PATTERNS: SmallPtrSetImpl, SmallPtrSet<
---

---
CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: ValueMap iterator refactored to single template class
OLD_API: class ValueMapIterator<DenseMapT, KeyT>
NEW_API: template <typename DenseMapT, typename KeyT, bool IsConst> class ValueMapIteratorImpl
GREP_PATTERNS: ValueMapIterator, ValueMapConstIterator, ValueMapIteratorImpl
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DIBuilder createCompileUnit signature changed to use DISourceLanguageName
OLD_API: createCompileUnit(unsigned Lang, DIFile *File, ...)
NEW_API: createCompileUnit(DISourceLanguageName Lang, DIFile *File, ...)
GREP_PATTERNS: createCompileUnit, DISourceLanguageName
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DICompileUnit SourceLanguage field type changed to DISourceLanguageName
OLD_API: unsigned SourceLanguage
NEW_API: DISourceLanguageName SourceLanguage
GREP_PATTERNS: getSourceLanguage, SourceLanguage, DISourceLanguageName
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DataLayout renamed IsNonIntegral to HasUnstableRepresentation
OLD_API: bool IsNonIntegral
NEW_API: bool HasUnstableRepresentation
GREP_PATTERNS: IsNonIntegral, HasUnstableRepresentation, getNonIntegralAddressSpaces
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: DataLayout added HasExternalState field and related methods
OLD_API: getNonIntegralAddressSpaces()
NEW_API: getNonStandardAddressSpaces(), hasUnstableRepresentation(), hasExternalState()
GREP_PATTERNS: getNonIntegralAddressSpaces, getNonStandardAddressSpaces, hasExternalState
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: CastInst::isBitOrNoopPointerCastable signature changed
OLD_API: isBitOrNoopPointerCastable(Type *SrcTy, Type *DstTy, Type *MidTy, Type *DstTy, Type *SrcIntPtrTy, Type *MidIntPtrTy, Type *DstIntPtrTy)
NEW_API: isBitOrNoopPointerCastable(Type *SrcTy, Type *DstTy, Type *MidTy, Type *DstTy, const DataLayout *DL)
GREP_PATTERNS: isBitOrNoopPointerCastable, SrcIntPtrTy, MidIntPtrTy, DstIntPtrTy
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: IRBuilder CreateLogicalAnd/Or now take MDNode parameter
OLD_API: Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "")
NEW_API: Value *CreateLogicalAnd(Value *Cond1, Value *Cond2, const Twine &Name = "", MDNode *BranchWeights = nullptr)
GREP_PATTERNS: CreateLogicalAnd, CreateLogicalOr
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: Added new metadata kinds MD_captures and MD_alloc_token
OLD_API: (no MD_captures or MD_alloc_token)
NEW_API: MD_captures (44), MD_alloc_token (45)
GREP_PATTERNS: MD_captures, MD_alloc_token, FixedMetadataKinds
---

---
CATEGORY: breaking
COMPONENT: llvm/ir
SUMMARY: Verifier TBAA methods now take const Instruction* instead of Instruction&
OLD_API: bool visitTBAAMetadata(Instruction &I, const MDNode *MD)
NEW_API: bool visitTBAAMetadata(const Instruction *I, const MDNode *MD)
GREP_PATTERNS: visitTBAAMetadata, verifyTBAABaseNode, TBAAVerifier
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Align constructor changed to use FromShiftValue tag
OLD_API: constexpr Align(LogValue CA)
NEW_API: constexpr Align(FromShiftValue, uint8_t Shift)
GREP_PATTERNS: Align::Align, LogValue, FromShiftValue
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Endian byte_swap and read methods deprecated
OLD_API: inline value_type byte_swap(value_type value)
NEW_API: LLVM_DEPRECATED inline value_type byte_swap(value_type value)
GREP_PATTERNS: byte_swap, endian::read, endian::write
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: FileSystem make_absolute moved from FileSystem.h to Path.h
OLD_API: void make_absolute(const Twine &current_directory, SmallVectorImpl<char> &path) in FileSystem.h
NEW_API: void make_absolute(const Twine &current_directory, SmallVectorImpl<char> &path) in Path.h
GREP_PATTERNS: make_absolute, FileSystem.h, Path.h
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: SpecialCaseList Matcher API refactored with RegexMatcher and GlobMatcher
OLD_API: class Matcher with insert(StringRef, unsigned, bool UseRegex)
NEW_API: class RegexMatcher, class GlobMatcher, class Matcher with match callback
GREP_PATTERNS: SpecialCaseList::Matcher, RegexMatcher, GlobMatcher
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Jobserver API added for job slot management
OLD_API: (no jobserver support)
NEW_API: class JobSlot, class JobserverClient
GREP_PATTERNS: JobSlot, JobserverClient, Jobserver.h
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Mustache template engine refactored to use intrusive list
OLD_API: using AstPtr = std::unique_ptr<ASTNode>
NEW_API: using AstPtr = ASTNode *, using ASTNodeList = iplist<ASTNode>
GREP_PATTERNS: Mustache, AstPtr, ASTNode, MustacheContext
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: Registry static members now use inline initialization
OLD_API: static node *Head; static node *Tail;
NEW_API: static inline node *Head = nullptr; static inline node *Tail = nullptr;
GREP_PATTERNS: Registry::Head, Registry::Tail
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: SMLoc comparison operators changed parameter type
OLD_API: constexpr bool operator==(const SMLoc &RHS) const
NEW_API: constexpr bool operator==(SMLoc RHS) const
GREP_PATTERNS: SMLoc::operator==, SMLoc::operator!=
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: YAMLTraits methods changed from const char* to StringRef
OLD_API: virtual bool preflightKey(const char *, bool, bool, bool &, void *&)
NEW_API: virtual bool preflightKey(StringRef, bool, bool, bool &, void *&)
GREP_PATTERNS: preflightKey, matchEnumScalar, bitSetMatch, enumCase, mapRequired, mapOptional
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: InstructionCost changed getMaxValue/getMinValue to static constexpr
OLD_API: static CostType getMaxValue()
NEW_API: static constexpr CostType MaxValue
GREP_PATTERNS: InstructionCost::getMaxValue, InstructionCost::MaxValue
---

---
CATEGORY: breaking
COMPONENT: llvm/support
SUMMARY: CommandLine parser added support for std::optional<std::string>
OLD_API: (no optional string parser)
NEW_API: class parser<std::optional<std::string>>
GREP_PATTERNS: parser<std::optional, optional string
---

---
CATEGORY: breaking
COMPONENT: llvm/cmake
SUMMARY: Added -Wno-pass-failed compiler flag
OLD_API: (no -Wno-pass-failed flag)
NEW_API: add_flag_if_supported("-Wno-pass-failed" NO_PASS_FAILED_FLAG)
GREP_PATTERNS: Wno-pass-failed, NO_PASS_FAILED_FLAG, HandleLLVMOptions.cmake
---

---
CATEGORY: breaking
COMPONENT: llvm/cmake
SUMMARY: LLVM_BUILD_INSTRUMENTED now supports CSIR and CSSPGO modes
OLD_API: LLVM_BUILD_INSTRUMENTED supports IR or Frontend
NEW_API: LLVM_BUILD_INSTRUMENTED supports IR, Frontend, CSIR, CSSPGO
GREP_PATTERNS: LLVM_BUILD_INSTRUMENTED, CSSPGO, CSIR
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: TOSA TargetEnv refactored with Level enum
OLD_API: explicit TargetEnv(const SmallVectorImpl<Profile> &profiles, const SmallVectorImpl<Extension> &extensions)
NEW_API: explicit TargetEnv(Level level, const ArrayRef<Profile> &profiles, const ArrayRef<Extension> &extensions)
GREP_PATTERNS: TargetEnv, TosaLevel, TOSA_LEVEL_EIGHTK
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: TOSA removed TosaLevelEnum in favor of Level enum
OLD_API: def TosaLevelType : I32EnumAttr<"TosaLevelEnum", ...>
NEW_API: enum class Level with eightK, none values
GREP_PATTERNS: TosaLevelEnum, TosaLevel, Level::eightK
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: TOSA variable op renamed sym_name parameter
OLD_API: (ins "StringRef":$name, ...)
NEW_API: (ins "StringRef":$sym_name, ...)
GREP_PATTERNS: tosa.variable, sym_name, variable_type
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: AMDGPU FatRawBufferCastOp validBytes changed from I32 to I64
OLD_API: Optional<I32>:$validBytes
NEW_API: Optional<I64>:$validBytes
GREP_PATTERNS: FatRawBufferCastOp, validBytes
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: NVVM ConvertFP6Type and ConvertFP8Type ops refactored
OLD_API: def ConvertFP6Type : I32EnumAttr, getIntrinsicID(NVVM::ConvertFP6Type, ...)
NEW_API: getIntrinsicID(mlir::Type dstTy, ...)
GREP_PATTERNS: ConvertFP6Type, ConvertFP8Type, ConvertF32x2ToF6x2Op, dstTy
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: LLVMIR DICompileUnit added splitDebugFilename parameter
OLD_API: OptionalParameter<"DINameTableKind">:$nameTableKind
NEW_API: OptionalParameter<"DINameTableKind">:$nameTableKind, OptionalParameter<"StringAttr">:$splitDebugFilename
GREP_PATTERNS: DICompileUnit, splitDebugFilename, LLVMAttrDefs.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: EmitC added do operation for do-while loops
OLD_API: (no emitc.do operation)
NEW_API: emitc.do operation with body and condition
GREP_PATTERNS: emitc.do, do_example, EmitC.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: Linalg added requirePaddingValueStrict function
OLD_API: (no requirePaddingValueStrict)
NEW_API: static bool requirePaddingValueStrict(ArrayRef<int64_t> inputShape, ...)
GREP_PATTERNS: requirePaddingValueStrict, LinalgRelayoutOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: Math added sincos fusion pass
OLD_API: (no math-sincos-fusion pass)
NEW_API: def MathSincosFusionPass : Pass<"math-sincos-fusion">
GREP_PATTERNS: math-sincos-fusion, MathSincosFusionPass
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: MemRef added MemOpInterfaces include
OLD_API: (no MemOpInterfaces.h include)
NEW_API: #include "mlir/Interfaces/MemOpInterfaces.h"
GREP_PATTERNS: MemOpInterfaces, MemRef.h
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: MemRef added memory space cast operations
OLD_API: (no memory space cast support)
NEW_API: isValidMemorySpaceCast, MemorySpaceCastOpInterface, isSourcePromotable
GREP_PATTERNS: MemorySpaceCastOpInterface, isValidMemorySpaceCast, MemRefOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: OpenACC loop added firstprivatization recipes
OLD_API: (no firstprivatizationRecipes)
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes, addFirstPrivatization method
GREP_PATTERNS: firstprivatizationRecipes, addFirstPrivatization, OpenACCOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: OpenMP added CanonicalLoopInfoType
OLD_API: (no CanonicalLoopInfoType)
NEW_API: def CanonicalLoopInfoType : OpenMP_Type<"CanonicalLoopInfo", "cli">
GREP_PATTERNS: CanonicalLoopInfoType, CanonicalLoopInfo, OpenMPOpBase.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: OpenMP refactored transform op base classes
OLD_API: class OpenMPTransform_Op<string mnemonic, list<Trait> traits = []>
NEW_API: class OpenMPTransformBase_Op<string mnemonic, ...>
GREP_PATTERNS: OpenMPTransform_Op, OpenMPTransformBase_Op
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: Ptr added pointer difference operations
OLD_API: (no ptr difference ops)
NEW_API: ptr::PtrType getPtrType(), Type getIntType(), nuw flag
GREP_PATTERNS: ptr.sub, getPtrType, getIntType, PtrOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: SparseTensor added LoopOrderingStrategy enum
OLD_API: (no LoopOrderingStrategy)
NEW_API: enum class LoopOrderingStrategy : unsigned { kDefault, ... }
GREP_PATTERNS: LoopOrderingStrategy, sparse_tensor, Passes.td
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: SparseTensor populateSparseReinterpretMap signature changed
OLD_API: void populateSparseReinterpretMap(RewritePatternSet &patterns, ...)
NEW_API: void populateSparseReinterpretMap(RewritePatternSet &patterns, LoopOrderingStrategy, ...)
GREP_PATTERNS: populateSparseReinterpretMap, createSparseReinterpretMapPass
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: Vector added MemOpInterfaces include
OLD_API: (no MemOpInterfaces.h include)
NEW_API: #include "mlir/Interfaces/MemOpInterfaces.h"
GREP_PATTERNS: MemOpInterfaces, Vector.h
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: XeGPU tile shape callback signature changed
OLD_API: ShapedType type, ArrayRef<int64_t> tileShape
NEW_API: ShapedType type, ArrayRef<int64_t> tileShape, bool returnSingleType
GREP_PATTERNS: tileShape, returnSingleType, XeGPU
---

---
CATEGORY: breaking
COMPONENT: mlir/dialect
SUMMARY: XeVM added special register operations
OLD_API: (no XeVM special register ops)
NEW_API: class XeVM_SpecialIdRegisterOp, multiclass XeVM_SpecialRegisterXYZ
GREP_PATTERNS: XeVM_SpecialIdRegisterOp, XeVM_SpecialRegisterXYZ, XeVMOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/interface
SUMMARY: Added MemOpInterfaces for memory space casting
OLD_API: (no MemOpInterfaces)
NEW_API: MemorySpaceCastOpInterface, verifyMemorySpaceCastOpInterface
GREP_PATTERNS: MemOpInterfaces, MemorySpaceCastOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir/interface
SUMMARY: RuntimeVerifiableOpInterface changed error message callback signature
OLD_API: static std::string generateErrorMessage(Operation *op, const std::string &msg)
NEW_API: function_ref<std::string(Operation *, StringRef)> generateErrorMessage
GREP_PATTERNS: RuntimeVerifiableOpInterface, generateErrorMessage
---

---
CATEGORY: breaking
COMPONENT: mlir/transform
SUMMARY: Added BubbleDownMemorySpaceCasts transform
OLD_API: (no BubbleDownMemorySpaceCasts)
NEW_API: populateBubbleDownMemorySpaceCastPatterns
GREP_PATTERNS: BubbleDownMemorySpaceCasts, populateBubbleDownMemorySpaceCastPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir/transform
SUMMARY: TuneExtension added selected_region_attr and selected_region_param
OLD_API: (no selected_region_attr/param)
NEW_API: OptionalAttr<APIntAttr>:$selected_region_attr, Optional<TransformParamTypeInterface>:$selected_region_param
GREP_PATTERNS: selected_region_attr, selected_region_param, TuneExtensionOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/transform
SUMMARY: Transform TuneExtension now includes TransformOps.h
OLD_API: (no TransformOps.h include)
NEW_API: #include "mlir/Dialect/Transform/IR/TransformOps.h"
GREP_PATTERNS: TuneExtensionOps.h, TransformOps.h
---

---
CATEGORY: breaking
COMPONENT: mlir/conversion
SUMMARY: Vector contract lowering changed Matmul to LLVMIntr
OLD_API: clEnumValN(::mlir::vector::VectorContractLowering::Matmul, "matmul", ...)
NEW_API: clEnumValN(::mlir::vector::VectorContractLowering::LLVMIntr, "llvmintr", ...)
GREP_PATTERNS: VectorContractLowering::Matmul, VectorContractLowering::LLVMIntr
---

---
CATEGORY: breaking
COMPONENT: mlir/conversion
SUMMARY: Vector transpose lowering changed Flat to LLVMIntr
OLD_API: clEnumValN(::mlir::vector::VectorTransposeLowering::Flat, "flat", ...)
NEW_API: clEnumValN(::mlir::vector::VectorTransposeLowering::LLVMIntr, "llvmintr", ...)
GREP_PATTERNS: VectorTransposeLowering::Flat, VectorTransposeLowering::LLVMIntr
---

---
CATEGORY: breaking
COMPONENT: mlir/bufferization
SUMMARY: Bufferization AllocationFn signature changed
OLD_API: using AllocationFn = std::function<FailureOr<Value>(OpBuilder &, Location, MemRefType)>
NEW_API: using AllocationFn = std::function<FailureOr<Value>(OpBuilder &, Location, MemRefType, ValueRange dynamicSizes)>
GREP_PATTERNS: AllocationFn, hoistDynamicAllocs
---

---
CATEGORY: breaking
COMPONENT: mlir/linalg
SUMMARY: Linalg transform ops added memory_space attribute
OLD_API: (no memory_space attribute)
NEW_API: OptionalAttr<AnyAttr>:$memory_space
GREP_PATTERNS: memory_space, LinalgTransformOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir/linalg
SUMMARY: Linalg transforms added PoisonPaddingOk option
OLD_API: (no PoisonPaddingOk parameter)
NEW_API: bool PoisonPaddingOk = false
GREP_PATTERNS: PoisonPaddingOk, Transforms.h
---

---
CATEGORY: breaking
COMPONENT: mlir/scf
SUMMARY: SCF TileUsingInterface signature changed
OLD_API: (signature without loops parameter)
NEW_API: RewriterBase &rewriter, Location loc, ArrayRef<LoopLikeOpInterface> loops, ...
GREP_PATTERNS: TileUsingInterface, LoopLikeOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir/fold
SUMMARY: FoldUtils tryToFold added maxIterations parameter
OLD_API: LogicalResult tryToFold(Operation *op, bool *inPlaceUpdate = nullptr)
NEW_API: LogicalResult tryToFold(Operation *op, bool *inPlaceUpdate = nullptr, int maxIterations = INT_MAX)
GREP_PATTERNS: tryToFold, maxIterations
---

---
CATEGORY: breaking
COMPONENT: mlir/cmake
SUMMARY: Python stub generation now supports VERBOSE flag
OLD_API: mlir_generate_type_stubs() without VERBOSE
NEW_API: mlir_generate_type_stubs() with VERBOSE option and --quiet flag
GREP_PATTERNS: mlir_generate_type_stubs, VERBOSE, nb_stubgen, --quiet
---

---
CATEGORY: breaking
COMPONENT: mlir/cmake
SUMMARY: Python stub generation improved PYTHONPATH handling
OLD_API: (no PYTHONPATH isolation)
NEW_API: PYTHONPATH isolation to prevent double import of _mlir
GREP_PATTERNS: PYTHONPATH, mlir_generate_type_stubs, AddMLIRPython.cmake
---

---
CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA Transforms removed PassesEnums generation
OLD_API: mlir_tablegen(PassesEnums.h.inc -gen-enum-decls), mlir_tablegen(PassesEnums.cpp.inc -gen-enum-defs)
NEW_API: (removed, enums now in Passes.td)
GREP_PATTERNS: PassesEnums.h.inc, PassesEnums.cpp.inc, CMakeLists.txt
---

---
CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA Transforms removed PassesEnums.h.inc include
OLD_API: #include "mlir/Dialect/Tosa/Transforms/PassesEnums.h.inc"
NEW_API: (removed, use Passes.h directly)
GREP_PATTERNS: PassesEnums.h.inc, Passes.h
---