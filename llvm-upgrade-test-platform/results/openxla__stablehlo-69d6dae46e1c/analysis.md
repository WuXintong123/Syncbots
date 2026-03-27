# LLVM Changelog Analysis
**From:** 7a3356951053
**To:** f8cb7987c64d

## Breaking Changes

- **[llvm]** LLVM_ABI_FRIEND macro removed, replaced with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND`
  - New: `LLVM_ABI`
  - Grep patterns: LLVM_ABI_FRIEND
- **[llvm]** APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend int ilogb`
  - New: `LLVM_ABI friend int ilogb`
  - Grep patterns: scalbn
- **[llvm]** ArrayRef constructors refactored with std::nullopt support
  - Old: `ArrayRef(const std::vector<T>&), ArrayRef(const SmallVectorTemplateCommon<T>&)`
  - New: `ArrayRef(std::nullopt_t), template-based constructors with SFINAE`
  - Grep patterns: ArrayRef, std::nullopt_t, MutableArrayRef
- **[llvm]** RuntimeLibcalls.def moved to generated RuntimeLibcalls.inc via TableGen
  - Old: `llvm/IR/RuntimeLibcalls.def with HANDLE_LIBCALL macros`
  - New: `llvm/IR/RuntimeLibcalls.td and generated RuntimeLibcalls.inc`
  - Grep patterns: RuntimeLibcalls.def, RuntimeLibcalls.inc, HANDLE_LIBCALL
- **[llvm]** DIBuilder createMemberType signature changed with Annotations parameter
  - Old: `createMemberType(DIScope*, StringRef, DIFile*, unsigned, DIType*)`
  - New: `createMemberType(DIScope*, StringRef, DIFile*, unsigned, DINode::DIFlags, DIType*, DINodeArray Annotations)`
  - Grep patterns: createMemberType, createBitFieldMemberType
- **[llvm]** DIBuilder createStructType signature changed with NumExtraInhabitants parameter
  - Old: `createStructType(DIScope*, StringRef, DIFile*, unsigned, DIType*, DINodeArray, unsigned, DIType*, StringRef)`
  - New: `createStructType(DIScope*, StringRef, DIFile*, unsigned, DIType*, DINodeArray, unsigned, DIType*, StringRef, DIType*, uint32_t)`
  - Grep patterns: createStructType, NumExtraInhabitants
- **[llvm]** DIBuilder createMethod signature changed with UseKeyInstructions parameter
  - Old: `createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, unsigned, int, DIType*)`
  - New: `createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, unsigned, int, DIType*, DITypeArray, bool UseKeyInstructions)`
  - Grep patterns: createMethod, UseKeyInstructions
- **[llvm]** DIBasicType refactored to store SizeInBits as Metadata instead of uint64_t
  - Old: `DIBasicType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)`
  - New: `DIBasicType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata`
  - Grep patterns: DIBasicType, SizeInBits, getRawSizeInBits
- **[llvm]** DIFixedPointType refactored to store SizeInBits as Metadata
  - Old: `DIFixedPointType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, ...)`
  - New: `DIFixedPointType(Context, Tag, uint32_t AlignInBits, ...) with getRawSizeInBits() returning Metadata`
  - Grep patterns: DIFixedPointType, SizeInBits, getRawSizeInBits
- **[llvm]** DIStringType refactored to store SizeInBits as Metadata
  - Old: `DIStringType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)`
  - New: `DIStringType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata`
  - Grep patterns: DIStringType, SizeInBits, getRawSizeInBits
- **[llvm]** DIDerivedType refactored to store SizeInBits and OffsetInBits as Metadata
  - Old: `DIDerivedType(Context, Tag, Line, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)`
  - New: `DIDerivedType(Context, Tag, Line, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata`
  - Grep patterns: DIDerivedType, SizeInBits, OffsetInBits, getRawSizeInBits, getRawOffsetInBits
- **[llvm]** DICompositeType refactored to store SizeInBits and OffsetInBits as Metadata
  - Old: `DICompositeType(Context, Tag, Line, RuntimeLang, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)`
  - New: `DICompositeType(Context, Tag, Line, RuntimeLang, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata`
  - Grep patterns: DICompositeType, SizeInBits, OffsetInBits, getRawSizeInBits, getRawOffsetInBits
- **[llvm]** DISubprogram refactored with UseKeyInstructions parameter
  - Old: `DISubprogram(..., StringRef TargetFuncName = "")`
  - New: `DISubprogram(..., StringRef TargetFuncName = "", bool UseKeyInstructions = false)`
  - Grep patterns: DISubprogram, UseKeyInstructions, getKeyInstructionsEnabled
- **[llvm]** Function.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend void BasicBlock::removeFromParent()`
  - New: `LLVM_ABI friend void BasicBlock::removeFromParent()`
  - Grep patterns: removeFromParent, LLVM_ABI_FRIEND
- **[llvm]** Compiler.h LLVM_ABI macros simplified, LLVM_ABI_FRIEND removed
  - Old: `LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with conditional definitions`
  - New: `LLVM_ABI, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT all map to __attribute__((visibility("default")))`
  - Grep patterns: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT
- **[llvm]** ConvertUTF.h functions marked with LLVM_ABI
  - Old: `bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - New: `LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - Grep patterns: IsSingleCodeUnitUTF8Codepoint, IsSingleCodeUnitUTF16Codepoint, IsSingleCodeUnitUTF32Codepoint
- **[llvm]** Error.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend Error errorCodeToError`
  - New: `LLVM_ABI friend Error errorCodeToError`
  - Grep patterns: errorCodeToError, LLVM_ABI_FRIEND
- **[llvm]** FileSystem.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool equivalent`
  - New: `LLVM_ABI friend bool equivalent`
  - Grep patterns: equivalent, LLVM_ABI_FRIEND
- **[llvm]** JSON.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool operator==, LLVM_ABI_FRIEND friend void Path::report`
  - New: `LLVM_ABI friend bool operator==, LLVM_ABI friend void Path::report`
  - Grep patterns: operator==, Path::report, LLVM_ABI_FRIEND
- **[llvm]** KnownFPClass.h methods marked with LLVM_ABI
  - Old: `bool isKnownNeverLogicalZero, void propagateDenormal`
  - New: `LLVM_ABI bool isKnownNeverLogicalZero, LLVM_ABI void propagateDenormal`
  - Grep patterns: isKnownNeverLogicalZero, propagateDenormal, propagateCanonicalizingSrc
- **[llvm]** MathExtras.h template functions marked constexpr
  - Old: `template <typename T> T maskTrailingOnes, template <typename T> T reverseBits`
  - New: `template <typename T> constexpr T maskTrailingOnes, template <typename T> constexpr T reverseBits`
  - Grep patterns: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, maxUIntN, minIntN, maxIntN, isUIntN, isIntN
- **[llvm]** Path.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend const_iterator begin, LLVM_ABI_FRIEND friend reverse_iterator rbegin`
  - New: `LLVM_ABI friend const_iterator begin, LLVM_ABI friend reverse_iterator rbegin`
  - Grep patterns: rbegin, LLVM_ABI_FRIEND
- **[llvm]** ProgramStack.h functions marked with LLVM_ABI
  - Old: `unsigned getDefaultStackSize(), void runOnNewStack`
  - New: `LLVM_ABI unsigned getDefaultStackSize(), LLVM_ABI void runOnNewStack`
  - Grep patterns: getDefaultStackSize, runOnNewStack
- **[llvm]** TextEncoding.h static methods marked with LLVM_ABI
  - Old: `static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)`
  - New: `LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)`
  - Grep patterns: TextEncodingConverter
- **[llvm]** Timer.h friend declaration changed from implicit to LLVM_ABI
  - Old: `friend void PrintStatisticsJSON`
  - New: `LLVM_ABI friend void PrintStatisticsJSON`
  - Grep patterns: PrintStatisticsJSON, LLVM_ABI_FRIEND
- **[mlir]** Affine Utils replaceAffineParallelWithNewYieldedValues signature changed
  - Old: `replaceAffineParallelWithNewYieldedValues(..., Operation *domOpFilter, Operation *postDomOpFilter, ...)`
  - New: `replaceAffineParallelWithNewYieldedValues(..., llvm::function_ref<bool(Operation *)> userFilterFn, ...)`
  - Grep patterns: replaceAffineParallelWithNewYieldedValues, userFilterFn, domOpFilter, postDomOpFilter
- **[mlir]** Arith ConstantOp build signature changed parameter order
  - Old: `build(OpBuilder&, OperationState&, int64_t value, Type type), build(OpBuilder&, OperationState&, const APFloat&, FloatType)`
  - New: `build(OpBuilder&, OperationState&, Type type, int64_t value), build(OpBuilder&, OperationState&, FloatType type, const APFloat&)`
  - Grep patterns: ConstantOp::build, int64_t value, APFloat
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
  - Old: `populateLowerContractionToSMMLAPatternPatterns`
  - New: `populateLowerContractionToNeonI8MMPatternPatterns`
  - Grep patterns: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
- **[mlir]** Linalg LinalgBase.td builder callback signature changed
  - Old: `void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>)`
  - New: `void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)`
  - Grep patterns: ImplicitLocOpBuilder, InFlightDiagnostic, emitError
- **[mlir]** Linalg LinalgStructuredOps.td builder callbacks now include emitError parameter
  - Old: `Block&, ArrayRef<NamedAttribute>)>`
  - New: `Block&, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)>`
  - Grep patterns: emitError, InFlightDiagnostic
- **[mlir]** Linalg Transforms vectorize return type changed to FailureOr<VectorizationResult>
  - Old: `LogicalResult vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)`
  - New: `FailureOr<VectorizationResult> vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)`
  - Grep patterns: vectorize, VectorizationResult, replacements
- **[mlir]** Linalg Transforms populateWinogradConv2DPatterns signature changed
  - Old: `populateWinogradConv2DPatterns(RewritePatternSet&, int64_t m, int64_t n, int64_t r)`
  - New: `populateWinogradConv2DPatterns(RewritePatternSet&, WinogradConv2DFmr)`
  - Grep patterns: populateWinogradConv2DPatterns, WinogradConv2DFmr
- **[mlir]** SCF TileUsingInterface.h refactored with ReductionTilingStrategy and setReductionDims
  - Old: `enum class ReductionTilingStrategy, no setReductionDims`
  - New: `ReductionTilingStrategy moved to TilingInterface, SCFTilingOptions::setReductionDims added`
  - Grep patterns: ReductionTilingStrategy, setReductionDims, reductionDims
- **[mlir]** SCF TileUsingInterface tileAndFuseConsumerOfSlice renamed to tileAndFuseConsumerOfSlices
  - Old: `tileAndFuseConsumerOfSlice(RewriterBase&, Operation*, MutableArrayRef<LoopLikeOpInterface>)`
  - New: `tileAndFuseConsumerOfSlices(RewriterBase&, ArrayRef<Operation*>, MutableArrayRef<LoopLikeOpInterface>)`
  - Grep patterns: tileAndFuseConsumerOfSlice, tileAndFuseConsumerOfSlices, candidateSlices
- **[mlir]** Tensor Transforms replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
  - Old: `replaceInsertSliceWithTiledConsumer(OpBuilder&, tensor::InsertSliceOp, ...)`
  - New: `replaceInsertSlicesWithTiledConsumer(OpBuilder&, ArrayRef<tensor::InsertSliceOp>, ArrayRef<OpOperand*>)`
  - Grep patterns: replaceInsertSliceWithTiledConsumer, replaceInsertSlicesWithTiledConsumer
- **[mlir]** Utils StaticValueUtils.h decomposeMixedValues parameter changed to ArrayRef
  - Old: `decomposeMixedValues(const SmallVectorImpl<OpFoldResult>&)`
  - New: `decomposeMixedValues(ArrayRef<OpFoldResult>)`
  - Grep patterns: decomposeMixedValues
- **[mlir]** XeGPU IR attribute syntax changed from braces to angle brackets
  - Old: `xegpu.load %1, %0 {l1_hint = ..., l2_hint = ..., l3_hint = ...}`
  - New: `xegpu.load %1, %0 <{l1_hint = ..., l2_hint = ..., l3_hint = ...}>`
  - Grep patterns: xegpu.load, xegpu.store, l1_hint, l2_hint, l3_hint
- **[mlir]** XeGPU IR removed transpose attribute from load/store operations
  - Old: `OptionalAttr<UnitAttr>: $transpose`
  - New: `No transpose attribute`
  - Grep patterns: transpose, OptionalAttr<UnitAttr>
- **[mlir]** XeGPU Utils moved targetinfo constants to XeGPUTargetInfo.h
  - Old: `namespace xegpu::targetinfo with constexpr constants in Utils.h`
  - New: `Constants moved to mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h`
  - Grep patterns: targetinfo, subgroupSize, packedSizeInBitsForDefault
- **[mlir]** IR Matchers.h changed std::nullopt to empty braces in fold call
  - Old: `op->fold(/*operands=*/std::nullopt, foldedOp)`
  - New: `op->fold(/*operands=*/{}, foldedOp)`
  - Grep patterns: std::nullopt
- **[mlir]** IR OpDefinition.h dump method marked with LLVM_DUMP_METHOD
  - Old: `void dump() const { llvm::errs() << *this << "\n"; }`
  - New: `LLVM_DUMP_METHOD void dump() const { llvm::errs() << *this << "\n"; }`
  - Grep patterns: LLVM_DUMP_METHOD
- **[mlir]** IR Visitors.h WalkResult moved to separate WalkResult.h header
  - Old: `class WalkResult defined in Visitors.h`
  - New: `class WalkResult in mlir/Support/WalkResult.h, Visitors.h includes it`
  - Grep patterns: WalkResult, mlir/Support/WalkResult.h
- **[mlir]** Interfaces TilingInterface getIterationDomainTileFromOperandTile renamed to getIterationDomainTileFromOperandTiles
  - Old: `getIterationDomainTileFromOperandTile with single offsets/sizes`
  - New: `getIterationDomainTileFromOperandTiles with operandNumbers and allOffsets/allSizes arrays`
  - Grep patterns: getIterationDomainTileFromOperandTile, getIterationDomainTileFromOperandTiles, operandNumbers
- **[mlir]** Interfaces TilingInterface tileReductionUsingScf signature changed
  - Old: `tileReductionUsingScf with ArrayRef<OpFoldResult> sizes and ArrayRef<int> reductionDim`
  - New: `tileReductionUsingScf with ArrayRef<OpFoldResult> tileSizes and SetVector<unsigned> reductionDims`
  - Grep patterns: tileReductionUsingScf, tileSizes, reductionDims, SetVector
- **[cmake]** GetClangResourceDir.cmake refactored to use cmake_path
  - Old: `set(ret_dir bin/${CLANG_RESOURCE_DIR})`
  - New: `set(ret_dir bin), cmake_path(APPEND ret_dir ${CLANG_RESOURCE_DIR})`
  - Grep patterns: GetClangResourceDir.cmake, cmake_path, APPEND

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ABI_FRIEND macro removed, replaced with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND
NEW_API: LLVM_ABI
GREP_PATTERNS: LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend int ilogb
NEW_API: LLVM_ABI friend int ilogb
GREP_PATTERNS: ilogb, scalbn, frexp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructors refactored with std::nullopt support
OLD_API: ArrayRef(const std::vector<T>&), ArrayRef(const SmallVectorTemplateCommon<T>&)
NEW_API: ArrayRef(std::nullopt_t), template-based constructors with SFINAE
GREP_PATTERNS: ArrayRef, std::nullopt_t, MutableArrayRef
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def moved to generated RuntimeLibcalls.inc via TableGen
OLD_API: llvm/IR/RuntimeLibcalls.def with HANDLE_LIBCALL macros
NEW_API: llvm/IR/RuntimeLibcalls.td and generated RuntimeLibcalls.inc
GREP_PATTERNS: RuntimeLibcalls.def, RuntimeLibcalls.inc, HANDLE_LIBCALL
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RTLIB namespace refactored with LibcallImpl enum and new API
OLD_API: RTLIB::Libcall enum, setLibcallName, getLibcallNames
NEW_API: RTLIB::LibcallImpl enum, setLibcallImpl, getLibcallImpls
GREP_PATTERNS: setLibcallName, getLibcallNames, LibcallImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMemberType signature changed with Annotations parameter
OLD_API: createMemberType(DIScope*, StringRef, DIFile*, unsigned, DIType*)
NEW_API: createMemberType(DIScope*, StringRef, DIFile*, unsigned, DINode::DIFlags, DIType*, DINodeArray Annotations)
GREP_PATTERNS: createMemberType, createBitFieldMemberType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createStructType signature changed with NumExtraInhabitants parameter
OLD_API: createStructType(DIScope*, StringRef, DIFile*, unsigned, DIType*, DINodeArray, unsigned, DIType*, StringRef)
NEW_API: createStructType(DIScope*, StringRef, DIFile*, unsigned, DIType*, DINodeArray, unsigned, DIType*, StringRef, DIType*, uint32_t)
GREP_PATTERNS: createStructType, NumExtraInhabitants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMethod signature changed with UseKeyInstructions parameter
OLD_API: createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, unsigned, int, DIType*)
NEW_API: createMethod(DIScope*, StringRef, StringRef, DIFile*, unsigned, DISubroutineType*, unsigned, int, DIType*, DITypeArray, bool UseKeyInstructions)
GREP_PATTERNS: createMethod, UseKeyInstructions
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType refactored to store SizeInBits as Metadata instead of uint64_t
OLD_API: DIBasicType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)
NEW_API: DIBasicType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata
GREP_PATTERNS: DIBasicType, SizeInBits, getRawSizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIFixedPointType refactored to store SizeInBits as Metadata
OLD_API: DIFixedPointType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, ...)
NEW_API: DIFixedPointType(Context, Tag, uint32_t AlignInBits, ...) with getRawSizeInBits() returning Metadata
GREP_PATTERNS: DIFixedPointType, SizeInBits, getRawSizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIStringType refactored to store SizeInBits as Metadata
OLD_API: DIStringType(Context, Tag, uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)
NEW_API: DIStringType(Context, Tag, uint32_t AlignInBits, unsigned Encoding) with getRawSizeInBits() returning Metadata
GREP_PATTERNS: DIStringType, SizeInBits, getRawSizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIDerivedType refactored to store SizeInBits and OffsetInBits as Metadata
OLD_API: DIDerivedType(Context, Tag, Line, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)
NEW_API: DIDerivedType(Context, Tag, Line, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata
GREP_PATTERNS: DIDerivedType, SizeInBits, OffsetInBits, getRawSizeInBits, getRawOffsetInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType refactored to store SizeInBits and OffsetInBits as Metadata
OLD_API: DICompositeType(Context, Tag, Line, RuntimeLang, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits, ...)
NEW_API: DICompositeType(Context, Tag, Line, RuntimeLang, uint32_t AlignInBits, ...) with getRawSizeInBits() and getRawOffsetInBits() returning Metadata
GREP_PATTERNS: DICompositeType, SizeInBits, OffsetInBits, getRawSizeInBits, getRawOffsetInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DISubprogram refactored with UseKeyInstructions parameter
OLD_API: DISubprogram(..., StringRef TargetFuncName = "")
NEW_API: DISubprogram(..., StringRef TargetFuncName = "", bool UseKeyInstructions = false)
GREP_PATTERNS: DISubprogram, UseKeyInstructions, getKeyInstructionsEnabled
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Function.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend void BasicBlock::removeFromParent()
NEW_API: LLVM_ABI friend void BasicBlock::removeFromParent()
GREP_PATTERNS: removeFromParent, LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils.h added MDProfLabels struct with metadata label constants
OLD_API: No MDProfLabels struct
NEW_API: struct MDProfLabels with BranchWeights, ValueProfile, FunctionEntryCount, etc.
GREP_PATTERNS: MDProfLabels, BranchWeights, ValueProfile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h LLVM_ABI macros simplified, LLVM_ABI_FRIEND removed
OLD_API: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with conditional definitions
NEW_API: LLVM_ABI, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT all map to __attribute__((visibility("default")))
GREP_PATTERNS: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT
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
OLD_API: LLVM_ABI_FRIEND friend Error errorCodeToError
NEW_API: LLVM_ABI friend Error errorCodeToError
GREP_PATTERNS: errorCodeToError, LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem.h friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool equivalent
NEW_API: LLVM_ABI friend bool equivalent
GREP_PATTERNS: equivalent, LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool operator==, LLVM_ABI_FRIEND friend void Path::report
NEW_API: LLVM_ABI friend bool operator==, LLVM_ABI friend void Path::report
GREP_PATTERNS: operator==, Path::report, LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownFPClass.h methods marked with LLVM_ABI
OLD_API: bool isKnownNeverLogicalZero, void propagateDenormal
NEW_API: LLVM_ABI bool isKnownNeverLogicalZero, LLVM_ABI void propagateDenormal
GREP_PATTERNS: isKnownNeverLogicalZero, propagateDenormal, propagateCanonicalizingSrc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras.h template functions marked constexpr
OLD_API: template <typename T> T maskTrailingOnes, template <typename T> T reverseBits
NEW_API: template <typename T> constexpr T maskTrailingOnes, template <typename T> constexpr T reverseBits
GREP_PATTERNS: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, maxUIntN, minIntN, maxIntN, isUIntN, isIntN
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Path.h friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend const_iterator begin, LLVM_ABI_FRIEND friend reverse_iterator rbegin
NEW_API: LLVM_ABI friend const_iterator begin, LLVM_ABI friend reverse_iterator rbegin
GREP_PATTERNS: begin, end, rbegin, rend, LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProgramStack.h functions marked with LLVM_ABI
OLD_API: unsigned getDefaultStackSize(), void runOnNewStack
NEW_API: LLVM_ABI unsigned getDefaultStackSize(), LLVM_ABI void runOnNewStack
GREP_PATTERNS: getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TextEncoding.h static methods marked with LLVM_ABI
OLD_API: static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)
NEW_API: LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding, TextEncoding)
GREP_PATTERNS: TextEncodingConverter, create
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Timer.h friend declaration changed from implicit to LLVM_ABI
OLD_API: friend void PrintStatisticsJSON
NEW_API: LLVM_ABI friend void PrintStatisticsJSON
GREP_PATTERNS: PrintStatisticsJSON, LLVM_ABI_FRIEND
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern.h added getPtrType method
OLD_API: No getPtrType method
NEW_API: Type getPtrType(unsigned addressSpace = 0) const
GREP_PATTERNS: getPtrType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine SimplifyAffineMinMaxPass added to Passes.td
OLD_API: No SimplifyAffineMinMaxPass
NEW_API: def SimplifyAffineMinMaxPass : InterfacePass<"affine-simplify-min-max", "FunctionOpInterface">
GREP_PATTERNS: SimplifyAffineMinMaxPass, affine-simplify-min-max
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Utils replaceAffineParallelWithNewYieldedValues signature changed
OLD_API: replaceAffineParallelWithNewYieldedValues(..., Operation *domOpFilter, Operation *postDomOpFilter, ...)
NEW_API: replaceAffineParallelWithNewYieldedValues(..., llvm::function_ref<bool(Operation *)> userFilterFn, ...)
GREP_PATTERNS: replaceAffineParallelWithNewYieldedValues, userFilterFn, domOpFilter, postDomOpFilter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantOp build signature changed parameter order
OLD_API: build(OpBuilder&, OperationState&, int64_t value, Type type), build(OpBuilder&, OperationState&, const APFloat&, FloatType)
NEW_API: build(OpBuilder&, OperationState&, Type type, int64_t value), build(OpBuilder&, OperationState&, FloatType type, const APFloat&)
GREP_PATTERNS: ConstantOp::build, int64_t value, APFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
OLD_API: populateLowerContractionToSMMLAPatternPatterns
NEW_API: populateLowerContractionToNeonI8MMPatternPatterns
GREP_PATTERNS: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC IR added ClassOp and FieldOp operations
OLD_API: No ClassOp, no FieldOp
NEW_API: emitc.class, emitc.field, emitc.getfield operations
GREP_PATTERNS: emitc.class, emitc.field, emitc.getfield, ClassOp, FieldOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC Transforms added WrapFuncInClassPass
OLD_API: No WrapFuncInClassPass
NEW_API: def WrapFuncInClassPass : Pass<"wrap-emitc-func-in-class">
GREP_PATTERNS: WrapFuncInClassPass, wrap-emitc-func-in-class
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC Transforms added populateFuncPatterns
OLD_API: No populateFuncPatterns
NEW_API: void populateFuncPatterns(RewritePatternSet&, StringRef namedAttribute)
GREP_PATTERNS: populateFuncPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func Utils new header with replaceFuncWithNewOrder and replaceCallOpWithNewOrder
OLD_API: No mlir/Dialect/Func/Utils/Utils.h
NEW_API: mlir/Dialect/Func/Utils/Utils.h with replaceFuncWithNewOrder and replaceCallOpWithNewOrder
GREP_PATTERNS: replaceFuncWithNewOrder, replaceCallOpWithNewOrder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVM membermask parameter added to operation
OLD_API: No membermask parameter
NEW_API: let arguments = (ins Optional<I32>:$membermask)
GREP_PATTERNS: membermask
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg IR added Diagnostics.h include and STLFunctionalExtras.h
OLD_API: No explicit Diagnostics.h include
NEW_API: #include "mlir/IR/Diagnostics.h", #include "llvm/ADT/STLFunctionalExtras.h"
GREP_PATTERNS: Diagnostics.h, STLFunctionalExtras.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgBase.td builder callback signature changed
OLD_API: void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>)
NEW_API: void(ImplicitLocOpBuilder&, Block&, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)
GREP_PATTERNS: ImplicitLocOpBuilder, InFlightDiagnostic, emitError
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgInterfaces added IndexingMapOpInterface include
OLD_API: No IndexingMapOpInterface include
NEW_API: #include "mlir/Interfaces/IndexingMapOpInterface.h"
GREP_PATTERNS: IndexingMapOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgStructuredOps.td builder callbacks now include emitError parameter
OLD_API: Block&, ArrayRef<NamedAttribute>)>
NEW_API: Block&, ArrayRef<NamedAttribute>, function_ref<InFlightDiagnostic()>)>
GREP_PATTERNS: emitError, InFlightDiagnostic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms vectorize return type changed to FailureOr<VectorizationResult>
OLD_API: LogicalResult vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)
NEW_API: FailureOr<VectorizationResult> vectorize(RewriterBase&, Operation*, ArrayRef<int64_t>, ...)
GREP_PATTERNS: vectorize, VectorizationResult, replacements
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms populateWinogradConv2DPatterns signature changed
OLD_API: populateWinogradConv2DPatterns(RewritePatternSet&, int64_t m, int64_t n, int64_t r)
NEW_API: populateWinogradConv2DPatterns(RewritePatternSet&, WinogradConv2DFmr)
GREP_PATTERNS: populateWinogradConv2DPatterns, WinogradConv2DFmr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td added build methods and addAsyncOnly, addWaitOnly methods
OLD_API: No build methods for accVar, no addAsyncOnly, addWaitOnly
NEW_API: build methods with accVar, addAsyncOnly, addAsyncOperand, addWaitOnly, addWaitOperands
GREP_PATTERNS: addAsyncOnly, addAsyncOperand, addWaitOnly, addWaitOperands, isCacheReadonly
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface.h refactored with ReductionTilingStrategy and setReductionDims
OLD_API: enum class ReductionTilingStrategy, no setReductionDims
NEW_API: ReductionTilingStrategy moved to TilingInterface, SCFTilingOptions::setReductionDims added
GREP_PATTERNS: ReductionTilingStrategy, setReductionDims, reductionDims
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface tileAndFuseConsumerOfSlice renamed to tileAndFuseConsumerOfSlices
OLD_API: tileAndFuseConsumerOfSlice(RewriterBase&, Operation*, MutableArrayRef<LoopLikeOpInterface>)
NEW_API: tileAndFuseConsumerOfSlices(RewriterBase&, ArrayRef<Operation*>, MutableArrayRef<LoopLikeOpInterface>)
GREP_PATTERNS: tileAndFuseConsumerOfSlice, tileAndFuseConsumerOfSlices, candidateSlices
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor Transforms replaceInsertSliceWithTiledConsumer renamed to replaceInsertSlicesWithTiledConsumer
OLD_API: replaceInsertSliceWithTiledConsumer(OpBuilder&, tensor::InsertSliceOp, ...)
NEW_API: replaceInsertSlicesWithTiledConsumer(OpBuilder&, ArrayRef<tensor::InsertSliceOp>, ArrayRef<OpOperand*>)
GREP_PATTERNS: replaceInsertSliceWithTiledConsumer, replaceInsertSlicesWithTiledConsumer
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Utils ReshapeOpsUtils.h added Arith.h include
OLD_API: No Arith.h include
NEW_API: #include "mlir/Dialect/Arith/IR/Arith.h"
GREP_PATTERNS: ReshapeOpsUtils.h, Arith.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Utils StaticValueUtils.h decomposeMixedValues parameter changed to ArrayRef
OLD_API: decomposeMixedValues(const SmallVectorImpl<OpFoldResult>&)
NEW_API: decomposeMixedValues(ArrayRef<OpFoldResult>)
GREP_PATTERNS: decomposeMixedValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector IR added IndexingMapOpInterface include
OLD_API: No IndexingMapOpInterface include
NEW_API: #include "mlir/Interfaces/IndexingMapOpInterface.h"
GREP_PATTERNS: IndexingMapOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU IR attribute syntax changed from braces to angle brackets
OLD_API: xegpu.load %1, %0 {l1_hint = ..., l2_hint = ..., l3_hint = ...}
NEW_API: xegpu.load %1, %0 <{l1_hint = ..., l2_hint = ..., l3_hint = ...}>
GREP_PATTERNS: xegpu.load, xegpu.store, l1_hint, l2_hint, l3_hint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU IR removed transpose attribute from load/store operations
OLD_API: OptionalAttr<UnitAttr>: $transpose
NEW_API: No transpose attribute
GREP_PATTERNS: transpose, OptionalAttr<UnitAttr>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU TargetInfo new header with target constants
OLD_API: No mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h
NEW_API: mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h with subgroupSize, packedSizeInBitsForDefault, etc.
GREP_PATTERNS: XeGPUTargetInfo.h, subgroupSize, packedSizeInBitsForDefault
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU Utils moved targetinfo constants to XeGPUTargetInfo.h
OLD_API: namespace xegpu::targetinfo with constexpr constants in Utils.h
NEW_API: Constants moved to mlir/Dialect/XeGPU/IR/XeGPUTargetInfo.h
GREP_PATTERNS: targetinfo, subgroupSize, packedSizeInBitsForDefault
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Matchers.h changed std::nullopt to empty braces in fold call
OLD_API: op->fold(/*operands=*/std::nullopt, foldedOp)
NEW_API: op->fold(/*operands=*/{}, foldedOp)
GREP_PATTERNS: fold, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpDefinition.h dump method marked with LLVM_DUMP_METHOD
OLD_API: void dump() const { llvm::errs() << *this << "\n"; }
NEW_API: LLVM_DUMP_METHOD void dump() const { llvm::errs() << *this << "\n"; }
GREP_PATTERNS: LLVM_DUMP_METHOD, dump
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Properties.td added ConstantProp class
OLD_API: No ConstantProp class
NEW_API: class ConstantProp<Property prop, string val>
GREP_PATTERNS: ConstantProp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Visitors.h WalkResult moved to separate WalkResult.h header
OLD_API: class WalkResult defined in Visitors.h
NEW_API: class WalkResult in mlir/Support/WalkResult.h, Visitors.h includes it
GREP_PATTERNS: WalkResult, mlir/Support/WalkResult.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces added IndexingMapOpInterface
OLD_API: No IndexingMapOpInterface
NEW_API: mlir/Interfaces/IndexingMapOpInterface.h and IndexingMapOpInterface.td
GREP_PATTERNS: IndexingMapOpInterface, getIndexingMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces TilingInterface added ReductionTilingStrategy enum
OLD_API: ReductionTilingStrategy in SCF TileUsingInterface.h
NEW_API: ReductionTilingStrategy moved to TilingInterface.h
GREP_PATTERNS: ReductionTilingStrategy
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces TilingInterface getIterationDomainTileFromOperandTile renamed to getIterationDomainTileFromOperandTiles
OLD_API: getIterationDomainTileFromOperandTile with single offsets/sizes
NEW_API: getIterationDomainTileFromOperandTiles with operandNumbers and allOffsets/allSizes arrays
GREP_PATTERNS: getIterationDomainTileFromOperandTile, getIterationDomainTileFromOperandTiles, operandNumbers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces TilingInterface tileReductionUsingScf signature changed
OLD_API: tileReductionUsingScf with ArrayRef<OpFoldResult> sizes and ArrayRef<int> reductionDim
NEW_API: tileReductionUsingScf with ArrayRef<OpFoldResult> tileSizes and SetVector<unsigned> reductionDims
GREP_PATTERNS: tileReductionUsingScf, tileSizes, reductionDims, SetVector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Support added StateStack.h header
OLD_API: No StateStack.h
NEW_API: mlir/Support/StateStack.h with StateStackFrame, StateStack, SaveStateStack
GREP_PATTERNS: StateStack, StateStackFrame, stackPush, stackPop, stackWalk
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Support added WalkResult.h header
OLD_API: WalkResult defined in IR/Visitors.h
NEW_API: mlir/Support/WalkResult.h with WalkResult class
GREP_PATTERNS: WalkResult, mlir/Support/WalkResult.h
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: GetClangResourceDir.cmake refactored to use cmake_path
OLD_API: set(ret_dir bin/${CLANG_RESOURCE_DIR})
NEW_API: set(ret_dir bin), cmake_path(APPEND ret_dir ${CLANG_RESOURCE_DIR})
GREP_PATTERNS: GetClangResourceDir.cmake, cmake_path, APPEND
---