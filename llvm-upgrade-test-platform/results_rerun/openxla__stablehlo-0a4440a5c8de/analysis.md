# LLVM Changelog Analysis
**From:** cb2f0d0a5f14
**To:** 113f01aa82d0

## Breaking Changes

- **[llvm]** APFloat API refactored - convertFromSignExtendedInteger and convertFromZeroExtendedInteger removed
  - Old: `APFloat::convertFromSignExtendedInteger`
  - New: `APFloat::convertFromUnsignedParts`
  - Grep patterns: convertFromSignExtendedInteger, convertFromZeroExtendedInteger
- **[llvm]** APFloat getExactInverse parameter renamed from inv to Inv
  - Old: `APFloat::getExactInverse(APFloat *inv)`
  - New: `APFloat::getExactInverse(APFloat *Inv)`
  - Grep patterns: getExactInverse
- **[llvm]** BitVector find_prev_unset now const
  - Old: `BitVector::find_prev_unset(unsigned PriorTo)`
  - New: `BitVector::find_prev_unset(unsigned PriorTo) const`
  - Grep patterns: find_prev_unset
- **[llvm]** DenseMap iterator API refactored - makeIterator and makeConstIterator signatures changed
  - Old: `DenseMapBase::makeIterator(BucketT *P, BucketT *E, DebugEpochBase &Epoch, bool NoAdvance)`
  - New: `DenseMapBase::makeIterator(BucketT *TheBucket)`
  - Grep patterns: makeIterator, makeConstIterator, RetreatPastEmptyBuckets
- **[llvm]** DenseMap end() implementation changed
  - Old: `DenseMapBase::end() returns getBucketsEnd()`
  - New: `DenseMapBase::end() returns iterator::makeEnd(buckets(), *this)`
  - Grep patterns: DenseMapBase::end
- **[llvm]** DenseMapInfo specializations for integer types consolidated into template
  - Old: `DenseMapInfo<unsigned>, DenseMapInfo<unsigned long>, DenseMapInfo<int>, etc.`
  - New: `DenseMapInfo<T> template with std::numeric_limits<T>::max()`
  - Grep patterns: DenseMapInfo<unsigned, DenseMapInfo<int>, DenseMapInfo<long
- **[llvm]** DenseMap init parameter renamed from InitialReserve to NumElementsToReserve
  - Old: `DenseMap(unsigned InitialReserve)`
  - New: `DenseMap(unsigned NumElementsToReserve)`
  - Grep patterns: InitialReserve, NumElementsToReserve
- **[llvm]** BasicBlock Number field initialization changed from -1u to ~0u
  - Old: `unsigned Number = -1u`
  - New: `unsigned Number = ~0u`
  - Grep patterns: Number = -1u
- **[llvm]** DataLayout getTypeAllocSize now returns TypeSize instead of inline implementation
  - Old: `inline TypeSize getTypeAllocSize(Type *Ty)`
  - New: `TypeSize getTypeAllocSize(Type *Ty) (non-inline)`
  - Grep patterns: getTypeAllocSize
- **[llvm]** GlobalObject setSectionPrefix now returns bool instead of void
  - Old: `void setSectionPrefix(StringRef Prefix)`
  - New: `bool setSectionPrefix(StringRef Prefix)`
  - Grep patterns: setSectionPrefix
- **[llvm]** Instruction dropUBImplyingAttrsAndMetadata now accepts optional Keep parameter
  - Old: `void dropUBImplyingAttrsAndMetadata()`
  - New: `void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})`
  - Grep patterns: dropUBImplyingAttrsAndMetadata
- **[llvm]** PatternMatch refactored - apint_match and apfloat_match replaced with ap_match template
  - Old: `apint_match, apfloat_match`
  - New: `ap_match<APInt>, ap_match<APFloat>`
  - Grep patterns: apint_match, apfloat_match, m_APInt, m_APFloat
- **[llvm]** RuntimeLibcalls API refactored - getLibcallName now returns StringRef, getSupportedLibcallImpl changed
  - Old: `static const char *getLibcallImplName(RTLIB::LibcallImpl CallImpl)`
  - New: `static StringRef getLibcallImplName(RTLIB::LibcallImpl CallImpl), static iota_range<RTLIB::LibcallImpl> lookupLibcallImplName(StringRef Name)`
  - Grep patterns: getLibcallImplName, getSupportedLibcallImpl, lookupLibcallImplName
- **[llvm]** LLVMRemarkStreamer refactored - LLVMRemarkFileHandle class added, setupLLVMOptimizationRemarks return type changed
  - Old: `Expected<std::unique_ptr<ToolOutputFile>> setupLLVMOptimizationRemarks(...)`
  - New: `Expected<LLVMRemarkFileHandle> setupLLVMOptimizationRemarks(...), void finalizeLLVMOptimizationRemarks(LLVMContext &Context)`
  - Grep patterns: setupLLVMOptimizationRemarks, LLVMRemarkFileHandle, finalizeLLVMOptimizationRemarks
- **[llvm]** Metadata dispatchRecalculateHash and dispatchResetHash signatures simplified
  - Old: `dispatchRecalculateHash(NodeTy *N, std::true_type), dispatchResetHash(NodeTy *N, std::true_type)`
  - New: `dispatchRecalculateHash(NodeTy *N), dispatchResetHash(NodeTy *N)`
  - Grep patterns: dispatchRecalculateHash, dispatchResetHash
- **[mlir]** IntegerRelation addLocalFloorDiv and addLocalModulo now return unsigned
  - Old: `void addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, int64_t divisor)`
  - New: `unsigned addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, int64_t divisor), unsigned addLocalModulo(ArrayRef<DynamicAPInt> exprs, int64_t modulus)`
  - Grep patterns: addLocalFloorDiv, addLocalModulo
- **[mlir]** Matrix LLL method parameter changed from Fraction to const Fraction&
  - Old: `void LLL(Fraction delta)`
  - New: `void LLL(const Fraction &delta)`
- **[mlir]** ArithToAMDGPU conversion patterns now include supportsScaledExtTrunc parameter
  - Old: `populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz)`
  - New: `populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz, bool supportsScaledExtTrunc)`
  - Grep patterns: populateArithToAMDGPUConversionPatterns
- **[mlir]** CMake tablegen macros refactored - add_public_tablegen_target replaced with add_mlir_dialect_tablegen_target and add_mlir_generic_tablegen_target
  - Old: `add_public_tablegen_target, add_dependencies(mlir-headers ...)`
  - New: `add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target`
  - Grep patterns: add_public_tablegen_target, add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target
- **[mlir]** Affine Analysis Utils init method now accepts fullAffineDependences parameter
  - Old: `bool init()`
  - New: `bool init(bool fullAffineDependences = true)`
  - Grep patterns: init.*fullAffineDependences
- **[mlir]** LLVMTypeConverter packFunctionResults and convertCallingConventionType signatures changed
  - Old: `Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false) const, Type convertCallingConventionType(Type type, bool useBarePointerCallConv = false) const`
  - New: `packFunctionResults(TypeRange types, bool useBarePointerCallConv = false, SmallVector<SmallVector<Type>> *groupedTypes = nullptr, ...), LogicalResult convertCallingConventionType(Type type, SmallVectorImpl<Type> &result, bool useBarePointerCallConv = false) const`
  - Grep patterns: packFunctionResults, convertCallingConventionType, promoteBarePtrsToDescriptors, promoteOperands
- **[mlir]** XeVMToLLVM conversion patterns signature changed
  - Old: `void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, RewritePatternSet &patterns)`
  - Grep patterns: populateXeVMToLLVMConversionPatterns
- **[mlir]** AMDGPU Transforms CMakeLists.txt refactored to use add_mlir_dialect_tablegen_target
  - Old: `add_public_tablegen_target, add_dependencies(mlir-headers ...)`
  - New: `add_mlir_dialect_tablegen_target`
  - Grep patterns: MLIRAMDGPUTransformsIncGen
- **[mlir]** Func Utils replaceFuncWithNewOrder and replaceCallOpWithNewOrder signatures changed
  - Old: `FailureOr<FuncOp> replaceFuncWithNewOrder(RewriterBase &rewriter, FuncOp funcOp, llvm::ArrayRef<unsigned> newArgsOrder, llvm::ArrayRef<unsigned> newResultsOrder)`
  - New: `mlir::FailureOr<mlir::func::FuncOp> replaceFuncWithNewMapping(ArrayRef<int> oldArgIdxToNewArgIdx, ArrayRef<int> oldResIdxToNewResIdx), deduplicateArgsOfFuncOp added`
  - Grep patterns: replaceFuncWithNewOrder, replaceCallOpWithNewOrder, replaceFuncWithNewMapping, deduplicateArgsOfFuncOp
- **[mlir]** GPU Transforms populateGpuPromoteShuffleToAMDGPUPatterns signature changed
  - Old: `void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns)`
  - New: `void populateGpuPromoteShuffleToAMDGPUPatterns(...)`
  - Grep patterns: populateGpuPromoteShuffleToAMDGPUPatterns
- **[mlir]** IRDL CMakeLists.txt refactored to use add_mlir_generic_tablegen_target
  - Old: `add_public_tablegen_target, add_dependencies(mlir-generic-headers ...)`
  - New: `add_mlir_generic_tablegen_target`
  - Grep patterns: MLIRIRDLInterfacesIncGen, MLIRIRDLOpsIncGen, MLIRIRDLTypesIncGen, MLIRIRDLAttributesIncGen
- **[mlir]** LLVMIR BasicPtxBuilderInterface refactored - insertValue now returns LogicalResult
  - Old: `void insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read)`
  - New: `LogicalResult insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read), countPlaceholderNumbers method added`
  - Grep patterns: insertValue, countPlaceholderNumbers, needsManualRegisterMapping
- **[mlir]** LLVMIR NVVMMemorySpace enum refactored with comparison operators
  - Old: `enum NVVMMemorySpace { ... }`
  - New: `enum class NVVMMemorySpace with operator== and operator!= overloads`
  - Grep patterns: NVVMMemorySpace, kSharedMemorySpace, Shared
- **[mlir]** LLVMIR NVVMOps.td PrefetchOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
  - Old: `static llvm::Intrinsic::ID getIntrinsicID(NVVM::PrefetchOp &op)`
  - New: `static NVVM::IDArgPair getIntrinsicIDAndArgs(NVVM::PrefetchOp &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: getIntrinsicID, getIntrinsicIDAndArgs, IDArgPair
- **[mlir]** LLVMIR NVVMOps.td CpAsyncBulkTensorPrefetchOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
  - Old: `static llvm::Intrinsic::ID getIntrinsicID(int tensorDims, bool isIm2Col)`
  - New: `static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: CpAsyncBulkTensorPrefetchOp.*getIntrinsicID, CpAsyncBulkTensorPrefetchOp.*getIntrinsicIDAndArgs
- **[mlir]** LLVMIR NVVMOps.td CpAsyncBulkTensorReduceOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
  - Old: `static llvm::Intrinsic::ID getIntrinsicID(int tensorDims, bool isIm2Col)`
  - New: `static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: CpAsyncBulkTensorReduceOp.*getIntrinsicID, CpAsyncBulkTensorReduceOp.*getIntrinsicIDAndArgs
- **[mlir]** LLVMIR NVVMOps.td Tcgen05GroupKind renamed to CTAGroupKind
  - Old: `NVVM::Tcgen05GroupKind::CTA_1`
  - New: `NVVM::CTAGroupKind::CTA_1`
  - Grep patterns: Tcgen05GroupKind, CTAGroupKind
- **[mlir]** Linalg Passes.td refactored - pass definitions reordered
  - Old: `LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass`
  - New: `Same passes but with different ordering and documentation`
  - Grep patterns: LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
- **[mlir]** Linalg Transforms populateLinalgNamedOpConversionPatterns removed, populateSimplifyDepthwiseConvPatterns added
  - Old: `void populateLinalgNamedOpConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateSimplifyDepthwiseConvPatterns(RewritePatternSet &patterns), void populateExtractSliceSinkingPatterns(...)`
  - Grep patterns: populateLinalgNamedOpConversionPatterns, populateSimplifyDepthwiseConvPatterns, populateExtractSliceSinkingPatterns
- **[mlir]** Math Transforms Passes.h refactored - individual expand functions replaced with populateExpansionPatterns
  - Old: `populateExpandCtlzPattern, populateExpandTanPattern, populateExpandSinhPattern, etc.`
  - New: `namespace math { void populateExpansionPatterns(RewritePatternSet &patterns, ArrayRef<StringRef> opMnemonics = {}); }`
  - Grep patterns: populateExpandCtlzPattern, populateExpandTanPattern, populateExpansionPatterns
- **[mlir]** MemRef MemRefOps.td alignment attributes changed to IntValidAlignment
  - Old: `ConfinedAttr<OptionalAttr<I64Attr>, [IntMinValue<1>, IntMaxValue<...>]>:$alignment`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>:$alignment`
  - Grep patterns: IntValidAlignment
- **[mlir]** NVGPU kMaxTMALastdimByte constant renamed to kTMALastdimByte with value change
  - Old: `constexpr unsigned kMaxTMALastdimByte = 128`
  - New: `constexpr unsigned kTMALastdimByte = 16`
  - Grep patterns: kMaxTMALastdimByte, kTMALastdimByte
- **[mlir]** OpenMP OpenMPClauses.td AllocatorHandleAttr replaced with Optional<I64>
  - Old: `OptionalAttr<AllocatorHandleAttr>:$allocator`
  - New: `Optional<I64>:$allocator`
  - Grep patterns: AllocatorHandleAttr
- **[mlir]** Ptr MemorySpaceInterfaces refactored - AtomicBinOp and AtomicOrdering changed from uint64_t to uint32_t
  - Old: `enum class AtomicBinOp : uint64_t, enum class AtomicOrdering : uint64_t`
  - New: `enum class AtomicBinOp : uint32_t, enum class AtomicOrdering : uint32_t`
  - Grep patterns: AtomicBinOp, AtomicOrdering

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat API refactored - convertFromSignExtendedInteger and convertFromZeroExtendedInteger removed
OLD_API: APFloat::convertFromSignExtendedInteger
NEW_API: APFloat::convertFromUnsignedParts
GREP_PATTERNS: convertFromSignExtendedInteger, convertFromZeroExtendedInteger
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat getExactInverse parameter renamed from inv to Inv
OLD_API: APFloat::getExactInverse(APFloat *inv)
NEW_API: APFloat::getExactInverse(APFloat *Inv)
GREP_PATTERNS: getExactInverse
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitVector find_prev_unset now const
OLD_API: BitVector::find_prev_unset(unsigned PriorTo)
NEW_API: BitVector::find_prev_unset(unsigned PriorTo) const
GREP_PATTERNS: find_prev_unset
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap iterator API refactored - makeIterator and makeConstIterator signatures changed
OLD_API: DenseMapBase::makeIterator(BucketT *P, BucketT *E, DebugEpochBase &Epoch, bool NoAdvance)
NEW_API: DenseMapBase::makeIterator(BucketT *TheBucket)
GREP_PATTERNS: makeIterator, makeConstIterator, RetreatPastEmptyBuckets
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap end() implementation changed
OLD_API: DenseMapBase::end() returns getBucketsEnd()
NEW_API: DenseMapBase::end() returns iterator::makeEnd(buckets(), *this)
GREP_PATTERNS: DenseMapBase::end
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMapInfo specializations for integer types consolidated into template
OLD_API: DenseMapInfo<unsigned>, DenseMapInfo<unsigned long>, DenseMapInfo<int>, etc.
NEW_API: DenseMapInfo<T> template with std::numeric_limits<T>::max()
GREP_PATTERNS: DenseMapInfo<unsigned, DenseMapInfo<int>, DenseMapInfo<long
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap init parameter renamed from InitialReserve to NumElementsToReserve
OLD_API: DenseMap(unsigned InitialReserve)
NEW_API: DenseMap(unsigned NumElementsToReserve)
GREP_PATTERNS: InitialReserve, NumElementsToReserve
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock Number field initialization changed from -1u to ~0u
OLD_API: unsigned Number = -1u
NEW_API: unsigned Number = ~0u
GREP_PATTERNS: Number = -1u
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout getTypeAllocSize now returns TypeSize instead of inline implementation
OLD_API: inline TypeSize getTypeAllocSize(Type *Ty)
NEW_API: TypeSize getTypeAllocSize(Type *Ty) (non-inline)
GREP_PATTERNS: getTypeAllocSize
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobalObject setSectionPrefix now returns bool instead of void
OLD_API: void setSectionPrefix(StringRef Prefix)
NEW_API: bool setSectionPrefix(StringRef Prefix)
GREP_PATTERNS: setSectionPrefix
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction dropUBImplyingAttrsAndMetadata now accepts optional Keep parameter
OLD_API: void dropUBImplyingAttrsAndMetadata()
NEW_API: void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})
GREP_PATTERNS: dropUBImplyingAttrsAndMetadata
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst getLengthInBytes and setLength methods added
OLD_API: N/A
NEW_API: std::optional<APInt> getLengthInBytes(), void setLength(uint64_t L)
GREP_PATTERNS: getLengthInBytes, setLength
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FixedMetadataKinds.def added MD_nofree metadata kind
OLD_API: N/A
NEW_API: LLVM_FIXED_MD_KIND(MD_nofree, "nofree", 43)
GREP_PATTERNS: MD_nofree
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GEPNoWrapFlags intersectForReassociate method added
OLD_API: N/A
NEW_API: GEPNoWrapFlags intersectForReassociate(GEPNoWrapFlags Other) const
GREP_PATTERNS: intersectForReassociate
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobalVariable addAttributes method added
OLD_API: N/A
NEW_API: void addAttributes(const AttrBuilder &AttrBuilder)
GREP_PATTERNS: GlobalVariable.*addAttributes
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AttributeSet addAttributes method added
OLD_API: N/A
NEW_API: AttributeSet addAttributes(LLVMContext &C, const AttrBuilder &B) const
GREP_PATTERNS: AttributeSet.*addAttributes
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch refactored - apint_match and apfloat_match replaced with ap_match template
OLD_API: apint_match, apfloat_match
NEW_API: ap_match<APInt>, ap_match<APFloat>
GREP_PATTERNS: apint_match, apfloat_match, m_APInt, m_APFloat
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch added ShiftLike_match and m_*OrSelf patterns
OLD_API: N/A
NEW_API: ShiftLike_match, m_ShlOrSelf, m_LShrOrSelf, m_AShrOrSelf, m_ZExtOrTruncOrSelf
GREP_PATTERNS: ShiftLike_match, m_ShlOrSelf, m_LShrOrSelf, m_AShrOrSelf
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils refactored - downscaleWeights and branch weight functions added
OLD_API: setExplicitlyUnknownBranchWeights(Instruction &I)
NEW_API: setExplicitlyUnknownBranchWeights(Instruction &I, StringRef PassName), setExplicitlyUnknownFunctionEntryCount(Function &F, StringRef PassName)
GREP_PATTERNS: setExplicitlyUnknownBranchWeights, isExplicitlyUnknownBranchWeightsMetadata, isExplicitlyUnknownProfileMetadata
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls API refactored - getLibcallName now returns StringRef, getSupportedLibcallImpl changed
OLD_API: static const char *getLibcallImplName(RTLIB::LibcallImpl CallImpl)
NEW_API: static StringRef getLibcallImplName(RTLIB::LibcallImpl CallImpl), static iota_range<RTLIB::LibcallImpl> lookupLibcallImplName(StringRef Name)
GREP_PATTERNS: getLibcallImplName, getSupportedLibcallImpl, lookupLibcallImplName
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type isTokenLikeTy method added
OLD_API: N/A
NEW_API: bool isTokenLikeTy() const
GREP_PATTERNS: isTokenLikeTy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVMRemarkStreamer refactored - LLVMRemarkFileHandle class added, setupLLVMOptimizationRemarks return type changed
OLD_API: Expected<std::unique_ptr<ToolOutputFile>> setupLLVMOptimizationRemarks(...)
NEW_API: Expected<LLVMRemarkFileHandle> setupLLVMOptimizationRemarks(...), void finalizeLLVMOptimizationRemarks(LLVMContext &Context)
GREP_PATTERNS: setupLLVMOptimizationRemarks, LLVMRemarkFileHandle, finalizeLLVMOptimizationRemarks
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata dispatchRecalculateHash and dispatchResetHash signatures simplified
OLD_API: dispatchRecalculateHash(NodeTy *N, std::true_type), dispatchResetHash(NodeTy *N, std::true_type)
NEW_API: dispatchRecalculateHash(NodeTy *N), dispatchResetHash(NodeTy *N)
GREP_PATTERNS: dispatchRecalculateHash, dispatchResetHash
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVMIntrinsicUtils utility functions added for FAdd, FMul, FDiv, FMA
OLD_API: N/A
NEW_API: FAddShouldFTZ, GetFAddRoundingMode, FMulShouldFTZ, GetFMulRoundingMode, FDivShouldFTZ, GetFDivRoundingMode, FMAShouldFTZ, GetFMARoundingMode
GREP_PATTERNS: FAddShouldFTZ, GetFAddRoundingMode, FMulShouldFTZ, GetFMulRoundingMode
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DeadCodeAnalysis now includes visitRegionBranchEdges and hasSymbolTable
OLD_API: N/A
NEW_API: void visitRegionBranchEdges(...), bool hasSymbolTable
GREP_PATTERNS: visitRegionBranchEdges, hasSymbolTable
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation addLocalFloorDiv and addLocalModulo now return unsigned
OLD_API: void addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, int64_t divisor)
NEW_API: unsigned addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, int64_t divisor), unsigned addLocalModulo(ArrayRef<DynamicAPInt> exprs, int64_t modulus)
GREP_PATTERNS: addLocalFloorDiv, addLocalModulo
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Matrix LLL method parameter changed from Fraction to const Fraction&
OLD_API: void LLL(Fraction delta)
NEW_API: void LLL(const Fraction &delta)
GREP_PATTERNS: LLL
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAMDGPU conversion patterns now include supportsScaledExtTrunc parameter
OLD_API: populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz)
NEW_API: populateArithToAMDGPUConversionPatterns(RewritePatternSet &patterns, bool convertFP8Arithmetic, bool saturateFP8Truncf, bool allowPackedF16Rtz, bool supportsScaledExtTrunc)
GREP_PATTERNS: populateArithToAMDGPUConversionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake tablegen macros refactored - add_public_tablegen_target replaced with add_mlir_dialect_tablegen_target and add_mlir_generic_tablegen_target
OLD_API: add_public_tablegen_target, add_dependencies(mlir-headers ...)
NEW_API: add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target
GREP_PATTERNS: add_public_tablegen_target, add_mlir_dialect_tablegen_target, add_mlir_generic_tablegen_target
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Analysis Utils init method now accepts fullAffineDependences parameter
OLD_API: bool init()
NEW_API: bool init(bool fullAffineDependences = true)
GREP_PATTERNS: init.*fullAffineDependences
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMTypeConverter packFunctionResults and convertCallingConventionType signatures changed
OLD_API: Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false) const, Type convertCallingConventionType(Type type, bool useBarePointerCallConv = false) const
NEW_API: packFunctionResults(TypeRange types, bool useBarePointerCallConv = false, SmallVector<SmallVector<Type>> *groupedTypes = nullptr, ...), LogicalResult convertCallingConventionType(Type type, SmallVectorImpl<Type> &result, bool useBarePointerCallConv = false) const
GREP_PATTERNS: packFunctionResults, convertCallingConventionType, promoteBarePtrsToDescriptors, promoteOperands
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToROCDL pass header now includes Pass forward declaration
OLD_API: N/A
NEW_API: class Pass forward declaration added
GREP_PATTERNS: createLowerGpuOpsToROCDLOpsPass
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes header now includes XeGPUToXeVM pass
OLD_API: N/A
NEW_API: #include "mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h"
GREP_PATTERNS: XeGPUToXeVM
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PtrToLLVM conversion header added
OLD_API: N/A
NEW_API: mlir/Conversion/PtrToLLVM/PtrToLLVM.h with populatePtrToLLVMConversionPatterns
GREP_PATTERNS: PtrToLLVM, populatePtrToLLVMConversionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPUToXeVM conversion header and pass added
OLD_API: N/A
NEW_API: mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h with populateXeGPUToXeVMConversionPatterns
GREP_PATTERNS: XeGPUToXeVM, populateXeGPUToXeVMConversionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeVMToLLVM conversion patterns signature changed
OLD_API: void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, RewritePatternSet &patterns)
GREP_PATTERNS: populateXeVMToLLVMConversionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU permlane_swap operation added
OLD_API: N/A
NEW_API: amdgpu.permlane_swap operation with row_length, fetch_inactive, bound_ctrl attributes
GREP_PATTERNS: permlane_swap, permlane16, permlane32
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU IR AMDGPU.td documentation updated for fetch_inactive and bound_ctrl
OLD_API: N/A
NEW_API: Documentation for fetch_inactive and bound_ctrl parameters
GREP_PATTERNS: fetch_inactive, bound_ctrl
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU Transforms CMakeLists.txt refactored to use add_mlir_dialect_tablegen_target
OLD_API: add_public_tablegen_target, add_dependencies(mlir-headers ...)
NEW_API: add_mlir_dialect_tablegen_target
GREP_PATTERNS: MLIRAMDGPUTransformsIncGen
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect FastMathAttr added to operations
OLD_API: N/A
NEW_API: OptionalAttr<Arith_FastMathAttr>:$fastmath
GREP_PATTERNS: complex.*fastmath, Arith_FastMathAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC isFundamentalType utility function added
OLD_API: N/A
NEW_API: bool isFundamentalType(mlir::Type type)
GREP_PATTERNS: isFundamentalType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC CallOp now has hasSideEffects and createBody methods
OLD_API: N/A
NEW_API: bool hasSideEffects(), Block &createBody()
GREP_PATTERNS: EmitC.*CallOp.*hasSideEffects, EmitC.*CallOp.*createBody
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func Utils replaceFuncWithNewOrder and replaceCallOpWithNewOrder signatures changed
OLD_API: FailureOr<FuncOp> replaceFuncWithNewOrder(RewriterBase &rewriter, FuncOp funcOp, llvm::ArrayRef<unsigned> newArgsOrder, llvm::ArrayRef<unsigned> newResultsOrder)
NEW_API: mlir::FailureOr<mlir::func::FuncOp> replaceFuncWithNewMapping(ArrayRef<int> oldArgIdxToNewArgIdx, ArrayRef<int> oldResIdxToNewResIdx), deduplicateArgsOfFuncOp added
GREP_PATTERNS: replaceFuncWithNewOrder, replaceCallOpWithNewOrder, replaceFuncWithNewMapping, deduplicateArgsOfFuncOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU BroadcastType enum and gpu.yield terminator added
OLD_API: N/A
NEW_API: gpu::BroadcastType enum, gpu::YieldOp getTerminator()
GREP_PATTERNS: BroadcastType, gpu.yield
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU TransformOps chipset attribute added
OLD_API: N/A
NEW_API: OptionalAttr<StrAttr>:$chipset
GREP_PATTERNS: chipset
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU Transforms populateGpuPromoteShuffleToAMDGPUPatterns signature changed
OLD_API: void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns)
NEW_API: void populateGpuPromoteShuffleToAMDGPUPatterns(...)
GREP_PATTERNS: populateGpuPromoteShuffleToAMDGPUPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IRDL CMakeLists.txt refactored to use add_mlir_generic_tablegen_target
OLD_API: add_public_tablegen_target, add_dependencies(mlir-generic-headers ...)
NEW_API: add_mlir_generic_tablegen_target
GREP_PATTERNS: MLIRIRDLInterfacesIncGen, MLIRIRDLOpsIncGen, MLIRIRDLTypesIncGen, MLIRIRDLAttributesIncGen
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR BasicPtxBuilderInterface refactored - insertValue now returns LogicalResult
OLD_API: void insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read)
NEW_API: LogicalResult insertValue(Value v, PTXRegisterMod itype = PTXRegisterMod::Read), countPlaceholderNumbers method added
GREP_PATTERNS: insertValue, countPlaceholderNumbers, needsManualRegisterMapping
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMAttrs.h now includes MemorySpaceInterfaces and DataLayoutInterfaces
OLD_API: N/A
NEW_API: #include "mlir/Dialect/Ptr/IR/MemorySpaceInterfaces.h", #include "mlir/Interfaces/DataLayoutInterfaces.h"
GREP_PATTERNS: MemorySpaceInterfaces, DataLayoutInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMTypes.h added isLoadableType and isTypeCompatibleWithAtomicOp functions
OLD_API: N/A
NEW_API: bool isLoadableType(Type type), bool isTypeCompatibleWithAtomicOp(Type type, const DataLayout &dataLayout)
GREP_PATTERNS: isLoadableType, isTypeCompatibleWithAtomicOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMMemorySpace enum refactored with comparison operators
OLD_API: enum NVVMMemorySpace { ... }
NEW_API: enum class NVVMMemorySpace with operator== and operator!= overloads
GREP_PATTERNS: NVVMMemorySpace, kSharedMemorySpace, Shared
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMOps.td refactored - multiple new operations and attributes added
OLD_API: N/A
NEW_API: CpAsyncBulkTensorGlobalToSharedClusterOp, CpAsyncBulkTensorSharedCTAToGlobalOp, ClusterLaunchControlTryCancelOp, ClusterLaunchControlQueryCancelOp, MBarrier operations
GREP_PATTERNS: CpAsyncBulkTensorGlobalToSharedCluster, CpAsyncBulkTensorSharedCTAToGlobal, ClusterLaunchControl, MBarrier
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMOps.td PrefetchOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
OLD_API: static llvm::Intrinsic::ID getIntrinsicID(NVVM::PrefetchOp &op)
NEW_API: static NVVM::IDArgPair getIntrinsicIDAndArgs(NVVM::PrefetchOp &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: getIntrinsicID, getIntrinsicIDAndArgs, IDArgPair
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMOps.td CpAsyncBulkTensorPrefetchOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
OLD_API: static llvm::Intrinsic::ID getIntrinsicID(int tensorDims, bool isIm2Col)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: CpAsyncBulkTensorPrefetchOp.*getIntrinsicID, CpAsyncBulkTensorPrefetchOp.*getIntrinsicIDAndArgs
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMOps.td CpAsyncBulkTensorReduceOp refactored - getIntrinsicID replaced with getIntrinsicIDAndArgs
OLD_API: static llvm::Intrinsic::ID getIntrinsicID(int tensorDims, bool isIm2Col)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: CpAsyncBulkTensorReduceOp.*getIntrinsicID, CpAsyncBulkTensorReduceOp.*getIntrinsicIDAndArgs
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR NVVMOps.td Tcgen05GroupKind renamed to CTAGroupKind
OLD_API: NVVM::Tcgen05GroupKind::CTA_1
NEW_API: NVVM::CTAGroupKind::CTA_1
GREP_PATTERNS: Tcgen05GroupKind, CTAGroupKind
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR ROCDLOps.td added concrete vector and pair types
OLD_API: N/A
NEW_API: ROCDL_V2I32Type, ROCDL_V3I32Type, ROCDL_V8BF16Type, ROCDL_V8F16Type, ROCDL_V8F32Type, ROCDL_V16BF16Type, ROCDL_V16F16Type, ROCDL_ConcretePair
GREP_PATTERNS: ROCDL_V2I32Type, ROCDL_V3I32Type, ROCDL_V8BF16Type, ROCDL_ConcretePair
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR XeVMOps.td added 1DBlockElemType and cache control attributes
OLD_API: N/A
NEW_API: XeVM_1DBlockElemType, XeVM_LoadCacheControlAttr, XeVM_StoreCacheControlAttr
GREP_PATTERNS: XeVM_1DBlockElemType, XeVM_LoadCacheControlAttr, XeVM_StoreCacheControlAttr
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Passes.td refactored - pass definitions reordered
OLD_API: LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
NEW_API: Same passes but with different ordering and documentation
GREP_PATTERNS: LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms populateLinalgNamedOpConversionPatterns removed, populateSimplifyDepthwiseConvPatterns added
OLD_API: void populateLinalgNamedOpConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateSimplifyDepthwiseConvPatterns(RewritePatternSet &patterns), void populateExtractSliceSinkingPatterns(...)
GREP_PATTERNS: populateLinalgNamedOpConversionPatterns, populateSimplifyDepthwiseConvPatterns, populateExtractSliceSinkingPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math Transforms Passes.td added MathExpandOpsPass
OLD_API: N/A
NEW_API: def MathExpandOpsPass : Pass<"math-expand-ops">
GREP_PATTERNS: MathExpandOpsPass
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math Transforms Passes.h refactored - individual expand functions replaced with populateExpansionPatterns
OLD_API: populateExpandCtlzPattern, populateExpandTanPattern, populateExpandSinhPattern, etc.
NEW_API: namespace math { void populateExpansionPatterns(RewritePatternSet &patterns, ArrayRef<StringRef> opMnemonics = {}); }
GREP_PATTERNS: populateExpandCtlzPattern, populateExpandTanPattern, populateExpansionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef MemRefOps.td alignment attributes changed to IntValidAlignment
OLD_API: ConfinedAttr<OptionalAttr<I64Attr>, [IntMinValue<1>, IntMaxValue<...>]>:$alignment
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>:$alignment
GREP_PATTERNS: IntValidAlignment, alignment
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef Transforms added populateFlattenVectorOpsOnMemrefPatterns and populateFlattenMemrefOpsPatterns
OLD_API: N/A
NEW_API: void populateFlattenVectorOpsOnMemrefPatterns(RewritePatternSet &patterns), void populateFlattenMemrefOpsPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFlattenVectorOpsOnMemrefPatterns, populateFlattenMemrefOpsPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU kMaxTMALastdimByte constant renamed to kTMALastdimByte with value change
OLD_API: constexpr unsigned kMaxTMALastdimByte = 128
NEW_API: constexpr unsigned kTMALastdimByte = 16
GREP_PATTERNS: kMaxTMALastdimByte, kTMALastdimByte
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td documentation updated for bounds and reduction arguments
OLD_API: N/A
NEW_API: Updated documentation for bounds arguments ordering and reduction value handling
GREP_PATTERNS: bounds, reduction
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPClauses.td AllocatorHandleAttr replaced with Optional<I64>
OLD_API: OptionalAttr<AllocatorHandleAttr>:$allocator
NEW_API: Optional<I64>:$allocator
GREP_PATTERNS: AllocatorHandleAttr, allocator
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPClauses.td added CollapseClauseSkip and TileSizesClauseSkip
OLD_API: N/A
NEW_API: class OpenMP_CollapseClauseSkip, class OpenMP_TileSizesClauseSkip
GREP_PATTERNS: CollapseClauseSkip, TileSizesClauseSkip
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPOps.td added target_allocmem and target_freemem operations
OLD_API: N/A
NEW_API: omp.target_allocmem, omp.target_freemem operations with getAllocatedType method
GREP_PATTERNS: target_allocmem, target_freemem, getAllocatedType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr MemorySpaceInterfaces refactored - AtomicBinOp and AtomicOrdering changed from uint64_t to uint32_t
OLD_API: enum class AtomicBinOp : uint64_t, enum class AtomicOrdering : uint64_t
NEW_API: enum class AtomicBinOp : uint32_t, enum class AtomicOrdering : uint32_t
GREP_PATTERNS: AtomicBinOp, AtomicOrdering
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr PtrAttrs.h now includes PtrEnums.h
OLD_API: N/A
NEW_API: #include "mlir/Dialect/Ptr/IR/PtrEnums.h"
GREP_PATTERNS: P