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
  - New: `ArrayRef with decltype SFINAE enable_if`
  - Grep patterns: ArrayRef constructor, SmallVectorTemplateCommon
- **[llvm]** BitVector init_words implementation changed
  - Old: `void init_words(bool t) with loop`
  - New: `void init_words(bool t) { llvm::fill(Bits, 0 - (BitWord)t); }`
  - Grep patterns: init_words, BitVector
- **[llvm]** APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend int ilogb`
  - New: `LLVM_ABI friend int ilogb`
  - Grep patterns: scalbn, APFloat
- **[llvm]** SlowDynamicAPInt friend functions changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend SlowDynamicAPInt ceilDiv`
  - New: `LLVM_ABI friend SlowDynamicAPInt ceilDiv`
  - Grep patterns: ceilDiv, floorDiv, SlowDynamicAPInt
- **[llvm]** TinyPtrVector operator ArrayRef removed
  - Old: `operator ArrayRef<EltTy>() const`
  - New: `Removed, use explicit conversion`
  - Grep patterns: TinyPtrVector, operator ArrayRef
- **[llvm]** RuntimeLibcalls.def moved to RuntimeLibcalls.td and RuntimeLibcalls.inc
  - Old: `#include "llvm/IR/RuntimeLibcalls.def"`
  - New: `#define GET_RUNTIME_LIBCALL_ENUM, #include "llvm/IR/RuntimeLibcalls.inc"`
  - Grep patterns: RuntimeLibcalls.def, RuntimeLibcalls.inc, HANDLE_LIBCALL
- **[llvm]** RTLIB namespace refactored with LibcallImpl enum
  - Old: `RTLIB::Libcall enum with setLibcallName`
  - New: `RTLIB::Libcall and RTLIB::LibcallImpl with setLibcallImpl`
  - Grep patterns: RTLIB::Libcall, RTLIB::LibcallImpl, setLibcallImpl
- **[llvm]** TargetLowering libcall API refactored
  - Old: `setLibcallName, getLibcallNames, setLibcallCallingConv`
  - New: `setLibcallImpl, getLibcallImpl, setLibcallImplCallingConv`
  - Grep patterns: setLibcallName, getLibcallNames, setLibcallCallingConv
- **[llvm]** DIBuilder createMemberType signature changed
  - Old: `createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, bool AlwaysPreserve = false)`
  - New: `createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, DINode::DIFlags Flags, DIType *Ty, DINodeArray Annotations = nullptr)`
  - Grep patterns: createMemberType, DIBuilder
- **[llvm]** DIBuilder createStructType signature changed
  - Old: `createStructType with SizeInBits parameter`
  - New: `createStructType with uint32_t NumExtraInhabitants parameter`
  - Grep patterns: createStructType, DIBuilder
- **[llvm]** DIBuilder createSubprogram signature changed
  - Old: `createSubprogram(unsigned LineNo, bool AlwaysPreserve = false)`
  - New: `createSubprogram(unsigned LineNo, unsigned Column, bool IsArtificial, bool AlwaysPreserve = false)`
  - Grep patterns: createSubprogram, DIBuilder
- **[llvm]** DIBuilder createMethod signature changed
  - Old: `createMethod(DIScope *Scope, StringRef Name, StringRef LinkageName, DIFile *File, unsigned LineNo, DISubroutineType *Ty, unsigned VTableIndex = 0, int ThisAdjustment = 0, DIType *VTableHolder = nullptr)`
  - New: `createMethod with UseKeyInstructions parameter added`
  - Grep patterns: createMethod, DIBuilder
- **[llvm]** DIBasicType storage changed from SizeInBits to metadata
  - Old: `DIBasicType(uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)`
  - New: `DIBasicType(uint32_t AlignInBits, unsigned Encoding) with Metadata *SizeInBits`
  - Grep patterns: DIBasicType, SizeInBits
- **[llvm]** DIFixedPointType storage changed from SizeInBits to metadata
  - Old: `DIFixedPointType(uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding, DIFlags Flags, unsigned Kind, int Factor)`
  - New: `DIFixedPointType(uint32_t AlignInBits, unsigned Encoding, DIFlags Flags, unsigned Kind, int Factor) with Metadata *SizeInBits`
  - Grep patterns: DIFixedPointType, SizeInBits
- **[llvm]** DIStringType storage changed from SizeInBits to metadata
  - Old: `DIStringType(uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)`
  - New: `DIStringType(uint32_t AlignInBits, unsigned Encoding) with Metadata *SizeInBits`
  - Grep patterns: DIStringType, SizeInBits
- **[llvm]** DIDerivedType storage changed from SizeInBits to metadata
  - Old: `DIDerivedType(unsigned Tag, unsigned Line, uint64_t SizeInBits, uint32_t AlignInBits)`
  - New: `DIDerivedType(unsigned Tag, unsigned Line, uint32_t AlignInBits) with Metadata *SizeInBits`
  - Grep patterns: DIDerivedType, SizeInBits
- **[llvm]** DICompositeType storage changed from SizeInBits to metadata
  - Old: `DICompositeType(unsigned Tag, unsigned Line, unsigned RuntimeLang, uint64_t SizeInBits, uint32_t AlignInBits)`
  - New: `DICompositeType(unsigned Tag, unsigned Line, unsigned RuntimeLang, uint32_t AlignInBits) with Metadata *SizeInBits`
  - Grep patterns: DICompositeType, SizeInBits
- **[llvm]** DILabel signature changed
  - Old: `DILabel(unsigned Line)`
  - New: `DILabel(unsigned Line, unsigned Column, bool IsArtificial, std::optional<unsigned> CoroSuspendIdx)`
  - Grep patterns: DILabel, Column, IsArtificial
- **[llvm]** DILocAndCoverageTracking inherits from DbgLocOrigin
  - Old: `class DILocAndCoverageTracking : public TrackingMDNodeRef`
  - New: `class DILocAndCoverageTracking : public TrackingMDNodeRef, public DbgLocOrigin`
  - Grep patterns: DILocAndCoverageTracking, DbgLocOrigin
- **[llvm]** Instruction::setDebugLoc calls getCopied()
  - Old: `void setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc); }`
  - New: `void setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc).getCopied(); }`
  - Grep patterns: setDebugLoc, getCopied
- **[llvm]** Function friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend void BasicBlock::removeFromParent()`
  - New: `LLVM_ABI friend void BasicBlock::removeFromParent()`
  - Grep patterns: removeFromParent, Function
- **[llvm]** IRBuilder CreateVScale removed LLVM_ABI annotation
  - Old: `LLVM_ABI Value *CreateVScale(Type *Ty, const Twine &Name = "")`
  - New: `Value *CreateVScale(Type *Ty, const Twine &Name = "")`
  - Grep patterns: CreateVScale, IRBuilder
- **[llvm]** OptBisect shouldRunPass signature changed
  - Old: `virtual bool shouldRunPass(const StringRef PassName, StringRef IRDescription)`
  - New: `virtual bool shouldRunPass(StringRef PassName, StringRef IRDescription) const`
  - Grep patterns: shouldRunPass, OptBisect
- **[llvm]** OptBisect Disabled changed from int to constexpr
  - Old: `static const int Disabled = std::numeric_limits<int>::max()`
  - New: `static constexpr int Disabled = std::numeric_limits<int>::max()`
  - Grep patterns: Disabled, OptBisect
- **[llvm]** OptBisect LastBisectNum changed to mutable
  - Old: `int LastBisectNum = 0`
  - New: `mutable int LastBisectNum = 0`
  - Grep patterns: LastBisectNum, OptBisect
- **[llvm]** ConvertUTF functions marked with LLVM_ABI
  - Old: `bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - New: `LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)`
  - Grep patterns: IsSingleCodeUnitUTF8Codepoint, ConvertUTF
- **[llvm]** Error friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend Error errorCodeToError`
  - New: `LLVM_ABI friend Error errorCodeToError`
  - Grep patterns: errorCodeToError
- **[llvm]** FileSystem friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool equivalent`
  - New: `LLVM_ABI friend bool equivalent`
  - Grep patterns: equivalent, FileSystem
- **[llvm]** JSON friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend bool operator==`
  - New: `LLVM_ABI friend bool operator==`
  - Grep patterns: operator==
- **[llvm]** KnownFPClass methods marked with LLVM_ABI
  - Old: `bool isKnownNeverLogicalZero(DenormalMode Mode) const`
  - New: `LLVM_ABI bool isKnownNeverLogicalZero(DenormalMode Mode) const`
  - Grep patterns: isKnownNeverLogicalZero, KnownFPClass
- **[llvm]** MathExtras functions changed to constexpr
  - Old: `template<typename T> T maskTrailingOnes(unsigned N)`
  - New: `template<typename T> constexpr T maskTrailingOnes(unsigned N)`
  - Grep patterns: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, MathExtras
- **[llvm]** MathExtras maxUIntN, minIntN, maxIntN changed to constexpr
  - Old: `inline uint64_t maxUIntN(uint64_t N)`
  - New: `inline constexpr uint64_t maxUIntN(uint64_t N)`
  - Grep patterns: maxUIntN, minIntN, maxIntN, MathExtras
- **[llvm]** MathExtras isUIntN, isIntN changed to constexpr
  - Old: `inline bool isUIntN(unsigned N, uint64_t x)`
  - New: `inline constexpr bool isUIntN(unsigned N, uint64_t x)`
  - Grep patterns: isUIntN, isIntN, MathExtras
- **[llvm]** Path friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `LLVM_ABI_FRIEND friend const_iterator begin`
  - New: `LLVM_ABI friend const_iterator begin`
  - Grep patterns: rbegin
- **[llvm]** ProgramStack functions marked with LLVM_ABI
  - Old: `unsigned getDefaultStackSize()`
  - New: `LLVM_ABI unsigned getDefaultStackSize()`
  - Grep patterns: getDefaultStackSize, runOnNewStack, ProgramStack
- **[llvm]** ScopedPrinter FlagEntry IsEnum comparison changed
  - Old: `bool IsEnum = (Flag.Value & EnumMask) != 0`
  - New: `bool IsEnum = (Flag.Value & EnumMask) != TFlag{}`
  - Grep patterns: IsEnum, FlagEntry, ScopedPrinter
- **[llvm]** Signals header refactored with stack trace support
  - Old: `No stack trace utilities`
  - New: `AddressSet, SymbolizedAddressMap, getStackTrace, symbolizeAddresses`
  - Grep patterns: getStackTrace, symbolizeAddresses, Signals
- **[llvm]** TextEncoding functions marked with LLVM_ABI
  - Old: `static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)`
  - New: `LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)`
  - Grep patterns: TextEncodingConverter, TextEncoding
- **[llvm]** Timer friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
  - Old: `friend void PrintStatisticsJSON(raw_ostream &OS)`
  - New: `LLVM_ABI friend void PrintStatisticsJSON(raw_ostream &OS)`
  - Grep patterns: PrintStatisticsJSON
- **[llvm]** Compiler.h LLVM_ABI macros refactored
  - Old: `LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with conditional definitions`
  - New: `LLVM_ABI, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with __attribute__((visibility("default")))`
  - Grep patterns: LLVM_ABI, LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT, Compiler.h
- **[mlir]** ControlFlowToLLVM populateAssertToLLVMConversionPattern signature changed
  - Old: `void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)`
  - New: `void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: populateAssertToLLVMConversionPattern, ControlFlowToLLVM
- **[mlir]** Conversion Passes include XeVMToLLVM
  - Old: `No XeVMToLLVM include`
  - New: `#include "mlir/Conversion/XeVMToLLVM/XeVMToLLVM.h"`
  - Grep patterns: XeVMToLLVM, Passes.h
- **[mlir]** AMDGPU Passes AmdgpuTransferReadToLoadPass renamed to AmdgpuMaskedloadToLoadPass
  - Old: `AmdgpuTransferReadToLoadPass, populateAmdgpuTransferReadToLoadPatterns`
  - New: `AmdgpuMaskedloadToLoadPass, populateAmdgpuMaskedloadToLoadPatterns`
  - Grep patterns: AmdgpuTransferReadToLoadPass, AmdgpuMaskedloadToLoadPass, populateAmdgpuTransferReadToLoadPatterns
- **[mlir]** Affine Utils replaceAllMemRefUsesWith userFilterFn parameter changed
  - Old: `Operation *domOpFilter = nullptr, Operation *postDomOpFilter = nullptr`
  - New: `llvm::function_ref<bool(Operation *)> userFilterFn = nullptr`
  - Grep patterns: replaceAllMemRefUsesWith, userFilterFn, Affine
- **[mlir]** Arith ConstantOp build signature changed
  - Old: `static void build(OpBuilder &builder, OperationState &result, int64_t value, Type type)`
  - New: `static void build(OpBuilder &builder, OperationState &result, Type type, int64_t value)`
  - Grep patterns: ConstantOp
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
  - Old: `void populateLowerContractionToSMMLAPatternPatterns`
  - New: `void populateLowerContractionToNeonI8MMPatternPatterns`
  - Grep patterns: populateLowerContractionToSMMLAPatternPatterns, populateLowerContractionToNeonI8MMPatternPatterns
- **[mlir]** Bufferization getBufferType return type changed
  - Old: `FailureOr<BaseMemRefType> getBufferType`
  - New: `FailureOr<BufferLikeType> getBufferType`
  - Grep patterns: getBufferType, BufferLikeType, Bufferization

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
NEW_API: ArrayRef with decltype SFINAE enable_if
GREP_PATTERNS: ArrayRef constructor, SmallVectorTemplateCommon
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MutableArrayRef(std::nullopt_t) constructor added
OLD_API: MutableArrayRef() default constructor
NEW_API: MutableArrayRef(std::nullopt_t)
GREP_PATTERNS: MutableArrayRef, std::nullopt_t
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef comparison operators added (operator<, >, <=, >=)
OLD_API: No comparison operators
NEW_API: operator<, operator>, operator<=, operator>= for ArrayRef
GREP_PATTERNS: ArrayRef operator<, ArrayRef operator>
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMapInfo specialization for std::optional<T> added
OLD_API: No DenseMapInfo for std::optional
NEW_API: template<typename T> struct DenseMapInfo<std::optional<T>>
GREP_PATTERNS: DenseMapInfo, std::optional
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DynamicAPInt constructor from APInt added
OLD_API: No APInt constructor
NEW_API: explicit DynamicAPInt(const APInt &Val)
GREP_PATTERNS: DynamicAPInt, APInt constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras fill() template function added
OLD_API: No fill function in STLExtras
NEW_API: template<typename R, typename T> void fill(R &&Range, T &&Value)
GREP_PATTERNS: llvm::fill, STLExtras
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: type_identity utility added to STLForwardCompat
OLD_API: No type_identity
NEW_API: struct type_identity, using type_identity_t
GREP_PATTERNS: type_identity, STLForwardCompat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitVector init_words implementation changed
OLD_API: void init_words(bool t) with loop
NEW_API: void init_words(bool t) { llvm::fill(Bits, 0 - (BitWord)t); }
GREP_PATTERNS: init_words, BitVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend int ilogb
NEW_API: LLVM_ABI friend int ilogb
GREP_PATTERNS: ilogb, scalbn, frexp, APFloat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SlowDynamicAPInt friend functions changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend SlowDynamicAPInt ceilDiv
NEW_API: LLVM_ABI friend SlowDynamicAPInt ceilDiv
GREP_PATTERNS: ceilDiv, floorDiv, gcd, SlowDynamicAPInt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TinyPtrVector operator ArrayRef removed
OLD_API: operator ArrayRef<EltTy>() const
NEW_API: Removed, use explicit conversion
GREP_PATTERNS: TinyPtrVector, operator ArrayRef
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Argument::hasDeadOnReturnAttr() added
OLD_API: No hasDeadOnReturnAttr method
NEW_API: LLVM_ABI bool hasDeadOnReturnAttr() const
GREP_PATTERNS: hasDeadOnReturnAttr, Argument
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def moved to RuntimeLibcalls.td and RuntimeLibcalls.inc
OLD_API: #include "llvm/IR/RuntimeLibcalls.def"
NEW_API: #define GET_RUNTIME_LIBCALL_ENUM, #include "llvm/IR/RuntimeLibcalls.inc"
GREP_PATTERNS: RuntimeLibcalls.def, RuntimeLibcalls.inc, HANDLE_LIBCALL
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RTLIB namespace refactored with LibcallImpl enum
OLD_API: RTLIB::Libcall enum with setLibcallName
NEW_API: RTLIB::Libcall and RTLIB::LibcallImpl with setLibcallImpl
GREP_PATTERNS: RTLIB::Libcall, RTLIB::LibcallImpl, setLibcallImpl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetLowering libcall API refactored
OLD_API: setLibcallName, getLibcallNames, setLibcallCallingConv
NEW_API: setLibcallImpl, getLibcallImpl, setLibcallImplCallingConv
GREP_PATTERNS: setLibcallName, getLibcallNames, setLibcallCallingConv
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMemberType signature changed
OLD_API: createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, bool AlwaysPreserve = false)
NEW_API: createMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, DINode::DIFlags Flags, DIType *Ty, DINodeArray Annotations = nullptr)
GREP_PATTERNS: createMemberType, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createBitFieldMemberType added
OLD_API: No createBitFieldMemberType
NEW_API: DIDerivedType *createBitFieldMemberType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNo, uint64_t StorageOffsetInBits, DINode::DIFlags Flags, DIType *Ty)
GREP_PATTERNS: createBitFieldMemberType, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createStructType signature changed
OLD_API: createStructType with SizeInBits parameter
NEW_API: createStructType with uint32_t NumExtraInhabitants parameter
GREP_PATTERNS: createStructType, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createSubprogram signature changed
OLD_API: createSubprogram(unsigned LineNo, bool AlwaysPreserve = false)
NEW_API: createSubprogram(unsigned LineNo, unsigned Column, bool IsArtificial, bool AlwaysPreserve = false)
GREP_PATTERNS: createSubprogram, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createMethod signature changed
OLD_API: createMethod(DIScope *Scope, StringRef Name, StringRef LinkageName, DIFile *File, unsigned LineNo, DISubroutineType *Ty, unsigned VTableIndex = 0, int ThisAdjustment = 0, DIType *VTableHolder = nullptr)
NEW_API: createMethod with UseKeyInstructions parameter added
GREP_PATTERNS: createMethod, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType storage changed from SizeInBits to metadata
OLD_API: DIBasicType(uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)
NEW_API: DIBasicType(uint32_t AlignInBits, unsigned Encoding) with Metadata *SizeInBits
GREP_PATTERNS: DIBasicType, SizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIFixedPointType storage changed from SizeInBits to metadata
OLD_API: DIFixedPointType(uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding, DIFlags Flags, unsigned Kind, int Factor)
NEW_API: DIFixedPointType(uint32_t AlignInBits, unsigned Encoding, DIFlags Flags, unsigned Kind, int Factor) with Metadata *SizeInBits
GREP_PATTERNS: DIFixedPointType, SizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIStringType storage changed from SizeInBits to metadata
OLD_API: DIStringType(uint64_t SizeInBits, uint32_t AlignInBits, unsigned Encoding)
NEW_API: DIStringType(uint32_t AlignInBits, unsigned Encoding) with Metadata *SizeInBits
GREP_PATTERNS: DIStringType, SizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIDerivedType storage changed from SizeInBits to metadata
OLD_API: DIDerivedType(unsigned Tag, unsigned Line, uint64_t SizeInBits, uint32_t AlignInBits)
NEW_API: DIDerivedType(unsigned Tag, unsigned Line, uint32_t AlignInBits) with Metadata *SizeInBits
GREP_PATTERNS: DIDerivedType, SizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType storage changed from SizeInBits to metadata
OLD_API: DICompositeType(unsigned Tag, unsigned Line, unsigned RuntimeLang, uint64_t SizeInBits, uint32_t AlignInBits)
NEW_API: DICompositeType(unsigned Tag, unsigned Line, unsigned RuntimeLang, uint32_t AlignInBits) with Metadata *SizeInBits
GREP_PATTERNS: DICompositeType, SizeInBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DISubprogram UseKeyInstructions parameter added
OLD_API: DISubprogram(DIFlags Flags, DISPFlags SPFlags)
NEW_API: DISubprogram(DIFlags Flags, DISPFlags SPFlags, bool UsesKeyInstructions)
GREP_PATTERNS: DISubprogram, UseKeyInstructions
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DILabel signature changed
OLD_API: DILabel(unsigned Line)
NEW_API: DILabel(unsigned Line, unsigned Column, bool IsArtificial, std::optional<unsigned> CoroSuspendIdx)
GREP_PATTERNS: DILabel, Column, IsArtificial
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc DbgLocOrigin struct added for stack trace tracking
OLD_API: No DbgLocOrigin
NEW_API: struct DbgLocOrigin with stack trace collection
GREP_PATTERNS: DbgLocOrigin, DebugLoc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DILocAndCoverageTracking inherits from DbgLocOrigin
OLD_API: class DILocAndCoverageTracking : public TrackingMDNodeRef
NEW_API: class DILocAndCoverageTracking : public TrackingMDNodeRef, public DbgLocOrigin
GREP_PATTERNS: DILocAndCoverageTracking, DbgLocOrigin
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction::setDebugLoc calls getCopied()
OLD_API: void setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc); }
NEW_API: void setDebugLoc(DebugLoc Loc) { DbgLoc = std::move(Loc).getCopied(); }
GREP_PATTERNS: setDebugLoc, getCopied
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Function friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend void BasicBlock::removeFromParent()
NEW_API: LLVM_ABI friend void BasicBlock::removeFromParent()
GREP_PATTERNS: removeFromParent, Function
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateVScale removed LLVM_ABI annotation
OLD_API: LLVM_ABI Value *CreateVScale(Type *Ty, const Twine &Name = "")
NEW_API: Value *CreateVScale(Type *Ty, const Twine &Name = "")
GREP_PATTERNS: CreateVScale, IRBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateOr added IsDisjoint parameter
OLD_API: Value *CreateOr(Value *LHS, Value *RHS, const Twine &Name = "")
NEW_API: Value *CreateOr(Value *LHS, Value *RHS, const Twine &Name = "", bool IsDisjoint = false)
GREP_PATTERNS: CreateOr, IsDisjoint
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect shouldRunPass signature changed
OLD_API: virtual bool shouldRunPass(const StringRef PassName, StringRef IRDescription)
NEW_API: virtual bool shouldRunPass(StringRef PassName, StringRef IRDescription) const
GREP_PATTERNS: shouldRunPass, OptBisect
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect Disabled changed from int to constexpr
OLD_API: static const int Disabled = std::numeric_limits<int>::max()
NEW_API: static constexpr int Disabled = std::numeric_limits<int>::max()
GREP_PATTERNS: Disabled, OptBisect
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect LastBisectNum changed to mutable
OLD_API: int LastBisectNum = 0
NEW_API: mutable int LastBisectNum = 0
GREP_PATTERNS: LastBisectNum, OptBisect
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_CastOrSelf function added
OLD_API: No m_CastOrSelf
NEW_API: inline match_combine_or<CastInst_match<OpTy, CastInst>, OpTy> m_CastOrSelf(const OpTy &Op)
GREP_PATTERNS: m_CastOrSelf, PatternMatch
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils MDProfLabels struct added
OLD_API: No MDProfLabels
NEW_API: struct MDProfLabels with static const char* members
GREP_PATTERNS: MDProfLabels, ProfDataUtils
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils functions added with LLVM_ABI
OLD_API: No isValueProfileMD, setExplicitlyUnknownBranchWeights
NEW_API: LLVM_ABI bool isValueProfileMD, LLVM_ABI void setExplicitlyUnknownBranchWeights
GREP_PATTERNS: isValueProfileMD, setExplicitlyUnknownBranchWeights
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConvertUTF functions marked with LLVM_ABI
OLD_API: bool IsSingleCodeUnitUTF8Codepoint(unsigned)
NEW_API: LLVM_ABI bool IsSingleCodeUnitUTF8Codepoint(unsigned)
GREP_PATTERNS: IsSingleCodeUnitUTF8Codepoint, ConvertUTF
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataExtractor signed integer getters added
OLD_API: No getS8, getS16, getS32, getS64
NEW_API: int8_t getS8(uint64_t *OffsetPtr, Error *Err = nullptr) const
GREP_PATTERNS: getS8, getS16, getS32, getS64, DataExtractor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Endian value() method added with operator conversion
OLD_API: operator value_type() const
NEW_API: value_type value() const, operator value_type() const { return value(); }
GREP_PATTERNS: Endian, value()
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend Error errorCodeToError
NEW_API: LLVM_ABI friend Error errorCodeToError
GREP_PATTERNS: errorCodeToError, Error
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool equivalent
NEW_API: LLVM_ABI friend bool equivalent
GREP_PATTERNS: equivalent, FileSystem
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend bool operator==
NEW_API: LLVM_ABI friend bool operator==
GREP_PATTERNS: operator==, JSON
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownFPClass methods marked with LLVM_ABI
OLD_API: bool isKnownNeverLogicalZero(DenormalMode Mode) const
NEW_API: LLVM_ABI bool isKnownNeverLogicalZero(DenormalMode Mode) const
GREP_PATTERNS: isKnownNeverLogicalZero, KnownFPClass
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras functions changed to constexpr
OLD_API: template<typename T> T maskTrailingOnes(unsigned N)
NEW_API: template<typename T> constexpr T maskTrailingOnes(unsigned N)
GREP_PATTERNS: maskTrailingOnes, maskLeadingOnes, maskTrailingZeros, maskLeadingZeros, reverseBits, MathExtras
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras maxUIntN, minIntN, maxIntN changed to constexpr
OLD_API: inline uint64_t maxUIntN(uint64_t N)
NEW_API: inline constexpr uint64_t maxUIntN(uint64_t N)
GREP_PATTERNS: maxUIntN, minIntN, maxIntN, MathExtras
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras isUIntN, isIntN changed to constexpr
OLD_API: inline bool isUIntN(unsigned N, uint64_t x)
NEW_API: inline constexpr bool isUIntN(unsigned N, uint64_t x)
GREP_PATTERNS: isUIntN, isIntN, MathExtras
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Path friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: LLVM_ABI_FRIEND friend const_iterator begin
NEW_API: LLVM_ABI friend const_iterator begin
GREP_PATTERNS: begin, end, rbegin, rend, Path
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProgramStack functions marked with LLVM_ABI
OLD_API: unsigned getDefaultStackSize()
NEW_API: LLVM_ABI unsigned getDefaultStackSize()
GREP_PATTERNS: getDefaultStackSize, runOnNewStack, ProgramStack
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopedPrinter HexNumber and FlagEntry constructors for enums added
OLD_API: HexNumber(uint64_t Value)
NEW_API: HexNumber(EnumT Value) with std::underlying_type_t
GREP_PATTERNS: HexNumber, FlagEntry, ScopedPrinter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopedPrinter FlagEntry IsEnum comparison changed
OLD_API: bool IsEnum = (Flag.Value & EnumMask) != 0
NEW_API: bool IsEnum = (Flag.Value & EnumMask) != TFlag{}
GREP_PATTERNS: IsEnum, FlagEntry, ScopedPrinter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Signals header refactored with stack trace support
OLD_API: No stack trace utilities
NEW_API: AddressSet, SymbolizedAddressMap, getStackTrace, symbolizeAddresses
GREP_PATTERNS: getStackTrace, symbolizeAddresses, Signals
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
SUMMARY: TextEncoding functions marked with LLVM_ABI
OLD_API: static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)
NEW_API: LLVM_ABI static ErrorOr<TextEncodingConverter> create(TextEncoding From, TextEncoding To)
GREP_PATTERNS: TextEncodingConverter, create, TextEncoding
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Timer friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
OLD_API: friend void PrintStatisticsJSON(raw_ostream &OS)
NEW_API: LLVM_ABI friend void PrintStatisticsJSON(raw_ostream &OS)
GREP_PATTERNS: PrintStatisticsJSON, Timer
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TrailingObjects verifyTrailingObjectsAssertions template parameter added
OLD_API: static void verifyTrailingObjectsAssertions()
NEW_API: template<bool Strict> static void verifyTrailingObjectsAssertions()
GREP_PATTERNS: verifyTrailingObjectsAssertions, TrailingObjects
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TrailingObjects getTrailingObjectsNonStrict methods added
OLD_API: No getTrailingObjectsNonStrict
NEW_API: MutableArrayRef<T> getTrailingObjectsNonStrict(size_t N), ArrayRef<T> getTrailingObjectsNonStrict(size_t N) const
GREP_PATTERNS: getTrailingObjectsNonStrict, TrailingObjects
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: UniqueBBID header added
OLD_API: No UniqueBBID
NEW_API: struct UniqueBBID with DenseMapInfo specialization
GREP_PATTERNS: UniqueBBID, DenseMapInfo
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h LLVM_ABI macros refactored
OLD_API: LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with conditional definitions
NEW_API: LLVM_ABI, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT with __attribute__((visibility("default")))
GREP_PATTERNS: LLVM_ABI, LLVM_ABI_FRIEND, LLVM_TEMPLATE_ABI, LLVM_ABI_EXPORT, Compiler.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h LLVM_ABI_FOR_TEST macro added
OLD_API: No LLVM_ABI_FOR_TEST
NEW_API: #define LLVM_ABI_FOR_TEST LLVM_ABI
GREP_PATTERNS: LLVM_ABI_FOR_TEST, Compiler.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowToLLVM populateAssertToLLVMConversionPattern signature changed
OLD_API: void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)
NEW_API: void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: populateAssertToLLVMConversionPattern, ControlFlowToLLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FuncToLLVM SymbolTableCollection forward declaration added
OLD_API: No SymbolTableCollection forward declaration
NEW_API: class SymbolTableCollection forward declaration
GREP_PATTERNS: SymbolTableCollection, FuncToLLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern getPtrType method added
OLD_API: No getPtrType
NEW_API: Type getPtrType(unsigned addressSpace = 0) const
GREP_PATTERNS: getPtrType, LLVMCommon
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PrintCallHelper SymbolTableCollection parameter added
OLD_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}
NEW_API: bool addNewline = true, std::optional<StringRef> runtimeFunctionName = {}, SymbolTableCollection *symbolTables = nullptr
GREP_PATTERNS: PrintCallHelper, SymbolTableCollection
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefToLLVM SymbolTableCollection forward declaration added
OLD_API: No SymbolTableCollection forward declaration
NEW_API: class SymbolTableCollection forward declaration
GREP_PATTERNS: SymbolTableCollection, MemRefToLLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes include XeVMToLLVM
OLD_API: No XeVMToLLVM include
NEW_API: #include "mlir/Conversion/XeVMToLLVM/XeVMToLLVM.h"
GREP_PATTERNS: XeVMToLLVM, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes.td ConvertXeVMToLLVMPass added
OLD_API: No ConvertXeVMToLLVMPass
NEW_API: def ConvertXeVMToLLVMPass : Pass<"convert-xevm-to-llvm">
GREP_PATTERNS: ConvertXeVMToLLVMPass, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeVMToLLVM conversion header added
OLD_API: No XeVMToLLVM header
NEW_API: mlir/Conversion/XeVMToLLVM/XeVMToLLVM.h with populateXeVMToLLVMConversionPatterns
GREP_PATTERNS: XeVMToLLVM, populateXeVMToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU Passes AmdgpuTransferReadToLoadPass renamed to AmdgpuMaskedloadToLoadPass
OLD_API: AmdgpuTransferReadToLoadPass, populateAmdgpuTransferReadToLoadPatterns
NEW_API: AmdgpuMaskedloadToLoadPass, populateAmdgpuMaskedloadToLoadPatterns
GREP_PATTERNS: AmdgpuTransferReadToLoadPass, AmdgpuMaskedloadToLoadPass, populateAmdgpuTransferReadToLoadPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine buildAffineMin/Max composeAffineMin parameter added
OLD_API: buildAffineMin(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)
NEW_API: buildAffineMin(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)
GREP_PATTERNS: buildAffineMin, buildAffineMax, composeAffineMin
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine SimplifyAffineMinMaxPass added
OLD_API: No SimplifyAffineMinMaxPass
NEW_API: def SimplifyAffineMinMaxPass : InterfacePass<"affine-simplify-min-max", "FunctionOpInterface">
GREP_PATTERNS: SimplifyAffineMinMaxPass, Affine
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Transforms simplifyAffineMinOp and simplifyAffineMaxOp added
OLD_API: No simplifyAffineMinOp, simplifyAffineMaxOp
NEW_API: bool simplifyAffineMinOp(RewriterBase &rewriter, AffineMinOp op), bool simplifyAffineMaxOp(RewriterBase &rewriter, AffineMaxOp op)
GREP_PATTERNS: simplifyAffineMinOp, simplifyAffineMaxOp, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Utils replaceAllMemRefUsesWith userFilterFn parameter changed
OLD_API: Operation *domOpFilter = nullptr, Operation *postDomOpFilter = nullptr
NEW_API: llvm::function_ref<bool(Operation *)> userFilterFn = nullptr
GREP_PATTERNS: replaceAllMemRefUsesWith, userFilterFn, Affine
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantOp build signature changed
OLD_API: static void build(OpBuilder &builder, OperationState &result, int64_t value, Type type)
NEW_API: static void build(OpBuilder &builder, OperationState &result, Type type, int64_t value)
GREP_PATTERNS: ConstantOp, build, Arith
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith ConstantOp getZeroConstant added
OLD_API: No getZeroConstant
NEW_API: Value getZeroConstant(OpBuilder &builder, Location loc, Type type)
GREP_PATTERNS: getZeroConstant, Arith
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
SUMMARY: Bufferization getBufferType return type changed
OLD_API: FailureOr<BaseMemRefType> getBufferType
NEW_API: FailureOr<BufferLikeType> getBufferType
GREP_PATTERNS: getBufferType, BufferLikeType, Bufferization
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC class operation added
OLD_API: No emitc.class operation
NEW_API: em