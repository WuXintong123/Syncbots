# LLVM Changelog Analysis
**From:** 7a3356951053
**To:** f8cb7987c64d

## Breaking Changes

- **[llvm]** LLVM_ABI_FRIEND macro replaced with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND`
  - New: `LLVM_ABI`
  - Grep patterns: LLVM_ABI_FRIEND
- **[llvm]** ArrayRef constructors refactored with std::nullopt support
  - Old: `ArrayRef(const std::vector<T>&), ArrayRef(const SmallVectorTemplateCommon<T>&)`
  - New: `ArrayRef(std::nullopt_t), ArrayRef with SFINAE on .data()`
  - Grep patterns: ArrayRef.*std::vector, ArrayRef.*SmallVector
- **[llvm]** APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend int ilogb, LLVM_ABI_FRIEND friend IEEEFloat scalbn`
  - New: `LLVM_ABI friend int ilogb, LLVM_ABI friend IEEEFloat scalbn`
  - Grep patterns: ilogb.*IEEEFloat, scalbn.*IEEEFloat, frexp.*IEEEFloat
- **[llvm]** SlowDynamicAPInt friend functions changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend SlowDynamicAPInt ceilDiv, floorDiv, gcd`
  - New: `LLVM_ABI friend SlowDynamicAPInt ceilDiv, floorDiv, gcd`
  - Grep patterns: ceilDiv.*SlowDynamicAPInt, floorDiv.*SlowDynamicAPInt, gcd.*SlowDynamicAPInt
- **[llvm]** RuntimeLibcalls.def moved to generated RuntimeLibcalls.inc via TableGen
  - Old: `#include "llvm/IR/RuntimeLibcalls.def" with HANDLE_LIBCALL macros`
  - New: `#include "llvm/IR/RuntimeLibcalls.inc" generated from RuntimeLibcalls.td`
  - Grep patterns: RuntimeLibcalls.def, HANDLE_LIBCALL, RuntimeLibcalls.inc
- **[llvm]** RuntimeLibcalls.h API refactored from name-based to impl-based
  - Old: `setLibcallName(RTLIB::Libcall, const char*), getLibcallNames()`
  - New: `setLibcallImpl(RTLIB::Libcall, RTLIB::LibcallImpl), getLibcallImpls()`
  - Grep patterns: setLibcallName, getLibcallNames, LibcallImpl
- **[llvm]** DIBuilder createMemberType signature changed to remove SizeInBits parameter
  - Old: `createMemberType(DIScope*, StringRef, DIFile*, unsigned, uint64_t SizeInBits, uint32_t AlignInBits, ...)`
  - New: `createMemberType(DIScope*, StringRef, DIFile*, unsigned, DINode::DIFlags, DIType*, DINodeArray)`
  - Grep patterns: createMemberType, SizeInBits.*AlignInBits
- **[llvm]** DIBuilder createStructType signature changed to add NumExtraInhabitants parameter
  - Old: `createStructType(..., StringRef UniqueIdentifier = "", DIType* Specification = nullptr)`
  - New: `createStructType(..., StringRef UniqueIdentifier = "", DIType* Specification = nullptr, uint32_t NumExtraInhabitants = 0)`
  - Grep patterns: createStructType, NumExtraInhabitants
- **[llvm]** DIBuilder createMethod signature changed to add UseKeyInstructions parameter
  - Old: `createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, ...)`
  - New: `createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, ..., bool UseKeyInstructions = false)`
  - Grep patterns: createMethod, UseKeyInstructions
- **[llvm]** DIBasicType refactored to store SizeInBits as Metadata instead of uint64_t
  - Old: `DIBasicType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)`
  - New: `DIBasicType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata`
  - Grep patterns: DIBasicType.*SizeInBits, getSizeInBits.*DIBasicType
- **[llvm]** DIFixedPointType refactored to store SizeInBits as Metadata
  - Old: `DIFixedPointType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, ...)`
  - New: `DIFixedPointType(Context, Tag, uint32_t AlignInBits, ...) with getRawSizeInBits() returning Metadata`
  - Grep patterns: DIFixedPointType.*SizeInBits, getImpl.*DIFixedPointType
- **[llvm]** DIStringType refactored to store SizeInBits as Metadata
  - Old: `DIStringType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)`
  - New: `DIStringType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata`
  - Grep patterns: DIStringType.*SizeInBits, getRawSizeInBits.*DIStringType
- **[llvm]** DIDerivedType refactored to store SizeInBits and OffsetInBits as Metadata
  - Old: `DIDerivedType(Context, Tag, Line, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)`
  - New: `DIDerivedType(Context, Tag, Line, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata`
  - Grep patterns: DIDerivedType.*SizeInBits, DIDerivedType.*OffsetInBits, getRawSizeInBits.*DIDerivedType
- **[llvm]** DICompositeType refactored to store SizeInBits and OffsetInBits as Metadata
  - Old: `DICompositeType(Context, Tag, Line, RuntimeLang, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)`
  - New: `DICompositeType(Context, Tag, Line, RuntimeLang, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata`
  - Grep patterns: DICompositeType.*SizeInBits, DICompositeType.*OffsetInBits, getRawSizeInBits.*DICompositeType
- **[llvm]** Function.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend void BasicBlock::removeFromParent()`
  - New: `LLVM_ABI friend void BasicBlock::removeFromParent()`
  - Grep patterns: removeFromParent.*LLVM_ABI
- **[llvm]** ConvertUTF.h functions marked with LLVM_ABI
  - Old: `bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - New: `LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - Grep patterns: IsSingleCodeUnitUTF8Codepoint, IsSingleCodeUnitUTF16Codepoint, IsSingleCodeUnitUTF32Codepoint
- **[llvm]** Error.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend Error errorCodeToError(std::error_code)`
  - New: `LLVM_ABI friend Error errorCodeToError(std::error_code)`
  - Grep patterns: errorCodeToError.*LLVM_ABI
- **[llvm]** FileSystem.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool equivalent(file_status, file_status)`
  - New: `LLVM_ABI friend bool equivalent(file_status, file_status)`
  - Grep patterns: equivalent.*file_status.*LLVM_ABI
- **[llvm]** JSON.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool operator==(const Value&, const Value&)`
  - New: `LLVM_ABI friend bool operator==(const Value&, const Value&)`
  - Grep patterns: operator==.*Value.*LLVM_ABI, Path::report.*LLVM_ABI
- **[llvm]** KnownFPClass.h methods marked with LLVM_ABI
  - Old: `bool isKnownNeverLogicalZero(DenormalMode Mode) const`
  - New: `LLVM_ABI bool isKnownNeverLogicalZero(DenormalMode Mode) const`
  - Grep patterns: isKnownNeverLogicalZero, isKnownNeverLogicalNegZero, isKnownNeverLogicalPosZero, propagateDenormal, propagateCanonicalizingSrc
- **[llvm]** MathExtras.h template functions made constexpr
  - Old: `template<typename T> T maskTrailingOnes(unsigned N)`
  - New: `template<typename T> constexpr T maskTrailingOnes(unsigned N)`
  - Grep patterns: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, maxUIntN, minIntN, maxIntN, isUIntN, isIntN
- **[llvm]** Path.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend const_iterator begin(StringRef, Style)`
  - New: `LLVM_ABI friend const_iterator begin(StringRef, Style)`
  - Grep patterns: begin.*StringRef.*LLVM_ABI, end.*StringRef.*LLVM_ABI, rbegin.*StringRef.*LLVM_ABI, rend.*StringRef.*LLVM_ABI
- **[llvm]** ProgramStack.h functions marked with LLVM_ABI
  - Old: `unsigned getDefaultStackSize(), void runOnNewStack(unsigned, function_ref<void()>)`
  - New: `LLVM_ABI unsigned getDefaultStackSize(), LLVM_ABI void runOnNewStack(unsigned, function_ref<void()>)`
  - Grep patterns: getDefaultStackSize, runOnNewStack
- **[llvm]** TextEncoding.h static methods marked with LLVM_ABI
  - Old: `static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)`
  - New: `LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)`
  - Grep patterns: TextEncodingConverter.*create
- **[llvm]** Timer.h friend declaration changed from implicit to LLVM_ABI
  - Old: `friend void PrintStatisticsJSON(raw_ostream&)`
  - New: `LLVM_ABI friend void PrintStatisticsJSON(raw_ostream&)`
  - Grep patterns: PrintStatisticsJSON.*LLVM_ABI
- **[llvm]** Compiler.h LLVM_ABI macros simplified to always use visibility attribute
  - Old: `Multiple conditional definitions of LLVM_ABI, LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT`
  - New: `Unified definitions using __attribute__((visibility("default")))`
  - Grep patterns: LLVM_ABI, LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT, LLVM_ENABLE_PLUGINS
- **[mlir]** Linalg block builder callback signature changed to include emitError parameter
  - Old: `void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>)`
  - New: `void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)`
  - Grep patterns: ImplicitLocOpBuilder.*Block.*NamedAttribute, emitError.*InFlightDiagnostic
- **[mlir]** Affine replaceAllMemRefUsesWith signature changed to use userFilterFn callback
  - Old: `replaceAllMemRefUsesWith(..., Operation* domOpFilter, Operation* postDomOpFilter, ...)`
  - New: `replaceAllMemRefUsesWith(..., llvm::function_ref<bool(Operation*)> userFilterFn, ...)`
  - Grep patterns: replaceAllMemRefUsesWith, userFilterFn, domOpFilter, postDomOpFilter
- **[mlir]** Arith ConstantOp and ConstantFloatOp build methods reordered type parameter
  - Old: `build(OpBuilder&, OperationState&, int64_t value, Type type)`
  - New: `build(OpBuilder&, OperationState&, Type type, int64_t value)`
  - Grep patterns: ConstantOp::build, ConstantFloatOp::build
- **[mlir]** ArmNeon pattern function renamed from SMML to NeonI8MM
  - Old: `populateLowerContractionToSMMLAPatternPatterns`
  - New: `populateLowerContractionToNeonI8MMPatternPatterns`
  - Grep patterns: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
- **[mlir]** Linalg vectorize function signature changed to return VectorizationResult
  - Old: `LogicalResult vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)`
  - New: `FailureOr<VectorizationResult> vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)`
  - Grep patterns: vectorize.*RewriterBase, VectorizationResult, replacements
- **[mlir]** Linalg WinogradConv2D patterns API changed
  - Old: `populateWinogradConv2DPatterns(RewritePatternSet&, int64_t m, int64_t r, ...)`
  - New: `populateWinogradConv2DPatterns(RewritePatternSet&, enum WinogradConv2DFmr, ...)`
  - Grep patterns: populateWinogradConv2DPatterns, WinogradConv2DFmr
- **[mlir]** SCF TileUsingInterface added reductionDims and changed tileAndFuseConsumerOfSlice
  - Old: `tileAndFuseConsumerOfSlice(RewriterBase&, Operation* candidateSliceOp, ...)`
  - New: `tileAndFuseConsumerOfSlices(RewriterBase&, ArrayRef<Operation*> candidateSlices, ...) with reductionDims support`
  - Grep patterns: tileAndFuseConsumerOfSlice, tileAndFuseConsumerOfSlices, reductionDims, setReductionDims
- **[mlir]** Tensor replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
  - Old: `replaceInsertSliceWithTiledConsumer(OpBuilder&, tensor::InsertSliceOp, ...)`
  - New: `replaceInsertSlicesWithTiledConsumer(OpBuilder&, ArrayRef<tensor::InsertSliceOp>, ArrayRef<OpOperand*>, ...)`
  - Grep patterns: replaceInsertSliceWithTiledConsumer, replaceInsertSlicesWithTiledConsumer
- **[mlir]** XeGPU ops changed attribute syntax from {} to <>
  - Old: `xegpu.load %1, %0 {l1_hint = ..., l2_hint = ..., l3_hint = ...}`
  - New: `xegpu.load %1, %0 <{l1_hint = ..., l2_hint = ..., l3_hint = ...}>`
  - Grep patterns: xegpu.load.*{, xegpu.store.*{, l1_hint, l2_hint, l3_hint
- **[mlir]** XeGPU removed transpose attribute from load/store ops
  - Old: `OptionalAttr<UnitAttr>: $transpose in xegpu.load and xegpu.store`
  - New: `transpose attribute removed from operation definitions`
  - Grep patterns: xegpu.load.*transpose, xegpu.store.*transpose, OptionalAttr.*transpose
- **[mlir]** XeGPU moved targetinfo constants from Utils to IR/XeGPUTargetInfo.h
  - Old: `namespace xegpu::targetinfo in mlir/Dialect/XeGPU/Utils/XeGPUUtils.h`
  - New: `namespace xegpu::targetinfo in mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h`
  - Grep patterns: XeGPUTargetInfo.h, XeGPUUtils.h, targetinfo
- **[mlir]** Matchers.h changed fold operands from std::nullopt to empty ArrayRef
  - Old: `op->fold(/*operands=*/std::nullopt, foldedOp)`
  - New: `op->fold(/*operands=*/{}, foldedOp)`
  - Grep patterns: fold.*std::nullopt, fold.*operands
- **[mlir]** OpDefinition.h dump method marked with LLVM_DUMP_METHOD
  - Old: `void dump() const { llvm::errs() << *this << "\n"; }`
  - New: `LLVM_DUMP_METHOD void dump() const { llvm::errs() << *this << "\n"; }`
  - Grep patterns: dump.*LLVM_DUMP_METHOD
- **[mlir]** TilingInterface getIterationDomainTileFromOperandTile changed to getIterationDomainTileFromOperandTiles
  - Old: `getIterationDomainTileFromOperandTile(ArrayRef<OpFoldResult> offsets, ArrayRef<OpFoldResult> sizes)`
  - New: `getIterationDomainTileFromOperandTiles(ArrayRef<unsigned> operandNumbers, ArrayRef<SmallVector<OpFoldResult>> allOffsets, ArrayRef<SmallVector<OpFoldResult>> allSizes)`
  - Grep patterns: getIterationDomainTileFromOperandTile, getIterationDomainTileFromOperandTiles, operandNumbers, allOffsets, allSizes
- **[mlir]** TilingInterface getIterationDomainTileFromOperandTile signature changed to support multiple operands
  - Old: `getIterationDomainTileFromOperandTile(ArrayRef<OpFoldResult> offsets, ArrayRef<OpFoldResult> sizes, ArrayRef<int> reductionDim)`
  - New: `getIterationDomainTileFromOperandTiles(ArrayRef<unsigned> operandNumbers, ArrayRef<SmallVector<OpFoldResult>> allOffsets, ArrayRef<SmallVector<OpFoldResult>> allSizes, ArrayRef<int> reductionDims)`
  - Grep patterns: getIterationDomainTileFromOperandTile, reductionDim, reductionDims
- **[mlir]** TilingInterface getPartialReductionIterationDomain changed to use SetVector<unsigned> for reductionDims
  - Old: `getPartialReductionIterationDomain(ArrayRef<int> reductionDim)`
  - New: `getPartialReductionIterationDomain(const SetVector<unsigned>& reductionDims)`
  - Grep patterns: getPartialReductionIterationDomain, reductionDim, reductionDims, SetVector
- **[mlir]** TilingInterface getPartialReductionResults changed to use SetVector<unsigned> and splitReductionIvs
  - Old: `getPartialReductionResults(ArrayRef<int> reductionDims)`
  - New: `getPartialReductionResults(const SetVector<unsigned>& reductionDims, ArrayRef<OpFoldResult> splitReductionIvs)`
  - Grep patterns: getPartialReductionResults, splitReductionIvs
- **[mlir]** TilingInterface getMergeOperandsAndResults changed to use SetVector<unsigned> and splitReductionIvs
  - Old: `getMergeOperandsAndResults(ArrayRef<int> reductionDims, SmallVector<OpFoldResult>& resultSizes)`
  - New: `getMergeOperandsAndResults(const SetVector<unsigned>& reductionDims, ArrayRef<OpFoldResult> splitReductionIvs, SmallVector<OpFoldResult>& resultSizes)`
  - Grep patterns: getMergeOperandsAndResults, splitReductionIvs
- **[mlir]** StaticValueUtils.h decomposeMixedValues changed parameter from SmallVectorImpl to ArrayRef
  - Old: `decomposeMixedValues(const SmallVectorImpl<OpFoldResult>&)`
  - New: `decomposeMixedValues(ArrayRef<OpFoldResult>)`
  - Grep patterns: decomposeMixedValues, SmallVectorImpl, ArrayRef
- **[cmake]** GetClangResourceDir.cmake changed to use cmake_path instead of string concatenation
  - Old: `set(ret_dir bin/${CLANG_RESOURCE_DIR})`
  - New: `set(ret_dir bin) followed by cmake_path(APPEND ret_dir ${CLANG_RESOURCE_DIR})`
  - Grep patterns: GetClangResourceDir.cmake, cmake_path, CLANG_RESOURCE_DIR

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ABI_FRIEND macro replaced with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND
NEW_API: LLVM_ABI
GREP_PATTERNS: LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructors refactored with std::nullopt support
OLD_API: ArrayRef(const std::vector<T>&), ArrayRef(const SmallVectorTemplateCommon<T>&)
NEW_API: ArrayRef(std::nullopt_t), ArrayRef with SFINAE on .data()
GREP_PATTERNS: ArrayRef.*std::vector, ArrayRef.*SmallVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend int ilogb, LLVM_ABI_FRIEND friend IEEEFloat scalbn
NEW_API: LLVM_ABI friend int ilogb, LLVM_ABI friend IEEEFloat scalbn
GREP_PATTERNS: ilogb.*IEEEFloat, scalbn.*IEEEFloat, frexp.*IEEEFloat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SlowDynamicAPInt friend functions changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend SlowDynamicAPInt ceilDiv, floorDiv, gcd
NEW_API: LLVM_ABI friend SlowDynamicAPInt ceilDiv, floorDiv, gcd
GREP_PATTERNS: ceilDiv.*SlowDynamicAPInt, floorDiv.*SlowDynamicAPInt, gcd.*SlowDynamicAPInt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def moved to generated RuntimeLibcalls.inc via TableGen
OLD_API: #include "llvm/IR/RuntimeLibcalls.def" with HANDLE_LIBCALL macros
NEW_API: #include "llvm/IR/RuntimeLibcalls.inc" generated from RuntimeLibcalls.td
GREP_PATTERNS: RuntimeLibcalls.def, HANDLE_LIBCALL, RuntimeLibcalls.inc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.h API refactored from name-based to impl-based
OLD_API: setLibcallName(RTLIB::Libcall, const char*), getLibcallNames()
NEW_API: setLibcallImpl(RTLIB::Libcall, RTLIB::LibcallImpl), getLibcallImpls()
GREP_PATTERNS: setLibcallName, getLibcallNames, LibcallImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMemberType signature changed to remove SizeInBits parameter
OLD_API: createMemberType(DIScope*, StringRef, DIFile*, unsigned, uint64_t SizeInBits, uint32_t AlignInBits, ...)
NEW_API: createMemberType(DIScope*, StringRef, DIFile*, unsigned, DINode::DIFlags, DIType*, DINodeArray)
GREP_PATTERNS: createMemberType, SizeInBits.*AlignInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createStructType signature changed to add NumExtraInhabitants parameter
OLD_API: createStructType(..., StringRef UniqueIdentifier = "", DIType* Specification = nullptr)
NEW_API: createStructType(..., StringRef UniqueIdentifier = "", DIType* Specification = nullptr, uint32_t NumExtraInhabitants = 0)
GREP_PATTERNS: createStructType, NumExtraInhabitants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMethod signature changed to add UseKeyInstructions parameter
OLD_API: createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, ...)
NEW_API: createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, ..., bool UseKeyInstructions = false)
GREP_PATTERNS: createMethod, UseKeyInstructions
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType refactored to store SizeInBits as Metadata instead of uint64_t
OLD_API: DIBasicType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)
NEW_API: DIBasicType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata
GREP_PATTERNS: DIBasicType.*SizeInBits, getSizeInBits.*DIBasicType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIFixedPointType refactored to store SizeInBits as Metadata
OLD_API: DIFixedPointType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, ...)
NEW_API: DIFixedPointType(Context, Tag, uint32_t AlignInBits, ...) with getRawSizeInBits() returning Metadata
GREP_PATTERNS: DIFixedPointType.*SizeInBits, getImpl.*DIFixedPointType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIStringType refactored to store SizeInBits as Metadata
OLD_API: DIStringType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)
NEW_API: DIStringType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata
GREP_PATTERNS: DIStringType.*SizeInBits, getRawSizeInBits.*DIStringType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIDerivedType refactored to store SizeInBits and OffsetInBits as Metadata
OLD_API: DIDerivedType(Context, Tag, Line, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)
NEW_API: DIDerivedType(Context, Tag, Line, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata
GREP_PATTERNS: DIDerivedType.*SizeInBits, DIDerivedType.*OffsetInBits, getRawSizeInBits.*DIDerivedType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType refactored to store SizeInBits and OffsetInBits as Metadata
OLD_API: DICompositeType(Context, Tag, Line, RuntimeLang, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)
NEW_API: DICompositeType(Context, Tag, Line, RuntimeLang, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata
GREP_PATTERNS: DICompositeType.*SizeInBits, DICompositeType.*OffsetInBits, getRawSizeInBits.*DICompositeType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DISubprogram added UseKeyInstructions parameter
OLD_API: DISubprogram(..., StringRef TargetFuncName = "")
NEW_API: DISubprogram(..., StringRef TargetFuncName = "", bool UseKeyInstructions = false)
GREP_PATTERNS: DISubprogram.*TargetFuncName, UseKeyInstructions.*DISubprogram
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Function.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend void BasicBlock::removeFromParent()
NEW_API: LLVM_ABI friend void BasicBlock::removeFromParent()
GREP_PATTERNS: removeFromParent.*LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils.h added MDProfLabels struct with metadata label constants
OLD_API: No MDProfLabels struct
NEW_API: struct MDProfLabels with BranchWeights, ValueProfile, FunctionEntryCount, etc.
GREP_PATTERNS: MDProfLabels, BranchWeights.*const char
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConvertUTF.h functions marked with LLVM_ABI
OLD_API: bool IsSingleCodeUnitUTF8Codepoint(unsigned)
NEW_API: LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)
GREP_PATTERNS: IsSingleCodeUnitUTF8Codepoint, IsSingleCodeUnitUTF16Codepoint, IsSingleCodeUnitUTF32Codepoint
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend Error errorCodeToError(std::error_code)
NEW_API: LLVM_ABI friend Error errorCodeToError(std::error_code)
GREP_PATTERNS: errorCodeToError.*LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool equivalent(file_status, file_status)
NEW_API: LLVM_ABI friend bool equivalent(file_status, file_status)
GREP_PATTERNS: equivalent.*file_status.*LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool operator==(const Value&, const Value&)
NEW_API: LLVM_ABI friend bool operator==(const Value&, const Value&)
GREP_PATTERNS: operator==.*Value.*LLVM_ABI, Path::report.*LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownFPClass.h methods marked with LLVM_ABI
OLD_API: bool isKnownNeverLogicalZero(DenormalMode Mode) const
NEW_API: LLVM_ABI bool isKnownNeverLogicalZero(DenormalMode Mode) const
GREP_PATTERNS: isKnownNeverLogicalZero, isKnownNeverLogicalNegZero, isKnownNeverLogicalPosZero, propagateDenormal, propagateCanonicalizingSrc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras.h template functions made constexpr
OLD_API: template<typename T> T maskTrailingOnes(unsigned N)
NEW_API: template<typename T> constexpr T maskTrailingOnes(unsigned N)
GREP_PATTERNS: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, maxUIntN, minIntN, maxIntN, isUIntN, isIntN
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Path.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend const_iterator begin(StringRef, Style)
NEW_API: LLVM_ABI friend const_iterator begin(StringRef, Style)
GREP_PATTERNS: begin.*StringRef.*LLVM_ABI, end.*StringRef.*LLVM_ABI, rbegin.*StringRef.*LLVM_ABI, rend.*StringRef.*LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProgramStack.h functions marked with LLVM_ABI
OLD_API: unsigned getDefaultStackSize(), void runOnNewStack(unsigned, function_ref<void()>)
NEW_API: LLVM_ABI unsigned getDefaultStackSize(), LLVM_ABI void runOnNewStack(unsigned, function_ref<void()>)
GREP_PATTERNS: getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TextEncoding.h static methods marked with LLVM_ABI
OLD_API: static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)
NEW_API: LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)
GREP_PATTERNS: TextEncodingConverter.*create
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Timer.h friend declaration changed from implicit to LLVM_ABI
OLD_API: friend void PrintStatisticsJSON(raw_ostream&)
NEW_API: LLVM_ABI friend void PrintStatisticsJSON(raw_ostream&)
GREP_PATTERNS: PrintStatisticsJSON.*LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h LLVM_ABI macros simplified to always use visibility attribute
OLD_API: Multiple conditional definitions of LLVM_ABI, LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT
NEW_API: Unified definitions using __attribute__((visibility("default")))
GREP_PATTERNS: LLVM_ABI, LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT, LLVM_ENABLE_PLUGINS
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: WalkResult moved from IR/Visitors.h to new Support/WalkResult.h
OLD_API: #include "mlir/IR/Visitors.h" for WalkResult
NEW_API: #include "mlir/Support/WalkResult.h" for WalkResult
GREP_PATTERNS: WalkResult, mlir/IR/Visitors.h, mlir/Support/WalkResult.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StateStack.h added for managing operation state stacks
OLD_API: No StateStack infrastructure
NEW_API: StateStack, StateStackFrame, StateStackFrameBase, SaveStateStack classes
GREP_PATTERNS: StateStack, StateStackFrame, stackPush, stackPop, stackWalk
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg block builder callback signature changed to include emitError parameter
OLD_API: void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>)
NEW_API: void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)
GREP_PATTERNS: ImplicitLocOpBuilder.*Block.*NamedAttribute, emitError.*InFlightDiagnostic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine replaceAllMemRefUsesWith signature changed to use userFilterFn callback
OLD_API: replaceAllMemRefUsesWith(..., Operation* domOpFilter, Operation* postDomOpFilter, ...)
NEW_API: replaceAllMemRefUsesWith(..., llvm::function_ref<bool(Operation*)> userFilterFn, ...)
GREP_PATTERNS: replaceAllMemRefUsesWith, userFilterFn, domOpFilter, postDomOpFilter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantOp and ConstantFloatOp build methods reordered type parameter
OLD_API: build(OpBuilder&, OperationState&, int64_t value, Type type)
NEW_API: build(OpBuilder&, OperationState&, Type type, int64_t value)
GREP_PATTERNS: ConstantOp::build, ConstantFloatOp::build
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon pattern function renamed from SMML to NeonI8MM
OLD_API: populateLowerContractionToSMMLAPatternPatterns
NEW_API: populateLowerContractionToNeonI8MMPatternPatterns
GREP_PATTERNS: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect added class operation support
OLD_API: No emitc.class operation
NEW_API: emitc.class, emitc.field, emitc.getfield operations with Block support
GREP_PATTERNS: emitc.class, emitc.field, emitc.getfield, ClassOp, FieldOp, GetFieldOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC WrapFuncInClassPass added
OLD_API: No wrap-emitc-func-in-class pass
NEW_API: WrapFuncInClassPass with populateFuncPatterns
GREP_PATTERNS: WrapFuncInClassPass, wrap-emitc-func-in-class, populateFuncPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect added Utils.h with replaceFuncWithNewOrder and replaceCallOpWithNewOrder
OLD_API: No func::Utils.h
NEW_API: func::replaceFuncWithNewOrder, func::replaceCallOpWithNewOrder in mlir/Dialect/Func/Utils/Utils.h
GREP_PATTERNS: replaceFuncWithNewOrder, replaceCallOpWithNewOrder, mlir/Dialect/Func/Utils/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVM ops added membermask optional argument
OLD_API: No membermask argument in NVVM ops
NEW_API: Optional<I32>:$membermask in NVVM operation definitions
GREP_PATTERNS: membermask, NVVM, Optional<I32>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg added IndexingMapOpInterface
OLD_API: No IndexingMapOpInterface
NEW_API: IndexingMapOpInterface in mlir/Interfaces/IndexingMapOpInterface.h and .td
GREP_PATTERNS: IndexingMapOpInterface, getIndexingMaps, getIndexingMapsArray
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg vectorize function signature changed to return VectorizationResult
OLD_API: LogicalResult vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)
NEW_API: FailureOr<VectorizationResult> vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)
GREP_PATTERNS: vectorize.*RewriterBase, VectorizationResult, replacements
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg WinogradConv2D patterns API changed
OLD_API: populateWinogradConv2DPatterns(RewritePatternSet&, int64_t m, int64_t r, ...)
NEW_API: populateWinogradConv2DPatterns(RewritePatternSet&, enum WinogradConv2DFmr, ...)
GREP_PATTERNS: populateWinogradConv2DPatterns, WinogradConv2DFmr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC ops added build methods and addAsyncOnly, addWaitOnly methods
OLD_API: No build methods for OpenACC ops with specific signatures
NEW_API: build methods with accVarType, accVar parameters and addAsyncOnly, addWaitOnly, addAsyncOperand, addWaitOperands methods
GREP_PATTERNS: addAsyncOnly, addWaitOnly, addAsyncOperand, addWaitOperands, isCacheReadonly
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface added reductionDims and changed tileAndFuseConsumerOfSlice
OLD_API: tileAndFuseConsumerOfSlice(RewriterBase&, Operation* candidateSliceOp, ...)
NEW_API: tileAndFuseConsumerOfSlices(RewriterBase&, ArrayRef<Operation*> candidateSlices, ...) with reductionDims support
GREP_PATTERNS: tileAndFuseConsumerOfSlice, tileAndFuseConsumerOfSlices, reductionDims, setReductionDims
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
OLD_API: replaceInsertSliceWithTiledConsumer(OpBuilder&, tensor::InsertSliceOp, ...)
NEW_API: replaceInsertSlicesWithTiledConsumer(OpBuilder&, ArrayRef<tensor::InsertSliceOp>, ArrayRef<OpOperand*>, ...)
GREP_PATTERNS: replaceInsertSliceWithTiledConsumer, replaceInsertSlicesWithTiledConsumer
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect added IndexingMapOpInterface
OLD_API: No IndexingMapOpInterface in Vector ops
NEW_API: Vector ops now include IndexingMapOpInterface with getIndexingMaps
GREP_PATTERNS: Vector.*IndexingMapOpInterface, getIndexingMaps.*Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU ops changed attribute syntax from {} to <>
OLD_API: xegpu.load %1, %0 {l1_hint = ..., l2_hint = ..., l3_hint = ...}
NEW_API: xegpu.load %1, %0 <{l1_hint = ..., l2_hint = ..., l3_hint = ...}>
GREP_PATTERNS: xegpu.load.*{, xegpu.store.*{, l1_hint, l2_hint, l3_hint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU removed transpose attribute from load/store ops
OLD_API: OptionalAttr<UnitAttr>: $transpose in xegpu.load and xegpu.store
NEW_API: transpose attribute removed from operation definitions
GREP_PATTERNS: xegpu.load.*transpose, xegpu.store.*transpose, OptionalAttr.*transpose
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU added XeGPUTargetInfo.h with target-specific constants
OLD_API: No XeGPUTargetInfo.h
NEW_API: mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h with subgroupSize, packedSizeInBits constants
GREP_PATTERNS: XeGPUTargetInfo, subgroupSize, packedSizeInBitsForDefault, packedSizeInBitsForDpasB
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU moved targetinfo constants from Utils to IR/XeGPUTargetInfo.h
OLD_API: namespace xegpu::targetinfo in mlir/Dialect/XeGPU/Utils/XeGPUUtils.h
NEW_API: namespace xegpu::targetinfo in mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h
GREP_PATTERNS: XeGPUTargetInfo.h, XeGPUUtils.h, targetinfo
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Matchers.h changed fold operands from std::nullopt to empty ArrayRef
OLD_API: op->fold(/*operands=*/std::nullopt, foldedOp)
NEW_API: op->fold(/*operands=*/{}, foldedOp)
GREP_PATTERNS: fold.*std::nullopt, fold.*operands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpDefinition.h dump method marked with LLVM_DUMP_METHOD
OLD_API: void dump() const { llvm::errs() << *this << "\n"; }
NEW_API: LLVM_DUMP_METHOD void dump() const { llvm::errs() << *this << "\n"; }
GREP_PATTERNS: dump.*LLVM_DUMP_METHOD
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Properties.td added ConstantProp class
OLD_API: No ConstantProp class
NEW_API: class ConstantProp<Property prop, string val> in mlir/IR/Properties.td
GREP_PATTERNS: ConstantProp, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface added ReductionTilingStrategy enum
OLD_API: No ReductionTilingStrategy in TilingInterface
NEW_API: enum class ReductionTilingStrategy in mlir/Interfaces/TilingInterface.h
GREP_PATTERNS: ReductionTilingStrategy, TilingInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getIterationDomainTileFromOperandTile changed to getIterationDomainTileFromOperandTiles
OLD_API: getIterationDomainTileFromOperandTile(ArrayRef<OpFoldResult> offsets, ArrayRef<OpFoldResult> sizes)
NEW_API: getIterationDomainTileFromOperandTiles(ArrayRef<unsigned> operandNumbers, ArrayRef<SmallVector<OpFoldResult>> allOffsets, ArrayRef<SmallVector<OpFoldResult>> allSizes)
GREP_PATTERNS: getIterationDomainTileFromOperandTile, getIterationDomainTileFromOperandTiles, operandNumbers, allOffsets, allSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getIterationDomainTileFromOperandTile signature changed to support multiple operands
OLD_API: getIterationDomainTileFromOperandTile(ArrayRef<OpFoldResult> offsets, ArrayRef<OpFoldResult> sizes, ArrayRef<int> reductionDim)
NEW_API: getIterationDomainTileFromOperandTiles(ArrayRef<unsigned> operandNumbers, ArrayRef<SmallVector<OpFoldResult>> allOffsets, ArrayRef<SmallVector<OpFoldResult>> allSizes, ArrayRef<int> reductionDims)
GREP_PATTERNS: getIterationDomainTileFromOperandTile, reductionDim, reductionDims
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getPartialReductionIterationDomain changed to use SetVector<unsigned> for reductionDims
OLD_API: getPartialReductionIterationDomain(ArrayRef<int> reductionDim)
NEW_API: getPartialReductionIterationDomain(const SetVector<unsigned>& reductionDims)
GREP_PATTERNS: getPartialReductionIterationDomain, reductionDim, reductionDims, SetVector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getPartialReductionResults changed to use SetVector<unsigned> and splitReductionIvs
OLD_API: getPartialReductionResults(ArrayRef<int> reductionDims)
NEW_API: getPartialReductionResults(const SetVector<unsigned>& reductionDims, ArrayRef<OpFoldResult> splitReductionIvs)
GREP_PATTERNS: getPartialReductionResults, splitReductionIvs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface getMergeOperandsAndResults changed to use SetVector<unsigned> and splitReductionIvs
OLD_API: getMergeOperandsAndResults(ArrayRef<int> reductionDims, SmallVector<OpFoldResult>& resultSizes)
NEW_API: getMergeOperandsAndResults(const SetVector<unsigned>& reductionDims, ArrayRef<OpFoldResult> splitReductionIvs, SmallVector<OpFoldResult>& resultSizes)
GREP_PATTERNS: getMergeOperandsAndResults, splitReductionIvs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ReshapeOpsUtils.h added Arith dialect include
OLD_API: No #include "mlir/Dialect/Arith/IR/Arith.h"
NEW_API: #include "mlir/Dialect/Arith/IR/Arith.h" added to ReshapeOpsUtils.h
GREP_PATTERNS: ReshapeOpsUtils.h, Arith.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StaticValueUtils.h decomposeMixedValues changed parameter from SmallVectorImpl to ArrayRef
OLD_API: decomposeMixedValues(const SmallVectorImpl<OpFoldResult>&)
NEW_API: decomposeMixedValues(ArrayRef<OpFoldResult>)
GREP_PATTERNS: decomposeMixedValues, SmallVectorImpl, ArrayRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern.h added getPtrType method
OLD_API: No getPtrType method
NEW_API: Type getPtrType(unsigned addressSpace = 0) const
GREP_PATTERNS: getPtrType, LLVMCommon.*Pattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine SimplifyAffineMinMaxPass added
OLD_API: No affine-simplify-min-max pass
NEW_API: SimplifyAffineMinMaxPass with affine-simplify-min-max pass name
GREP_PATTERNS: SimplifyAffineMinMaxPass, affine-simplify-min-max
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: GetClangResourceDir.cmake changed to use cmake_path instead of string concatenation
OLD_API: set(ret_dir bin/${CLANG_RESOURCE_DIR})
NEW_API: set(ret_dir bin) followed by cmake_path(APPEND ret_dir ${CLANG_RESOURCE_DIR})
GREP_PATTERNS: GetClangResourceDir.cmake, cmake_path, CLANG_RESOURCE_DIR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added TransposeLoadOp
OLD_API: No amdgpu.transpose_load operation
NEW_API: AMDGPU_TransposeLoadOp with ds_read_tr instruction wrapper
GREP_PATTERNS: amdgpu.transpose_load, TransposeLoadOp, ds_read_tr
---