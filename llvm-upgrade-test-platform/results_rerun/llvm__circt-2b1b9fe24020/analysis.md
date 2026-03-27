# LLVM Changelog Analysis
**From:** 945ce1aa3d29
**To:** ace1c838ca91

## Breaking Changes

- **[llvm]** LLVM_ABI_FRIEND macro removed, replaced with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND`
  - New: `LLVM_ABI`
  - Grep patterns: LLVM_ABI_FRIEND
- **[llvm]** ArrayRef constructors refactored with SFINAE constraints
  - Old: `ArrayRef(const SmallVectorTemplateCommon<U *, DummyT> &Vec)`
  - New: `ArrayRef with decltype SFINAE constraint`
  - Grep patterns: ArrayRef constructor, SmallVectorTemplateCommon
- **[llvm]** RuntimeLibcalls refactored from .def to .td/.inc
  - Old: `HANDLE_LIBCALL macro in RuntimeLibcalls.def`
  - New: `RuntimeLibcalls.td with tablegen generation to RuntimeLibcalls.inc`
  - Grep patterns: RuntimeLibcalls.def, HANDLE_LIBCALL, RuntimeLibcalls.inc
- **[llvm]** TargetLowering libcall API refactored to use LibcallImpl
  - Old: `setLibcallName, getLibcallNames, setLibcallCallingConv`
  - New: `setLibcallImpl, getLibcallImpl, setLibcallImplCallingConv`
  - Grep patterns: setLibcallName, getLibcallNames, LibcallImpl
- **[llvm]** DIBuilder createMemberType signature changed
  - Old: `createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, bool AlwaysPreserve = false)`
  - New: `createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, DINode::DIFlags Flags, DIType *Ty, DINodeArray Annotations = nullptr)`
  - Grep patterns: createMemberType
- **[llvm]** DIBuilder createStructType signature changed
  - Old: `createStructType with SizeInBits parameter`
  - New: `createStructType with uint32_t NumExtraInhabitants parameter`
  - Grep patterns: createStructType
- **[llvm]** DIBuilder createSubprogram signature changed
  - Old: `createSubprogram(unsigned LineNo, bool AlwaysPreserve = false)`
  - New: `createSubprogram(unsigned LineNo, unsigned Column, bool IsArtificial, bool AlwaysPreserve = false, bool UseKeyInstructions = false)`
  - Grep patterns: createSubprogram
- **[llvm]** DIBuilder createMethod signature changed
  - Old: `createMethod(DIScope *Scope, StringRef Name, StringRef LinkageName, DIFile *File, unsigned LineNo, DISubroutineType *Ty, unsigned VTableIndex = 0, int ThisAdjustment = 0, DIType *VTableHolder = nullptr)`
  - New: `createMethod with bool UseKeyInstructions parameter and DITypeArray ThrownTypes`
  - Grep patterns: createMethod
- **[llvm]** DIType storage refactored to use Metadata for SizeInBits and OffsetInBits
  - Old: `DIType with uint64_t SizeInBits, uint64_t OffsetInBits`
  - New: `DIType with Metadata *SizeInBits, Metadata *OffsetInBits`
  - Grep patterns: getSizeInBits, getOffsetInBits, getRawSizeInBits, getRawOffsetInBits
- **[llvm]** DIBasicType constructor signature changed
  - Old: `DIBasicType(LLVMContext &C, DIBasicTypeKind, Storage, Tag, 0, SizeInBits, AlignInBits, 0, Flags)`
  - New: `DIBasicType(LLVMContext &C, DIBasicTypeKind, Storage, Tag, 0, AlignInBits, NumExtraInhabitants, Flags)`
  - Grep patterns: DIBasicType constructor
- **[llvm]** DIFixedPointType constructor signature changed
  - Old: `DIFixedPointType with uint64_t SizeInBits parameter`
  - New: `DIFixedPointType with Metadata *SizeInBits parameter`
  - Grep patterns: DIFixedPointType constructor
- **[llvm]** DIStringType constructor signature changed
  - Old: `DIStringType with uint64_t SizeInBits`
  - New: `DIStringType with Metadata *SizeInBits`
  - Grep patterns: DIStringType constructor
- **[llvm]** DIDerivedType constructor signature changed
  - Old: `DIDerivedType(unsigned Tag, unsigned Line, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits)`
  - New: `DIDerivedType(unsigned Tag, unsigned Line, uint32_t AlignInBits, uint64_t OffsetInBits, DIFlags Flags)`
  - Grep patterns: DIDerivedType constructor
- **[llvm]** DICompositeType constructor signature changed
  - Old: `DICompositeType with uint64_t SizeInBits parameter`
  - New: `DICompositeType with Metadata *SizeInBits parameter`
  - Grep patterns: DICompositeType constructor
- **[llvm]** DILabel constructor signature changed
  - Old: `DILabel(LLVMContext &C, StorageType Storage, unsigned Line)`
  - New: `DILabel(LLVMContext &C, StorageType Storage, unsigned Line, unsigned Column, bool IsArtificial, std::optional<unsigned> CoroSuspendIdx)`
  - Grep patterns: DILabel constructor, getColumn, isArtificial
- **[llvm]** Instruction setDebugLoc calls getCopied on DebugLoc
  - Old: `setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc); }`
  - New: `setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc).getCopied(); }`
  - Grep patterns: setDebugLoc, getCopied
- **[llvm]** IRBuilder CreateOr signature changed
  - Old: `CreateOr(Value *LHS, Value *RHS, const Twine &Name = "")`
  - New: `CreateOr(Value *LHS, Value *RHS, const Twine &Name = "", bool IsDisjoint = false)`
  - Grep patterns: CreateOr, IsDisjoint
- **[llvm]** OptBisect shouldRunPass signature changed
  - Old: `virtual bool shouldRunPass(const StringRef PassName, StringRef IRDescription)`
  - New: `virtual bool shouldRunPass(StringRef PassName, StringRef IRDescription) const`
  - Grep patterns: shouldRunPass
- **[llvm]** OptBisect Disabled changed to constexpr
  - Old: `static const int Disabled = std::numeric_limits<int>::max()`
  - New: `static constexpr int Disabled = std::numeric_limits<int>::max()`
  - Grep patterns: Disabled, constexpr
- **[llvm]** OptBisect LastBisectNum changed to mutable
  - Old: `int LastBisectNum = 0`
  - New: `mutable int LastBisectNum = 0`
  - Grep patterns: LastBisectNum, mutable
- **[llvm]** ConvertUTF functions marked with LLVM_ABI
  - Old: `bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - New: `LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - Grep patterns: IsSingleCodeUnitUTF8Codepoint, IsSingleCodeUnitUTF16Codepoint, IsSingleCodeUnitUTF32Codepoint
- **[llvm]** Error errorCodeToError marked with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend Error errorCodeToError(std::error_code)`
  - New: `LLVM_ABI friend Error errorCodeToError(std::error_code)`
  - Grep patterns: errorCodeToError
- **[llvm]** FileSystem equivalent marked with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool equivalent(file_status A, file_status B)`
  - New: `LLVM_ABI friend bool equivalent(file_status A, file_status B)`
  - Grep patterns: equivalent
- **[llvm]** JSON operator== marked with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool operator==(const Value &, const Value &)`
  - New: `LLVM_ABI friend bool operator==(const Value &, const Value &)`
  - Grep patterns: JSON operator==
- **[llvm]** JSON Path::report marked with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend void Path::report(llvm::StringLiteral Message)`
  - New: `LLVM_ABI friend void Path::report(llvm::StringLiteral Message)`
  - Grep patterns: Path::report
- **[llvm]** KnownFPClass methods marked with LLVM_ABI
  - Old: `bool isKnownNeverLogicalZero(DenormalMode Mode) const`
  - New: `LLVM_ABI bool isKnownNeverLogicalZero(DenormalMode Mode) const`
  - Grep patterns: isKnownNeverLogicalZero, isKnownNeverLogicalNegZero, isKnownNeverLogicalPosZero, propagateDenormal, propagateCanonicalizingSrc
- **[llvm]** MathExtras functions made constexpr
  - Old: `template<typename T> T maskTrailingOnes(unsigned N)`
  - New: `template<typename T> constexpr T maskTrailingOnes(unsigned N)`
  - Grep patterns: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, maxUIntN, minIntN, maxIntN, isUIntN, isIntN
- **[llvm]** Path iterator friends marked with LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend const_iterator begin(StringRef path, Style style)`
  - New: `LLVM_ABI friend const_iterator begin(StringRef path, Style style)`
  - Grep patterns: Path begin, Path end, Path rbegin, Path rend
- **[llvm]** ProgramStack functions marked with LLVM_ABI
  - Old: `unsigned getDefaultStackSize()`
  - New: `LLVM_ABI unsigned getDefaultStackSize()`
  - Grep patterns: getDefaultStackSize, runOnNewStack
- **[llvm]** ScopedPrinter HexNumber and FlagEntry support enums
  - Old: `HexNumber(uint64_t Value), FlagEntry(StringRef Name, uint64_t Value)`
  - New: `HexNumber(EnumT Value) with cast, FlagEntry(StringRef Name, EnumT Value) with cast`
  - Grep patterns: HexNumber, FlagEntry
- **[llvm]** Signals header refactored with stack trace support
  - Old: `No stack trace collection in Signals.h`
  - New: `AddressSet, SymbolizedAddressMap, getStackTrace, symbolizeAddresses`
  - Grep patterns: getStackTrace, symbolizeAddresses, AddressSet, SymbolizedAddressMap
- **[llvm]** TextEncoding create methods marked with LLVM_ABI
  - Old: `static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)`
  - New: `LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)`
  - Grep patterns: TextEncodingConverter create
- **[llvm]** Timer PrintStatisticsJSON marked with LLVM_ABI
  - Old: `friend void PrintStatisticsJSON(raw_ostream &OS)`
  - New: `LLVM_ABI friend void PrintStatisticsJSON(raw_ostream &OS)`
  - Grep patterns: PrintStatisticsJSON
- **[llvm]** Compiler.h LLVM_ABI macros refactored
  - Old: `LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with conditional definitions`
  - New: `LLVM_ABI __attribute__((visibility("default"))), LLVM_TEMPLATE_ABI LLVM_ABI, LLVM_ABI_EXPORT LLVM_ABI, LLVM_ABI_FOR_TEST LLVM_ABI`
  - Grep patterns: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT, LLVM_ABI_FOR_TEST
- **[mlir]** ControlFlowToLLVM populateAssertToLLVMConversionPattern signature changed
  - Old: `void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)`
  - New: `void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: populateAssertToLLVMConversionPattern
- **[mlir]** FuncToLLVM ConvertFuncToLLVM header requires SymbolTableCollection forward declaration
  - Old: `No SymbolTableCollection forward declaration`
  - New: `class SymbolTableCollection forward declaration added`
  - Grep patterns: SymbolTableCollection
- **[mlir]** LLVMCommon PrintCallHelper signature changed
  - Old: `bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}`
  - New: `bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr`
  - Grep patterns: PrintCallHelper, runtimeFunctionName
- **[mlir]** MemRefToLLVM header requires SymbolTableCollection forward declaration
  - Old: `No SymbolTableCollection forward declaration`
  - New: `class SymbolTableCollection forward declaration added`
  - Grep patterns: MemRefToLLVM SymbolTableCollection
- **[mlir]** Conversion Passes header includes XeVMToLLVM
  - Old: `No XeVMToLLVM include`
  - New: `#include "mlir/Conversion/XeVMToLLVM/XeVMToLLVM.h"`
  - Grep patterns: XeVMToLLVM
- **[mlir]** AMDGPU Passes AmdgpuTransferReadToLoadPass renamed to AmdgpuMaskedloadToLoadPass
  - Old: `AmdgpuTransferReadToLoadPass, populateAmdgpuTransferReadToLoadPatterns`
  - New: `AmdgpuMaskedloadToLoadPass, populateAmdgpuMaskedloadToLoadPatterns`
  - Grep patterns: AmdgpuTransferReadToLoadPass, AmdgpuMaskedloadToLoadPass, populateAmdgpuTransferReadToLoadPatterns, populateAmdgpuMaskedloadToLoadPatterns
- **[mlir]** Affine IR AffineOps helper functions signature changed
  - Old: `affine::makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)`
  - New: `affine::makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)`
  - Grep patterns: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
- **[mlir]** Affine Utils replaceAllMemRefUsesWith signature changed
  - Old: `replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands = {}, Operation *domOpFilter = nullptr, Operation *postDomOpFilter = nullptr, bool allowNonDereferencingOps = false, bool replaceInDeallocOp = false)`
  - New: `replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands = {}, llvm::function_ref<bool(Operation *)> userFilterFn = nullptr, bool allowNonDereferencingOps = false, bool replaceInDeallocOp = false)`
  - Grep patterns: replaceAllMemRefUsesWith, userFilterFn
- **[mlir]** Arith IR ConstantOp build methods signature changed
  - Old: `static void build(OpBuilder &builder, OperationState &result, int64_t value, Type type)`
  - New: `static void build(OpBuilder &builder, OperationState &result, Type type, int64_t value)`
  - Grep patterns: ConstantOp build, APFloat
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
  - Old: `void populateLowerContractionToSMMLAPatternPatterns`
  - New: `void populateLowerContractionToNeonI8MMPatternPatterns`
  - Grep patterns: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
- **[mlir]** Bufferization BufferizableOpInterface FailureOr<BaseMemRefType> changed to FailureOr<BufferLikeType>
  - Old: `FailureOr<BaseMemRefType> getBufferType`
  - New: `FailureOr<BufferLikeType> getBufferType`
  - Grep patterns: getBufferType, BufferLikeType
- **[mlir]** Bufferization UnstructuredControlFlow FailureOr<BaseMemRefType> changed to FailureOr<BufferLikeType>
  - Old: `FailureOr<BaseMemRefType>`
  - New: `FailureOr<BufferLikeType>`
  - Grep patterns: UnstructuredControlFlow, BufferLikeType
- **[mlir]** GPU TransformOps blockDims parameter renamed to blockSizes
  - Old: `scf::ForallOp forallOp, ArrayRef<int64_t> blockDims`
  - New: `scf::ForallOp forallOp, ArrayRef<int64_t> blockSizes`
  - Grep patterns: blockDims, blockSizes
- **[mlir]** GPU Utils IdBuilderResult refactored with predicateOps
  - Old: `SmallVector<int64_t> availableMappingSizes, SmallVector<int64_t> activeMappingSizes, SmallVector<Value> activeIdOps`
  - New: `SmallVector<Value> predicateOps`
  - Grep patterns: predicateOps, availableMappingSizes, activeMappingSizes, activeIdOps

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
SUMMARY: ArrayRef constructors refactored with SFINAE constraints
OLD_API: ArrayRef(const SmallVectorTemplateCommon<U *, DummyT> &Vec)
NEW_API: ArrayRef with decltype SFINAE constraint
GREP_PATTERNS: ArrayRef constructor, SmallVectorTemplateCommon
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MutableArrayRef nullopt_t constructor added
OLD_API: MutableArrayRef() default constructor
NEW_API: MutableArrayRef(std::nullopt_t)
GREP_PATTERNS: MutableArrayRef, nullopt_t
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef comparison operators added
OLD_API: No operator<, operator>, operator<=, operator>=
NEW_API: inline bool operator<(ArrayRef<T> LHS, ArrayRef<T> RHS)
GREP_PATTERNS: ArrayRef operator<, ArrayRef operator>
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMapInfo specialization for std::optional added
OLD_API: No DenseMapInfo<std::optional<T>>
NEW_API: template<typename T> struct DenseMapInfo<std::optional<T>>
GREP_PATTERNS: DenseMapInfo optional
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DynamicAPInt constructor from APInt added
OLD_API: No explicit DynamicAPInt(const APInt &Val)
NEW_API: explicit DynamicAPInt(const APInt &Val)
GREP_PATTERNS: DynamicAPInt APInt constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras fill function added
OLD_API: No llvm::fill template
NEW_API: template<typename R, typename T> void fill(R &&Range, T &&Value)
GREP_PATTERNS: llvm::fill
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: type_identity added to STLForwardCompat
OLD_API: No type_identity
NEW_API: struct type_identity with using type = T
GREP_PATTERNS: type_identity
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls refactored from .def to .td/.inc
OLD_API: HANDLE_LIBCALL macro in RuntimeLibcalls.def
NEW_API: RuntimeLibcalls.td with tablegen generation to RuntimeLibcalls.inc
GREP_PATTERNS: RuntimeLibcalls.def, HANDLE_LIBCALL, RuntimeLibcalls.inc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetLowering libcall API refactored to use LibcallImpl
OLD_API: setLibcallName, getLibcallNames, setLibcallCallingConv
NEW_API: setLibcallImpl, getLibcallImpl, setLibcallImplCallingConv
GREP_PATTERNS: setLibcallName, getLibcallNames, LibcallImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMemberType signature changed
OLD_API: createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, bool AlwaysPreserve = false)
NEW_API: createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, DINode::DIFlags Flags, DIType *Ty, DINodeArray Annotations = nullptr)
GREP_PATTERNS: createMemberType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createBitFieldMemberType added
OLD_API: No createBitFieldMemberType
NEW_API: DIDerivedType *createBitFieldMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, uint64_t StorageOffsetInBits, DINode::DIFlags Flags, DIType *Ty)
GREP_PATTERNS: createBitFieldMemberType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createStructType signature changed
OLD_API: createStructType with SizeInBits parameter
NEW_API: createStructType with uint32_t NumExtraInhabitants parameter
GREP_PATTERNS: createStructType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createSubprogram signature changed
OLD_API: createSubprogram(unsigned LineNo, bool AlwaysPreserve = false)
NEW_API: createSubprogram(unsigned LineNo, unsigned Column, bool IsArtificial, bool AlwaysPreserve = false, bool UseKeyInstructions = false)
GREP_PATTERNS: createSubprogram
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMethod signature changed
OLD_API: createMethod(DIScope *Scope, StringRef Name, StringRef LinkageName, DIFile *File, unsigned LineNo, DISubroutineType *Ty, unsigned VTableIndex = 0, int ThisAdjustment = 0, DIType *VTableHolder = nullptr)
NEW_API: createMethod with bool UseKeyInstructions parameter and DITypeArray ThrownTypes
GREP_PATTERNS: createMethod
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIType storage refactored to use Metadata for SizeInBits and OffsetInBits
OLD_API: DIType with uint64_t SizeInBits, uint64_t OffsetInBits
NEW_API: DIType with Metadata *SizeInBits, Metadata *OffsetInBits
GREP_PATTERNS: getSizeInBits, getOffsetInBits, getRawSizeInBits, getRawOffsetInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType constructor signature changed
OLD_API: DIBasicType(LLVMContext &C, DIBasicTypeKind, Storage, Tag, 0, SizeInBits, AlignInBits, 0, Flags)
NEW_API: DIBasicType(LLVMContext &C, DIBasicTypeKind, Storage, Tag, 0, AlignInBits, NumExtraInhabitants, Flags)
GREP_PATTERNS: DIBasicType constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIFixedPointType constructor signature changed
OLD_API: DIFixedPointType with uint64_t SizeInBits parameter
NEW_API: DIFixedPointType with Metadata *SizeInBits parameter
GREP_PATTERNS: DIFixedPointType constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIStringType constructor signature changed
OLD_API: DIStringType with uint64_t SizeInBits
NEW_API: DIStringType with Metadata *SizeInBits
GREP_PATTERNS: DIStringType constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIDerivedType constructor signature changed
OLD_API: DIDerivedType(unsigned Tag, unsigned Line, uint64_t SizeInBits, uint32_t AlignInBits, uint64_t OffsetInBits)
NEW_API: DIDerivedType(unsigned Tag, unsigned Line, uint32_t AlignInBits, uint64_t OffsetInBits, DIFlags Flags)
GREP_PATTERNS: DIDerivedType constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType constructor signature changed
OLD_API: DICompositeType with uint64_t SizeInBits parameter
NEW_API: DICompositeType with Metadata *SizeInBits parameter
GREP_PATTERNS: DICompositeType constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DISubprogram UseKeyInstructions field added
OLD_API: DISubprogram without UseKeyInstructions
NEW_API: DISubprogram with bool UseKeyInstructions field
GREP_PATTERNS: getKeyInstructionsEnabled, UseKeyInstructions
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DILabel constructor signature changed
OLD_API: DILabel(LLVMContext &C, StorageType Storage, unsigned Line)
NEW_API: DILabel(LLVMContext &C, StorageType Storage, unsigned Line, unsigned Column, bool IsArtificial, std::optional<unsigned> CoroSuspendIdx)
GREP_PATTERNS: DILabel constructor, getColumn, isArtificial
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc DbgLocOrigin tracking added
OLD_API: DebugLoc without origin tracking
NEW_API: DebugLoc with DbgLocOrigin base class for stack trace collection
GREP_PATTERNS: DbgLocOrigin, getCopied
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction setDebugLoc calls getCopied on DebugLoc
OLD_API: setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc); }
NEW_API: setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc).getCopied(); }
GREP_PATTERNS: setDebugLoc, getCopied
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateOr signature changed
OLD_API: CreateOr(Value *LHS, Value *RHS, const Twine &Name = "")
NEW_API: CreateOr(Value *LHS, Value *RHS, const Twine &Name = "", bool IsDisjoint = false)
GREP_PATTERNS: CreateOr, IsDisjoint
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Argument hasDeadOnReturnAttr added
OLD_API: No hasDeadOnReturnAttr method
NEW_API: LLVM_ABI bool hasDeadOnReturnAttr() const
GREP_PATTERNS: hasDeadOnReturnAttr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect shouldRunPass signature changed
OLD_API: virtual bool shouldRunPass(const StringRef PassName, StringRef IRDescription)
NEW_API: virtual bool shouldRunPass(StringRef PassName, StringRef IRDescription) const
GREP_PATTERNS: shouldRunPass
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect Disabled changed to constexpr
OLD_API: static const int Disabled = std::numeric_limits<int>::max()
NEW_API: static constexpr int Disabled = std::numeric_limits<int>::max()
GREP_PATTERNS: Disabled, constexpr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect LastBisectNum changed to mutable
OLD_API: int LastBisectNum = 0
NEW_API: mutable int LastBisectNum = 0
GREP_PATTERNS: LastBisectNum, mutable
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_CastOrSelf added
OLD_API: No m_CastOrSelf matcher
NEW_API: inline match_combine_or<CastInst_match<OpTy, CastInst>, OpTy> m_CastOrSelf(const OpTy &Op)
GREP_PATTERNS: m_CastOrSelf
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils MDProfLabels struct added
OLD_API: No MDProfLabels struct
NEW_API: struct MDProfLabels with static const char* members for branch weights, value profile, etc.
GREP_PATTERNS: MDProfLabels, BranchWeights, ValueProfile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils functions added
OLD_API: No isValueProfileMD, setExplicitlyUnknownBranchWeights, etc.
NEW_API: LLVM_ABI bool isValueProfileMD, LLVM_ABI void setExplicitlyUnknownBranchWeights, etc.
GREP_PATTERNS: isValueProfileMD, setExplicitlyUnknownBranchWeights, hasExplicitlyUnknownBranchWeights
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConvertUTF functions marked with LLVM_ABI
OLD_API: bool IsSingleCodeUnitUTF8Codepoint(unsigned)
NEW_API: LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)
GREP_PATTERNS: IsSingleCodeUnitUTF8Codepoint, IsSingleCodeUnitUTF16Codepoint, IsSingleCodeUnitUTF32Codepoint
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataExtractor signed integer getters added
OLD_API: No getS8, getS16, getS32, getS64 methods
NEW_API: int8_t getS8(uint64_t *OffsetPtr, Error *Err = nullptr) const
GREP_PATTERNS: getS8, getS16, getS32, getS64
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Endian value() method added
OLD_API: operator value_type() const
NEW_API: value_type value() const with operator value_type() calling value()
GREP_PATTERNS: Endian value, operator value_type
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error errorCodeToError marked with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend Error errorCodeToError(std::error_code)
NEW_API: LLVM_ABI friend Error errorCodeToError(std::error_code)
GREP_PATTERNS: errorCodeToError
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem equivalent marked with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool equivalent(file_status A, file_status B)
NEW_API: LLVM_ABI friend bool equivalent(file_status A, file_status B)
GREP_PATTERNS: equivalent
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON operator== marked with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool operator==(const Value &, const Value &)
NEW_API: LLVM_ABI friend bool operator==(const Value &, const Value &)
GREP_PATTERNS: JSON operator==
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON Path::report marked with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend void Path::report(llvm::StringLiteral Message)
NEW_API: LLVM_ABI friend void Path::report(llvm::StringLiteral Message)
GREP_PATTERNS: Path::report
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownFPClass methods marked with LLVM_ABI
OLD_API: bool isKnownNeverLogicalZero(DenormalMode Mode) const
NEW_API: LLVM_ABI bool isKnownNeverLogicalZero(DenormalMode Mode) const
GREP_PATTERNS: isKnownNeverLogicalZero, isKnownNeverLogicalNegZero, isKnownNeverLogicalPosZero, propagateDenormal, propagateCanonicalizingSrc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras functions made constexpr
OLD_API: template<typename T> T maskTrailingOnes(unsigned N)
NEW_API: template<typename T> constexpr T maskTrailingOnes(unsigned N)
GREP_PATTERNS: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, maxUIntN, minIntN, maxIntN, isUIntN, isIntN
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Path iterator friends marked with LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend const_iterator begin(StringRef path, Style style)
NEW_API: LLVM_ABI friend const_iterator begin(StringRef path, Style style)
GREP_PATTERNS: Path begin, Path end, Path rbegin, Path rend
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProgramStack functions marked with LLVM_ABI
OLD_API: unsigned getDefaultStackSize()
NEW_API: LLVM_ABI unsigned getDefaultStackSize()
GREP_PATTERNS: getDefaultStackSize, runOnNewStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopedPrinter HexNumber and FlagEntry support enums
OLD_API: HexNumber(uint64_t Value), FlagEntry(StringRef Name, uint64_t Value)
NEW_API: HexNumber(EnumT Value) with cast, FlagEntry(StringRef Name, EnumT Value) with cast
GREP_PATTERNS: HexNumber, FlagEntry, EnumT
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Signals header refactored with stack trace support
OLD_API: No stack trace collection in Signals.h
NEW_API: AddressSet, SymbolizedAddressMap, getStackTrace, symbolizeAddresses
GREP_PATTERNS: getStackTrace, symbolizeAddresses, AddressSet, SymbolizedAddressMap
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetOpcodes new generic opcodes added
OLD_API: No G_TRUNC_SSAT_S, G_TRUNC_SSAT_U, G_TRUNC_USAT_U, G_GET_ROUNDING
NEW_API: HANDLE_TARGET_OPCODE(G_TRUNC_SSAT_S), HANDLE_TARGET_OPCODE(G_TRUNC_SSAT_U), HANDLE_TARGET_OPCODE(G_TRUNC_USAT_U), HANDLE_TARGET_OPCODE(G_GET_ROUNDING)
GREP_PATTERNS: G_TRUNC_SSAT_S, G_TRUNC_SSAT_U, G_TRUNC_USAT_U, G_GET_ROUNDING
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TextEncoding create methods marked with LLVM_ABI
OLD_API: static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)
NEW_API: LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)
GREP_PATTERNS: TextEncodingConverter create
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Timer PrintStatisticsJSON marked with LLVM_ABI
OLD_API: friend void PrintStatisticsJSON(raw_ostream &OS)
NEW_API: LLVM_ABI friend void PrintStatisticsJSON(raw_ostream &OS)
GREP_PATTERNS: PrintStatisticsJSON
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TrailingObjects verifyTrailingObjectsAssertions template parameter added
OLD_API: static void verifyTrailingObjectsAssertions()
NEW_API: template<bool Strict> static void verifyTrailingObjectsAssertions()
GREP_PATTERNS: verifyTrailingObjectsAssertions, getTrailingObjectsNonStrict
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: UniqueBBID header added
OLD_API: No UniqueBBID type
NEW_API: struct UniqueBBID with BaseID and CloneID, DenseMapInfo specialization
GREP_PATTERNS: UniqueBBID, DenseMapInfo<UniqueBBID>
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h LLVM_ABI macros refactored
OLD_API: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with conditional definitions
NEW_API: LLVM_ABI __attribute__((visibility("default"))), LLVM_TEMPLATE_ABI LLVM_ABI, LLVM_ABI_EXPORT LLVM_ABI, LLVM_ABI_FOR_TEST LLVM_ABI
GREP_PATTERNS: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT, LLVM_ABI_FOR_TEST
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowToLLVM populateAssertToLLVMConversionPattern signature changed
OLD_API: void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)
NEW_API: void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: populateAssertToLLVMConversionPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FuncToLLVM ConvertFuncToLLVM header requires SymbolTableCollection forward declaration
OLD_API: No SymbolTableCollection forward declaration
NEW_API: class SymbolTableCollection forward declaration added
GREP_PATTERNS: SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern getPtrType added
OLD_API: No getPtrType method
NEW_API: Type getPtrType(unsigned addressSpace = 0) const
GREP_PATTERNS: getPtrType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon PrintCallHelper signature changed
OLD_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}
NEW_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr
GREP_PATTERNS: PrintCallHelper, runtimeFunctionName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefToLLVM header requires SymbolTableCollection forward declaration
OLD_API: No SymbolTableCollection forward declaration
NEW_API: class SymbolTableCollection forward declaration added
GREP_PATTERNS: MemRefToLLVM SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes header includes XeVMToLLVM
OLD_API: No XeVMToLLVM include
NEW_API: #include "mlir/Conversion/XeVMToLLVM/XeVMToLLVM.h"
GREP_PATTERNS: XeVMToLLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes.td ConvertXeVMToLLVMPass added
OLD_API: No ConvertXeVMToLLVMPass
NEW_API: def ConvertXeVMToLLVMPass : Pass<"convert-xevm-to-llvm">
GREP_PATTERNS: ConvertXeVMToLLVMPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeVMToLLVM conversion pass header added
OLD_API: No XeVMToLLVM/XeVMToLLVM.h
NEW_API: mlir/Conversion/XeVMToLLVM/XeVMToLLVM.h with populateXeVMToLLVMConversionPatterns
GREP_PATTERNS: XeVMToLLVM, populateXeVMToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU Passes AmdgpuTransferReadToLoadPass renamed to AmdgpuMaskedloadToLoadPass
OLD_API: AmdgpuTransferReadToLoadPass, populateAmdgpuTransferReadToLoadPatterns
NEW_API: AmdgpuMaskedloadToLoadPass, populateAmdgpuMaskedloadToLoadPatterns
GREP_PATTERNS: AmdgpuTransferReadToLoadPass, AmdgpuMaskedloadToLoadPass, populateAmdgpuTransferReadToLoadPatterns, populateAmdgpuMaskedloadToLoadPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine IR AffineOps helper functions signature changed
OLD_API: affine::makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)
NEW_API: affine::makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)
GREP_PATTERNS: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Passes SimplifyAffineMinMaxPass added
OLD_API: No SimplifyAffineMinMaxPass
NEW_API: def SimplifyAffineMinMaxPass : InterfacePass<"affine-simplify-min-max", "FunctionOpInterface">
GREP_PATTERNS: SimplifyAffineMinMaxPass, affine-simplify-min-max
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Transforms simplifyAffineMinOp and simplifyAffineMaxOp added
OLD_API: No simplifyAffineMinOp, simplifyAffineMaxOp
NEW_API: bool simplifyAffineMinOp(RewriterBase &rewriter, AffineMinOp op), bool simplifyAffineMaxOp(RewriterBase &rewriter, AffineMaxOp op)
GREP_PATTERNS: simplifyAffineMinOp, simplifyAffineMaxOp, simplifyAffineMinMaxOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Utils replaceAllMemRefUsesWith signature changed
OLD_API: replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands = {}, Operation *domOpFilter = nullptr, Operation *postDomOpFilter = nullptr, bool allowNonDereferencingOps = false, bool replaceInDeallocOp = false)
NEW_API: replaceAllMemRefUsesWith(Value oldMemRef, Value newMemRef, ArrayRef<Value> symbolOperands = {}, llvm::function_ref<bool(Operation *)> userFilterFn = nullptr, bool allowNonDereferencingOps = false, bool replaceInDeallocOp = false)
GREP_PATTERNS: replaceAllMemRefUsesWith, userFilterFn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith IR ConstantOp build methods signature changed
OLD_API: static void build(OpBuilder &builder, OperationState &result, int64_t value, Type type)
NEW_API: static void build(OpBuilder &builder, OperationState &result, Type type, int64_t value)
GREP_PATTERNS: ConstantOp build, APFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith IR getZeroConstant added
OLD_API: No getZeroConstant
NEW_API: Value getZeroConstant(OpBuilder &builder, Location loc, Type type)
GREP_PATTERNS: getZeroConstant
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
OLD_API: void populateLowerContractionToSMMLAPatternPatterns
NEW_API: void populateLowerContractionToNeonI8MMPatternPatterns
GREP_PATTERNS: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization BufferizableOpInterface FailureOr<BaseMemRefType> changed to FailureOr<BufferLikeType>
OLD_API: FailureOr<BaseMemRefType> getBufferType
NEW_API: FailureOr<BufferLikeType> getBufferType
GREP_PATTERNS: getBufferType, BufferLikeType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization UnstructuredControlFlow FailureOr<BaseMemRefType> changed to FailureOr<BufferLikeType>
OLD_API: FailureOr<BaseMemRefType>
NEW_API: FailureOr<BufferLikeType>
GREP_PATTERNS: UnstructuredControlFlow, BufferLikeType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC IR emitc.class operation added
OLD_API: No emitc.class operation
NEW_API: emitc.class @modelClass { ... } with optional final keyword
GREP_PATTERNS: emitc.class, emitc.field_access
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC Transforms WrapFuncInClassPass added
OLD_API: No WrapFuncInClassPass
NEW_API: def WrapFuncInClassPass : Pass<"wrap-emitc-func-in-class">
GREP_PATTERNS: WrapFuncInClassPass, wrap-emitc-func-in-class
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC Transforms populateFuncPatterns added
OLD_API: No populateFuncPatterns
NEW_API: void populateFuncPatterns(RewritePatternSet &patterns, StringRef namedAttribute)
GREP_PATTERNS: populateFuncPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func Utils replaceFuncWithNewOrder and replaceCallOpWithNewOrder added
OLD_API: No replaceFuncWithNewOrder, replaceCallOpWithNewOrder
NEW_API: FailureOr<FuncOp> replaceFuncWithNewOrder(RewriterBase &rewriter, FuncOp funcOp, llvm::ArrayRef<unsigned> newArgsOrder, llvm::ArrayRef<unsigned> newResultsOrder)
GREP_PATTERNS: replaceFuncWithNewOrder, replaceCallOpWithNewOrder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU TransformOps blockDims parameter renamed to blockSizes
OLD_API: scf::ForallOp forallOp, ArrayRef<int64_t> blockDims
NEW_API: scf::ForallOp forallOp, ArrayRef<int64_t> blockSizes
GREP_PATTERNS: blockDims, blockSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU Utils IdBuilderResult refactored with predicateOps
OLD_API: SmallVector<int64_t> availableMappingSizes, SmallVector<int64_t> activeMappingSizes, SmallVector<Value> activeIdOps
NEW_API: SmallVector<Value> predicateOps
GREP_PATTERNS: predicateOps, availableMappingSizes, activeMappingSizes, activeIdOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU Utils GpuLaneIdBuilder added
OLD_API: No GpuLaneIdBuilder
NEW_API: struct GpuLaneIdBuilder : public GpuIdBuilder with warpSize parameter
GREP_PATTERNS: GpuLaneIdBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR CMakeLists.txt XeVM dialect added
OLD_API: No XeVM dialect build rules
NEW_API: add_mlir_dialect(XeVMOps xevm), mlir_tablegen(XeVMConversions.inc -gen-llvmir-conversions), etc.
GREP_PATTERNS: XeVMOps, XeVMConversions.inc, XeVMOpsEnums
---

CATEGORY: