# LLVM Changelog Analysis
**From:** d78ff5f6a9c1
**To:** eda3e96b401a

## Breaking Changes

- **[llvm]** APFloat and IEEEFloat constructors and methods marked with LLVM_ABI
  - Old: `IEEEFloat(const fltSemantics &);`
  - New: `LLVM_ABI IEEEFloat(const fltSemantics &);`
  - Grep patterns: IEEEFloat, DoubleAPFloat, LLVM_ABI, opStatus
- **[llvm]** APInt arithmetic and manipulation methods marked with LLVM_ABI
  - Old: `APInt udiv(const APInt &RHS) const;`
  - New: `LLVM_ABI APInt udiv(const APInt &RHS) const;`
  - Grep patterns: LLVM_ABI
- **[llvm]** APSInt Profile method marked with LLVM_ABI
  - Old: `void Profile(FoldingSetNodeID &ID) const;`
  - New: `LLVM_ABI void Profile(FoldingSetNodeID &ID) const;`
  - Grep patterns: APSInt, Profile, LLVM_ABI
- **[llvm]** StringRef string search and manipulation methods marked with LLVM_ABI
  - Old: `size_t find(StringRef Str, size_t From = 0) const;`
  - New: `LLVM_ABI size_t find(StringRef Str, size_t From = 0) const;`
  - Grep patterns: StringRef, find_first_of, LLVM_ABI
- **[llvm]** CommandLine parser classes and functions marked with LLVM_ABI
  - Old: `class Option {`
  - New: `class LLVM_ABI Option {`
  - Grep patterns: CommandLine, Option, parser, LLVM_ABI, LLVM_TEMPLATE_ABI
- **[llvm]** BinaryStream reader/writer classes marked with LLVM_ABI
  - Old: `explicit BinaryStreamReader(BinaryStreamRef Ref);`
  - New: `LLVM_ABI explicit BinaryStreamReader(BinaryStreamRef Ref);`
  - Grep patterns: BinaryStreamReader, BinaryStreamWriter, BinaryStreamRef, LLVM_ABI
- **[llvm]** FoldingSet base class methods marked with LLVM_ABI
  - Old: `explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - New: `LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - Grep patterns: FoldingSetBase, FoldingSetNodeID, LLVM_ABI
- **[llvm]** Statistic registration and printing functions marked with LLVM_ABI
  - Old: `void EnableStatistics(bool DoPrintOnExit = true);`
  - New: `LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);`
  - Grep patterns: Statistic, EnableStatistics, PrintStatistics, LLVM_ABI
- **[llvm]** StringExtras utility functions marked with LLVM_ABI
  - Old: `void SplitString(StringRef Source, SmallVectorImpl<StringRef> &OutFragments, StringRef Delimiters = " \t\n\v\f\r");`
  - New: `LLVM_ABI void SplitString(StringRef Source, SmallVectorImpl<StringRef> &OutFragments, StringRef Delimiters = " \t\n\v\f\r");`
  - Grep patterns: SplitString, printEscapedString, convertToSnakeFromCamelCase, LLVM_ABI
- **[llvm]** StringMap implementation methods marked with LLVM_ABI
  - Old: `StringMapImpl(unsigned InitSize, unsigned ItemSize);`
  - New: `LLVM_ABI StringMapImpl(unsigned InitSize, unsigned ItemSize);`
  - Grep patterns: StringMapImpl, RehashTable, LookupBucketFor, LLVM_ABI
- **[llvm]** Twine string conversion methods marked with LLVM_ABI
  - Old: `void toVector(SmallVectorImpl<char> &Out) const;`
  - New: `LLVM_ABI void toVector(SmallVectorImpl<char> &Out) const;`
  - Grep patterns: toVector, toNullTerminatedStringRef, LLVM_ABI, LLVM_DUMP_METHOD
- **[llvm]** Support module functions marked with LLVM_ABI for compression, CRC, and other utilities
  - Old: `bool isAvailable();`
  - New: `LLVM_ABI bool isAvailable();`
  - Grep patterns: Compression, BinaryStreamError, BuryPointer, LLVM_ABI
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects inheritance
  - Old: `class StructLayout final : public TrailingObjects<StructLayout, TypeSize>`
  - New: `class StructLayout final : private TrailingObjects<StructLayout, TypeSize>`
  - Grep patterns: StructLayout, TrailingObjects, DataLayout
- **[llvm]** Value.def reordered constant value definitions
  - Old: `HANDLE_GLOBAL_VALUE(Function) ... HANDLE_CONSTANT(BlockAddress) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function)`
  - New: `HANDLE_CONSTANT(ConstantArray) ... HANDLE_GLOBAL_VALUE(Function) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue)`
  - Grep patterns: Value.def, HANDLE_CONSTANT, HANDLE_GLOBAL_VALUE, ConstantFirstVal
- **[llvm]** IRBuilder memory intrinsic methods removed TBAATag parameter
  - Old: `CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)`
  - New: `CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, ...)`
  - Grep patterns: CreateMemCpyInline, CreateMemTransferInst, CreateElementUnorderedAtomicMemSet, TBAATag
- **[llvm]** Intrinsics.td objc intrinsic definitions reordered
  - Old: `def int_objc_unsafeClaimAutoreleasedReturnValue (before def int_objc_claimAutoreleasedReturnValue)`
  - New: `def int_objc_claimAutoreleasedReturnValue (before def int_objc_unsafeClaimAutoreleasedReturnValue)`
  - Grep patterns: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
- **[mlir]** MLIR dataflow analysis virtual methods changed from return void to return void (no-op)
  - Old: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }`
  - New: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}`
  - Grep patterns: buildOperationEquivalentLatticeAnchor, initializeEquivalentLatticeAnchor
- **[mlir]** SliceAnalysis getBackwardSlice changed return type from void to LogicalResult
  - Old: `void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)`
  - New: `LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)`
  - Grep patterns: getBackwardSlice, SliceAnalysis
- **[mlir]** LLVMCommon Pattern intrinsic rewrite and getStridedElementPtr signature changes
  - Old: `Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - New: `Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - Grep patterns: getStridedElementPtr, intrinsicRewrite, LLVMCommon
- **[mlir]** AMX dialect CMakeLists.txt changed from conversion generation to interface generation
  - Old: `mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions)`
  - New: `add_mlir_interface(AMXInterfaces)`
  - Grep patterns: AMXConversions.inc, AMXInterfaces, add_mlir_interface
- **[mlir]** Bufferization foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
  - Old: `LogicalResult foldToMemrefToTensorPair(RewriterBase &rewriter, ...)`
  - New: `LogicalResult foldToBufferToTensorPair(RewriterBase &rewriter, ...)`
  - Grep patterns: foldToMemrefToTensorPair, foldToBufferToTensorPair
- **[mlir]** Polynomial dialect removed from CMakeLists.txt
  - Old: `add_subdirectory(Polynomial)`
  - New: `(removed)`
  - Grep patterns: Polynomial, add_subdirectory
- **[mlir]** Func dialect DuplicateFunctionEliminationPass macro name changed
  - Old: `#define GEN_PASS_DECL`
  - New: `#define GEN_PASS_DECL_DUPLICATEFUNCTIONELIMINATIONPASS`
  - Grep patterns: GEN_PASS_DECL, DuplicateFunctionEliminationPass
- **[mlir]** NVVM dialect intrinsic generation refactored with IDArgPair and getIntrinsicIDAndArgs
  - Old: `createIntrinsicCall(builder, llvm::Intrinsic::nvvm_barrier, ...)`
  - New: `static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: IDArgPair, getIntrinsicIDAndArgs, CpAsyncBulkSharedCTAToGlobalOp
- **[mlir]** LLVMIR LegalizeForExport pass macro name changed
  - Old: `#define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT`
  - New: `#define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORTPASS`
  - Grep patterns: GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT, LegalizeForExport
- **[mlir]** LLVMIR OptimizeForNVVM pass moved to LLVM namespace and macro renamed
  - Old: `namespace NVVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET`
  - New: `namespace LLVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGETPASS`
  - Grep patterns: NVVMOptimizeForTarget, OptimizeForNVVM, namespace LLVM
- **[mlir]** LLVMIR RequestCWrappers pass macro name changed
  - Old: `#define GEN_PASS_DECL_LLVMREQUESTCWRAPPERS`
  - New: `#define GEN_PASS_DECL_LLVMREQUESTCWRAPPERSPASS`
  - Grep patterns: GEN_PASS_DECL_LLVMREQUESTCWRAPPERS, RequestCWrappers
- **[mlir]** OpenACC dialect async operand formatting changed
  - Old: `type($asyncOperands), $asyncOperandsDeviceType) `)``
  - New: `type($asyncOperands), $asyncOperandsDeviceType, $asyncOnly)`
  - Grep patterns: asyncOperands, asyncOperandsDeviceType, asyncOnly, OpenACC
- **[mlir]** OpenACC privatizations and firstprivatizations renamed to recipes
  - Old: `OptionalAttr<SymbolRefArrayAttr>:$privatizations, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizations`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes`
  - Grep patterns: privatizations, firstprivatizations, privatizationRecipes, firstprivatizationRecipes
- **[mlir]** ROCDL vector type definitions refactored with ROCDL_ConcreteVector class
  - Old: `def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>`
  - New: `class ROCDL_ConcreteVector<Type elem, int length>, def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>`
  - Grep patterns: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDL_V2I16Type
- **[mlir]** ROCDL stochastic rounding operation descriptions updated
  - Old: `let summary = "Scale and convert f16 to packed fp8 using stochastic rounding"`
  - New: `(descriptions expanded with more detail about seed and byte selection)`
  - Grep patterns: stochastic rounding, Scale and convert
- **[mlir]** SPIRV NonUniformOps documentation updated with result type requirements
  - Old: `(minimal documentation)`
  - New: `Result Type must be a Boolean type, Value must be a scalar or vector of floating-point type`
  - Grep patterns: NonUniformOps, Result Type, Boolean type
- **[mlir]** Utils isZeroIndex renamed to isZeroInteger and isOneInteger added
  - Old: `bool isZeroIndex(OpFoldResult v);`
  - New: `bool isZeroInteger(OpFoldResult v), bool isOneInteger(OpFoldResult v)`
  - Grep patterns: isZeroIndex, isZeroInteger, isOneInteger
- **[mlir]** IR Properties.td hash_value call changed to unqualified lookup
  - Old: `[{::llvm::hash_value(::llvm::ArrayRef<}]`
  - New: `[{hash_value(::llvm::ArrayRef<}]`
  - Grep patterns: hash_value, Properties.td
- **[mlir]** FunctionInterfaces eraseResult return type changed to ::llvm::LogicalResult
  - Old: `LogicalResult eraseResult(unsigned resultIndex)`
  - New: `::llvm::LogicalResult eraseResult(unsigned resultIndex)`
  - Grep patterns: eraseResult, FunctionInterfaces
- **[mlir]** PDLL AST Nodes getArguments and getAttributes methods refactored
  - Old: `MutableArrayRef<Expr *> getArguments(), ArrayRef<Expr *> getArguments() const, MutableArrayRef<NamedAttributeDecl *> getAttributes() const`
  - New: `MutableArrayRef<Expr *> getArguments() { return getTrailingObjects(numArgs); }, ArrayRef<Expr *> getArguments() const { return getTrailingObjects(numArgs); }, ArrayRef<NamedAttributeDecl *> getAttributes() const`
  - Grep patterns: getArguments, getAttributes, getTrailingObjects

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ABI macro added to numerous ADT and Support API functions for ABI stability
OLD_API: void print(llvm::raw_ostream& OS) const;
NEW_API: LLVM_ABI void print(llvm::raw_ostream &OS) const;
GREP_PATTERNS: LLVM_ABI, print, fitsInFloatSemantics, convert, add, sub, mul, div
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat and IEEEFloat constructors and methods marked with LLVM_ABI
OLD_API: IEEEFloat(const fltSemantics &);
NEW_API: LLVM_ABI IEEEFloat(const fltSemantics &);
GREP_PATTERNS: IEEEFloat, DoubleAPFloat, LLVM_ABI, opStatus
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt arithmetic and manipulation methods marked with LLVM_ABI
OLD_API: APInt udiv(const APInt &RHS) const;
NEW_API: LLVM_ABI APInt udiv(const APInt &RHS) const;
GREP_PATTERNS: APInt, udiv, sdiv, urem, srem, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APSInt Profile method marked with LLVM_ABI
OLD_API: void Profile(FoldingSetNodeID &ID) const;
NEW_API: LLVM_ABI void Profile(FoldingSetNodeID &ID) const;
GREP_PATTERNS: APSInt, Profile, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef string search and manipulation methods marked with LLVM_ABI
OLD_API: size_t find(StringRef Str, size_t From = 0) const;
NEW_API: LLVM_ABI size_t find(StringRef Str, size_t From = 0) const;
GREP_PATTERNS: StringRef, find, rfind, find_first_of, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine parser classes and functions marked with LLVM_ABI
OLD_API: class Option {
NEW_API: class LLVM_ABI Option {
GREP_PATTERNS: CommandLine, Option, parser, LLVM_ABI, LLVM_TEMPLATE_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BinaryStream reader/writer classes marked with LLVM_ABI
OLD_API: explicit BinaryStreamReader(BinaryStreamRef Ref);
NEW_API: LLVM_ABI explicit BinaryStreamReader(BinaryStreamRef Ref);
GREP_PATTERNS: BinaryStreamReader, BinaryStreamWriter, BinaryStreamRef, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector DenseMapInfo specialization added
OLD_API: (no DenseMapInfo for SmallVector)
NEW_API: template <typename T, unsigned N> struct DenseMapInfo<llvm::SmallVector<T, N>>
GREP_PATTERNS: SmallVector, DenseMapInfo, getEmptyKey, getTombstoneKey
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FoldingSet base class methods marked with LLVM_ABI
OLD_API: explicit FoldingSetBase(unsigned Log2InitSize = 6);
NEW_API: LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);
GREP_PATTERNS: FoldingSetBase, FoldingSetNodeID, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Statistic registration and printing functions marked with LLVM_ABI
OLD_API: void EnableStatistics(bool DoPrintOnExit = true);
NEW_API: LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);
GREP_PATTERNS: Statistic, EnableStatistics, PrintStatistics, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringExtras utility functions marked with LLVM_ABI
OLD_API: void SplitString(StringRef Source, SmallVectorImpl<StringRef> &OutFragments, StringRef Delimiters = " \t\n\v\f\r");
NEW_API: LLVM_ABI void SplitString(StringRef Source, SmallVectorImpl<StringRef> &OutFragments, StringRef Delimiters = " \t\n\v\f\r");
GREP_PATTERNS: SplitString, printEscapedString, convertToSnakeFromCamelCase, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMap implementation methods marked with LLVM_ABI
OLD_API: StringMapImpl(unsigned InitSize, unsigned ItemSize);
NEW_API: LLVM_ABI StringMapImpl(unsigned InitSize, unsigned ItemSize);
GREP_PATTERNS: StringMapImpl, RehashTable, LookupBucketFor, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Twine string conversion methods marked with LLVM_ABI
OLD_API: void toVector(SmallVectorImpl<char> &Out) const;
NEW_API: LLVM_ABI void toVector(SmallVectorImpl<char> &Out) const;
GREP_PATTERNS: Twine, toVector, toNullTerminatedStringRef, LLVM_ABI, LLVM_DUMP_METHOD
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support module functions marked with LLVM_ABI for compression, CRC, and other utilities
OLD_API: bool isAvailable();
NEW_API: LLVM_ABI bool isAvailable();
GREP_PATTERNS: Compression, CRC, BinaryStreamError, BuryPointer, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout StructLayout changed from public to private TrailingObjects inheritance
OLD_API: class StructLayout final : public TrailingObjects<StructLayout, TypeSize>
NEW_API: class StructLayout final : private TrailingObjects<StructLayout, TypeSize>
GREP_PATTERNS: StructLayout, TrailingObjects, DataLayout
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value.def reordered constant value definitions
OLD_API: HANDLE_GLOBAL_VALUE(Function) ... HANDLE_CONSTANT(BlockAddress) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function)
NEW_API: HANDLE_CONSTANT(ConstantArray) ... HANDLE_GLOBAL_VALUE(Function) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue)
GREP_PATTERNS: Value.def, HANDLE_CONSTANT, HANDLE_GLOBAL_VALUE, ConstantFirstVal
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder memory intrinsic methods removed TBAATag parameter
OLD_API: CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)
NEW_API: CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, ...)
GREP_PATTERNS: CreateMemCpyInline, CreateMemTransferInst, CreateElementUnorderedAtomicMemSet, TBAATag
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td objc intrinsic definitions reordered
OLD_API: def int_objc_unsafeClaimAutoreleasedReturnValue (before def int_objc_claimAutoreleasedReturnValue)
NEW_API: def int_objc_claimAutoreleasedReturnValue (before def int_objc_unsafeClaimAutoreleasedReturnValue)
GREP_PATTERNS: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake ICU and Iconv configuration added
OLD_API: (no ICU/Iconv configuration)
NEW_API: LLVM_ENABLE_ICU, LLVM_ENABLE_ICONV, HAVE_ICU, HAVE_ICONV cmake variables
GREP_PATTERNS: LLVM_ENABLE_ICU, LLVM_ENABLE_ICONV, find_package(ICU), find_package(Iconv)
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR dataflow analysis virtual methods changed from return void to return void (no-op)
OLD_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }
NEW_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}
GREP_PATTERNS: buildOperationEquivalentLatticeAnchor, initializeEquivalentLatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis getBackwardSlice changed return type from void to LogicalResult
OLD_API: void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)
NEW_API: LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)
GREP_PATTERNS: getBackwardSlice, SliceAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern intrinsic rewrite and getStridedElementPtr signature changes
OLD_API: Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)
NEW_API: Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)
GREP_PATTERNS: getStridedElementPtr, intrinsicRewrite, LLVMCommon
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect intrinsic generation refactored with new interface methods
OLD_API: class AMX_IntrOp<string mnemonic, int numResults, list<Trait> traits = []>
NEW_API: std::string getIntrinsicName(), SmallVector<Value> getIntrinsicOperands(::mlir::ArrayRef<Value> operands, ...)
GREP_PATTERNS: AMX_IntrOp, getIntrinsicName, getIntrinsicOperands, AMXInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect CMakeLists.txt changed from conversion generation to interface generation
OLD_API: mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions)
NEW_API: add_mlir_interface(AMXInterfaces)
GREP_PATTERNS: AMXConversions.inc, AMXInterfaces, add_mlir_interface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect new pass for unsigned-when-equivalent transformation
OLD_API: (no ArithUnsignedWhenEquivalentPass)
NEW_API: def ArithUnsignedWhenEquivalentPass : Pass<"arith-unsigned-when-equivalent">
GREP_PATTERNS: ArithUnsignedWhenEquivalentPass, arith-unsigned-when-equivalent
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
OLD_API: LogicalResult foldToMemrefToTensorPair(RewriterBase &rewriter, ...)
NEW_API: LogicalResult foldToBufferToTensorPair(RewriterBase &rewriter, ...)
GREP_PATTERNS: foldToMemrefToTensorPair, foldToBufferToTensorPair
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization BufferizationState class added to public API
OLD_API: (BufferizationState was internal)
NEW_API: class BufferizationState (public in BufferizableOpInterface.h)
GREP_PATTERNS: BufferizationState, BufferizableOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization removeSymbol and insertSymbol functions added
OLD_API: (no removeSymbol/insertSymbol)
NEW_API: void removeSymbol(Operation *op, BufferizationState &state), void insertSymbol(Operation *op, BufferizationState &state)
GREP_PATTERNS: removeSymbol, insertSymbol, BufferizationState
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Polynomial dialect removed from CMakeLists.txt
OLD_API: add_subdirectory(Polynomial)
NEW_API: (removed)
GREP_PATTERNS: Polynomial, add_subdirectory
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect getFunctionPointerAlignmentIdentifier method added
OLD_API: (no getFunctionPointerAlignmentIdentifier)
NEW_API: StringAttr getFunctionPointerAlignmentIdentifier(MLIRContext *context) const;
GREP_PATTERNS: getFunctionPointerAlignmentIdentifier, DLTIAttrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect DuplicateFunctionEliminationPass macro name changed
OLD_API: #define GEN_PASS_DECL
NEW_API: #define GEN_PASS_DECL_DUPLICATEFUNCTIONELIMINATIONPASS
GREP_PATTERNS: GEN_PASS_DECL, DuplicateFunctionEliminationPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect CompilationAttrInterfaces verifyTarget method added
OLD_API: (no verifyTarget)
NEW_API: "::mlir::LogicalResult", "verifyTarget", (ins "::mlir::Operation *":$module)
GREP_PATTERNS: verifyTarget, CompilationAttrInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect new populateGpuPromoteShuffleToAMDGPUPatterns function
OLD_API: (no populateGpuPromoteShuffleToAMDGPUPatterns)
NEW_API: void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateGpuPromoteShuffleToAMDGPUPatterns, GPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMRequiresSMTraits new interface and CMakeLists.txt generation
OLD_API: (no NVVMRequiresSMTraits)
NEW_API: NVVMRequiresSMTraits.h.inc, NVVMRequiresSMTraits.cpp.inc, NVVMRequiresSMTraits.td
GREP_PATTERNS: NVVMRequiresSMTraits, NVVMCheckSMVersion, NVVMRequiresSM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMInterfaces forward declarations added
OLD_API: (no forward declarations)
NEW_API: class LLVMTypeConverter, class RewriterBase
GREP_PATTERNS: LLVMInterfaces, LLVMTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect intrinsic generation refactored with IDArgPair and getIntrinsicIDAndArgs
OLD_API: createIntrinsicCall(builder, llvm::Intrinsic::nvvm_barrier, ...)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: IDArgPair, getIntrinsicIDAndArgs, CpAsyncBulkSharedCTAToGlobalOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM CpAsyncBulkSharedCTAToGlobalOp byteMask operand added
OLD_API: Optional<I64>:$l2CacheHint);
NEW_API: Optional<I64>:$l2CacheHint, Optional<I16>:$byteMask);
GREP_PATTERNS: CpAsyncBulkSharedCTAToGlobalOp, byteMask, l2CacheHint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM verifyTarget method added to module
OLD_API: (no verifyTarget)
NEW_API: LogicalResult verifyTarget(Operation *gpuModule);
GREP_PATTERNS: verifyTarget, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LegalizeForExport pass macro name changed
OLD_API: #define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT
NEW_API: #define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORTPASS
GREP_PATTERNS: GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT, LegalizeForExport
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR OptimizeForNVVM pass moved to LLVM namespace and macro renamed
OLD_API: namespace NVVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET
NEW_API: namespace LLVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGETPASS
GREP_PATTERNS: NVVMOptimizeForTarget, OptimizeForNVVM, namespace LLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR RequestCWrappers pass macro name changed
OLD_API: #define GEN_PASS_DECL_LLVMREQUESTCWRAPPERS
NEW_API: #define GEN_PASS_DECL_LLVMREQUESTCWRAPPERSPASS
GREP_PATTERNS: GEN_PASS_DECL_LLVMREQUESTCWRAPPERS, RequestCWrappers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR Passes.td new pass definitions added
OLD_API: (no explicit pass definitions in Passes.td)
NEW_API: def LLVMLegalizeForExportPass, def NVVMOptimizeForTargetPass
GREP_PATTERNS: LLVMLegalizeForExportPass, NVVMOptimizeForTargetPass, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms BufferizationState forward declaration added
OLD_API: (no forward declaration)
NEW_API: class BufferizationState;
GREP_PATTERNS: BufferizationState, Linalg
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect getType and getViewSource methods added to ops
OLD_API: (no getType/getViewSource)
NEW_API: MemRefType getType(), Value getViewSource()
GREP_PATTERNS: getType, getViewSource, MemRefOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef FlattenMemrefsPass added
OLD_API: (no FlattenMemrefsPass)
NEW_API: def FlattenMemrefsPass : Pass<"flatten-memref">
GREP_PATTERNS: FlattenMemrefsPass, flatten-memref
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef populateFlattenMemrefsPatterns function added
OLD_API: (no populateFlattenMemrefsPatterns)
NEW_API: void populateFlattenMemrefsPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateFlattenMemrefsPatterns, MemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect async operand formatting changed
OLD_API: type($asyncOperands), $asyncOperandsDeviceType) `)`
NEW_API: type($asyncOperands), $asyncOperandsDeviceType, $asyncOnly)
GREP_PATTERNS: asyncOperands, asyncOperandsDeviceType, asyncOnly, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC privatizations and firstprivatizations renamed to recipes
OLD_API: OptionalAttr<SymbolRefArrayAttr>:$privatizations, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizations
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes
GREP_PATTERNS: privatizations, firstprivatizations, privatizationRecipes, firstprivatizationRecipes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP reduction_byref and private_needs_barrier attributes added
OLD_API: type($reduction_vars), $reduction_syms) attr-dict
NEW_API: type($reduction_vars), $reduction_byref, $reduction_syms) attr-dict
GREP_PATTERNS: reduction_byref, private_needs_barrier, OpenMP
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL vector type definitions refactored with ROCDL_ConcreteVector class
OLD_API: def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>
NEW_API: class ROCDL_ConcreteVector<Type elem, int length>, def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>
GREP_PATTERNS: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDL_V2I16Type
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL new vector types added (V2F32Type, V6I32Type, V8I32Type, V16F32Type, V32F16Type, V32BF16Type, V32F32Type)
OLD_API: (no V2F32Type, V6I32Type, etc.)
NEW_API: def ROCDL_V2F32Type, def ROCDL_V6I32Type, def ROCDL_V8I32Type, def ROCDL_V16F32Type, def ROCDL_V32F16Type, def ROCDL_V32BF16Type, def ROCDL_V32F32Type
GREP_PATTERNS: ROCDL_V2F32Type, ROCDL_V6I32Type, ROCDL_V8I32Type, ROCDL_V16F32Type, ROCDL_V32F16Type, ROCDL_V32BF16Type, ROCDL_V32F32Type
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL stochastic rounding operation descriptions updated
OLD_API: let summary = "Scale and convert f16 to packed fp8 using stochastic rounding"
NEW_API: (descriptions expanded with more detail about seed and byte selection)
GREP_PATTERNS: stochastic rounding, Scale and convert, ROCDL
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL ScaleArgInfo class added for type constraint information
OLD_API: (no ScaleArgInfo)
NEW_API: class ScaleArgInfo<TypeConstraint argTyVal, string typeName>
GREP_PATTERNS: ScaleArgInfo, TypeConstraint, ROCDL
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV NonUniformOps documentation updated with result type requirements
OLD_API: (minimal documentation)
NEW_API: Result Type must be a Boolean type, Value must be a scalar or vector of floating-point type
GREP_PATTERNS: NonUniformOps, Result Type, Boolean type, SPIRV
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV LayoutUtils MatrixType forward declaration and decorateType method added
OLD_API: (no MatrixType forward declaration)
NEW_API: class MatrixType, static Type decorateType(spirv::MatrixType matrixType, Size &size, ...)
GREP_PATTERNS: MatrixType, decorateType, LayoutUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor FoldTensorSubsetOpsPass added
OLD_API: (no FoldTensorSubsetOpsPass)
NEW_API: def FoldTensorSubsetOpsPass : Pass<"fold-tensor-subset-ops">
GREP_PATTERNS: FoldTensorSubsetOpsPass, fold-tensor-subset-ops
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dropGivenUnitDims utility function added
OLD_API: (no dropGivenUnitDims)
NEW_API: CollapseShapeOp dropGivenUnitDims(OpBuilder &b, Location loc, Value src, ...)
GREP_PATTERNS: dropGivenUnitDims, Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa stringifyTypeInfo function added
OLD_API: (no stringifyTypeInfo)
NEW_API: static llvm::SmallString<7> stringifyTypeInfo(const TypeInfo &typeInfo);
GREP_PATTERNS: stringifyTypeInfo, TosaProfileCompliance
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Utils isZeroIndex renamed to isZeroInteger and isOneInteger added
OLD_API: bool isZeroIndex(OpFoldResult v);
NEW_API: bool isZeroInteger(OpFoldResult v), bool isOneInteger(OpFoldResult v)
GREP_PATTERNS: isZeroIndex, isZeroInteger, isOneInteger
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect intrinsic generation refactored with new signature
OLD_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&);
NEW_API: SmallVector<Value> getIntrinsicOperands(::mlir::ArrayRef<Value> operands, ...)
GREP_PATTERNS: X86Vector, getIntrinsicOperands, getIntrinsicName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU UnrollOptions struct and related functions added
OLD_API: (no UnrollOptions)
NEW_API: struct UnrollOptions with FilterConstraintFnType, NativeShapeFnType, UnrolledTypeFnType
GREP_PATTERNS: UnrollOptions, FilterConstraintFnType, NativeShapeFnType, UnrolledTypeFnType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU populateXeGPUUnrollPatterns function added
OLD_API: (no populateXeGPUUnrollPatterns)
NEW_API: void populateXeGPUUnrollPatterns(RewritePatternSet &patterns, const UnrollOptions &options);
GREP_PATTERNS: populateXeGPUUnrollPatterns, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpImplementation parseSlash and parseOptionalSlash methods added
OLD_API: (no parseSlash/parseOptionalSlash)
NEW_API: virtual ParseResult parseSlash(), virtual ParseResult parseOptionalSlash()
GREP_PATTERNS: parseSlash, parseOptionalSlash, OpImplementation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Properties.td hash_value call changed to unqualified lookup
OLD_API: [{::llvm::hash_value(::llvm::ArrayRef<}]
NEW_API: [{hash_value(::llvm::ArrayRef<}]
GREP_PATTERNS: hash_value, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataLayoutInterfaces getDefaultFunctionPointerAlignment and getFunctionPointerAlignment added
OLD_API: (no getDefaultFunctionPointerAlignment/getFunctionPointerAlignment)
NEW_API: Attribute getDefaultFunctionPointerAlignment(DataLayoutEntryInterface entry), Attribute getFunctionPointerAlignment() const
GREP_PATTERNS: getDefaultFunctionPointerAlignment, getFunctionPointerAlignment, DataLayoutInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces eraseResult return type changed to ::llvm::LogicalResult
OLD_API: LogicalResult eraseResult(unsigned resultIndex)
NEW_API: ::llvm::LogicalResult eraseResult(unsigned resultIndex)
GREP_PATTERNS: eraseResult, FunctionInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDLL AST Nodes getArguments and getAttributes methods refactored
OLD_API: MutableArrayRef<Expr *> getArguments(), ArrayRef<Expr *> getArguments() const, MutableArrayRef<NamedAttributeDecl *> getAttributes() const
NEW_API: MutableArrayRef<Expr *> getArguments() { return getTrailingObjects(numArgs); }, ArrayRef<Expr *> getArguments() const { return getTrailingObjects(numArgs); }, ArrayRef<NamedAttributeDecl *> getAttributes() const
GREP_PATTERNS: getArguments, getAttributes, getTrailingObjects, PDLL
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake MLIR_IRDL_TO_CPP_EXE and IRDLToCpp.cmake added
OLD_API: (no MLIR_IRDL_TO_CPP_EXE)
NEW_API: set(MLIR_CONFIG_IRDL_TO_CPP_EXE mlir-irdl-to-cpp), add_irdl_to_cpp_target function
GREP_PATTERNS: MLIR_IRDL_TO_CPP_EXE, IRDLToCpp.cmake, add_irdl_to_cpp_target
---