# LLVM Changelog Analysis
**From:** 6c64c8a6f3f7
**To:** 813f7c3820d0

## Breaking Changes

- **[llvm]** APInt constructor default parameter changed from true to false for implicitTrunc
  - Old: `APInt(numBits, val, bool implicitTrunc = true)`
  - New: `APInt(numBits, val, bool implicitTrunc = false)`
  - Grep patterns: implicitTrunc
- **[llvm]** ArrayRef constructors now use LLVM_LIFETIME_BOUND attribute
  - Old: `ArrayRef(const T *data, size_t length)`
  - New: `ArrayRef(const T *data LLVM_LIFETIME_BOUND, size_t length)`
  - Grep patterns: ArrayRef, LLVM_LIFETIME_BOUND
- **[llvm]** StringRef methods now use data() and size() instead of direct member access
  - Old: `StringRef::begin/end using Data/Length members`
  - New: `StringRef::begin/end using data()/size() methods`
  - Grep patterns: StringRef, begin()
- **[llvm]** DIBuilder createClassType signature changed with new parameters
  - Old: `createClassType(..., StringRef UniqueIdentifier = "")`
  - New: `createClassType(..., StringRef UniqueIdentifier = "", DIType *Specification = nullptr, uint32_t NumExtraInhabitants = 0)`
  - Grep patterns: createClassType, Specification, NumExtraInhabitants
- **[llvm]** DataLayout getNonIntegralAddressSpaces return type changed
  - Old: `ArrayRef<unsigned> getNonIntegralAddressSpaces() const`
  - New: `SmallVector<unsigned, 8> getNonIntegralAddressSpaces() const`
  - Grep patterns: getNonIntegralAddressSpaces, NonIntegralAddressSpaces
- **[llvm]** DIBasicType and DICompositeType signatures changed with NumExtraInhabitants
  - Old: `DIBasicType/DICompositeType with Flags parameter`
  - New: `DIBasicType/DICompositeType with uint32_t NumExtraInhabitants parameter`
  - Grep patterns: DIBasicType, DICompositeType, NumExtraInhabitants, getNumExtraInhabitants
- **[llvm]** StructuralHash return type changed from IRHash to stable_hash
  - Old: `IRHash StructuralHash(const Function &F, bool DetailedHash = false)`
  - New: `stable_hash StructuralHash(const Function &F, bool DetailedHash = false)`
  - Grep patterns: StructuralHash, IRHash, stable_hash
- **[llvm]** Type::isScalableTy signature changed to require SmallPtrSet parameter
  - Old: `bool containsScalableVectorType(SmallPtrSetImpl<Type *> *Visited = nullptr) const`
  - New: `bool isScalableTy(SmallPtrSetImpl<const Type *> &Visited) const`
  - Grep patterns: isScalableTy, containsScalableVectorType, Visited
- **[llvm]** StructType setBody changed to setBodyOrError with error handling
  - Old: `void setBody(ArrayRef<Type *> Elements, bool isPacked = false)`
  - New: `Error setBodyOrError(ArrayRef<Type *> Elements, bool isPacked = false)`
  - Grep patterns: setBody, setBodyOrError, checkBody
- **[llvm]** Intrinsics.td LLVMAnyPointerType changed from iPTRAny to pAny
  - Old: `class LLVMAnyPointerType : LLVMAnyType<iPTRAny>`
  - New: `class LLVMAnyPointerType : LLVMAnyType<pAny>`
  - Grep patterns: LLVMAnyPointerType, iPTRAny
- **[llvm]** ModuleSummaryIndexYAML FunctionSummaryYaml renamed to GlobalValueSummaryYaml
  - Old: `struct FunctionSummaryYaml`
  - New: `struct GlobalValueSummaryYaml`
  - Grep patterns: FunctionSummaryYaml, GlobalValueSummaryYaml, Aliasee
- **[llvm]** ExtensibleRTTI RTTIExtends now supports multiple parent classes
  - Old: `class RTTIExtends : public ParentT`
  - New: `class RTTIExtends : public ParentT, public ParentTs...`
  - Grep patterns: RTTIExtends, classof
- **[mlir]** AMX operations changed from getVectorType to getTileType
  - Old: `VectorType getVectorType()`
  - New: `TileType getTileType()`
  - Grep patterns: getTileType, getVectorType, getLhsTileType, getRhsTileType
- **[mlir]** populateAMXLegalizeForLLVMExportPatterns signature changed
  - Old: `void populateAMXLegalizeForLLVMExportPatterns(RewritePatternSet &patterns)`
  - New: `void populateAMXLegalizeForLLVMExportPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns)`
  - Grep patterns: populateAMXLegalizeForLLVMExportPatterns, registerConvertAMXToLLVMInterface
- **[mlir]** AffineOps delinearize_index and linearize_index builders changed
  - Old: `OpBuilder with ArrayRef<OpFoldResult> basis`
  - New: `OpBuilder with both ArrayRef<OpFoldResult> and ArrayRef<int64_t> basis variants`
  - Grep patterns: delinearize_index, linearize_index, getMixedBasis
- **[mlir]** AffineLoopUtils permuteLoops parameter changed from MutableArrayRef to ArrayRef
  - Old: `unsigned permuteLoops(MutableArrayRef<AffineForOp> inputNest, ...)`
  - New: `unsigned permuteLoops(ArrayRef<AffineForOp> inputNest, ...)`
  - Grep patterns: permuteLoops, MutableArrayRef
- **[mlir]** ArithTransforms populateArithIntNarrowingPatterns renamed
  - Old: `void populateArithIntNarrowingPatterns(RewritePatternSet &patterns, ...)`
  - New: `void populateIntRangeNarrowingPatterns(RewritePatternSet &patterns, ArrayRef<unsigned> bitwidthsSupported)`
  - Grep patterns: populateArithIntNarrowingPatterns, populateIntRangeNarrowingPatterns
- **[mlir]** BufferizableOpInterface AliasList template parameter removed
  - Old: `template <typename T> class AliasList`
  - New: `class AliasList`
  - Grep patterns: AliasList
- **[mlir]** DLTI DataLayoutEntryInterface parameter type changed
  - Old: `ArrayRefParameter<"DeviceIDTargetDeviceSpecPair", "">`
  - New: `ArrayRefParameter<"DataLayoutEntryInterface">`
  - Grep patterns: DataLayoutEntryInterface, DeviceIDTargetDeviceSpecPair
- **[mlir]** DecomposeCallGraphTypes ValueDecomposer class removed
  - Old: `class ValueDecomposer with decomposeValue methods`
  - New: `N/A - class removed`
  - Grep patterns: ValueDecomposer, decomposeValue
- **[mlir]** GeneralizePadOpPattern constructor signature changed
  - Old: `GeneralizePadOpPattern(MLIRContext *context, optimizeCopyFn callback)`
  - New: `GeneralizePadOpPattern(MLIRContext *context, PatternBenefit benefit = 1)`
  - Grep patterns: GeneralizePadOpPattern, populateInsertSliceVectorizationPatterns, populateDecomposeProjectedPermutationPatterns
- **[mlir]** MeshOps sharded_dims_sizes renamed to sharded_dims_offsets
  - Old: `SmallVector<int64_t> static_sharded_dims_sizes, getStaticShardedDimsSizes()`
  - New: `SmallVector<int64_t> static_sharded_dims_offsets, getStaticShardedDimsOffsets()`
  - Grep patterns: sharded_dims_offsets, sharded_dims_sizes, getStaticShardedDimsOffsets, getDynamicShardedDimsOffsets
- **[mlir]** OpenACCOps firstprivateOperands parameter name corrected
  - Old: `gangFirstPrivateOperands`
  - New: `firstprivateOperands`
  - Grep patterns: firstprivateOperands, gangFirstPrivateOperands
- **[mlir]** SCFUtils loopUnrollByFactor return type changed
  - Old: `LogicalResult loopUnrollByFactor(...)`
  - New: `FailureOr<UnrolledLoopInfo> loopUnrollByFactor(...), struct UnrolledLoopInfo`
  - Grep patterns: loopUnrollByFactor, UnrolledLoopInfo
- **[mlir]** SparseIterationTypeConverter now extends TypeConverter directly
  - Old: `struct SparseIterationTypeConverter : public OneToNTypeConverter`
  - New: `struct SparseIterationTypeConverter : public TypeConverter`
  - Grep patterns: SparseIterationTypeConverter, OneToNTypeConverter
- **[mlir]** Dominance properlyDominates and postDominates signatures changed
  - Old: `bool properlyDominates(Block *a, Block *b) const, bool postDominates(Operation *a, Operation *b)`
  - New: `bool properlyDominatesImpl(...), bool properlyPostDominates(..., bool enclosingOpOk = true) const`
  - Grep patterns: properlyDominatesImpl, properlyPostDominates, postDominates, enclosingOpOk
- **[mlir]** PatternMatch ForwardingListener constructor changed
  - Old: `ForwardingListener(OpBuilder::Listener *listener) : listener(listener) {}`
  - New: `ForwardingListener(OpBuilder::Listener *listener) : listener(listener), rewriteListener(...)`
  - Grep patterns: ForwardingListener, rewriteListener
- **[mlir]** DataLayoutInterfaces DeviceIDTargetDeviceSpecPair renamed
  - Old: `using DeviceIDTargetDeviceSpecPair, DeviceIDTargetDeviceSpecPairListRef`
  - New: `using TargetDeviceSpecEntry = std::pair<StringAttr, TargetDeviceSpecInterface>`
  - Grep patterns: TargetDeviceSpecEntry, DeviceIDTargetDeviceSpecPair
- **[mlir]** IndentedOstream string slicing changed from slice to substr
  - Old: `str.slice(0, idx), str.slice(idx + 1, StringRef::npos)`
  - New: `str.substr(0, idx), str.substr(idx + 1)`
  - Grep patterns: substr
- **[mlir]** DialectConversion materializeTargetConversion return type changed
  - Old: `Value materializeTargetConversion(...), TargetMaterializationCallbackFn returns Value`
  - New: `SmallVector<Value> materializeTargetConversion(...), TargetMaterializationCallbackFn returns SmallVector<Value>`
  - Grep patterns: materializeTargetConversion, TargetMaterializationCallbackFn, replaceOpWithMultiple
- **[mlir]** OneToNTypeConversion class removed and merged into TypeConverter
  - Old: `class OneToNTypeConverter : public TypeConverter, OneToNMaterializationCallbackFn`
  - New: `Use TypeConverter directly, applyPartialOneToNConversion takes TypeConverter &`
  - Grep patterns: OneToNTypeConverter, OneToNMaterializationCallbackFn, applyPartialOneToNConversion
- **[mlir]** Passes CSE pass macro renamed
  - Old: `#define GEN_PASS_DECL_CSEPASS`
  - New: `#define GEN_PASS_DECL_CSE`
  - Grep patterns: GEN_PASS_DECL_CSE, GEN_PASS_DECL_CSEPASS
- **[cmake]** HandleOutOfTreeLLVM.cmake file removed
  - Old: `cmake/Modules/HandleOutOfTreeLLVM.cmake`
  - New: `N/A - file deleted`
  - Grep patterns: HandleOutOfTreeLLVM
- **[cmake]** CMAKE_MODULE_LINKER_FLAGS Apple dynamic_lookup changed
  - Old: `-Wl,-undefined -Wl,suppress`
  - New: `-Wl,-undefined -Wl,dynamic_lookup`
  - Grep patterns: CMAKE_MODULE_LINKER_FLAGS, dynamic_lookup, suppress
- **[mlir]** AMDGPU raw_buffer_atomic_fadd now supports BF16
  - Old: `AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16]>]>`
  - New: `AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16, BF16]>]>`
  - Grep patterns: raw_buffer_atomic_fadd

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt constructor default parameter changed from true to false for implicitTrunc
OLD_API: APInt(numBits, val, bool implicitTrunc = true)
NEW_API: APInt(numBits, val, bool implicitTrunc = false)
GREP_PATTERNS: APInt, implicitTrunc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructors now use LLVM_LIFETIME_BOUND attribute
OLD_API: ArrayRef(const T *data, size_t length)
NEW_API: ArrayRef(const T *data LLVM_LIFETIME_BOUND, size_t length)
GREP_PATTERNS: ArrayRef, LLVM_LIFETIME_BOUND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef methods now use data() and size() instead of direct member access
OLD_API: StringRef::begin/end using Data/Length members
NEW_API: StringRef::begin/end using data()/size() methods
GREP_PATTERNS: StringRef, begin(), end(), Data, Length
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New TrieRawHashMap and TrieHashIndexGenerator headers added
OLD_API: N/A
NEW_API: llvm/ADT/TrieRawHashMap.h, llvm/ADT/TrieHashIndexGenerator.h
GREP_PATTERNS: TrieRawHashMap, TrieHashIndexGenerator, ThreadSafeTrieRawHashMap
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createClassType signature changed with new parameters
OLD_API: createClassType(..., StringRef UniqueIdentifier = "")
NEW_API: createClassType(..., StringRef UniqueIdentifier = "", DIType *Specification = nullptr, uint32_t NumExtraInhabitants = 0)
GREP_PATTERNS: createClassType, Specification, NumExtraInhabitants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout getNonIntegralAddressSpaces return type changed
OLD_API: ArrayRef<unsigned> getNonIntegralAddressSpaces() const
NEW_API: SmallVector<unsigned, 8> getNonIntegralAddressSpaces() const
GREP_PATTERNS: getNonIntegralAddressSpaces, NonIntegralAddressSpaces
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType and DICompositeType signatures changed with NumExtraInhabitants
OLD_API: DIBasicType/DICompositeType with Flags parameter
NEW_API: DIBasicType/DICompositeType with uint32_t NumExtraInhabitants parameter
GREP_PATTERNS: DIBasicType, DICompositeType, NumExtraInhabitants, getNumExtraInhabitants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StructuralHash return type changed from IRHash to stable_hash
OLD_API: IRHash StructuralHash(const Function &F, bool DetailedHash = false)
NEW_API: stable_hash StructuralHash(const Function &F, bool DetailedHash = false)
GREP_PATTERNS: StructuralHash, IRHash, stable_hash
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type::isScalableTy signature changed to require SmallPtrSet parameter
OLD_API: bool containsScalableVectorType(SmallPtrSetImpl<Type *> *Visited = nullptr) const
NEW_API: bool isScalableTy(SmallPtrSetImpl<const Type *> &Visited) const
GREP_PATTERNS: isScalableTy, containsScalableVectorType, Visited
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StructType setBody changed to setBodyOrError with error handling
OLD_API: void setBody(ArrayRef<Type *> Elements, bool isPacked = false)
NEW_API: Error setBodyOrError(ArrayRef<Type *> Elements, bool isPacked = false)
GREP_PATTERNS: setBody, setBodyOrError, checkBody
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FastMathFlags new utility functions added
OLD_API: N/A
NEW_API: FastMathFlags::intersectRewrite, FastMathFlags::unionValue
GREP_PATTERNS: intersectRewrite, unionValue, RewriteMask, ValueMask
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Function viewCFG methods added
OLD_API: N/A
NEW_API: void viewCFG(const char *OutputFileName) const, void viewCFGOnly(const char *OutputFileName) const
GREP_PATTERNS: viewCFG, viewCFGOnly
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CmpInst isEquivalence method added
OLD_API: N/A
NEW_API: bool isEquivalence(bool Invert = false) const
GREP_PATTERNS: isEquivalence
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td LLVMAnyPointerType changed from iPTRAny to pAny
OLD_API: class LLVMAnyPointerType : LLVMAnyType<iPTRAny>
NEW_API: class LLVMAnyPointerType : LLVMAnyType<pAny>
GREP_PATTERNS: LLVMAnyPointerType, iPTRAny, pAny
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndexYAML FunctionSummaryYaml renamed to GlobalValueSummaryYaml
OLD_API: struct FunctionSummaryYaml
NEW_API: struct GlobalValueSummaryYaml
GREP_PATTERNS: FunctionSummaryYaml, GlobalValueSummaryYaml, Aliasee
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Operator isCommutative method added
OLD_API: N/A
NEW_API: bool isCommutative() const
GREP_PATTERNS: isCommutative
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_NonZeroNotDenormalFP matcher added
OLD_API: N/A
NEW_API: m_NonZeroNotDenormalFP()
GREP_PATTERNS: m_NonZeroNotDenormalFP, is_non_zero_not_denormal_fp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def new fminimum and fmaximum libcalls added
OLD_API: N/A
NEW_API: FMINIMUM_F32, FMINIMUM_F64, FMAXIMUM_F32, FMAXIMUM_F64, etc.
GREP_PATTERNS: FMINIMUM, FMAXIMUM, fminimumf, fmaximumf
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler isArm64ECMangledFunctionName function added
OLD_API: N/A
NEW_API: bool isArm64ECMangledFunctionName(StringRef Name)
GREP_PATTERNS: isArm64ECMangledFunctionName, @$$h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ExtensibleRTTI RTTIExtends now supports multiple parent classes
OLD_API: class RTTIExtends : public ParentT
NEW_API: class RTTIExtends : public ParentT, public ParentTs...
GREP_PATTERNS: RTTIExtends, classof
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support/Compiler.h LLVM_LIFETIME_BOUND macro added
OLD_API: N/A
NEW_API: #define LLVM_LIFETIME_BOUND [[clang::lifetimebound]]
GREP_PATTERNS: LLVM_LIFETIME_BOUND
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Endian.h memcpy cast to void pointer added
OLD_API: memcpy(&ret, ...)
NEW_API: memcpy(static_cast<void *>(&ret), ...)
GREP_PATTERNS: memcpy, static_cast
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVPTXAddrSpace.h header added with address space enums
OLD_API: N/A
NEW_API: llvm/Support/NVPTXAddrSpace.h with NVPTXAS::AddressSpace enum
GREP_PATTERNS: NVPTXAddrSpace, NVPTXAS
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetOpcodes.def G_STEP_VECTOR and G_FSINCOS opcodes added
OLD_API: N/A
NEW_API: HANDLE_TARGET_OPCODE(G_STEP_VECTOR), HANDLE_TARGET_OPCODE(G_FSINCOS)
GREP_PATTERNS: G_STEP_VECTOR, G_FSINCOS
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits.h LLVM_ABI macro added to trait structs
OLD_API: template <> struct ScalarEnumerationTraits<Type>
NEW_API: template <> struct LLVM_ABI ScalarEnumerationTraits<Type>
GREP_PATTERNS: LLVM_ABI, ScalarEnumerationTraits, ScalarBitSetTraits, ScalarTraits
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis omitUsesFromAbove parameter added
OLD_API: N/A
NEW_API: bool omitUsesFromAbove = true
GREP_PATTERNS: omitUsesFromAbove
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect now has TileType definition
OLD_API: N/A
NEW_API: def AMX_TileType with shape and elementType parameters
GREP_PATTERNS: AMX_TileType, AMX_Type, getTileType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX operations changed from getVectorType to getTileType
OLD_API: VectorType getVectorType()
NEW_API: TileType getTileType()
GREP_PATTERNS: getTileType, getVectorType, getLhsTileType, getRhsTileType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMXDialect now includes GET_TYPEDEF_CLASSES
OLD_API: N/A
NEW_API: #define GET_TYPEDEF_CLASSES, #include "mlir/Dialect/AMX/AMXTypes.h.inc"
GREP_PATTERNS: GET_TYPEDEF_CLASSES, AMXTypes.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: populateAMXLegalizeForLLVMExportPatterns signature changed
OLD_API: void populateAMXLegalizeForLLVMExportPatterns(RewritePatternSet &patterns)
NEW_API: void populateAMXLegalizeForLLVMExportPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns)
GREP_PATTERNS: populateAMXLegalizeForLLVMExportPatterns, registerConvertAMXToLLVMInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineOps now includes StaticValueUtils header
OLD_API: N/A
NEW_API: #include "mlir/Dialect/Utils/StaticValueUtils.h"
GREP_PATTERNS: StaticValueUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineOps delinearize_index and linearize_index builders changed
OLD_API: OpBuilder with ArrayRef<OpFoldResult> basis
NEW_API: OpBuilder with both ArrayRef<OpFoldResult> and ArrayRef<int64_t> basis variants
GREP_PATTERNS: delinearize_index, linearize_index, getMixedBasis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineLoopUtils permuteLoops parameter changed from MutableArrayRef to ArrayRef
OLD_API: unsigned permuteLoops(MutableArrayRef<AffineForOp> inputNest, ...)
NEW_API: unsigned permuteLoops(ArrayRef<AffineForOp> inputNest, ...)
GREP_PATTERNS: permuteLoops, MutableArrayRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineUtils delinearizeIndex and linearizeIndex functions added
OLD_API: N/A
NEW_API: FailureOr<SmallVector<Value>> delinearizeIndex(...), OpFoldResult linearizeIndex(...)
GREP_PATTERNS: delinearizeIndex, linearizeIndex
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithTransforms populateArithIntNarrowingPatterns renamed
OLD_API: void populateArithIntNarrowingPatterns(RewritePatternSet &patterns, ...)
NEW_API: void populateIntRangeNarrowingPatterns(RewritePatternSet &patterns, ArrayRef<unsigned> bitwidthsSupported)
GREP_PATTERNS: populateArithIntNarrowingPatterns, populateIntRangeNarrowingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BufferizableOpInterface AliasList template parameter removed
OLD_API: template <typename T> class AliasList
NEW_API: class AliasList
GREP_PATTERNS: AliasList
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FuncBufferizableOpInterfaceImpl getReturnOps function added
OLD_API: N/A
NEW_API: SmallVector<func::ReturnOp> getReturnOps(func::FuncOp funcOp)
GREP_PATTERNS: getReturnOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI DataLayoutEntryInterface parameter type changed
OLD_API: ArrayRefParameter<"DeviceIDTargetDeviceSpecPair", "">
NEW_API: ArrayRefParameter<"DataLayoutEntryInterface">
GREP_PATTERNS: DataLayoutEntryInterface, DeviceIDTargetDeviceSpecPair
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DecomposeCallGraphTypes ValueDecomposer class removed
OLD_API: class ValueDecomposer with decomposeValue methods
NEW_API: N/A - class removed
GREP_PATTERNS: ValueDecomposer, decomposeValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMAttrDefs count and upperBound optional parameters added
OLD_API: N/A
NEW_API: OptionalParameter<"::mlir::Attribute">:$count, OptionalParameter<"::mlir::Attribute">:$upperBound
GREP_PATTERNS: count, upperBound
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMDialect includes InstrTypes.h and adds assume tags
OLD_API: N/A
NEW_API: #include "llvm/IR/InstrTypes.h", struct AssumeAlignTag, struct AssumeSeparateStorageTag
GREP_PATTERNS: AssumeAlignTag, AssumeSeparateStorageTag
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMInterfaces getIsExactName and getNonNegName methods added
OLD_API: N/A
NEW_API: StringRef getIsExactName(), StringRef getNonNegName()
GREP_PATTERNS: getIsExactName, getNonNegName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIntrinsicOps memset builders and operand bundles added
OLD_API: N/A
NEW_API: build with isVolatile parameter, ArrayRef<llvm::OperandBundleDefT<Value>> opBundles
GREP_PATTERNS: isVolatile, opBundles, OperandBundleDefT
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMOps new integer arithmetic and cast ops with flags
OLD_API: N/A
NEW_API: LLVM_IntArithmeticOpWithExactFlag, LLVM_CastOpWithNNegFlag, LLVM_CastOpWithOverflowFlag
GREP_PATTERNS: LLVM_IntArithmeticOpWithExactFlag, LLVM_CastOpWithNNegFlag, LLVM_CastOpWithOverflowFlag
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMTypes LLVMX86AMXType added
OLD_API: N/A
NEW_API: def LLVMX86AMXType : LLVMType<"LLVMX86AMX", "x86_amx">
GREP_PATTERNS: LLVMX86AMXType, x86_amx
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LinalgInterfaces indexing_maps documentation updated
OLD_API: N/A
NEW_API: Documentation clarifies explicit indexing maps requirement
GREP_PATTERNS: indexing_maps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LinalgStructuredOps cast attribute and builders changed
OLD_API: N/A
NEW_API: DefaultValuedOptionalAttr<TypeFnAttr, "TypeFn::cast_signed">:$cast, buildStructuredOp variants
GREP_PATTERNS: cast, buildStructuredOp, getIteratorTypesArray, regionBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LinalgTransformOps Syntax resultOptional parameter added
OLD_API: Type &resultType
NEW_API: Type &resultType, bool resultOptional = true
GREP_PATTERNS: resultOptional
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GeneralizePadOpPattern constructor signature changed
OLD_API: GeneralizePadOpPattern(MLIRContext *context, optimizeCopyFn callback)
NEW_API: GeneralizePadOpPattern(MLIRContext *context, PatternBenefit benefit = 1)
GREP_PATTERNS: GeneralizePadOpPattern, populateInsertSliceVectorizationPatterns, populateDecomposeProjectedPermutationPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshOps sharded_dims_sizes renamed to sharded_dims_offsets
OLD_API: SmallVector<int64_t> static_sharded_dims_sizes, getStaticShardedDimsSizes()
NEW_API: SmallVector<int64_t> static_sharded_dims_offsets, getStaticShardedDimsOffsets()
GREP_PATTERNS: sharded_dims_offsets, sharded_dims_sizes, getStaticShardedDimsOffsets, getDynamicShardedDimsOffsets
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MeshOps new equality comparison methods added
OLD_API: N/A
NEW_API: bool equalHaloSizes(const MeshSharding &rhs) const, bool equalShardSizes(const MeshSharding &rhs) const
GREP_PATTERNS: equalHaloSizes, equalShardSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACCOps data exit ops refactored with new base classes
OLD_API: Individual op definitions
NEW_API: OpenACC_DataExitOpWithVarPtr, OpenACC_DataExitOpNoVarPtr base classes
GREP_PATTERNS: OpenACC_DataExitOpWithVarPtr, OpenACC_DataExitOpNoVarPtr, getBody
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACCOps firstprivateOperands parameter name corrected
OLD_API: gangFirstPrivateOperands
NEW_API: firstprivateOperands
GREP_PATTERNS: firstprivateOperands, gangFirstPrivateOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMPOps bind clause and loop construct changes
OLD_API: N/A
NEW_API: OpenMP_BindClauseSkip, bind_kind attribute, loop construct binding documentation
GREP_PATTERNS: bind_kind, OpenMP_BindClauseSkip
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCFUtils loopUnrollByFactor return type changed
OLD_API: LogicalResult loopUnrollByFactor(...)
NEW_API: FailureOr<UnrolledLoopInfo> loopUnrollByFactor(...), struct UnrolledLoopInfo
GREP_PATTERNS: loopUnrollByFactor, UnrolledLoopInfo
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseIterationTypeConverter now extends TypeConverter directly
OLD_API: struct SparseIterationTypeConverter : public OneToNTypeConverter
NEW_API: struct SparseIterationTypeConverter : public TypeConverter
GREP_PATTERNS: SparseIterationTypeConverter, OneToNTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TensorOps decomposeOperation method added
OLD_API: N/A
NEW_API: FailureOr<SmallVector<Value>> decomposeOperation(OpBuilder &builder)
GREP_PATTERNS: decomposeOperation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TosaOpBase Tosa_ElementwiseUnaryOp class added
OLD_API: N/A
NEW_API: class Tosa_ElementwiseUnaryOp<string mnemonic, list<Trait> traits = []>
GREP_PATTERNS: Tosa_ElementwiseUnaryOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorTransforms populateVectorStepLoweringPatterns added
OLD_API: N/A
NEW_API: void populateVectorStepLoweringPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateVectorStepLoweringPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Block isReachable method added
OLD_API: N/A
NEW_API: bool isReachable(Block *other, SmallPtrSet<Block *, 16> &&except = {})
GREP_PATTERNS: isReachable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CommonAttrConstraints IntegerSetAttr constraint added
OLD_API: N/A
NEW_API: IntegerSetAttr constraint with storageType and returnType
GREP_PATTERNS: IntegerSetAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dominance properlyDominates and postDominates signatures changed
OLD_API: bool properlyDominates(Block *a, Block *b) const, bool postDominates(Operation *a, Operation *b)
NEW_API: bool properlyDominatesImpl(...), bool properlyPostDominates(..., bool enclosingOpOk = true) const
GREP_PATTERNS: properlyDominatesImpl, properlyPostDominates, postDominates, enclosingOpOk
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch ForwardingListener constructor changed
OLD_API: ForwardingListener(OpBuilder::Listener *listener) : listener(listener) {}
NEW_API: ForwardingListener(OpBuilder::Listener *listener) : listener(listener), rewriteListener(...)
GREP_PATTERNS: ForwardingListener, rewriteListener
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataLayoutInterfaces DeviceIDTargetDeviceSpecPair renamed
OLD_API: using DeviceIDTargetDeviceSpecPair, DeviceIDTargetDeviceSpecPairListRef
NEW_API: using TargetDeviceSpecEntry = std::pair<StringAttr, TargetDeviceSpecInterface>
GREP_PATTERNS: TargetDeviceSpecEntry, DeviceIDTargetDeviceSpecPair
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ViewLikeInterface printDynamicIndexList and parseDynamicIndexList added
OLD_API: N/A
NEW_API: void printDynamicIndexList(...), ParseResult parseDynamicIndexList(...)
GREP_PATTERNS: printDynamicIndexList, parseDynamicIndexList
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IndentedOstream string slicing changed from slice to substr
OLD_API: str.slice(0, idx), str.slice(idx + 1, StringRef::npos)
NEW_API: str.substr(0, idx), str.substr(idx + 1)
GREP_PATTERNS: substr, slice
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion materializeTargetConversion return type changed
OLD_API: Value materializeTargetConversion(...), TargetMaterializationCallbackFn returns Value
NEW_API: SmallVector<Value> materializeTargetConversion(...), TargetMaterializationCallbackFn returns SmallVector<Value>
GREP_PATTERNS: materializeTargetConversion, TargetMaterializationCallbackFn, replaceOpWithMultiple
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneToNTypeConversion class removed and merged into TypeConverter
OLD_API: class OneToNTypeConverter : public TypeConverter, OneToNMaterializationCallbackFn
NEW_API: Use TypeConverter directly, applyPartialOneToNConversion takes TypeConverter &
GREP_PATTERNS: OneToNTypeConverter, OneToNMaterializationCallbackFn, applyPartialOneToNConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Passes CSE pass macro renamed
OLD_API: #define GEN_PASS_DECL_CSEPASS
NEW_API: #define GEN_PASS_DECL_CSE
GREP_PATTERNS: GEN_PASS_DECL_CSE, GEN_PASS_DECL_CSEPASS
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: WalkPatternRewriteDriver header added
OLD_API: N/A
NEW_API: mlir/Transforms/WalkPatternRewriteDriver.h with walkAndApplyPatterns function
GREP_PATTERNS: WalkPatternRewriteDriver, walkAndApplyPatterns
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMakePolicy CMP0156 added for library deduplication
OLD_API: N/A
NEW_API: cmake_policy(SET CMP0156 NEW)
GREP_PATTERNS: CMP0156
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleOutOfTreeLLVM.cmake file removed
OLD_API: cmake/Modules/HandleOutOfTreeLLVM.cmake
NEW_API: N/A - file deleted
GREP_PATTERNS: HandleOutOfTreeLLVM
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMAKE_MODULE_LINKER_FLAGS Apple dynamic_lookup changed
OLD_API: -Wl,-undefined -Wl,suppress
NEW_API: -Wl,-undefined -Wl,dynamic_lookup
GREP_PATTERNS: CMAKE_MODULE_LINKER_FLAGS, dynamic_lookup, suppress
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU raw_buffer_atomic_fadd now supports BF16
OLD_API: AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16]>]>
NEW_API: AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16, BF16]>]>
GREP_PATTERNS: raw_buffer_atomic_fadd, BF16
---