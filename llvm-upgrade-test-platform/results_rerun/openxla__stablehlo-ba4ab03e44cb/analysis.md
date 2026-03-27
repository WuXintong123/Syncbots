# LLVM Changelog Analysis
**From:** 741fef3a4453
**To:** 2b8bff6f66fd

## Breaking Changes

- **[llvm]** APFloat and APInt constructors and methods marked with LLVM_ABI
  - Old: `IEEEFloat(const fltSemantics &);`
  - New: `LLVM_ABI IEEEFloat(const fltSemantics &);`
  - Grep patterns: IEEEFloat, LLVM_ABI, APFloat
- **[llvm]** APInt arithmetic operations marked with LLVM_ABI
  - Old: `APInt udiv(const APInt &RHS) const;`
  - New: `LLVM_ABI APInt udiv(const APInt &RHS) const;`
  - Grep patterns: LLVM_ABI
- **[llvm]** StringRef utility functions marked with LLVM_ABI
  - Old: `bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);`
  - New: `LLVM_ABI bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);`
  - Grep patterns: getAsUnsignedInteger, getAsSignedInteger, LLVM_ABI
- **[llvm]** CommandLine parser functions marked with LLVM_ABI
  - Old: `bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");`
  - New: `LLVM_ABI bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");`
  - Grep patterns: ParseCommandLineOptions, LLVM_ABI, CommandLine
- **[llvm]** BinaryStream reader/writer functions marked with LLVM_ABI
  - Old: `explicit BinaryStreamReader(BinaryStreamRef Ref);`
  - New: `LLVM_ABI explicit BinaryStreamReader(BinaryStreamRef Ref);`
  - Grep patterns: BinaryStreamReader, BinaryStreamWriter, LLVM_ABI
- **[llvm]** FoldingSet operations marked with LLVM_ABI
  - Old: `explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - New: `LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - Grep patterns: FoldingSetBase, FoldingSetNodeID, LLVM_ABI
- **[llvm]** SmallVector and SmallPtrSet marked with LLVM_ABI
  - Old: `void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);`
  - New: `LLVM_ABI void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);`
  - Grep patterns: mallocForGrow, grow_pod, SmallPtrSetImplBase, LLVM_ABI
- **[llvm]** Statistic registration functions marked with LLVM_ABI
  - Old: `void RegisterStatistic();`
  - New: `LLVM_ABI void RegisterStatistic();`
  - Grep patterns: RegisterStatistic, EnableStatistics, PrintStatistics, LLVM_ABI
- **[llvm]** Compression functions marked with LLVM_ABI
  - Old: `bool isAvailable();`
  - New: `LLVM_ABI bool isAvailable();`
  - Grep patterns: compress, decompress, isAvailable, LLVM_ABI
- **[llvm]** APFixedPoint conversion methods now require FixedPointSemantics parameter
  - Old: `static APFixedPoint getFromIntValue(const APSInt &Value, bool *Overflow = nullptr);`
  - New: `LLVM_ABI static APFixedPoint getFromIntValue(const APSInt &Value, const FixedPointSemantics &DstFXSema, bool *Overflow = nullptr);`
  - Grep patterns: getFromIntValue, getFromFloatValue, FixedPointSemantics
- **[llvm]** APFloat friend functions marked with LLVM_ABI_FRIEND
  - Old: `friend int ilogb(const IEEEFloat &Arg);`
  - New: `LLVM_ABI_FRIEND friend int ilogb(const IEEEFloat &Arg);`
  - Grep patterns: LLVM_ABI_FRIEND, scalbn
- **[llvm]** Value.def constant ordering changed
  - Old: `HANDLE_GLOBAL_VALUE(Function), HANDLE_CONSTANT(BlockAddress), HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function)`
  - New: `HANDLE_CONSTANT(ConstantArray), HANDLE_GLOBAL_VALUE(Function), HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue)`
  - Grep patterns: Value.def, ConstantFirstVal, ConstantLastVal
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects
  - Old: `class StructLayout final : public TrailingObjects<StructLayout, TypeSize>`
  - New: `class StructLayout final : private TrailingObjects<StructLayout, TypeSize>`
  - Grep patterns: StructLayout, TrailingObjects, DataLayout
- **[llvm]** IRBuilder memory operation TBAA parameters removed
  - Old: `CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)`
  - New: `CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, ...)`
  - Grep patterns: CreateMemCpyInline, CreateMemTransferInst, TBAATag
- **[llvm]** Intrinsics.td objc claim autorelease intrinsics reordered
  - Old: `def int_objc_unsafeClaimAutoreleasedReturnValue (defined after int_objc_claimAutoreleasedReturnValue)`
  - New: `def int_objc_unsafeClaimAutoreleasedReturnValue (defined before int_objc_claimAutoreleasedReturnValue)`
  - Grep patterns: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
- **[llvm]** User class bit fields marked with LLVM_PREFERRED_TYPE
  - Old: `const bool HasHungOffUses : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1;`
  - Grep patterns: HasHungOffUses, HasDescriptor, LLVM_PREFERRED_TYPE
- **[llvm]** Metadata bit fields marked with LLVM_PREFERRED_TYPE
  - Old: `bool IsResizable : 1; bool IsLarge : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsLarge : 1;`
  - Grep patterns: IsResizable, IsLarge, LLVM_PREFERRED_TYPE
- **[llvm]** ModuleSummaryIndex bit fields marked with LLVM_PREFERRED_TYPE
  - Old: `bool HasTailCall : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned HasTailCall : 1;`
  - Grep patterns: HasTailCall, LLVM_PREFERRED_TYPE, ModuleSummaryIndex
- **[llvm]** ImmutableSet bit fields marked with LLVM_PREFERRED_TYPE
  - Old: `bool IsMutable : 1; bool IsDigestCached : 1; bool IsCanonicalized : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsDigestCached : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsCanonicalized : 1;`
  - Grep patterns: IsMutable, IsDigestCached, IsCanonicalized, LLVM_PREFERRED_TYPE
- **[llvm]** Support headers marked with LLVM_ABI for AArch64, ARM, CSKY attributes
  - Old: `static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();`
  - New: `LLVM_ABI static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();`
  - Grep patterns: AArch64AttributeParser, ARMAttributeParser, CSKYAttributeParser, LLVM_ABI
- **[llvm]** ARMWinEH SavedRegisterMask marked with LLVM_ABI
  - Old: `std::pair<uint16_t, uint32_t> SavedRegisterMask(const RuntimeFunction &RF, bool Prologue = true);`
  - New: `LLVM_ABI std::pair<uint16_t, uint32_t> SavedRegisterMask(const RuntimeFunction &RF, bool Prologue = true);`
  - Grep patterns: SavedRegisterMask, ARMWinEH, LLVM_ABI
- **[llvm]** Allocator printBumpPtrAllocatorStats marked with LLVM_ABI
  - Old: `void printBumpPtrAllocatorStats(unsigned NumSlabs, size_t BytesAllocated, size_t NumAllocs);`
  - New: `LLVM_ABI void printBumpPtrAllocatorStats(unsigned NumSlabs, size_t BytesAllocated, size_t NumAllocs);`
  - Grep patterns: printBumpPtrAllocatorStats, LLVM_ABI
- **[llvm]** BalancedPartitioning marked with LLVM_ABI
  - Old: `void run(std::vector<BPFunctionNode> &Nodes) const;`
  - New: `LLVM_ABI BalancedPartitioning(const BalancedPartitioningConfig &Config); LLVM_ABI void run(std::vector<BPFunctionNode> &Nodes) const;`
  - Grep patterns: BalancedPartitioning, LLVM_ABI
- **[llvm]** Base64 decoding marked with LLVM_ABI
  - Old: `llvm::Error decodeBase64(llvm::StringRef Input, std::vector<char> &Output);`
  - New: `LLVM_ABI llvm::Error decodeBase64(llvm::StringRef Input, std::vector<char> &Output);`
  - Grep patterns: decodeBase64, LLVM_ABI
- **[llvm]** BinaryStreamError marked with LLVM_ABI
  - Old: `class BinaryStreamError : public ErrorInfo<BinaryStreamError>`
  - New: `class LLVM_ABI BinaryStreamError : public ErrorInfo<BinaryStreamError>`
  - Grep patterns: BinaryStreamError, LLVM_ABI
- **[llvm]** BlockFrequency printRelativeBlockFreq marked with LLVM_ABI
  - Old: `void printRelativeBlockFreq(raw_ostream &OS, BlockFrequency EntryFreq, BlockFrequency Freq);`
  - New: `LLVM_ABI void printRelativeBlockFreq(raw_ostream &OS, BlockFrequency EntryFreq, BlockFrequency Freq);`
  - Grep patterns: printRelativeBlockFreq, LLVM_ABI
- **[llvm]** BranchProbability constructor and methods marked with LLVM_ABI
  - Old: `static BranchProbability getBranchProbability(uint64_t Numerator, uint64_t Denominator);`
  - New: `LLVM_ABI BranchProbability(uint32_t Numerator, uint32_t Denominator); LLVM_ABI static BranchProbability getBranchProbability(uint64_t Numerator, uint64_t Denominator);`
  - Grep patterns: BranchProbability, LLVM_ABI
- **[llvm]** BuryPointer marked with LLVM_ABI
  - Old: `void BuryPointer(const void *Ptr);`
  - New: `LLVM_ABI void BuryPointer(const void *Ptr);`
  - Grep patterns: BuryPointer, LLVM_ABI
- **[llvm]** COM initialization marked with LLVM_ABI
  - Old: `explicit InitializeCOMRAII(COMThreadingMode Threading, bool SpeedOverMemory = false);`
  - New: `LLVM_ABI explicit InitializeCOMRAII(COMThreadingMode Threading, bool SpeedOverMemory = false);`
  - Grep patterns: InitializeCOMRAII, LLVM_ABI
- **[llvm]** CRC functions marked with LLVM_ABI
  - Old: `uint32_t crc32(ArrayRef<uint8_t> Data);`
  - New: `LLVM_ABI uint32_t crc32(ArrayRef<uint8_t> Data);`
  - Grep patterns: LLVM_ABI
- **[llvm]** CachePruning functions marked with LLVM_ABI
  - Old: `Expected<CachePruningPolicy> parseCachePruningPolicy(StringRef PolicyStr);`
  - New: `LLVM_ABI Expected<CachePruningPolicy> parseCachePruningPolicy(StringRef PolicyStr);`
  - Grep patterns: parseCachePruningPolicy, pruneCache, LLVM_ABI
- **[llvm]** Caching localCache marked with LLVM_ABI
  - Old: `Expected<FileCache> localCache(StringRef CachePath, StringRef TempDir, function_ref<Expected<AddStreamFn>(StringRef)> CacheHitCallback);`
  - New: `LLVM_ABI Expected<FileCache> localCache(StringRef CachePath, StringRef TempDir, function_ref<Expected<AddStreamFn>(StringRef)> CacheHitCallback);`
  - Grep patterns: localCache, LLVM_ABI
- **[llvm]** Chrono format functions marked with LLVM_ABI
  - Old: `static void format(const sys::TimePoint<> &TP, llvm::raw_ostream &OS, StringRef Style);`
  - New: `LLVM_ABI static void format(const sys::TimePoint<> &TP, llvm::raw_ostream &OS, StringRef Style);`
  - Grep patterns: format, Chrono, LLVM_ABI
- **[llvm]** Chrono unit specializations marked with LLVM_ABI
  - Old: `template <> struct unit<std::ratio<3600>> { static const char value[]; };`
  - New: `template <> struct unit<std::ratio<3600>> { LLVM_ABI static const char value[]; };`
  - Grep patterns: LLVM_ABI, Chrono
- **[llvm]** CommandLine classes and functions marked with LLVM_ABI and LLVM_TEMPLATE_ABI
  - Old: `class Option, class generic_parser_base, extern template class basic_parser<bool>`
  - New: `class LLVM_ABI Option, class LLVM_ABI generic_parser_base, extern template class LLVM_TEMPLATE_ABI basic_parser<bool>`
  - Grep patterns: LLVM_ABI, LLVM_TEMPLATE_ABI, CommandLine, Option, generic_parser_base
- **[mlir]** getBackwardSlice now returns LogicalResult instead of void
  - Old: `void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());`
  - New: `LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());`
  - Grep patterns: getBackwardSlice, SliceAnalysis, LogicalResult
- **[mlir]** getStridedElementPtr signature changed to include ConversionPatternRewriter
  - Old: `Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices);`
  - New: `Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices);`
  - Grep patterns: getStridedElementPtr, LLVMCommon, Pattern
- **[mlir]** foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
  - Old: `LogicalResult foldToMemrefToTensorPair(RewriterBase &rewriter, ...);`
  - New: `LogicalResult foldToBufferToTensorPair(RewriterBase &rewriter, ...);`
  - Grep patterns: foldToBufferToTensorPair, foldToMemrefToTensorPair, Bufferization
- **[mlir]** Polynomial dialect removed from CMakeLists
  - Old: `add_subdirectory(Polynomial)`
  - New: `(removed)`
  - Grep patterns: Polynomial, CMakeLists, add_subdirectory
- **[mlir]** Func pass declaration macro changed
  - Old: `#define GEN_PASS_DECL`
  - New: `#define GEN_PASS_DECL_DUPLICATEFUNCTIONELIMINATIONPASS`
  - Grep patterns: GEN_PASS_DECL, DuplicateFunctionElimination
- **[mlir]** LLVM legalize for export pass macro changed
  - Old: `#define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT`
  - New: `#define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORTPASS`
  - Grep patterns: GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT, LegalizeForExport
- **[mlir]** NVVM optimize for target pass moved to LLVM namespace
  - Old: `namespace NVVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET`
  - New: `namespace LLVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGETPASS`
  - Grep patterns: GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET, OptimizeForNVVM, namespace
- **[mlir]** LLVM request C wrappers pass macro changed
  - Old: `#define GEN_PASS_DECL_LLVMREQUESTCWRAPPERS`
  - New: `#define GEN_PASS_DECL_LLVMREQUESTCWRAPPERSPASS`
  - Grep patterns: GEN_PASS_DECL_LLVMREQUESTCWRAPPERS, RequestCWrappers
- **[mlir]** ROCDL vector type definitions refactored
  - Old: `def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>;`
  - New: `class ROCDL_ConcreteVector<Type elem, int length> : ..., def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>;`
  - Grep patterns: ROCDL_ConcreteVector, FixedVectorOfLengthAndType
- **[mlir]** ROCDL scale and convert operations documentation updated
  - Old: `let summary = "Scale and convert f16 to packed fp8 using stochastic rounding";`
  - New: `class ScaleArgInfo<TypeConstraint argTyVal, string typeName>, updated documentation`
  - Grep patterns: ScaleArgInfo, stochastic rounding
- **[mlir]** OpenACC privatization recipe attributes renamed
  - Old: `OptionalAttr<SymbolRefArrayAttr>:$privatizations, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizations`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes`
  - Grep patterns: privatizationRecipes, firstprivatizationRecipes, OpenACC
- **[mlir]** StaticValueUtils isZeroIndex renamed to isZeroInteger
  - Old: `bool isZeroIndex(OpFoldResult v);`
  - New: `bool isZeroInteger(OpFoldResult v), bool isOneInteger(OpFoldResult v);`
  - Grep patterns: isZeroInteger, isOneInteger, StaticValueUtils
- **[mlir]** Vector getDpsInitsMutable changed from getSourceMutable to getBaseMutable
  - Old: `MutableOperandRange getDpsInitsMutable() { return getSourceMutable(); }`
  - New: `MutableOperandRange getDpsInitsMutable() { return getBaseMutable(); }`
  - Grep patterns: getDpsInitsMutable, getBaseMutable, Vector
- **[mlir]** X86Vector intrinsic operands method signature changed
  - Old: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&);`
  - New: `SmallVector<Value> getIntrinsicOperands(::mlir::ArrayRef<Value> operands, const LLVMTypeConverter&);`
  - Grep patterns: getIntrinsicOperands, X86Vector
- **[mlir]** XeGPU lane layout and data types changed to int32_t
  - Old: `AttrBuilder<(ins "llvm::ArrayRef<int>": $lane_layout, "llvm::ArrayRef<int>": $lane_data)`
  - New: `AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $lane_layout, "llvm::ArrayRef<int32_t>": $lane_data)`
  - Grep patterns: lane_layout, lane_data

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ABI macro added to public API functions for ABI stability
OLD_API: void print(llvm::raw_ostream& OS) const;
NEW_API: LLVM_ABI void print(llvm::raw_ostream &OS) const;
GREP_PATTERNS: LLVM_ABI, print, APFixedPoint
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat and APInt constructors and methods marked with LLVM_ABI
OLD_API: IEEEFloat(const fltSemantics &);
NEW_API: LLVM_ABI IEEEFloat(const fltSemantics &);
GREP_PATTERNS: IEEEFloat, LLVM_ABI, APFloat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt arithmetic operations marked with LLVM_ABI
OLD_API: APInt udiv(const APInt &RHS) const;
NEW_API: LLVM_ABI APInt udiv(const APInt &RHS) const;
GREP_PATTERNS: udiv, sdiv, urem, srem, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef utility functions marked with LLVM_ABI
OLD_API: bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);
NEW_API: LLVM_ABI bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);
GREP_PATTERNS: getAsUnsignedInteger, getAsSignedInteger, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine parser functions marked with LLVM_ABI
OLD_API: bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");
NEW_API: LLVM_ABI bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");
GREP_PATTERNS: ParseCommandLineOptions, LLVM_ABI, CommandLine
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BinaryStream reader/writer functions marked with LLVM_ABI
OLD_API: explicit BinaryStreamReader(BinaryStreamRef Ref);
NEW_API: LLVM_ABI explicit BinaryStreamReader(BinaryStreamRef Ref);
GREP_PATTERNS: BinaryStreamReader, BinaryStreamWriter, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FoldingSet operations marked with LLVM_ABI
OLD_API: explicit FoldingSetBase(unsigned Log2InitSize = 6);
NEW_API: LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);
GREP_PATTERNS: FoldingSetBase, FoldingSetNodeID, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector and SmallPtrSet marked with LLVM_ABI
OLD_API: void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);
NEW_API: LLVM_ABI void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);
GREP_PATTERNS: mallocForGrow, grow_pod, SmallPtrSetImplBase, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Statistic registration functions marked with LLVM_ABI
OLD_API: void RegisterStatistic();
NEW_API: LLVM_ABI void RegisterStatistic();
GREP_PATTERNS: RegisterStatistic, EnableStatistics, PrintStatistics, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compression functions marked with LLVM_ABI
OLD_API: bool isAvailable();
NEW_API: LLVM_ABI bool isAvailable();
GREP_PATTERNS: compress, decompress, isAvailable, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ICU and Iconv support added to CMake configuration
OLD_API: (no prior ICU/Iconv checks in config-ix.cmake)
NEW_API: find_package(ICU COMPONENTS uc i18n), find_package(Iconv), HAVE_ICU, HAVE_ICONV
GREP_PATTERNS: LLVM_ENABLE_ICU, LLVM_ENABLE_ICONV, HAVE_ICU, HAVE_ICONV
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFixedPoint conversion methods now require FixedPointSemantics parameter
OLD_API: static APFixedPoint getFromIntValue(const APSInt &Value, bool *Overflow = nullptr);
NEW_API: LLVM_ABI static APFixedPoint getFromIntValue(const APSInt &Value, const FixedPointSemantics &DstFXSema, bool *Overflow = nullptr);
GREP_PATTERNS: getFromIntValue, getFromFloatValue, FixedPointSemantics
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat friend functions marked with LLVM_ABI_FRIEND
OLD_API: friend int ilogb(const IEEEFloat &Arg);
NEW_API: LLVM_ABI_FRIEND friend int ilogb(const IEEEFloat &Arg);
GREP_PATTERNS: LLVM_ABI_FRIEND, ilogb, scalbn, frexp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt clearBits method added
OLD_API: (no clearBits method)
NEW_API: void clearBits(unsigned LoBit, unsigned HiBit)
GREP_PATTERNS: clearBits, setBitsSlowCase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value.def constant ordering changed
OLD_API: HANDLE_GLOBAL_VALUE(Function), HANDLE_CONSTANT(BlockAddress), HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function)
NEW_API: HANDLE_CONSTANT(ConstantArray), HANDLE_GLOBAL_VALUE(Function), HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue)
GREP_PATTERNS: Value.def, ConstantFirstVal, ConstantLastVal
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout StructLayout changed from public to private TrailingObjects
OLD_API: class StructLayout final : public TrailingObjects<StructLayout, TypeSize>
NEW_API: class StructLayout final : private TrailingObjects<StructLayout, TypeSize>
GREP_PATTERNS: StructLayout, TrailingObjects, DataLayout
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createVariantMemberType method added
OLD_API: (no createVariantMemberType method)
NEW_API: DIDerivedType *createVariantMemberType(DIScope *Scope, DINodeArray Elements, Constant *Discriminant, DIType *Ty);
GREP_PATTERNS: createVariantMemberType, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout address size methods added
OLD_API: (no getAddressSize, getAddressSizeInBits, getAddressType methods)
NEW_API: unsigned getAddressSize(unsigned AS), unsigned getAddressSizeInBits(unsigned AS), IntegerType *getAddressType(LLVMContext &C, unsigned AddressSpace)
GREP_PATTERNS: getAddressSize, getAddressSizeInBits, getAddressType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder memory operation TBAA parameters removed
OLD_API: CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)
NEW_API: CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, ...)
GREP_PATTERNS: CreateMemCpyInline, CreateMemTransferInst, TBAATag
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InlineAsm getter methods added
OLD_API: (no getAsmString, getConstraintString methods)
NEW_API: StringRef getAsmString() const, StringRef getConstraintString() const
GREP_PATTERNS: getAsmString, getConstraintString, InlineAsm
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td objc claim autorelease intrinsics reordered
OLD_API: def int_objc_unsafeClaimAutoreleasedReturnValue (defined after int_objc_claimAutoreleasedReturnValue)
NEW_API: def int_objc_unsafeClaimAutoreleasedReturnValue (defined before int_objc_claimAutoreleasedReturnValue)
GREP_PATTERNS: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler hybrid patchable target suffix constant added
OLD_API: (no HybridPatchableTargetSuffix constant)
NEW_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target";
GREP_PATTERNS: HybridPatchableTargetSuffix, Mangler
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: User class bit fields marked with LLVM_PREFERRED_TYPE
OLD_API: const bool HasHungOffUses : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1;
GREP_PATTERNS: HasHungOffUses, HasDescriptor, LLVM_PREFERRED_TYPE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata bit fields marked with LLVM_PREFERRED_TYPE
OLD_API: bool IsResizable : 1; bool IsLarge : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsLarge : 1;
GREP_PATTERNS: IsResizable, IsLarge, LLVM_PREFERRED_TYPE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex bit fields marked with LLVM_PREFERRED_TYPE
OLD_API: bool HasTailCall : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned HasTailCall : 1;
GREP_PATTERNS: HasTailCall, LLVM_PREFERRED_TYPE, ModuleSummaryIndex
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ImmutableSet bit fields marked with LLVM_PREFERRED_TYPE
OLD_API: bool IsMutable : 1; bool IsDigestCached : 1; bool IsCanonicalized : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsDigestCached : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsCanonicalized : 1;
GREP_PATTERNS: IsMutable, IsDigestCached, IsCanonicalized, LLVM_PREFERRED_TYPE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support headers marked with LLVM_ABI for AArch64, ARM, CSKY attributes
OLD_API: static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();
NEW_API: LLVM_ABI static std::vector<SubsectionAndTagToTagName> &returnTagsNamesMap();
GREP_PATTERNS: AArch64AttributeParser, ARMAttributeParser, CSKYAttributeParser, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ARMWinEH SavedRegisterMask marked with LLVM_ABI
OLD_API: std::pair<uint16_t, uint32_t> SavedRegisterMask(const RuntimeFunction &RF, bool Prologue = true);
NEW_API: LLVM_ABI std::pair<uint16_t, uint32_t> SavedRegisterMask(const RuntimeFunction &RF, bool Prologue = true);
GREP_PATTERNS: SavedRegisterMask, ARMWinEH, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Allocator printBumpPtrAllocatorStats marked with LLVM_ABI
OLD_API: void printBumpPtrAllocatorStats(unsigned NumSlabs, size_t BytesAllocated, size_t NumAllocs);
NEW_API: LLVM_ABI void printBumpPtrAllocatorStats(unsigned NumSlabs, size_t BytesAllocated, size_t NumAllocs);
GREP_PATTERNS: printBumpPtrAllocatorStats, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BalancedPartitioning marked with LLVM_ABI
OLD_API: void run(std::vector<BPFunctionNode> &Nodes) const;
NEW_API: LLVM_ABI BalancedPartitioning(const BalancedPartitioningConfig &Config); LLVM_ABI void run(std::vector<BPFunctionNode> &Nodes) const;
GREP_PATTERNS: BalancedPartitioning, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Base64 decoding marked with LLVM_ABI
OLD_API: llvm::Error decodeBase64(llvm::StringRef Input, std::vector<char> &Output);
NEW_API: LLVM_ABI llvm::Error decodeBase64(llvm::StringRef Input, std::vector<char> &Output);
GREP_PATTERNS: decodeBase64, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BinaryStreamError marked with LLVM_ABI
OLD_API: class BinaryStreamError : public ErrorInfo<BinaryStreamError>
NEW_API: class LLVM_ABI BinaryStreamError : public ErrorInfo<BinaryStreamError>
GREP_PATTERNS: BinaryStreamError, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BlockFrequency printRelativeBlockFreq marked with LLVM_ABI
OLD_API: void printRelativeBlockFreq(raw_ostream &OS, BlockFrequency EntryFreq, BlockFrequency Freq);
NEW_API: LLVM_ABI void printRelativeBlockFreq(raw_ostream &OS, BlockFrequency EntryFreq, BlockFrequency Freq);
GREP_PATTERNS: printRelativeBlockFreq, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BranchProbability constructor and methods marked with LLVM_ABI
OLD_API: static BranchProbability getBranchProbability(uint64_t Numerator, uint64_t Denominator);
NEW_API: LLVM_ABI BranchProbability(uint32_t Numerator, uint32_t Denominator); LLVM_ABI static BranchProbability getBranchProbability(uint64_t Numerator, uint64_t Denominator);
GREP_PATTERNS: BranchProbability, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BuryPointer marked with LLVM_ABI
OLD_API: void BuryPointer(const void *Ptr);
NEW_API: LLVM_ABI void BuryPointer(const void *Ptr);
GREP_PATTERNS: BuryPointer, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: COM initialization marked with LLVM_ABI
OLD_API: explicit InitializeCOMRAII(COMThreadingMode Threading, bool SpeedOverMemory = false);
NEW_API: LLVM_ABI explicit InitializeCOMRAII(COMThreadingMode Threading, bool SpeedOverMemory = false);
GREP_PATTERNS: InitializeCOMRAII, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CRC functions marked with LLVM_ABI
OLD_API: uint32_t crc32(ArrayRef<uint8_t> Data);
NEW_API: LLVM_ABI uint32_t crc32(ArrayRef<uint8_t> Data);
GREP_PATTERNS: crc32, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CachePruning functions marked with LLVM_ABI
OLD_API: Expected<CachePruningPolicy> parseCachePruningPolicy(StringRef PolicyStr);
NEW_API: LLVM_ABI Expected<CachePruningPolicy> parseCachePruningPolicy(StringRef PolicyStr);
GREP_PATTERNS: parseCachePruningPolicy, pruneCache, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Caching localCache marked with LLVM_ABI
OLD_API: Expected<FileCache> localCache(StringRef CachePath, StringRef TempDir, function_ref<Expected<AddStreamFn>(StringRef)> CacheHitCallback);
NEW_API: LLVM_ABI Expected<FileCache> localCache(StringRef CachePath, StringRef TempDir, function_ref<Expected<AddStreamFn>(StringRef)> CacheHitCallback);
GREP_PATTERNS: localCache, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Chrono format functions marked with LLVM_ABI
OLD_API: static void format(const sys::TimePoint<> &TP, llvm::raw_ostream &OS, StringRef Style);
NEW_API: LLVM_ABI static void format(const sys::TimePoint<> &TP, llvm::raw_ostream &OS, StringRef Style);
GREP_PATTERNS: format, Chrono, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Chrono unit specializations marked with LLVM_ABI
OLD_API: template <> struct unit<std::ratio<3600>> { static const char value[]; };
NEW_API: template <> struct unit<std::ratio<3600>> { LLVM_ABI static const char value[]; };
GREP_PATTERNS: unit, LLVM_ABI, Chrono
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine classes and functions marked with LLVM_ABI and LLVM_TEMPLATE_ABI
OLD_API: class Option, class generic_parser_base, extern template class basic_parser<bool>
NEW_API: class LLVM_ABI Option, class LLVM_ABI generic_parser_base, extern template class LLVM_TEMPLATE_ABI basic_parser<bool>
GREP_PATTERNS: LLVM_ABI, LLVM_TEMPLATE_ABI, CommandLine, Option, generic_parser_base
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: getBackwardSlice now returns LogicalResult instead of void
OLD_API: void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());
NEW_API: LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());
GREP_PATTERNS: getBackwardSlice, SliceAnalysis, LogicalResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: getStridedElementPtr signature changed to include ConversionPatternRewriter
OLD_API: Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices);
NEW_API: Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices);
GREP_PATTERNS: getStridedElementPtr, LLVMCommon, Pattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
OLD_API: LogicalResult foldToMemrefToTensorPair(RewriterBase &rewriter, ...);
NEW_API: LogicalResult foldToBufferToTensorPair(RewriterBase &rewriter, ...);
GREP_PATTERNS: foldToBufferToTensorPair, foldToMemrefToTensorPair, Bufferization
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Polynomial dialect removed from CMakeLists
OLD_API: add_subdirectory(Polynomial)
NEW_API: (removed)
GREP_PATTERNS: Polynomial, CMakeLists, add_subdirectory
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func pass declaration macro changed
OLD_API: #define GEN_PASS_DECL
NEW_API: #define GEN_PASS_DECL_DUPLICATEFUNCTIONELIMINATIONPASS
GREP_PATTERNS: GEN_PASS_DECL, DuplicateFunctionElimination, Func
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU compilation attribute interface verifyTarget method added
OLD_API: (no verifyTarget method)
NEW_API: }], "::mlir::LogicalResult", "verifyTarget", (ins "::mlir::Operation *":$module)>
GREP_PATTERNS: verifyTarget, CompilationAttrInterfaces, GPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU promote shuffle to AMDGPU patterns function added
OLD_API: (no populateGpuPromoteShuffleToAMDGPUPatterns function)
NEW_API: void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateGpuPromoteShuffleToAMDGPUPatterns, GPU, Transforms
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM requires SM traits infrastructure added
OLD_API: (no NVVMRequiresSMTraits)
NEW_API: #include "mlir/Dialect/LLVMIR/NVVMRequiresSMTraits.h", struct NVVMCheckSMVersion, class NVVMRequiresSM
GREP_PATTERNS: NVVMRequiresSMTraits, NVVMCheckSMVersion, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM cp.async.bulk.global.shared.cta byteMask operand added
OLD_API: Optional<I64>:$l2CacheHint);
NEW_API: Optional<I64>:$l2CacheHint, Optional<I16>:$byteMask);
GREP_PATTERNS: CpAsyncBulkSharedCTAToGlobalOp, byteMask, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM DotAccumulate4WayType enum and intrinsic ID method added
OLD_API: (no DotAccumulate4WayType, no getIntrinsicID method)
NEW_API: def DotAccumulate4WayType : I32EnumAttr<"DotAccumulate4WayType", ...>, static llvm::Intrinsic::ID getIntrinsicID(...)
GREP_PATTERNS: DotAccumulate4WayType, getIntrinsicID, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM module verifyTarget method added
OLD_API: (no verifyTarget method)
NEW_API: LogicalResult verifyTarget(Operation *gpuModule);
GREP_PATTERNS: verifyTarget, NVVM, NVVMOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM legalize for export pass macro changed
OLD_API: #define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT
NEW_API: #define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORTPASS
GREP_PATTERNS: GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT, LegalizeForExport
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM optimize for target pass moved to LLVM namespace
OLD_API: namespace NVVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET
NEW_API: namespace LLVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGETPASS
GREP_PATTERNS: GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET, OptimizeForNVVM, namespace
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM request C wrappers pass macro changed
OLD_API: #define GEN_PASS_DECL_LLVMREQUESTCWRAPPERS
NEW_API: #define GEN_PASS_DECL_LLVMREQUESTCWRAPPERSPASS
GREP_PATTERNS: GEN_PASS_DECL_LLVMREQUESTCWRAPPERS, RequestCWrappers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL vector type definitions refactored
OLD_API: def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>;
NEW_API: class ROCDL_ConcreteVector<Type elem, int length> : ..., def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>;
GREP_PATTERNS: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDL
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL scale and convert operations documentation updated
OLD_API: let summary = "Scale and convert f16 to packed fp8 using stochastic rounding";
NEW_API: class ScaleArgInfo<TypeConstraint argTyVal, string typeName>, updated documentation
GREP_PATTERNS: ScaleArgInfo, ROCDL, stochastic rounding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC async operand device type attribute added
OLD_API: type($asyncOperands), $asyncOperandsDeviceType) `)`
NEW_API: type($asyncOperands), $asyncOperandsDeviceType, $asyncOnly)
GREP_PATTERNS: asyncOnly, asyncOperandsDeviceType, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC privatization recipe attributes renamed
OLD_API: OptionalAttr<SymbolRefArrayAttr>:$privatizations, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizations
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes
GREP_PATTERNS: privatizationRecipes, firstprivatizationRecipes, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP reduction byref and private barrier attributes added
OLD_API: type($reduction_vars), $reduction_syms) attr-dict
NEW_API: type($reduction_vars), $reduction_byref, $reduction_syms) attr-dict, type($private_vars), $private_syms, $private_needs_barrier) attr-dict
GREP_PATTERNS: reduction_byref, private_needs_barrier, OpenMP
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg batch reduce matmul operation added
OLD_API: (no batch_reduce_matmul operation)
NEW_API: def BatchReduceMatmulOp : Linalg_Op<"batch_reduce_matmul", ...>, with region builder and indexing maps
GREP_PATTERNS: batch_reduce_matmul, BatchReduceMatmulOp, Linalg
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef view source and mixed output shape methods added
OLD_API: (no getViewSource, getMixedOutputShape methods)
NEW_API: Value getViewSource() { return getMemref(); }, SmallVector<OpFoldResult> getMixedOutputShape()
GREP_PATTERNS: getViewSource, getMixedOutputShape, MemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef flatten memref pass added
OLD_API: (no flatten-memref pass)
NEW_API: def FlattenMemrefsPass : Pass<"flatten-memref">
GREP_PATTERNS: FlattenMemrefsPass, flatten-memref, MemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor fold tensor subset ops pass added
OLD_API: (no fold-tensor-subset-ops pass)
NEW_API: def FoldTensorSubsetOpsPass : Pass<"fold-tensor-subset-ops">
GREP_PATTERNS: FoldTensorSubsetOpsPass, fold-tensor-subset-ops, Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa profile compliance stringifyTypeInfo method added
OLD_API: (no stringifyTypeInfo method)
NEW_API: static llvm::SmallString<7> stringifyTypeInfo(const TypeInfo &typeInfo);
GREP_PATTERNS: stringifyTypeInfo, TosaProfileCompliance
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StaticValueUtils isZeroIndex renamed to isZeroInteger
OLD_API: bool isZeroIndex(OpFoldResult v);
NEW_API: bool isZeroInteger(OpFoldResult v), bool isOneInteger(OpFoldResult v);
GREP_PATTERNS: isZeroInteger, isOneInteger, StaticValueUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector getDpsInitsMutable changed from getSourceMutable to getBaseMutable
OLD_API: MutableOperandRange getDpsInitsMutable() { return getSourceMutable(); }
NEW_API: MutableOperandRange getDpsInitsMutable() { return getBaseMutable(); }
GREP_PATTERNS: getDpsInitsMutable, getBaseMutable, Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector intrinsic operands method signature changed
OLD_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&);
NEW_API: SmallVector<Value> getIntrinsicOperands(::mlir::ArrayRef<Value> operands, const LLVMTypeConverter&);
GREP_PATTERNS: getIntrinsicOperands, X86Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU lane layout and data types changed to int32_t
OLD_API: AttrBuilder<(ins "llvm::ArrayRef<int>": $lane_layout, "llvm::ArrayRef<int>": $lane_data)
NEW_API: AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $lane_layout, "llvm::ArrayRef<int32_t>": $lane_data)
GREP_PATTERNS: lane_layout, lane_data, int32_t, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout order attribute added
OLD_API: (no order attribute in LayoutAttr)
NEW_API: AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $lane_layout, "llvm::ArrayRef<int32_t>": $lane_data, "llvm::ArrayRef<int32_t>": $order)
GREP_PATTERNS: order, LayoutAttr, XeGPU
---

CATEGORY: breaking