# LLVM Changelog Analysis
**From:** 6c64c8a6f3f7
**To:** 813f7c3820d0

## Breaking Changes

- **[llvm]** APInt constructor default parameter changed from true to false
  - Old: `APInt(numBits, val, implicitTrunc = true)`
  - New: `APInt(numBits, val, implicitTrunc = false)`
  - Grep patterns: APInt.*implicitTrunc
- **[llvm]** ArrayRef constructors now require LLVM_LIFETIME_BOUND annotation
  - Old: `ArrayRef(const T *data, size_t length)`
  - New: `ArrayRef(const T *data LLVM_LIFETIME_BOUND, size_t length)`
  - Grep patterns: ArrayRef.*data.*length, ArrayRef.*begin.*end
- **[llvm]** StringRef methods now use data() and size() instead of direct member access
  - Old: `StringRef::begin/end using Data/Length directly`
  - New: `StringRef::begin/end using data()/size() methods`
  - Grep patterns: StringRef.*Data, StringRef.*Length, compareMemory.*end.*Suffix
- **[llvm]** DIBuilder createClassType signature changed with new parameters
  - Old: `createClassType(..., StringRef UniqueIdentifier = "")`
  - New: `createClassType(..., StringRef UniqueIdentifier = "", DIType *Specification = nullptr, uint32_t NumExtraInhabitants = 0)`
  - Grep patterns: createClassType, UniqueIdentifier, Specification, NumExtraInhabitants
- **[llvm]** DataLayout getNonIntegralAddressSpaces return type changed
  - Old: `ArrayRef<unsigned> getNonIntegralAddressSpaces() const`
  - New: `SmallVector<unsigned, 8> getNonIntegralAddressSpaces() const`
  - Grep patterns: getNonIntegralAddressSpaces, NonIntegralAddressSpaces
- **[llvm]** DIBasicType and DICompositeType signatures changed with NumExtraInhabitants
  - Old: `DIBasicType/DICompositeType with Flags parameter`
  - New: `DIBasicType/DICompositeType with NumExtraInhabitants parameter`
  - Grep patterns: DIBasicType, DICompositeType, NumExtraInhabitants, getNumExtraInhabitants
- **[llvm]** StructType setBody now returns Error instead of void
  - Old: `void setBody(ArrayRef<Type *> Elements, bool isPacked = false)`
  - New: `Error setBodyOrError(ArrayRef<Type *> Elements, bool isPacked = false)`
  - Grep patterns: setBody, setBodyOrError, checkBody
- **[llvm]** Intrinsics.td LLVMAnyPointerType changed from iPTRAny to pAny
  - Old: `class LLVMAnyPointerType : LLVMAnyType<iPTRAny>`
  - New: `class LLVMAnyPointerType : LLVMAnyType<pAny>`
  - Grep patterns: LLVMAnyPointerType, iPTRAny
- **[llvm]** StructuralHash return type changed from IRHash to stable_hash
  - Old: `IRHash StructuralHash(const Function &F, bool DetailedHash = false)`
  - New: `stable_hash StructuralHash(const Function &F, bool DetailedHash = false)`
  - Grep patterns: StructuralHash, IRHash, stable_hash, FunctionHashInfo
- **[llvm]** Type isScalableTy signature changed
  - Old: `bool containsScalableVectorType(SmallPtrSetImpl<Type *> *Visited = nullptr) const`
  - New: `bool isScalableTy(SmallPtrSetImpl<const Type *> &Visited) const`
  - Grep patterns: isScalableTy, containsScalableVectorType
- **[llvm]** Endian.h memcpy now uses explicit void* cast
  - Old: `memcpy(&ret, ...)`
  - New: `memcpy(static_cast<void *>(&ret), ...)`
  - Grep patterns: memcpy.*static_cast.*void
- **[llvm]** ExtensibleRTTI RTTIExtends now supports multiple parent classes
  - Old: `class RTTIExtends : public ParentT`
  - New: `class RTTIExtends : public ParentT, public ParentTs...`
  - Grep patterns: RTTIExtends, classof
- **[llvm]** StringMapEntry tuple_size and tuple_element specializations changed
  - Old: `namespace std { struct tuple_size<llvm::StringMapEntry<ValueTy>> }`
  - New: `struct std::tuple_size<llvm::StringMapEntry<ValueTy>>`
  - Grep patterns: StringMapEntry, tuple_size, tuple_element
- **[llvm]** ModuleSummaryIndexYAML FunctionSummaryYaml renamed to GlobalValueSummaryYaml
  - Old: `struct FunctionSummaryYaml`
  - New: `struct GlobalValueSummaryYaml`
  - Grep patterns: FunctionSummaryYaml, GlobalValueSummaryYaml, AliasSummary
- **[cmake]** HandleOutOfTreeLLVM.cmake file deleted
  - Old: `cmake/Modules/HandleOutOfTreeLLVM.cmake`
  - New: `N/A (file removed)`
  - Grep patterns: HandleOutOfTreeLLVM
- **[cmake]** HandleLLVMOptions.cmake Darwin linker flag changed
  - Old: `-Wl,-undefined -Wl,suppress`
  - New: `-Wl,-undefined -Wl,dynamic_lookup`
  - Grep patterns: CMAKE_MODULE_LINKER_FLAGS, suppress, dynamic_lookup
- **[mlir]** AMX Transforms populateAMXLegalizeForLLVMExportPatterns signature changed
  - Old: `void populateAMXLegalizeForLLVMExportPatterns(RewritePatternSet &patterns)`
  - New: `void populateAMXLegalizeForLLVMExportPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns)`
  - Grep patterns: populateAMXLegalizeForLLVMExportPatterns, registerConvertAMXToLLVMInterface
- **[mlir]** Affine permuteLoops parameter changed from MutableArrayRef to ArrayRef
  - Old: `unsigned permuteLoops(MutableArrayRef<AffineForOp> inputNest, ...)`
  - New: `unsigned permuteLoops(ArrayRef<AffineForOp> inputNest, ...)`
  - Grep patterns: permuteLoops
- **[mlir]** Arith populateArithIntNarrowingPatterns renamed to populateIntRangeNarrowingPatterns
  - Old: `void populateArithIntNarrowingPatterns(RewritePatternSet &patterns, ...)`
  - New: `void populateIntRangeNarrowingPatterns(RewritePatternSet &patterns, ArrayRef<unsigned> bitwidthsSupported)`
  - Grep patterns: populateArithIntNarrowingPatterns, populateIntRangeNarrowingPatterns
- **[mlir]** Bufferization AliasList template parameter removed
  - Old: `template <typename T> class AliasList`
  - New: `class AliasList`
  - Grep patterns: AliasList
- **[mlir]** DLTI DataLayoutEntryInterface parameter type changed
  - Old: `ArrayRefParameter<"DeviceIDTargetDeviceSpecPair", "">:$entries`
  - New: `ArrayRefParameter<"DataLayoutEntryInterface">:$entries`
  - Grep patterns: DataLayoutEntryInterface, DeviceIDTargetDeviceSpecPair
- **[mlir]** Func DecomposeCallGraphTypes ValueDecomposer class removed
  - Old: `class ValueDecomposer { ... }`
  - New: `N/A (class removed)`
  - Grep patterns: ValueDecomposer, decomposeValue
- **[mlir]** LLVMIR LLVMIntrinsicOps.td memset builders changed
  - Old: `build($_builder, $_state, dst, val, len)`
  - New: `build($_builder, $_state, dst, val, len, isVolatile, ...)`
  - Grep patterns: memset.*build, isVolatile, opBundles
- **[mlir]** Linalg GeneralizePadOpPattern constructor signature changed
  - Old: `GeneralizePadOpPattern(MLIRContext *context, std::function optimizeCopyFn)`
  - New: `GeneralizePadOpPattern(MLIRContext *context, PatternBenefit benefit = 1)`
  - Grep patterns: GeneralizePadOpPattern, optimizeCopyFn
- **[mlir]** Mesh MeshOps sharded_dims_sizes renamed to sharded_dims_offsets
  - Old: `SmallVector<int64_t> static_sharded_dims_sizes, getStaticShardedDimsSizes()`
  - New: `SmallVector<int64_t> static_sharded_dims_offsets, getStaticShardedDimsOffsets()`
  - Grep patterns: sharded_dims_sizes, sharded_dims_offsets, getStaticShardedDimsSizes, getStaticShardedDimsOffsets
- **[mlir]** OpenACC OpenACCOps.td firstprivateOperands parameter name fixed
  - Old: `gangFirstPrivateOperands`
  - New: `firstprivateOperands`
  - Grep patterns: firstprivateOperands, gangFirstPrivateOperands
- **[mlir]** SCF Utils loopUnrollByFactor return type changed
  - Old: `LogicalResult loopUnrollByFactor(...)`
  - New: `FailureOr<UnrolledLoopInfo> loopUnrollByFactor(...), struct UnrolledLoopInfo`
  - Grep patterns: loopUnrollByFactor, UnrolledLoopInfo
- **[mlir]** SparseTensor SparseIterationTypeConverter base class changed
  - Old: `struct SparseIterationTypeConverter : public OneToNTypeConverter`
  - New: `struct SparseIterationTypeConverter : public TypeConverter`
  - Grep patterns: SparseIterationTypeConverter, OneToNTypeConverter
- **[mlir]** IR Dominance properlyDominates and postDominates signatures changed
  - Old: `bool properlyDominates(Block *a, Block *b) const, bool postDominates(Operation *a, Operation *b)`
  - New: `bool properlyDominatesImpl(Block *a, Block *b) const, bool properlyPostDominates(Operation *a, Operation *b, bool enclosingOpOk = true) const`
  - Grep patterns: properlyDominates, properlyDominatesImpl, properlyPostDominates, postDominates
- **[mlir]** IR PatternMatch ForwardingListener constructor changed
  - Old: `ForwardingListener(OpBuilder::Listener *listener) : listener(listener) {}`
  - New: `ForwardingListener(OpBuilder::Listener *listener) : listener(listener), rewriteListener(...) {}`
  - Grep patterns: ForwardingListener, rewriteListener
- **[mlir]** Interfaces DataLayoutInterfaces DeviceIDTargetDeviceSpecPair renamed
  - Old: `using DeviceIDTargetDeviceSpecPair = ..., using DeviceIDTargetDeviceSpecPairListRef = ...`
  - New: `using TargetDeviceSpecEntry = std::pair<StringAttr, TargetDeviceSpecInterface>`
  - Grep patterns: DeviceIDTargetDeviceSpecPair, TargetDeviceSpecEntry
- **[mlir]** Support IndentedOstream string slicing changed
  - Old: `str.slice(0, idx), str.slice(idx + 1, StringRef::npos)`
  - New: `str.substr(0, idx), str.substr(idx + 1)`
  - Grep patterns: slice.*StringRef::npos, substr
- **[mlir]** Transforms DialectConversion materializeTargetConversion return type changed
  - Old: `Value materializeTargetConversion(...), TargetMaterializationCallbackFn returns Value`
  - New: `SmallVector<Value> materializeTargetConversion(...), TargetMaterializationCallbackFn returns SmallVector<Value>`
  - Grep patterns: materializeTargetConversion, TargetMaterializationCallbackFn, replaceOpWithMultiple
- **[mlir]** Transforms OneToNTypeConversion class removed
  - Old: `class OneToNTypeConverter : public TypeConverter, applyPartialOneToNConversion(Operation *op, OneToNTypeConverter &typeConverter, ...)`
  - New: `applyPartialOneToNConversion(Operation *op, TypeConverter &typeConverter, ...)`
  - Grep patterns: OneToNTypeConverter, OneToNMaterializationCallbackFn
- **[mlir]** Transforms Passes CSE pass macro renamed
  - Old: `#define GEN_PASS_DECL_CSEPASS`
  - New: `#define GEN_PASS_DECL_CSE`
  - Grep patterns: GEN_PASS_DECL_CSE, GEN_PASS_DECL_CSEPASS
- **[amdgpu]** AMDGPU raw_buffer_atomic_fadd now supports BF16
  - Old: `AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16]>]>`
  - New: `AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16, BF16]>]>`
  - Grep patterns: raw_buffer_atomic_fadd

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt constructor default parameter changed from true to false
OLD_API: APInt(numBits, val, implicitTrunc = true)
NEW_API: APInt(numBits, val, implicitTrunc = false)
GREP_PATTERNS: APInt.*implicitTrunc
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructors now require LLVM_LIFETIME_BOUND annotation
OLD_API: ArrayRef(const T *data, size_t length)
NEW_API: ArrayRef(const T *data LLVM_LIFETIME_BOUND, size_t length)
GREP_PATTERNS: ArrayRef.*data.*length, ArrayRef.*begin.*end
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef methods now use data() and size() instead of direct member access
OLD_API: StringRef::begin/end using Data/Length directly
NEW_API: StringRef::begin/end using data()/size() methods
GREP_PATTERNS: StringRef.*Data, StringRef.*Length, compareMemory.*end.*Suffix
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New TrieRawHashMap and TrieHashIndexGenerator headers added
OLD_API: N/A
NEW_API: llvm/ADT/TrieRawHashMap.h, llvm/ADT/TrieHashIndexGenerator.h
GREP_PATTERNS: TrieRawHashMap, TrieHashIndexGenerator, ThreadSafeTrieRawHashMap
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createClassType signature changed with new parameters
OLD_API: createClassType(..., StringRef UniqueIdentifier = "")
NEW_API: createClassType(..., StringRef UniqueIdentifier = "", DIType *Specification = nullptr, uint32_t NumExtraInhabitants = 0)
GREP_PATTERNS: createClassType, UniqueIdentifier, Specification, NumExtraInhabitants
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout getNonIntegralAddressSpaces return type changed
OLD_API: ArrayRef<unsigned> getNonIntegralAddressSpaces() const
NEW_API: SmallVector<unsigned, 8> getNonIntegralAddressSpaces() const
GREP_PATTERNS: getNonIntegralAddressSpaces, NonIntegralAddressSpaces
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType and DICompositeType signatures changed with NumExtraInhabitants
OLD_API: DIBasicType/DICompositeType with Flags parameter
NEW_API: DIBasicType/DICompositeType with NumExtraInhabitants parameter
GREP_PATTERNS: DIBasicType, DICompositeType, NumExtraInhabitants, getNumExtraInhabitants
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StructType setBody now returns Error instead of void
OLD_API: void setBody(ArrayRef<Type *> Elements, bool isPacked = false)
NEW_API: Error setBodyOrError(ArrayRef<Type *> Elements, bool isPacked = false)
GREP_PATTERNS: setBody, setBodyOrError, checkBody
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FastMathFlags new utility functions added
OLD_API: N/A
NEW_API: FastMathFlags::intersectRewrite, FastMathFlags::unionValue
GREP_PATTERNS: intersectRewrite, unionValue, RewriteMask, ValueMask
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Function viewCFG methods added
OLD_API: N/A
NEW_API: void viewCFG(const char *OutputFileName) const, void viewCFGOnly(const char *OutputFileName) const
GREP_PATTERNS: viewCFG, viewCFGOnly
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CmpInst isEquivalence method added
OLD_API: N/A
NEW_API: bool isEquivalence(bool Invert = false) const
GREP_PATTERNS: isEquivalence
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td LLVMAnyPointerType changed from iPTRAny to pAny
OLD_API: class LLVMAnyPointerType : LLVMAnyType<iPTRAny>
NEW_API: class LLVMAnyPointerType : LLVMAnyType<pAny>
GREP_PATTERNS: LLVMAnyPointerType, iPTRAny, pAny
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StructuralHash return type changed from IRHash to stable_hash
OLD_API: IRHash StructuralHash(const Function &F, bool DetailedHash = false)
NEW_API: stable_hash StructuralHash(const Function &F, bool DetailedHash = false)
GREP_PATTERNS: StructuralHash, IRHash, stable_hash, FunctionHashInfo
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type isScalableTy signature changed
OLD_API: bool containsScalableVectorType(SmallPtrSetImpl<Type *> *Visited = nullptr) const
NEW_API: bool isScalableTy(SmallPtrSetImpl<const Type *> &Visited) const
GREP_PATTERNS: isScalableTy, containsScalableVectorType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_LIFETIME_BOUND macro added to Compiler.h
OLD_API: N/A
NEW_API: #define LLVM_LIFETIME_BOUND [[clang::lifetimebound]]
GREP_PATTERNS: LLVM_LIFETIME_BOUND
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Endian.h memcpy now uses explicit void* cast
OLD_API: memcpy(&ret, ...)
NEW_API: memcpy(static_cast<void *>(&ret), ...)
GREP_PATTERNS: memcpy.*static_cast.*void
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ExtensibleRTTI RTTIExtends now supports multiple parent classes
OLD_API: class RTTIExtends : public ParentT
NEW_API: class RTTIExtends : public ParentT, public ParentTs...
GREP_PATTERNS: RTTIExtends, classof, isA
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMapEntry tuple_size and tuple_element specializations changed
OLD_API: namespace std { struct tuple_size<llvm::StringMapEntry<ValueTy>> }
NEW_API: struct std::tuple_size<llvm::StringMapEntry<ValueTy>>
GREP_PATTERNS: StringMapEntry, tuple_size, tuple_element
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler isArm64ECMangledFunctionName function added
OLD_API: N/A
NEW_API: bool inline isArm64ECMangledFunctionName(StringRef Name)
GREP_PATTERNS: isArm64ECMangledFunctionName, Arm64EC
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndexYAML FunctionSummaryYaml renamed to GlobalValueSummaryYaml
OLD_API: struct FunctionSummaryYaml
NEW_API: struct GlobalValueSummaryYaml
GREP_PATTERNS: FunctionSummaryYaml, GlobalValueSummaryYaml, AliasSummary
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Operator isCommutative method added
OLD_API: N/A
NEW_API: bool isCommutative() const
GREP_PATTERNS: Operator.*isCommutative
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_NonZeroNotDenormalFP matcher added
OLD_API: N/A
NEW_API: inline cstfp_pred_ty<is_non_zero_not_denormal_fp> m_NonZeroNotDenormalFP()
GREP_PATTERNS: m_NonZeroNotDenormalFP, is_non_zero_not_denormal_fp
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def new fminimum and fmaximum entries added
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(FMINIMUM_F32, "fminimumf"), HANDLE_LIBCALL(FMAXIMUM_F32, "fmaximumf")
GREP_PATTERNS: FMINIMUM, FMAXIMUM, fminimum, fmaximum
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits LLVM_ABI macro added to trait specializations
OLD_API: template <> struct ScalarEnumerationTraits<Type>
NEW_API: template <> struct LLVM_ABI ScalarEnumerationTraits<Type>
GREP_PATTERNS: LLVM_ABI.*ScalarEnumerationTraits, LLVM_ABI.*ScalarBitSetTraits, LLVM_ABI.*ScalarTraits
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMakePolicy.cmake CMP0156 policy added
OLD_API: N/A
NEW_API: cmake_policy(SET CMP0156 NEW)
GREP_PATTERNS: CMP0156, duplicate.*libraries
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleOutOfTreeLLVM.cmake file deleted
OLD_API: cmake/Modules/HandleOutOfTreeLLVM.cmake
NEW_API: N/A (file removed)
GREP_PATTERNS: HandleOutOfTreeLLVM
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleLLVMOptions.cmake Darwin linker flag changed
OLD_API: -Wl,-undefined -Wl,suppress
NEW_API: -Wl,-undefined -Wl,dynamic_lookup
GREP_PATTERNS: CMAKE_MODULE_LINKER_FLAGS, suppress, dynamic_lookup
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis omitUsesFromAbove parameter added
OLD_API: N/A
NEW_API: bool omitUsesFromAbove = true
GREP_PATTERNS: omitUsesFromAbove
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect now has type definitions with TileType
OLD_API: N/A
NEW_API: class AMX_Type, def AMX_TileType, TileType getTileType()
GREP_PATTERNS: AMX_Type, AMX_TileType, getTileType, TileTypeElementType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX Transforms populateAMXLegalizeForLLVMExportPatterns signature changed
OLD_API: void populateAMXLegalizeForLLVMExportPatterns(RewritePatternSet &patterns)
NEW_API: void populateAMXLegalizeForLLVMExportPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns)
GREP_PATTERNS: populateAMXLegalizeForLLVMExportPatterns, registerConvertAMXToLLVMInterface
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine AffineOps.h now includes StaticValueUtils.h
OLD_API: N/A
NEW_API: #include "mlir/Dialect/Utils/StaticValueUtils.h"
GREP_PATTERNS: StaticValueUtils
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine delinearize_index and linearize_index ops have new builders
OLD_API: OpBuilder<(ins "Value":$linear_index, "ArrayRef<OpFoldResult>":$basis)>
NEW_API: OpBuilder<(ins "Value":$linear_index, "ArrayRef<OpFoldResult>":$basis)>, OpBuilder<(ins "Value":$linear_index, "ArrayRef<int64_t>":$basis)>
GREP_PATTERNS: delinearize_index, linearize_index, getMixedBasis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine permuteLoops parameter changed from MutableArrayRef to ArrayRef
OLD_API: unsigned permuteLoops(MutableArrayRef<AffineForOp> inputNest, ...)
NEW_API: unsigned permuteLoops(ArrayRef<AffineForOp> inputNest, ...)
GREP_PATTERNS: permuteLoops
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Utils delinearizeIndex and linearizeIndex functions added
OLD_API: N/A
NEW_API: FailureOr<SmallVector<Value>> delinearizeIndex(...), OpFoldResult linearizeIndex(...)
GREP_PATTERNS: delinearizeIndex, linearizeIndex
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith populateArithIntNarrowingPatterns renamed to populateIntRangeNarrowingPatterns
OLD_API: void populateArithIntNarrowingPatterns(RewritePatternSet &patterns, ...)
NEW_API: void populateIntRangeNarrowingPatterns(RewritePatternSet &patterns, ArrayRef<unsigned> bitwidthsSupported)
GREP_PATTERNS: populateArithIntNarrowingPatterns, populateIntRangeNarrowingPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization AliasList template parameter removed
OLD_API: template <typename T> class AliasList
NEW_API: class AliasList
GREP_PATTERNS: AliasList
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization FuncBufferizableOpInterfaceImpl getReturnOps function added
OLD_API: N/A
NEW_API: SmallVector<func::ReturnOp> getReturnOps(func::FuncOp funcOp)
GREP_PATTERNS: getReturnOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI DataLayoutEntryInterface parameter type changed
OLD_API: ArrayRefParameter<"DeviceIDTargetDeviceSpecPair", "">:$entries
NEW_API: ArrayRefParameter<"DataLayoutEntryInterface">:$entries
GREP_PATTERNS: DataLayoutEntryInterface, DeviceIDTargetDeviceSpecPair
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func DecomposeCallGraphTypes ValueDecomposer class removed
OLD_API: class ValueDecomposer { ... }
NEW_API: N/A (class removed)
GREP_PATTERNS: ValueDecomposer, decomposeValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMAttrDefs.td new optional parameters added
OLD_API: N/A
NEW_API: OptionalParameter<"::mlir::Attribute">:$count, OptionalParameter<"::mlir::Attribute">:$upperBound
GREP_PATTERNS: count, upperBound
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMDialect.h new tag structs added
OLD_API: N/A
NEW_API: struct AssumeAlignTag, struct AssumeSeparateStorageTag
GREP_PATTERNS: AssumeAlignTag, AssumeSeparateStorageTag
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMInterfaces.td new interface methods added
OLD_API: N/A
NEW_API: getIsExactName, getNonNegName interface methods
GREP_PATTERNS: getIsExactName, getNonNegName
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMIntrinsicOps.td memset builders changed
OLD_API: build($_builder, $_state, dst, val, len)
NEW_API: build($_builder, $_state, dst, val, len, isVolatile, ...)
GREP_PATTERNS: memset.*build, isVolatile, opBundles
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMOps.td new op classes with flags added
OLD_API: N/A
NEW_API: class LLVM_IntArithmeticOpWithExactFlag, class LLVM_CastOpWithNNegFlag, class LLVM_CastOpWithOverflowFlag
GREP_PATTERNS: LLVM_IntArithmeticOpWithExactFlag, LLVM_CastOpWithNNegFlag, LLVM_CastOpWithOverflowFlag
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMTypes.td LLVMX86AMXType added
OLD_API: N/A
NEW_API: def LLVMX86AMXType : LLVMType<"LLVMX86AMX", "x86_amx">
GREP_PATTERNS: LLVMX86AMXType, x86_amx
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgInterfaces.td documentation updated
OLD_API: N/A
NEW_API: explicit indexing maps documentation added
GREP_PATTERNS: indexing.*maps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgStructuredOps.td new attributes and builders added
OLD_API: N/A
NEW_API: DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps, cast attribute, buildStructuredOp overloads
GREP_PATTERNS: indexing_maps, cast, buildStructuredOp, regionBuilder
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg GeneralizePadOpPattern constructor signature changed
OLD_API: GeneralizePadOpPattern(MLIRContext *context, std::function optimizeCopyFn)
NEW_API: GeneralizePadOpPattern(MLIRContext *context, PatternBenefit benefit = 1)
GREP_PATTERNS: GeneralizePadOpPattern, optimizeCopyFn
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg new vectorization pattern functions added
OLD_API: N/A
NEW_API: void populateInsertSliceVectorizationPatterns(RewritePatternSet &patterns), void populateDecomposeProjectedPermutationPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateInsertSliceVectorizationPatterns, populateDecomposeProjectedPermutationPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh MeshOps sharded_dims_sizes renamed to sharded_dims_offsets
OLD_API: SmallVector<int64_t> static_sharded_dims_sizes, getStaticShardedDimsSizes()
NEW_API: SmallVector<int64_t> static_sharded_dims_offsets, getStaticShardedDimsOffsets()
GREP_PATTERNS: sharded_dims_sizes, sharded_dims_offsets, getStaticShardedDimsSizes, getStaticShardedDimsOffsets
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh MeshOps new comparison methods added
OLD_API: N/A
NEW_API: bool equalHaloSizes(const MeshSharding &rhs) const, bool equalShardSizes(const MeshSharding &rhs) const
GREP_PATTERNS: equalHaloSizes, equalShardSizes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh MeshOps getDpsInitsMutable method added
OLD_API: N/A
NEW_API: MutableOperandRange getDpsInitsMutable() { return getDestinationMutable(); }
GREP_PATTERNS: getDpsInitsMutable
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td new builder overloads and classes added
OLD_API: N/A
NEW_API: class OpenACC_DataExitOpWithVarPtr, class OpenACC_DataExitOpNoVarPtr, multiple build overloads
GREP_PATTERNS: OpenACC_DataExitOpWithVarPtr, OpenACC_DataExitOpNoVarPtr, varPtrPtr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td getBody method added
OLD_API: N/A
NEW_API: Block &getBody() { return getRegion().front(); }
GREP_PATTERNS: getBody.*getRegion
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td firstprivateOperands parameter name fixed
OLD_API: gangFirstPrivateOperands
NEW_API: firstprivateOperands
GREP_PATTERNS: firstprivateOperands, gangFirstPrivateOperands
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPClauses.td bind clause added
OLD_API: N/A
NEW_API: class OpenMP_BindClauseSkip, OptionalAttr<BindKindAttr>:$bind_kind
GREP_PATTERNS: OpenMP_BindClauseSkip, bind_kind, BindKindAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPOps.td loop construct documentation updated
OLD_API: N/A
NEW_API: loop construct with 3 binding types documentation
GREP_PATTERNS: loop.*construct, binding.*region
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF Utils loopUnrollByFactor return type changed
OLD_API: LogicalResult loopUnrollByFactor(...)
NEW_API: FailureOr<UnrolledLoopInfo> loopUnrollByFactor(...), struct UnrolledLoopInfo
GREP_PATTERNS: loopUnrollByFactor, UnrolledLoopInfo
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseTensor SparseIterationTypeConverter base class changed
OLD_API: struct SparseIterationTypeConverter : public OneToNTypeConverter
NEW_API: struct SparseIterationTypeConverter : public TypeConverter
GREP_PATTERNS: SparseIterationTypeConverter, OneToNTypeConverter
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor TensorOps.td decomposeOperation method added
OLD_API: N/A
NEW_API: FailureOr<SmallVector<Value>> decomposeOperation(OpBuilder &builder)
GREP_PATTERNS: decomposeOperation
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa TosaOpBase.td Tosa_ElementwiseUnaryOp class added
OLD_API: N/A
NEW_API: class Tosa_ElementwiseUnaryOp<string mnemonic, list<Trait> traits = []>
GREP_PATTERNS: Tosa_ElementwiseUnaryOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector LoweringPatterns populateVectorStepLoweringPatterns function added
OLD_API: N/A
NEW_API: void populateVectorStepLoweringPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateVectorStepLoweringPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Block isReachable method added
OLD_API: N/A
NEW_API: bool isReachable(Block *other, SmallPtrSet<Block *, 16> &&except = {})
GREP_PATTERNS: isReachable
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR CommonAttrConstraints.td IntegerSetAttr constraint added
OLD_API: N/A
NEW_API: let storageType = [{::mlir::IntegerSetAttr }], let returnType = [{ ::mlir::IntegerSet }]
GREP_PATTERNS: IntegerSetAttr, IntegerSet
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Dominance properlyDominates and postDominates signatures changed
OLD_API: bool properlyDominates(Block *a, Block *b) const, bool postDominates(Operation *a, Operation *b)
NEW_API: bool properlyDominatesImpl(Block *a, Block *b) const, bool properlyPostDominates(Operation *a, Operation *b, bool enclosingOpOk = true) const
GREP_PATTERNS: properlyDominates, properlyDominatesImpl, properlyPostDominates, postDominates
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR PatternMatch ForwardingListener constructor changed
OLD_API: ForwardingListener(OpBuilder::Listener *listener) : listener(listener) {}
NEW_API: ForwardingListener(OpBuilder::Listener *listener) : listener(listener), rewriteListener(...) {}
GREP_PATTERNS: ForwardingListener, rewriteListener
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces DataLayoutInterfaces DeviceIDTargetDeviceSpecPair renamed
OLD_API: using DeviceIDTargetDeviceSpecPair = ..., using DeviceIDTargetDeviceSpecPairListRef = ...
NEW_API: using TargetDeviceSpecEntry = std::pair<StringAttr, TargetDeviceSpecInterface>
GREP_PATTERNS: DeviceIDTargetDeviceSpecPair, TargetDeviceSpecEntry
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces ViewLikeInterface printDynamicIndexList and parseDynamicIndexList functions added
OLD_API: N/A
NEW_API: inline void printDynamicIndexList(...), inline ParseResult parseDynamicIndexList(...)
GREP_PATTERNS: printDynamicIndexList, parseDynamicIndexList
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Support IndentedOstream string slicing changed
OLD_API: str.slice(0, idx), str.slice(idx + 1, StringRef::npos)
NEW_API: str.substr(0, idx), str.substr(idx + 1)
GREP_PATTERNS: slice.*StringRef::npos, substr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion materializeTargetConversion return type changed
OLD_API: Value materializeTargetConversion(...), TargetMaterializationCallbackFn returns Value
NEW_API: SmallVector<Value> materializeTargetConversion(...), TargetMaterializationCallbackFn returns SmallVector<Value>
GREP_PATTERNS: materializeTargetConversion, TargetMaterializationCallbackFn, replaceOpWithMultiple
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms OneToNTypeConversion class removed
OLD_API: class OneToNTypeConverter : public TypeConverter, applyPartialOneToNConversion(Operation *op, OneToNTypeConverter &typeConverter, ...)
NEW_API: applyPartialOneToNConversion(Operation *op, TypeConverter &typeConverter, ...)
GREP_PATTERNS: OneToNTypeConverter, OneToNMaterializationCallbackFn
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms Passes CSE pass macro renamed
OLD_API: #define GEN_PASS_DECL_CSEPASS
NEW_API: #define GEN_PASS_DECL_CSE
GREP_PATTERNS: GEN_PASS_DECL_CSE, GEN_PASS_DECL_CSEPASS
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms WalkPatternRewriteDriver header added
OLD_API: N/A
NEW_API: mlir/Transforms/WalkPatternRewriteDriver.h with walkAndApplyPatterns function
GREP_PATTERNS: WalkPatternRewriteDriver, walkAndApplyPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg TransformOps Syntax resultOptional parameter added
OLD_API: Type &resultType)
NEW_API: Type &resultType, bool resultOptional = true)
GREP_PATTERNS: resultOptional
---

---
CATEGORY: breaking
COMPONENT: amdgpu
SUMMARY: AMDGPU raw_buffer_atomic_fadd now supports BF16
OLD_API: AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16]>]>
NEW_API: AnyTypeOf<[F32, VectorOfLengthAndType<[2], [F16, BF16]>]>
GREP_PATTERNS: raw_buffer_atomic_fadd, BF16
---