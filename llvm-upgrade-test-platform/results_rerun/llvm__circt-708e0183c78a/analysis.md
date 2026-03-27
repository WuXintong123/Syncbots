# LLVM Changelog Analysis
**From:** 8f7dfc689c47
**To:** 681ecae9133b

## Breaking Changes

- **[llvm-ir]** IRBuilder lifetime intrinsic methods signature changed
  - Old: `CreateLifetimeStart(Value *Ptr, ConstantInt *Size = nullptr)`
  - New: `CreateLifetimeStart(Value *Ptr)`
  - Grep patterns: CreateLifetimeStart, CreateLifetimeEnd
- **[llvm-ir]** Instruction::dropUBImplyingAttrsAndMetadata signature changed
  - Old: `void dropUBImplyingAttrsAndMetadata()`
  - New: `void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})`
  - Grep patterns: dropUBImplyingAttrsAndMetadata
- **[llvm-ir]** Intrinsics::getDeclaration deprecated in favor of getOrInsertDeclaration
  - Old: `inline Function *getDeclaration(Module *M, ID id, ArrayRef<Type *> Tys = {})`
  - New: `(deprecated, use getOrInsertDeclaration)`
  - Grep patterns: getDeclaration, getOrInsertDeclaration
- **[llvm-adt]** DenseMap refactored with iterator_range bucket accessors
  - Old: `void moveFromOldBuckets(BucketT *OldBucketsBegin, BucketT *OldBucketsEnd)`
  - New: `void moveFromOldBuckets(iterator_range<BucketT *> OldBuckets)`
  - Grep patterns: moveFromOldBuckets, buckets(), inlineBuckets
- **[llvm-adt]** SmallPtrSet refactored with NumEntries replacing NumNonEmpty
  - Old: `unsigned NumNonEmpty`
  - New: `unsigned NumEntries`
  - Grep patterns: NumNonEmpty, NumEntries, small_buckets, buckets
- **[llvm-adt]** SmallPtrSet::reserve parameter renamed
  - Old: `void reserve(size_type NumEntries)`
  - New: `void reserve(size_type NewNumEntries)`
  - Grep patterns: reserve
- **[llvm-ir]** BasicBlock Number field initialization changed
  - Old: `unsigned Number = -1u`
  - New: `unsigned Number = ~0u`
  - Grep patterns: Number = -1u, Number = ~0u
- **[llvm-ir]** DebugInfo assignment marker API removed
  - Old: `class DbgAssignIt, AssignmentMarkerRange, getAssignmentMarkers`
  - New: `(removed)`
  - Grep patterns: DbgAssignIt, AssignmentMarkerRange, getAssignmentMarkers
- **[llvm-ir]** DebugInfoMetadata getAtomGroup/getAtomRank inlined
  - Old: `uint64_t getAtomGroup() const; uint8_t getAtomRank() const;`
  - New: `uint64_t getAtomGroup() const { return AtomGroup; } uint8_t getAtomRank() const { return AtomRank; }`
  - Grep patterns: getAtomGroup, getAtomRank
- **[llvm-ir]** IRBuilder CreateVectorInterleave marked LLVM_ABI
  - Old: `Value *CreateVectorInterleave(ArrayRef<Value *> Ops, const Twine &Name = "")`
  - New: `LLVM_ABI Value *CreateVectorInterleave(ArrayRef<Value *> Ops, const Twine &Name = "")`
  - Grep patterns: CreateVectorInterleave
- **[llvm-ir]** RuntimeLibcalls API refactored with lookup functions
  - Old: `static const char *getLibcallImplName(RTLIB::LibcallImpl CallImpl), RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const`
  - New: `static StringRef getLibcallImplName(RTLIB::LibcallImpl CallImpl), static iota_range<RTLIB::LibcallImpl> lookupLibcallImplName(StringRef Name)`
  - Grep patterns: getLibcallImplName, getSupportedLibcallImpl, lookupLibcallImplName, getLibcallName, getMemcpyName
- **[llvm-ir]** RuntimeLibcalls setTargetRuntimeLibcallSets signature extended
  - Old: `void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI)`
  - New: `void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)`
  - Grep patterns: setTargetRuntimeLibcallSets
- **[llvm-support]** Atomic.h functions marked LLVM_ABI
  - Old: `void MemoryFence(), cas_flag CompareAndSwap(volatile cas_flag* ptr, ...)`
  - New: `LLVM_ABI void MemoryFence(), LLVM_ABI cas_flag CompareAndSwap(volatile cas_flag *ptr, ...)`
  - Grep patterns: MemoryFence, CompareAndSwap
- **[llvm-support]** DebugLog macro refactored for file name handling
  - Old: `__SHORT_FILE__ macro, DEBUGLOG_WITH_STREAM_TYPE_AND_FILE using __SHORT_FILE__`
  - New: `__LLVM_FILE_NAME__ macro, DEBUGLOG_WITH_STREAM_TYPE_AND_FILE using __LLVM_FILE_NAME__`
  - Grep patterns: __SHORT_FILE__, __LLVM_FILE_NAME__, DEBUGLOG_WITH_STREAM_TYPE_AND_FILE
- **[llvm-support]** GraphWriter refactored with base class pattern
  - Old: `class GraphWriter { GraphWriter(raw_ostream &o, const GraphType &g, bool SN) }`
  - New: `template class GraphWriterBase, class GraphWriter : public GraphWriterBase<GraphType, GraphWriter<GraphType>>`
  - Grep patterns: GraphWriter, GraphWriterBase, emitEdge
- **[llvm-support]** SwapByteOrder IsLittleEndianHost changed to constexpr
  - Old: `static const bool IsLittleEndianHost = !IsBigEndianHost`
  - New: `constexpr bool IsLittleEndianHost = !IsBigEndianHost`
  - Grep patterns: IsLittleEndianHost
- **[mlir-llvm-common]** MemRefBuilder computeSizes refactored to computeSize
  - Old: `static void computeSizes(OpBuilder &builder, Location loc, ArrayRef<UnrankedMemRefDescriptor> values, ArrayRef<unsigned> addressSpaces, SmallVectorImpl<Value> &sizes)`
  - New: `static Value computeSize(OpBuilder &builder, Location loc, unsigned addressSpace)`
  - Grep patterns: computeSizes, computeSize
- **[mlir-llvm-common]** TypeConverter packFunctionResults signature extended
  - Old: `Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false) const`
  - New: `Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false, SmallVector<SmallVector<Type>> *groupedTypes = nullptr, ...) const`
  - Grep patterns: packFunctionResults
- **[mlir-llvm-common]** TypeConverter convertCallingConventionType refactored
  - Old: `Type convertCallingConventionType(Type type, bool useBarePointerCallConv = false) const`
  - New: `LogicalResult convertCallingConventionType(Type type, SmallVectorImpl<Type> &result, bool useBarePointerCallConv = false) const`
  - Grep patterns: convertCallingConventionType
- **[mlir-llvm-common]** TypeConverter promoteBarePtrsToDescriptors replaced with promoteOperands
  - Old: `void promoteBarePtrsToDescriptors(ConversionPatternRewriter &rewriter, Location loc, ArrayRef<Type> stdTypes, SmallVectorImpl<Value> &values) const`
  - New: `SmallVector<Value, 4> promoteOperands(Location loc, ValueRange opOperands, ArrayRef<ValueRange> adaptorOperands, bool useBarePtrCallConv = false) const`
  - Grep patterns: promoteBarePtrsToDescriptors, promoteOperands
- **[mlir-commonfolders]** CommonFolders template parameters extended with result types
  - Old: `template<class AttrElementT, class ElementValueT = typename AttrElementT::ValueType, ...>`
  - New: `template<class AttrElementT, class ResultAttrElementT = AttrElementT, class ResultElementValueT = typename ResultAttrElementT::ValueType, ...>`
  - Grep patterns: CommonFolders, constFoldBinaryOp, constFoldUnaryOp, ResultAttrElementT, ResultElementValueT
- **[mlir-gpu]** GPU ops kernelFunc/kernelModule attributes renamed
  - Old: `OptionalAttr<SymbolRefAttr>:$kernelFunc, OptionalAttr<SymbolRefAttr>:$kernelModule`
  - New: `OptionalAttr<FlatSymbolRefAttr>:$module, OptionalAttr<FlatSymbolRefAttr>:$function`
  - Grep patterns: kernelFunc, kernelModule, function
- **[mlir-llvmir]** LLVM_LifetimeBaseOp intrinsic operand count changed
  - Old: `class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [1], ...>`
  - New: `class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [0], ...>`
  - Grep patterns: LLVM_LifetimeBaseOp
- **[mlir-nvvm]** NVVM ldmatrix intrinsic signature extended
  - Old: `auto intId = getLdMatrixIntrinsicId($layout, $num)`
  - New: `auto intId = getLdMatrixIntrinsicId($layout, $num, $shape, $eltType)`
  - Grep patterns: getLdMatrixIntrinsicId
- **[mlir-rocdl]** ROCDL intrinsic adds requiresArgAndResultAttrs parameter
  - Old: `int requiresAccessGroup = 0, int requiresAliasAnalysis = 0, list<int> immArgPositions = []`
  - New: `int requiresAccessGroup = 0, int requiresAliasAnalysis = 0, int requiresArgAndResultAttrs = 0, list<int> immArgPositions = []`
  - Grep patterns: requiresArgAndResultAttrs
- **[mlir-linalg]** Linalg namespace syntax changed
  - Old: `namespace mlir { namespace linalg {`
  - New: `namespace mlir::linalg {`
  - Grep patterns: namespace mlir::linalg
- **[mlir-openmp]** OpenMP DeclareTargetAttr adds automap field
  - Old: `OptionalParameter<"DeclareTargetDeviceTypeAttr">:$device_type, OptionalParameter<"DeclareTargetCaptureClauseAttr">:$capture_clause`
  - New: `(ins OptionalParameter<"DeclareTargetDeviceTypeAttr">:$device_type, OptionalParameter<"DeclareTargetCaptureClauseAttr">:$capture_clause, OptionalParameter<"BoolAttr">:$automap)`
  - Grep patterns: automap, DeclareTargetAttr
- **[mlir-spirv]** SPIRV builtin attribute renamed
  - Old: `OptionalAttr<StrAttr>:$builtin`
  - New: `OptionalAttr<StrAttr>:$built_in`
  - Grep patterns: builtin, built_in
- **[mlir-vector]** VectorUtils scalableDims parameter renamed
  - Old: `ArrayRef<bool> scalableDims = {}`
  - New: `ArrayRef<bool> inputScalableVecDims = {}`
  - Grep patterns: scalableDims, inputScalableVecDims
- **[mlir-xegpu]** XeGPU PrefetchOp refactored with getMixedOffsets
  - Old: `OperandRange getSizes(), ArrayRef<int64_t> getStaticOffsets(), ArrayRef<int64_t> getStaticSizes(), ArrayRef<int64_t> getStaticStrides()`
  - New: `SmallVector<OpFoldResult> getMixedOffsets(), SmallVector<OpFoldResult> getMixedSizes(), SmallVector<OpFoldResult> getMixedStrides()`
  - Grep patterns: getMixedOffsets, getMixedSizes, getMixedStrides, getStaticOffsets, getStaticSizes, getStaticStrides
- **[mlir-xegpu]** XeGPU LoadNdOp refactored with getMixedOffsets
  - Old: `OperandRange getSizes(), ArrayRef<int64_t> getStaticOffsets(), ArrayRef<int64_t> getStaticSizes(), ArrayRef<int64_t> getStaticStrides()`
  - New: `SmallVector<OpFoldResult> getMixedOffsets(), SmallVector<OpFoldResult> getMixedSizes(), SmallVector<OpFoldResult> getMixedStrides()`
  - Grep patterns: LoadNdOp, getMixedOffsets, getMixedSizes, getMixedStrides
- **[mlir-xegpu]** XeGPU StoreNdOp refactored with getMixedOffsets
  - Old: `OperandRange getSizes(), ArrayRef<int64_t> getStaticOffsets(), ArrayRef<int64_t> getStaticSizes(), ArrayRef<int64_t> getStaticStrides()`
  - New: `SmallVector<OpFoldResult> getMixedOffsets(), SmallVector<OpFoldResult> getMixedSizes(), SmallVector<OpFoldResult> getMixedStrides()`
  - Grep patterns: StoreNdOp, getMixedOffsets, getMixedSizes, getMixedStrides

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: New PtrToAddr cast instruction added, shifts instruction opcodes
OLD_API: HANDLE_CAST_INST(47, PtrToInt, ...) LAST_CAST_INST(50)
NEW_API: HANDLE_CAST_INST(47, PtrToInt, ...) HANDLE_CAST_INST(48, PtrToAddr, ...) LAST_CAST_INST(51)
GREP_PATTERNS: PtrToIntInst, IntToPtrInst, BitCastInst, AddrSpaceCastInst, LAST_CAST_INST, FIRST_FUNCLETPAD_INST, FIRST_OTHER_INST
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PtrToAddrInst class added with operator support
OLD_API: (no PtrToAddrInst class)
NEW_API: class PtrToAddrInst : public CastInst
GREP_PATTERNS: PtrToAddrInst, PtrToAddrOperator, getPointerOperand, getPointerAddressSpace
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder lifetime intrinsic methods signature changed
OLD_API: CreateLifetimeStart(Value *Ptr, ConstantInt *Size = nullptr)
NEW_API: CreateLifetimeStart(Value *Ptr)
GREP_PATTERNS: CreateLifetimeStart, CreateLifetimeEnd
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder adds CreatePtrToAddr method
OLD_API: (no CreatePtrToAddr)
NEW_API: Value *CreatePtrToAddr(Value *V, const Twine &Name = "")
GREP_PATTERNS: CreatePtrToAddr
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instruction::dropUBImplyingAttrsAndMetadata signature changed
OLD_API: void dropUBImplyingAttrsAndMetadata()
NEW_API: void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})
GREP_PATTERNS: dropUBImplyingAttrsAndMetadata
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ConstantRange::truncate method added
OLD_API: (no truncate method)
NEW_API: LLVM_ABI ConstantRange truncate(uint32_t BitWidth, unsigned NoWrapKind = 0) const
GREP_PATTERNS: ConstantRange::truncate
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants::getPtrToAddr static method added
OLD_API: (no getPtrToAddr)
NEW_API: LLVM_ABI static Constant *getPtrToAddr(Constant *C, Type *Ty, bool OnlyIfReduced = false)
GREP_PATTERNS: getPtrToAddr
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Intrinsics::getDeclaration deprecated in favor of getOrInsertDeclaration
OLD_API: inline Function *getDeclaration(Module *M, ID id, ArrayRef<Type *> Tys = {})
NEW_API: (deprecated, use getOrInsertDeclaration)
GREP_PATTERNS: getDeclaration, getOrInsertDeclaration
---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap refactored with iterator_range bucket accessors
OLD_API: void moveFromOldBuckets(BucketT *OldBucketsBegin, BucketT *OldBucketsEnd)
NEW_API: void moveFromOldBuckets(iterator_range<BucketT *> OldBuckets)
GREP_PATTERNS: moveFromOldBuckets, buckets(), inlineBuckets
---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap constructor overloads added for range initialization
OLD_API: DenseMap(std::initializer_list<...> Vals)
NEW_API: DenseMap(llvm::from_range_t, const RangeT &Range)
GREP_PATTERNS: from_range_t, DenseMap constructor
---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallPtrSet refactored with NumEntries replacing NumNonEmpty
OLD_API: unsigned NumNonEmpty
NEW_API: unsigned NumEntries
GREP_PATTERNS: NumNonEmpty, NumEntries, small_buckets, buckets
---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallPtrSet::reserve parameter renamed
OLD_API: void reserve(size_type NumEntries)
NEW_API: void reserve(size_type NewNumEntries)
GREP_PATTERNS: reserve
---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: SmallPtrSet adds iterator_range bucket accessors
OLD_API: (no small_buckets/buckets methods)
NEW_API: iterator_range<const void **> small_buckets(), iterator_range<const void **> buckets()
GREP_PATTERNS: small_buckets, buckets
---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: StringMap adds buckets iterator_range accessor
OLD_API: (no buckets method)
NEW_API: iterator_range<StringMapEntryBase **> buckets()
GREP_PATTERNS: StringMap::buckets
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: StringRef::getAutoSenseRadix function added
OLD_API: (no getAutoSenseRadix)
NEW_API: LLVM_ABI unsigned getAutoSenseRadix(StringRef &Str)
GREP_PATTERNS: getAutoSenseRadix
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock Number field initialization changed
OLD_API: unsigned Number = -1u
NEW_API: unsigned Number = ~0u
GREP_PATTERNS: Number = -1u, Number = ~0u
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugInfo assignment marker API removed
OLD_API: class DbgAssignIt, AssignmentMarkerRange, getAssignmentMarkers
NEW_API: (removed)
GREP_PATTERNS: DbgAssignIt, AssignmentMarkerRange, getAssignmentMarkers
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugInfoMetadata getAtomGroup/getAtomRank inlined
OLD_API: uint64_t getAtomGroup() const; uint8_t getAtomRank() const;
NEW_API: uint64_t getAtomGroup() const { return AtomGroup; } uint8_t getAtomRank() const { return AtomRank; }
GREP_PATTERNS: getAtomGroup, getAtomRank
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder CreateVectorInterleave marked LLVM_ABI
OLD_API: Value *CreateVectorInterleave(ArrayRef<Value *> Ops, const Twine &Name = "")
NEW_API: LLVM_ABI Value *CreateVectorInterleave(ArrayRef<Value *> Ops, const Twine &Name = "")
GREP_PATTERNS: CreateVectorInterleave
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: InstVisitor adds visitPtrToAddrInst
OLD_API: (no visitPtrToAddrInst)
NEW_API: RetTy visitPtrToAddrInst(PtrToAddrInst &I) { DELEGATE(CastInst); }
GREP_PATTERNS: visitPtrToAddrInst
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ProfDataUtils adds weight scaling functions
OLD_API: (no downscaleWeights, calculateCountScale, scaleBranchCount)
NEW_API: SmallVector<uint32_t> downscaleWeights(ArrayRef<uint64_t> Weights, uint64_t Scale), uint64_t calculateCountScale(uint64_t MaxCount), uint32_t scaleBranchCount(uint64_t Count, uint64_t Scale)
GREP_PATTERNS: downscaleWeights, calculateCountScale, scaleBranchCount
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: RuntimeLibcalls API refactored with lookup functions
OLD_API: static const char *getLibcallImplName(RTLIB::LibcallImpl CallImpl), RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const
NEW_API: static StringRef getLibcallImplName(RTLIB::LibcallImpl CallImpl), static iota_range<RTLIB::LibcallImpl> lookupLibcallImplName(StringRef Name)
GREP_PATTERNS: getLibcallImplName, getSupportedLibcallImpl, lookupLibcallImplName, getLibcallName, getMemcpyName
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: RuntimeLibcalls setTargetRuntimeLibcallSets signature extended
OLD_API: void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI)
NEW_API: void setTargetRuntimeLibcallSets(const Triple &TT, FloatABI::ABIType FloatABI, EABI ABIType, StringRef ABIName)
GREP_PATTERNS: setTargetRuntimeLibcallSets
---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: VPIntrinsics adds vp_load_ff intrinsic
OLD_API: (no vp_load_ff)
NEW_API: BEGIN_REGISTER_VP_INTRINSIC(vp_load_ff, 1, 2), BEGIN_REGISTER_VP_SDNODE(VP_LOAD_FF, -1, vp_load_ff, 2, 3)
GREP_PATTERNS: vp_load_ff, VP_LOAD_FF
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Atomic.h functions marked LLVM_ABI
OLD_API: void MemoryFence(), cas_flag CompareAndSwap(volatile cas_flag* ptr, ...)
NEW_API: LLVM_ABI void MemoryFence(), LLVM_ABI cas_flag CompareAndSwap(volatile cas_flag *ptr, ...)
GREP_PATTERNS: MemoryFence, CompareAndSwap
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: DXILABI adds getResourceClassName function
OLD_API: (no getResourceClassName)
NEW_API: LLVM_ABI StringRef getResourceClassName(ResourceClass RC)
GREP_PATTERNS: getResourceClassName
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: DebugLog macro refactored for file name handling
OLD_API: __SHORT_FILE__ macro, DEBUGLOG_WITH_STREAM_TYPE_AND_FILE using __SHORT_FILE__
NEW_API: __LLVM_FILE_NAME__ macro, DEBUGLOG_WITH_STREAM_TYPE_AND_FILE using __LLVM_FILE_NAME__
GREP_PATTERNS: __SHORT_FILE__, __LLVM_FILE_NAME__, DEBUGLOG_WITH_STREAM_TYPE_AND_FILE
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: GraphWriter refactored with base class pattern
OLD_API: class GraphWriter { GraphWriter(raw_ostream &o, const GraphType &g, bool SN) }
NEW_API: template class GraphWriterBase, class GraphWriter : public GraphWriterBase<GraphType, GraphWriter<GraphType>>
GREP_PATTERNS: GraphWriter, GraphWriterBase, emitEdge
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LEB128 adds template functions with configurable size
OLD_API: (no appendLEB128 template)
NEW_API: template<...> inline void appendLEB128(SmallVectorImpl<U> &Buffer, T Value)
GREP_PATTERNS: appendLEB128, LEB128ValueSize, MaxLEB128SizeBytes
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: MathExtras adds pi constant
OLD_API: (no pi constant)
NEW_API: constexpr const char *pis = "3.141592653589793238462643383279502884"
GREP_PATTERNS: pis
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ScopedPrinter adds enumToStringRef template
OLD_API: (no enumToStringRef)
NEW_API: StringRef enumToStringRef(T Value, ArrayRef<EnumEntry<TEnum>> EnumValues)
GREP_PATTERNS: enumToStringRef
---
CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: SwapByteOrder IsLittleEndianHost changed to constexpr
OLD_API: static const bool IsLittleEndianHost = !IsBigEndianHost
NEW_API: constexpr bool IsLittleEndianHost = !IsBigEndianHost
GREP_PATTERNS: IsLittleEndianHost
---
CATEGORY: breaking
COMPONENT: mlir-presburger
SUMMARY: IntegerRelation adds iterVarKind and addLocalModulo methods
OLD_API: (no iterVarKind, no addLocalModulo overloads)
NEW_API: auto iterVarKind(VarKind kind), unsigned addLocalModulo(ArrayRef<DynamicAPInt> exprs, ...), unsigned addLocalModulo(ArrayRef<int64_t> exprs, int64_t modulus)
GREP_PATTERNS: iterVarKind, addLocalModulo
---
CATEGORY: breaking
COMPONENT: mlir-llvm-common
SUMMARY: MemRefBuilder computeSizes refactored to computeSize
OLD_API: static void computeSizes(OpBuilder &builder, Location loc, ArrayRef<UnrankedMemRefDescriptor> values, ArrayRef<unsigned> addressSpaces, SmallVectorImpl<Value> &sizes)
NEW_API: static Value computeSize(OpBuilder &builder, Location loc, unsigned addressSpace)
GREP_PATTERNS: computeSizes, computeSize
---
CATEGORY: breaking
COMPONENT: mlir-llvm-common
SUMMARY: Pattern adds copyUnrankedDescriptor method
OLD_API: (no copyUnrankedDescriptor)
NEW_API: Value copyUnrankedDescriptor(OpBuilder &builder, Location loc, UnrankedMemRefType memRefType, Value operand, bool toDynamic) const
GREP_PATTERNS: copyUnrankedDescriptor
---
CATEGORY: breaking
COMPONENT: mlir-llvm-common
SUMMARY: TypeConverter packFunctionResults signature extended
OLD_API: Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false) const
NEW_API: Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false, SmallVector<SmallVector<Type>> *groupedTypes = nullptr, ...) const
GREP_PATTERNS: packFunctionResults
---
CATEGORY: breaking
COMPONENT: mlir-llvm-common
SUMMARY: TypeConverter convertCallingConventionType refactored
OLD_API: Type convertCallingConventionType(Type type, bool useBarePointerCallConv = false) const
NEW_API: LogicalResult convertCallingConventionType(Type type, SmallVectorImpl<Type> &result, bool useBarePointerCallConv = false) const
GREP_PATTERNS: convertCallingConventionType
---
CATEGORY: breaking
COMPONENT: mlir-llvm-common
SUMMARY: TypeConverter promoteBarePtrsToDescriptors replaced with promoteOperands
OLD_API: void promoteBarePtrsToDescriptors(ConversionPatternRewriter &rewriter, Location loc, ArrayRef<Type> stdTypes, SmallVectorImpl<Value> &values) const
NEW_API: SmallVector<Value, 4> promoteOperands(Location loc, ValueRange opOperands, ArrayRef<ValueRange> adaptorOperands, bool useBarePtrCallConv = false) const
GREP_PATTERNS: promoteBarePtrsToDescriptors, promoteOperands
---
CATEGORY: breaking
COMPONENT: mlir-emitc
SUMMARY: MemRefToEmitC adds string constants
OLD_API: (no memcpyFunctionName, cppStringLibraryHeader, cStringLibraryHeader)
NEW_API: constexpr const char *memcpyFunctionName = "memcpy", constexpr const char *cppStringLibraryHeader = "cstring", constexpr const char *cStringLibraryHeader = "string.h"
GREP_PATTERNS: memcpyFunctionName, cppStringLibraryHeader, cStringLibraryHeader
---
CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: Passes.h includes VectorToAMX header
OLD_API: (no VectorToAMX include)
NEW_API: #include "mlir/Conversion/VectorToAMX/VectorToAMX.h"
GREP_PATTERNS: VectorToAMX
---
CATEGORY: breaking
COMPONENT: mlir-vectortoamx
SUMMARY: New VectorToAMX conversion dialect added
OLD_API: (no VectorToAMX dialect)
NEW_API: namespace mlir, class Pass, class RewritePatternSet, GEN_PASS_DECL_CONVERTVECTORTOAMX, populateVectorToAMXConversionPatterns
GREP_PATTERNS: VectorToAMX, CONVERTVECTORTOAMX
---
CATEGORY: breaking
COMPONENT: mlir-commonfolders
SUMMARY: CommonFolders template parameters extended with result types
OLD_API: template<class AttrElementT, class ElementValueT = typename AttrElementT::ValueType, ...>
NEW_API: template<class AttrElementT, class ResultAttrElementT = AttrElementT, class ResultElementValueT = typename ResultAttrElementT::ValueType, ...>
GREP_PATTERNS: CommonFolders, constFoldBinaryOp, constFoldUnaryOp, ResultAttrElementT, ResultElementValueT
---
CATEGORY: breaking
COMPONENT: mlir-gpu
SUMMARY: GPU ops kernelFunc/kernelModule attributes renamed
OLD_API: OptionalAttr<SymbolRefAttr>:$kernelFunc, OptionalAttr<SymbolRefAttr>:$kernelModule
NEW_API: OptionalAttr<FlatSymbolRefAttr>:$module, OptionalAttr<FlatSymbolRefAttr>:$function
GREP_PATTERNS: kernelFunc, kernelModule, module, function
---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: BasicPtxBuilderInterface adds operator<< overload
OLD_API: (no operator<< for BasicPtxBuilderInterface)
NEW_API: inline llvm::raw_ostream &operator<<(llvm::raw_ostream &os, ...)
GREP_PATTERNS: BasicPtxBuilderInterface, operator<<
---
CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVM_LifetimeBaseOp intrinsic operand count changed
OLD_API: class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [1], ...>
NEW_API: class LLVM_LifetimeBaseOp<string opName> : LLVM_ZeroResultIntrOp<opName, [0], ...>
GREP_PATTERNS: LLVM_LifetimeBaseOp
---
CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM ldmatrix intrinsic signature extended
OLD_API: auto intId = getLdMatrixIntrinsicId($layout, $num)
NEW_API: auto intId = getLdMatrixIntrinsicId($layout, $num, $shape, $eltType)
GREP_PATTERNS: getLdMatrixIntrinsicId
---
CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM adds masked event ID support
OLD_API: (no maskedEventId attribute)
NEW_API: Arguments<(ins OptionalAttr<I16Attr>:$maskedEventId, OptionalAttr<I32Attr>:$eventId)>
GREP_PATTERNS: maskedEventId, eventId
---
CATEGORY: breaking
COMPONENT: mlir-rocdl
SUMMARY: ROCDL intrinsic adds requiresArgAndResultAttrs parameter
OLD_API: int requiresAccessGroup = 0, int requiresAliasAnalysis = 0, list<int> immArgPositions = []
NEW_API: int requiresAccessGroup = 0, int requiresAliasAnalysis = 0, int requiresArgAndResultAttrs = 0, list<int> immArgPositions = []
GREP_PATTERNS: requiresArgAndResultAttrs
---
CATEGORY: breaking
COMPONENT: mlir-rocdl
SUMMARY: ROCDL adds ConcretePair type class
OLD_API: (no ROCDL_ConcretePair)
NEW_API: class ROCDL_ConcretePair<Type elem0, Type elem1>
GREP_PATTERNS: ROCDL_ConcretePair
---
CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg namespace syntax changed
OLD_API: namespace mlir { namespace linalg {
NEW_API: namespace mlir::linalg {
GREP_PATTERNS: namespace mlir::linalg
---
CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg adds MatmulTransposeA/B and BatchMatmulTransposeA/B ops
OLD_API: (no MatmulTransposeAOp, MatmulTransposeBOp, BatchMatmulTransposeAOp, BatchMatmulTransposeBOp)
NEW_API: class MatmulTransposeAOp : public MatmulOp, class MatmulTransposeBOp : public MatmulOp, class BatchMatmulTransposeAOp : public BatchMatmulOp, class BatchMatmulTransposeBOp : public BatchMatmulOp
GREP_PATTERNS: MatmulTransposeAOp, MatmulTransposeBOp, BatchMatmulTransposeAOp, BatchMatmulTransposeBOp
---
CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg adds LinalgMorphOpsPass
OLD_API: (no LinalgMorphOpsPass)
NEW_API: def LinalgMorphOpsPass : Pass<"linalg-morph-ops">
GREP_PATTERNS: LinalgMorphOpsPass, linalg-morph-ops
---
CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg adds populateLinalgNamedToElementwisePatterns
OLD_API: (no populateLinalgNamedToElementwisePatterns)
NEW_API: void populateLinalgNamedToElementwisePatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateLinalgNamedToElementwisePatterns
---
CATEGORY: breaking
COMPONENT: mlir-openacc
SUMMARY: OpenACC adds addFirstPrivatization overloads
OLD_API: (no addFirstPrivatization)
NEW_API: void addFirstPrivatization(MLIRContext *, mlir::acc::FirstprivateOp op, ...)
GREP_PATTERNS: addFirstPrivatization
---
CATEGORY: breaking
COMPONENT: mlir-openmp
SUMMARY: OpenMP DeclareTargetAttr adds automap field
OLD_API: OptionalParameter<"DeclareTargetDeviceTypeAttr">:$device_type, OptionalParameter<"DeclareTargetCaptureClauseAttr">:$capture_clause
NEW_API: (ins OptionalParameter<"DeclareTargetDeviceTypeAttr">:$device_type, OptionalParameter<"DeclareTargetCaptureClauseAttr">:$capture_clause, OptionalParameter<"BoolAttr">:$automap)
GREP_PATTERNS: automap, DeclareTargetAttr
---
CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: SCF for loop documentation updated with unsigned example
OLD_API: (no unsigned i32 example)
NEW_API: scf.for unsigned %iv_32 = %lb_32 to %ub_32 step %step_32 : i32
GREP_PATTERNS: scf.for unsigned
---
CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV builtin attribute renamed
OLD_API: OptionalAttr<StrAttr>:$builtin
NEW_API: OptionalAttr<StrAttr>:$built_in
GREP_PATTERNS: builtin, built_in
---
CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRVImageInterfaces adds OpDefinition include
OLD_API: (no OpDefinition include)
NEW_API: #include "mlir/IR/OpDefinition.h"
GREP_PATTERNS: SPIRVImageInterfaces
---
CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: VectorOps adds Alignment include
OLD_API: (no Alignment include)
NEW_API: #include "llvm/Support/Alignment.h"
GREP_PATTERNS: VectorOps
---
CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: VectorOps adds alignment attributes
OLD_API: (no alignment attributes)
NEW_API: ConfinedAttr<OptionalAttr<I64Attr>, [...]>
GREP_PATTERNS: alignment, ConfinedAttr
---
CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: VectorUtils scalableDims parameter renamed
OLD_API: ArrayRef<bool> scalableDims = {}
NEW_API: ArrayRef<bool> inputScalableVecDims = {}
GREP_PATTERNS: scalableDims, inputScalableVecDims
---
CATEGORY: breaking
COMPONENT: mlir-wasmssa
SUMMARY: New WasmSSA dialect added
OLD_API: (no WasmSSA dialect)
NEW_API: namespace mlir::wasmssa, WasmSSA_Op, WasmSSA_BlockLikeOp, WasmSSA_LoopOp, WasmSSA_FuncOp, WasmSSA_ImportOp, WasmSSA_IfOp, WasmSSA_BinaryNumericalOp, WasmSSA_BinaryComparisonOp, WasmSSA_ShiftRotateOp, WasmSSA_ConversionOp, WasmSSA_UnaryNumericalOp
GREP_PATTERNS: WasmSSA, wasmssa, WasmSSA_Op, WasmSSA_LoopOp, WasmSSA_FuncOp
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU adds attribute interface generation
OLD_API: (no XeGPUAttrInterface)
NEW_API: set(LLVM_TARGET_DEFINITIONS XeGPUAttrs.td), mlir_tablegen(XeGPUAttrInterface.h.inc -gen-attr-interface-decls)
GREP_PATTERNS: XeGPUAttrInterface
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU LayoutAttr and SliceAttr forward declarations added
OLD_API: (no forward declarations)
NEW_API: class LayoutAttr, class SliceAttr
GREP_PATTERNS: LayoutAttr, SliceAttr
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU adds layout interface methods
OLD_API: (no getSgLayoutAsInt, getSgDataAsInt, delinearizeSubgroupId, getOffsets)
NEW_API: std::optional<SmallVector<int64_t>> getSgLayoutAsInt() const, std::optional<SmallVector<int64_t>> getSgDataAsInt() const, FailureOr<SmallVector<Value>> delinearizeSubgroupId(...), FailureOr<SmallVector<SmallVector<Value>>> getOffsets(...)
GREP_PATTERNS: getSgLayoutAsInt, getSgDataAsInt, delinearizeSubgroupId, getOffsets
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU SliceAttr adds flatten and offset methods
OLD_API: (no flatten, delinearizeSubgroupId, getOffsets)
NEW_API: SliceAttr flatten() const, FailureOr<SmallVector<Value>> delinearizeSubgroupId(...), FailureOr<SmallVector<SmallVector<Value>>> getOffsets(...)
GREP_PATTERNS: flatten, delinearizeSubgroupId, getOffsets
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU MemDescType adds cloneWith and getStrides
OLD_API: (no cloneWith, getStrides)
NEW_API: MemDescType cloneWith(std::optional<llvm::ArrayRef<int64_t>> shape, Type elementType) const, ArrayAttr getStrides()
GREP_PATTERNS: cloneWith, getStrides
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU adds getChipStr utility
OLD_API: (no getChipStr)
NEW_API: std::optional<std::string> getChipStr(Operation *op)
GREP_PATTERNS: getChipStr
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU CreateDescOp builder signature extended
OLD_API: (no CreateDescOp builder with tdesc, source, offsets)
NEW_API: OpBuilder<(ins "Type": $tdesc, "Value ": $source, "llvm::ArrayRef<OpFoldResult>": $offsets)>
GREP_PATTERNS: CreateDescOp, tdesc
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU PrefetchOp refactored with getMixedOffsets
OLD_API: OperandRange getSizes(), ArrayRef<int64_t> getStaticOffsets(), ArrayRef<int64_t> getStaticSizes(), ArrayRef<int64_t> getStaticStrides()
NEW_API: SmallVector<OpFoldResult> getMixedOffsets(), SmallVector<OpFoldResult> getMixedSizes(), SmallVector<OpFoldResult> getMixedStrides()
GREP_PATTERNS: getMixedOffsets, getMixedSizes, getMixedStrides, getStaticOffsets, getStaticSizes, getStaticStrides
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU LoadNdOp refactored with getMixedOffsets
OLD_API: OperandRange getSizes(), ArrayRef<int64_t> getStaticOffsets(), ArrayRef<int64_t> getStaticSizes(), ArrayRef<int64_t> getStaticStrides()
NEW_API: SmallVector<OpFoldResult> getMixedOffsets(), SmallVector<OpFoldResult> getMixedSizes(), SmallVector<OpFoldResult> getMixedStrides()
GREP_PATTERNS: LoadNdOp, getMixedOffsets, getMixedSizes, getMixedStrides
---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU StoreNdOp refactored with getMixedOffsets
OLD_API: OperandRange getSizes(), ArrayRef<int64_t> getStaticOffsets(), ArrayRef<int64_t> getStaticSizes(), ArrayRef<int64_t> getStaticStrides()
NEW_API: SmallVector<OpFoldResult> getMixedOffsets(), SmallVector<OpFoldResult> getMixedSizes(), SmallVector<OpFoldResult> getMixedStrides()
GREP_PATTERNS: StoreNdOp, getMixedOffsets, getMixedSizes, getMixedStrides
---
CATEGORY: breaking
COMPONENT: mlir