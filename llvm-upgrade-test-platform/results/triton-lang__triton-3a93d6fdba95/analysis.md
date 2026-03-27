# LLVM Changelog Analysis
**From:** 064f02dac0c8
**To:** f6ded0be897e

## Breaking Changes

- **[mlir]** CMake TableGen target macros renamed for dialect and generic targets
  - Old: `add_public_tablegen_target`
  - New: `add_mlir_dialect_tablegen_target / add_mlir_generic_tablegen_target`
  - Grep patterns: add_public_tablegen_target, add_dependencies.*mlir-headers, add_dependencies.*mlir-generic-headers
- **[mlir]** DenseMap iterator API refactored with bidirectional iteration support
  - Old: `DenseMapIterator with forward_iterator_tag`
  - New: `DenseMapIterator with bidirectional_iterator_tag and retreat() method`
  - Grep patterns: DenseMapIterator, iterator_category, forward_iterator_tag, retreat
- **[mlir]** DenseMapInfo specializations consolidated into template for integral types
  - Old: `DenseMapInfo<unsigned>, DenseMapInfo<int>, DenseMapInfo<unsigned long>, etc.`
  - New: `DenseMapInfo<T> template with std::numeric_limits<T>::max()`
  - Grep patterns: DenseMapInfo.*unsigned, DenseMapInfo.*int, DenseMapInfo.*long, getEmptyKey.*~0
- **[llvm]** BitVector iterator changed from forward to bidirectional with retreat() method
  - Old: `BitVector::iterator with forward_iterator_tag`
  - New: `BitVector::iterator with bidirectional_iterator_tag and retreat() method`
  - Grep patterns: BitVector.*iterator, forward_iterator_tag, retreat, find_prev_unset
- **[mlir]** DataLayout pointer properties renamed from IsNonIntegral to HasUnstableRepresentation
  - Old: `IsNonIntegral, getNonIntegralAddressSpaces`
  - New: `HasUnstableRepresentation, HasExternalState, getNonStandardAddressSpaces`
  - Grep patterns: IsNonIntegral, getNonIntegralAddressSpaces, hasUnstableRepresentation, hasExternalState
- **[mlir]** GlobalObject setSectionPrefix return type changed from void to bool
  - Old: `void setSectionPrefix(StringRef Prefix)`
  - New: `bool setSectionPrefix(StringRef Prefix)`
  - Grep patterns: setSectionPrefix
- **[mlir]** LLVMRemarkStreamer API refactored with LLVMRemarkFileHandle wrapper class
  - Old: `setupLLVMOptimizationRemarks returns Expected<unique_ptr<ToolOutputFile>>`
  - New: `setupLLVMOptimizationRemarks returns Expected<LLVMRemarkFileHandle>, finalizeLLVMOptimizationRemarks added`
  - Grep patterns: setupLLVMOptimizationRemarks, LLVMRemarkFileHandle, finalizeLLVMOptimizationRemarks
- **[mlir]** Metadata hash dispatch methods simplified by removing bool_type parameter
  - Old: `dispatchRecalculateHash(NodeTy*, std::true_type), dispatchResetHash(NodeTy*, std::false_type)`
  - New: `dispatchRecalculateHash(NodeTy*), dispatchResetHash(NodeTy*)`
  - Grep patterns: dispatchRecalculateHash, dispatchResetHash, std::true_type, std::false_type
- **[mlir]** PatternMatch API refactored with ap_match template replacing apint_match and apfloat_match
  - Old: `apint_match, apfloat_match, m_APInt, m_APFloat`
  - New: `ap_match<APInt>, ap_match<APFloat>, m_APInt, m_APFloat`
  - Grep patterns: apint_match, apfloat_match, ap_match, m_APInt, m_APFloat
- **[mlir]** PatternMatch adds ShiftLike_match and m_*OrSelf patterns for shift operations
  - Old: `No shift-or-self matching patterns`
  - New: `ShiftLike_match, m_ShlOrSelf, m_LShrOrSelf, m_AShrOrSelf, m_ZExtOrTruncOrSelf`
  - Grep patterns: ShiftLike_match, m_ShlOrSelf, m_LShrOrSelf, m_AShrOrSelf, m_ZExtOrTruncOrSelf
- **[mlir]** Verifier TBAA methods changed from Instruction& to const Instruction
  - Old: `visitTBAAMetadata(Instruction&, const MDNode*), verifyTBAABaseNode(Instruction&)`
  - New: `visitTBAAMetadata(const Instruction*, const MDNode*), verifyTBAABaseNode(const Instruction*)`
  - Grep patterns: visitTBAAMetadata, verifyTBAABaseNode, verifyTBAABaseNodeImpl
- **[mlir]** Affine analysis init() method signature changed to include fullAffineDependences parameter
  - Old: `bool init()`
  - New: `bool init(bool fullAffineDependences = true)`
  - Grep patterns: AffineAnalysis.*init, fullAffineDependences
- **[mlir]** ArithToAMDGPU conversion patterns API expanded with supportsScaledExtTrunc parameter
  - Old: `populateArithToAMDGPUConversionPatterns(RewritePatternSet&, bool, bool, bool)`
  - New: `populateArithToAMDGPUConversionPatterns(RewritePatternSet&, bool, bool, bool, bool)`
  - Grep patterns: populateArithToAMDGPUConversionPatterns, supportsScaledExtTrunc
- **[mlir]** Conversion pass CMakeLists changed from add_public_tablegen_target to add_mlir_generic_tablegen_target
  - Old: `add_public_tablegen_target(MLIRConversionPassIncGen)`
  - New: `add_mlir_generic_tablegen_target(MLIRConversionPassIncGen)`
  - Grep patterns: MLIRConversionPassIncGen, add_public_tablegen_target
- **[mlir]** GPUToROCDL pass header refactored with forward declaration of Pass class
  - Old: `createLowerGpuOpsToROCDLOpsPass with inline parameters`
  - New: `createLowerGpuOpsToROCDLOpsPass with forward-declared Pass class`
  - Grep patterns: createLowerGpuOpsToROCDLOpsPass, GPUToROCDLPass
- **[mlir]** Vector contract and transpose lowering enum values renamed from Matmul/Flat to LLVMIntr
  - Old: `VectorContractLowering::Matmul, VectorTransposeLowering::Flat`
  - New: `VectorContractLowering::LLVMIntr, VectorTransposeLowering::LLVMIntr`
  - Grep patterns: VectorContractLowering, VectorTransposeLowering, Matmul, LLVMIntr
- **[mlir]** XeVMToLLVM conversion patterns API changed to require ConversionTarget parameter
  - Old: `populateXeVMToLLVMConversionPatterns(RewritePatternSet&)`
  - New: `populateXeVMToLLVMConversionPatterns(ConversionTarget&, RewritePatternSet&)`
  - Grep patterns: populateXeVMToLLVMConversionPatterns, ConversionTarget
- **[mlir]** AMDGPU FatRawBufferCastOp validBytes operand type changed from I32 to I64
  - Old: `Optional<I32>:$validBytes`
  - New: `Optional<I64>:$validBytes`
  - Grep patterns: FatRawBufferCastOp, validBytes, Optional.*I32, Optional.*I64
- **[mlir]** Complex dialect adds fastmath attribute to operations
  - Old: `Complex ops without fastmath attribute`
  - New: `OptionalAttr<Arith_FastMathAttr>:$fastmath`
  - Grep patterns: Complex.*fastmath, Arith_FastMathAttr
- **[mlir]** EmitC dialect adds isFundamentalType utility function
  - Old: `No isFundamentalType function`
  - New: `bool isFundamentalType(mlir::Type type)`
  - Grep patterns: isFundamentalType, EmitC
- **[mlir]** EmitC dialect adds hasSideEffects and createBody methods to operations
  - Old: `Operations without explicit side effect and body creation methods`
  - New: `bool hasSideEffects(), Block& createBody()`
  - Grep patterns: hasSideEffects, createBody, EmitC
- **[mlir]** GPU dialect adds BroadcastType enum and lane attribute to operations
  - Old: `GPU ops without BroadcastType and lane attribute`
  - New: `def GPU_BroadcastType, Optional<I32>:$lane`
  - Grep patterns: GPU_BroadcastType, gpu.*lane, BroadcastType
- **[mlir]** GPU dialect Transforms API changed for populateGpuPromoteShuffleToAMDGPUPatterns
  - Old: `void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet&)`
  - New: `void populateGpuPromoteShuffleToAMDGPUPatterns(...)`
  - Grep patterns: populateGpuPromoteShuffleToAMDGPUPatterns
- **[mlir]** IRDL dialect CMakeLists changed to use add_mlir_generic_tablegen_target
  - Old: `add_public_tablegen_target with add_dependencies(mlir-generic-headers)`
  - New: `add_mlir_generic_tablegen_target`
  - Grep patterns: MLIRIRDLInterfacesIncGen, MLIRIRDLOpsIncGen, add_mlir_generic_tablegen_target
- **[mlir]** LLVMIR BasicPtxBuilderInterface API refactored with LogicalResult return and manual register mapping
  - Old: `void insertValue(Value, PTXRegisterMod), PtxBuilder(Operation*, PatternRewriter&)`
  - New: `LogicalResult insertValue(Value, PTXRegisterMod), PtxBuilder with needsManualRegisterMapping parameter`
  - Grep patterns: insertValue, PtxBuilder, needsManualRegisterMapping, countPlaceholderNumbers
- **[mlir]** LLVMIR dialect adds target and mmra attributes to module
  - Old: `No target or mmra attributes on LLVM module`
  - New: `getTargetAttrName(), getMmraAttrName()`
  - Grep patterns: llvm.target, llvm.mmra, getTargetAttrName, getMmraAttrName
- **[mlir]** LLVMIR LLVMTypes adds isLoadableType and isTypeCompatibleWithAtomicOp functions
  - Old: `No isLoadableType or isTypeCompatibleWithAtomicOp`
  - New: `bool isLoadableType(Type), bool isTypeCompatibleWithAtomicOp(Type, const DataLayout&)`
  - Grep patterns: isLoadableType, isTypeCompatibleWithAtomicOp, LLVMTypes
- **[mlir]** NVVM dialect memory space enum changed from kSharedMemorySpace to Shared
  - Old: `NVVM::NVVMMemorySpace::kSharedMemorySpace`
  - New: `NVVM::NVVMMemorySpace::Shared`
  - Grep patterns: kSharedMemorySpace, NVVMMemorySpace::Shared, static_cast.*NVVMMemorySpace
- **[mlir]** NVVM PrefetchOp API changed from getIntrinsicID to getIntrinsicIDAndArgs
  - Old: `static llvm::Intrinsic::ID getIntrinsicID(NVVM::PrefetchOp&)`
  - New: `static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(NVVM::PrefetchOp&, LLVM::ModuleTranslation&, ...)`
  - Grep patterns: getIntrinsicID, getIntrinsicIDAndArgs, PrefetchOp, IDArgPair
- **[mlir]** NVVM CpAsyncBulkTensorPrefetchOp and CpAsyncBulkTensorReduceOp API changed to getIntrinsicIDAndArgs
  - Old: `static llvm::Intrinsic::ID getIntrinsicID(int, bool)`
  - New: `static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation&, LLVM::ModuleTranslation&, ...)`
  - Grep patterns: CpAsyncBulkTensorPrefetchOp, CpAsyncBulkTensorReduceOp, getIntrinsicIDAndArgs
- **[mlir]** NVVM Tcgen05GroupKind enum renamed to CTAGroupKind
  - Old: `NVVM::Tcgen05GroupKind::CTA_1`
  - New: `NVVM::CTAGroupKind::CTA_1`
  - Grep patterns: Tcgen05GroupKind, CTAGroupKind, CTA_1
- **[mlir]** NVVM adds ClusterLaunchControlTryCancelOp and ClusterLaunchControlQueryCancelOp
  - Old: `No cluster launch control operations`
  - New: `nvvm.cluster.launch.control.try_cancel, nvvm.cluster.launch.control.query_cancel`
  - Grep patterns: ClusterLaunchControlTryCancelOp, ClusterLaunchControlQueryCancelOp, getIntrinsicIDAndArgs
- **[mlir]** ROCDL dialect adds vector type definitions for V2I32, V3I32, V8BF16, etc.
  - Old: `No concrete vector type definitions in ROCDL`
  - New: `def ROCDL_V2I32Type, def ROCDL_V3I32Type, def ROCDL_V8BF16Type, etc.`
  - Grep patterns: ROCDL_V2I32Type, ROCDL_V3I32Type, ROCDL_ConcreteVector
- **[mlir]** Linalg dialect adds requirePaddingValueStrict static method
  - Old: `No requirePaddingValueStrict method`
  - New: `static bool requirePaddingValueStrict(ArrayRef<int64_t>, ArrayRef<int64_t>, ...)`
  - Grep patterns: requirePaddingValueStrict, LinalgRelayoutOps
- **[mlir]** Linalg Passes reorganized with LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
  - Old: `Passes defined inline in Passes.td`
  - New: `Passes moved to separate definitions with proper inheritance`
  - Grep patterns: LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
- **[mlir]** Linalg Transforms API changed with new pattern population functions
  - Old: `populateLinalgNamedOpConversionPatterns`
  - New: `populateSimplifyDepthwiseConvPatterns, populateExtractSliceSinkingPatterns`
  - Grep patterns: populateLinalgNamedOpConversionPatterns, populateSimplifyDepthwiseConvPatterns, populateExtractSliceSinkingPatterns
- **[mlir]** Math dialect adds clampf operation
  - Old: `No clampf operation`
  - New: `math.clampf with min and max operands`
  - Grep patterns: clampf, math.clampf, clamping
- **[mlir]** Math Transforms API consolidated with populateExpansionPatterns
  - Old: `populateExpandCtlzPattern, populateExpandTanPattern, populateExpandSinhPattern, etc.`
  - New: `void populateExpansionPatterns(RewritePatternSet&, ArrayRef<StringRef> opMnemonics)`
  - Grep patterns: populateExpandCtlzPattern, populateExpandTanPattern, populateExpansionPatterns
- **[mlir]** Math Transforms adds MathExpandOpsPass
  - Old: `No MathExpandOpsPass`
  - New: `def MathExpandOpsPass : Pass<"math-expand-ops">`
  - Grep patterns: MathExpandOpsPass, math-expand-ops
- **[mlir]** MemRef dialect includes MemOpInterfaces instead of CopyOpInterface
  - Old: `#include "mlir/Interfaces/CopyOpInterface.h"`
  - New: `#include "mlir/Interfaces/MemOpInterfaces.h"`
  - Grep patterns: MemOpInterfaces, CopyOpInterface, MemRef
- **[mlir]** MemRef ops alignment attribute changed to IntValidAlignment<I64Attr>
  - Old: `ConfinedAttr<OptionalAttr<I64Attr>, [IntMinValue<1>, IntMaxValue<...>]>`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>`
  - Grep patterns: IntValidAlignment, MemRef.*Attr
- **[mlir]** MemRef dialect adds MemorySpaceCastOpInterface and related methods
  - Old: `No MemorySpaceCastOpInterface`
  - New: `bool isValidMemorySpaceCast, MemorySpaceCastOpInterface cloneMemorySpaceCastOp`
  - Grep patterns: MemorySpaceCastOpInterface, isValidMemorySpaceCast, cloneMemorySpaceCastOp
- **[mlir]** MemRef Transforms adds populateFlattenVectorOpsOnMemrefPatterns and populateFlattenMemrefOpsPatterns
  - Old: `No flatten patterns for memref`
  - New: `void populateFlattenVectorOpsOnMemrefPatterns, void populateFlattenMemrefOpsPatterns`
  - Grep patterns: populateFlattenVectorOpsOnMemrefPatterns, populateFlattenMemrefOpsPatterns
- **[mlir]** NVGPU dialect constant kMaxTMALastdimByte renamed to kTMALastdimByte with value change
  - Old: `constexpr unsigned kMaxTMALastdimByte = 128`
  - New: `constexpr unsigned kTMALastdimByte = 16`
  - Grep patterns: kMaxTMALastdimByte, kTMALastdimByte, TMALastdimByte
- **[mlir]** OpenACC dialect adds reduction operation documentation and methods
  - Old: `ReductionOp without detailed bounds documentation`
  - New: `addReduction methods with bounds argument documentation`
  - Grep patterns: addReduction, OpenACC, ReductionOp, bounds
- **[mlir]** OpenMP dialect AllocatorHandleAttr changed to Optional<I64>
  - Old: `OptionalAttr<AllocatorHandleAttr>:$allocator`
  - New: `Optional<I64>:$allocator`
  - Grep patterns: AllocatorHandleAttr, Optional.*I64
- **[mlir]** OpenMP dialect adds CollapseClauseSkip and TileSizesClauseSkip classes
  - Old: `No CollapseClauseSkip or TileSizesClauseSkip`
  - New: `class OpenMP_CollapseClauseSkip, class OpenMP_TileSizesClauseSkip`
  - Grep patterns: CollapseClauseSkip, TileSizesClauseSkip, OpenMP
- **[mlir]** Ptr dialect MemorySpaceInterfaces refactored with enum type changes
  - Old: `enum class AtomicBinOp : uint64_t, enum class AtomicOrdering : uint64_t`
  - New: `enum class AtomicBinOp : uint32_t, enum class AtomicOrdering : uint32_t`
  - Grep patterns: AtomicBinOp, AtomicOrdering, MemorySpaceInterfaces
- **[mlir]** Ptr dialect PtrAttrs includes PtrEnums header
  - Old: `#include "mlir/Dialect/Ptr/IR/PtrOpsEnums.h.inc"`
  - New: `#include "mlir/Dialect/Ptr/IR/PtrEnums.h"`
  - Grep patterns: PtrEnums, PtrOpsEnums, PtrAttrs
- **[mlir]** Ptr dialect PtrOps includes InferTypeOpInterface
  - Old: `PtrOps without InferTypeOpInterface`
  - New: `#include "mlir/Interfaces/InferTypeOpInterface.h"`
  - Grep patterns: PtrOps, InferTypeOpInterface
- **[mlir]** SCF TileUsingInterface adds CustomLoopHeaderInfo and custom loop generation functions
  - Old: `SCFTilingOptions with only loopType and interchangeVector`
  - New: `CustomLoopHeaderInfo, GenerateLoopHeaderFn, GenerateLoopTerminatorFn, setCustomLoopGenerationFns`
  - Grep patterns: CustomLoopHeaderInfo, GenerateLoopHeaderFn, GenerateLoopTerminatorFn, setCustomLoopGenerationFns
- **[mlir]** SCF Utils adds isPerfectlyNestedForLoops function
  - Old: `No isPerfectlyNestedForLoops function`
  - New: `bool isPerfectlyNestedForLoops(MutableArrayRef<LoopLikeOpInterface>)`
  - Grep patterns: isPerfectlyNestedForLoops, SCF.*Utils
- **[mlir]** SPIRV dialect adds ARM vendor operations and graph operations
  - Old: `No SPIRV_ArmVendorOp or graph operations`
  - New: `class SPIRV_ArmVendorOp, spirv.ARM.GraphARM, spirv.ARM.GraphEntryPoint`
  - Grep patterns: SPIRV_ArmVendorOp, GraphARM, GraphEntryPoint, SPIRV_GraphARMOp
- **[mlir]** SPIRV memory and cooperative matrix ops alignment attribute changed to IntValidAlignment
  - Old: `ConfinedAttr<OptionalAttr<I32Attr>, [IntMinValue<1>, IntMaxValue<...>]>`
  - New: `OptionalAttr<IntValidAlignment<I32Attr>>`
  - Grep patterns: IntValidAlignment, SPIRV.*Attr, CooperativeMatrix
- **[mlir]** Tensor dialect InParallelOpInterface replaces ParallelCombiningOpInterface
  - Old: `ParallelCombiningOpInterface getParallelCombiningParent()`
  - New: `InParallelOpInterface getParallelCombiningParent()`
  - Grep patterns: ParallelCombiningOpInterface, InParallelOpInterface, getParallelCombiningParent
- **[mlir]** Tensor Transforms adds getCollapsedExtractSliceInfo and getExpandedExtractSliceInfo functions
  - Old: `No slice info extraction functions`
  - New: `LogicalResult getCollapsedExtractSliceInfo, LogicalResult getExpandedExtractSliceInfo`
  - Grep patterns: getCollapsedExtractSliceInfo, getExpandedExtractSliceInfo, Tensor.*Transforms
- **[mlir]** Transform dialect adds SMTExtension subdirectory and operations
  - Old: `No SMT extension for Transform dialect`
  - New: `mlir/Dialect/Transform/SMTExtension/ with SMTExtensionOps`
  - Grep patterns: SMTExtension, registerSMTExtension, SMTExtensionOps
- **[mlir]** Vector dialect adds getSource deprecated method and changes getIndexVec to getIndices
  - Old: `getVector(), getRes(), getIndexVec()`
  - New: `getSource() with deprecated getVector(), getIndices()`
  - Grep patterns: getSource, getVector, getRes, getIndices, getIndexVec
- **[mlir]** Vector ops alignment attribute changed to IntValidAlignment<I64Attr>
  - Old: `ConfinedAttr<OptionalAttr<I64Attr>, [IntMinValue<1>, IntMaxValue<...>]>`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>`
  - Grep patterns: IntValidAlignment, Vector.*alignment, vector.load, vector.store
- **[mlir]** Vector Transforms adds populateVectorShuffleLoweringPatterns and unroll patterns
  - Old: `populateVectorFromElementsLoweringPatterns`
  - New: `populateVectorShuffleLoweringPatterns, populateVectorToElementsUnrollPatterns, populateVectorFromElementsUnrollPatterns`
  - Grep patterns: populateVectorShuffleLoweringPatterns, populateVectorToElementsUnrollPatterns, populateVectorFromElementsUnrollPatterns
- **[mlir]** Vector Utils unrollVectorValue API changed with optional padValue parameter
  - Old: `unrollVectorValue(TypedValue<VectorType>, Value padValue, ...)`
  - New: `unrollVectorValue(TypedValue<VectorType>, std::optional<Value> padValue = std::nullopt, ...)`
  - Grep patterns: unrollVectorValue, padValue, std::optional, std::nullopt
- **[mlir]** XeGPU dialect DistributeLayoutAttr methods refactored with Effective prefix
  - Old: `isWgLayout(), isSgLayout(), getSgLayoutAsInt(), getSgDataAsInt()`
  - New: `isForWorkgroup(), isForSubgroup(), getEffectiveSgLayoutAsInt(), getEffectiveSgDataAsInt()`
  - Grep patterns: isWgLayout, isSgLayout, isForWorkgroup, isForSubgroup, getEffectiveSgLayoutAsInt, getEffectiveSgDataAsInt

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake TableGen target macros renamed for dialect and generic targets
OLD_API: add_public_tablegen_target
NEW_API: add_mlir_dialect_tablegen_target / add_mlir_generic_tablegen_target
GREP_PATTERNS: add_public_tablegen_target, add_dependencies.*mlir-headers, add_dependencies.*mlir-generic-headers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DenseMap iterator API refactored with bidirectional iteration support
OLD_API: DenseMapIterator with forward_iterator_tag
NEW_API: DenseMapIterator with bidirectional_iterator_tag and retreat() method
GREP_PATTERNS: DenseMapIterator, iterator_category, forward_iterator_tag, retreat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DenseMapInfo specializations consolidated into template for integral types
OLD_API: DenseMapInfo<unsigned>, DenseMapInfo<int>, DenseMapInfo<unsigned long>, etc.
NEW_API: DenseMapInfo<T> template with std::numeric_limits<T>::max()
GREP_PATTERNS: DenseMapInfo.*unsigned, DenseMapInfo.*int, DenseMapInfo.*long, getEmptyKey.*~0
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat conversion methods refactored with new signatures
OLD_API: convertFromSignExtendedInteger, convertFromZeroExtendedInteger
NEW_API: convertFromUnsignedParts, handleOverflow
GREP_PATTERNS: convertFromSignExtendedInteger, convertFromZeroExtendedInteger, getExactInverse
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitVector iterator changed from forward to bidirectional with retreat() method
OLD_API: BitVector::iterator with forward_iterator_tag
NEW_API: BitVector::iterator with bidirectional_iterator_tag and retreat() method
GREP_PATTERNS: BitVector.*iterator, forward_iterator_tag, retreat, find_prev_unset
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataLayout pointer properties renamed from IsNonIntegral to HasUnstableRepresentation
OLD_API: IsNonIntegral, getNonIntegralAddressSpaces
NEW_API: HasUnstableRepresentation, HasExternalState, getNonStandardAddressSpaces
GREP_PATTERNS: IsNonIntegral, getNonIntegralAddressSpaces, hasUnstableRepresentation, hasExternalState
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GlobalObject setSectionPrefix return type changed from void to bool
OLD_API: void setSectionPrefix(StringRef Prefix)
NEW_API: bool setSectionPrefix(StringRef Prefix)
GREP_PATTERNS: setSectionPrefix
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ProfDataUtils API expanded with PassName parameter and new functions
OLD_API: setExplicitlyUnknownBranchWeights(Instruction&), isExplicitlyUnknownBranchWeightsMetadata
NEW_API: setExplicitlyUnknownBranchWeights(Instruction&, StringRef), setExplicitlyUnknownFunctionEntryCount, isExplicitlyUnknownProfileMetadata
GREP_PATTERNS: setExplicitlyUnknownBranchWeights, isExplicitlyUnknownBranchWeightsMetadata, setExplicitlyUnknownFunctionEntryCount
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMRemarkStreamer API refactored with LLVMRemarkFileHandle wrapper class
OLD_API: setupLLVMOptimizationRemarks returns Expected<unique_ptr<ToolOutputFile>>
NEW_API: setupLLVMOptimizationRemarks returns Expected<LLVMRemarkFileHandle>, finalizeLLVMOptimizationRemarks added
GREP_PATTERNS: setupLLVMOptimizationRemarks, LLVMRemarkFileHandle, finalizeLLVMOptimizationRemarks
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Metadata hash dispatch methods simplified by removing bool_type parameter
OLD_API: dispatchRecalculateHash(NodeTy*, std::true_type), dispatchResetHash(NodeTy*, std::false_type)
NEW_API: dispatchRecalculateHash(NodeTy*), dispatchResetHash(NodeTy*)
GREP_PATTERNS: dispatchRecalculateHash, dispatchResetHash, std::true_type, std::false_type
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch API refactored with ap_match template replacing apint_match and apfloat_match
OLD_API: apint_match, apfloat_match, m_APInt, m_APFloat
NEW_API: ap_match<APInt>, ap_match<APFloat>, m_APInt, m_APFloat
GREP_PATTERNS: apint_match, apfloat_match, ap_match, m_APInt, m_APFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch adds ShiftLike_match and m_*OrSelf patterns for shift operations
OLD_API: No shift-or-self matching patterns
NEW_API: ShiftLike_match, m_ShlOrSelf, m_LShrOrSelf, m_AShrOrSelf, m_ZExtOrTruncOrSelf
GREP_PATTERNS: ShiftLike_match, m_ShlOrSelf, m_LShrOrSelf, m_AShrOrSelf, m_ZExtOrTruncOrSelf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Verifier TBAA methods changed from Instruction& to const Instruction*
OLD_API: visitTBAAMetadata(Instruction&, const MDNode*), verifyTBAABaseNode(Instruction&)
NEW_API: visitTBAAMetadata(const Instruction*, const MDNode*), verifyTBAABaseNode(const Instruction*)
GREP_PATTERNS: visitTBAAMetadata, verifyTBAABaseNode, verifyTBAABaseNodeImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis init() method signature changed to include fullAffineDependences parameter
OLD_API: bool init()
NEW_API: bool init(bool fullAffineDependences = true)
GREP_PATTERNS: AffineAnalysis.*init, fullAffineDependences
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAMDGPU conversion patterns API expanded with supportsScaledExtTrunc parameter
OLD_API: populateArithToAMDGPUConversionPatterns(RewritePatternSet&, bool, bool, bool)
NEW_API: populateArithToAMDGPUConversionPatterns(RewritePatternSet&, bool, bool, bool, bool)
GREP_PATTERNS: populateArithToAMDGPUConversionPatterns, supportsScaledExtTrunc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion pass CMakeLists changed from add_public_tablegen_target to add_mlir_generic_tablegen_target
OLD_API: add_public_tablegen_target(MLIRConversionPassIncGen)
NEW_API: add_mlir_generic_tablegen_target(MLIRConversionPassIncGen)
GREP_PATTERNS: MLIRConversionPassIncGen, add_public_tablegen_target
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToROCDL pass header refactored with forward declaration of Pass class
OLD_API: createLowerGpuOpsToROCDLOpsPass with inline parameters
NEW_API: createLowerGpuOpsToROCDLOpsPass with forward-declared Pass class
GREP_PATTERNS: createLowerGpuOpsToROCDLOpsPass, GPUToROCDLPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector contract and transpose lowering enum values renamed from Matmul/Flat to LLVMIntr
OLD_API: VectorContractLowering::Matmul, VectorTransposeLowering::Flat
NEW_API: VectorContractLowering::LLVMIntr, VectorTransposeLowering::LLVMIntr
GREP_PATTERNS: VectorContractLowering, VectorTransposeLowering, Matmul, Flat, LLVMIntr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New PtrToLLVM conversion dialect and header added
OLD_API: No PtrToLLVM conversion
NEW_API: mlir/Conversion/PtrToLLVM/PtrToLLVM.h with populatePtrToLLVMConversionPatterns
GREP_PATTERNS: PtrToLLVM, populatePtrToLLVMConversionPatterns, registerConvertPtrToLLVMInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New XeGPUToXeVM conversion dialect and header added
OLD_API: No XeGPUToXeVM conversion
NEW_API: mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h with populateXeGPUToXeVMConversionPatterns
GREP_PATTERNS: XeGPUToXeVM, populateXeGPUToXeVMConversionPatterns, ConvertXeGPUToXeVMPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeVMToLLVM conversion patterns API changed to require ConversionTarget parameter
OLD_API: populateXeVMToLLVMConversionPatterns(RewritePatternSet&)
NEW_API: populateXeVMToLLVMConversionPatterns(ConversionTarget&, RewritePatternSet&)
GREP_PATTERNS: populateXeVMToLLVMConversionPatterns, ConversionTarget
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU FatRawBufferCastOp validBytes operand type changed from I32 to I64
OLD_API: Optional<I32>:$validBytes
NEW_API: Optional<I64>:$validBytes
GREP_PATTERNS: FatRawBufferCastOp, validBytes, Optional.*I32, Optional.*I64
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect adds new permlane_swap operation
OLD_API: No permlane_swap operation
NEW_API: amdgpu.permlane_swap with fetch_inactive and bound_ctrl attributes
GREP_PATTERNS: permlane_swap, fetch_inactive, bound_ctrl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect adds fastmath attribute to operations
OLD_API: Complex ops without fastmath attribute
NEW_API: OptionalAttr<Arith_FastMathAttr>:$fastmath
GREP_PATTERNS: Complex.*fastmath, Arith_FastMathAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect adds isFundamentalType utility function
OLD_API: No isFundamentalType function
NEW_API: bool isFundamentalType(mlir::Type type)
GREP_PATTERNS: isFundamentalType, EmitC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect adds hasSideEffects and createBody methods to operations
OLD_API: Operations without explicit side effect and body creation methods
NEW_API: bool hasSideEffects(), Block& createBody()
GREP_PATTERNS: hasSideEffects, createBody, EmitC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect Utils API refactored with new function mapping signatures
OLD_API: replaceFuncWithNewOrder, replaceCallOpWithNewOrder
NEW_API: replaceFuncWithNewMapping, replaceCallOpWithNewMapping, deduplicateArgsOfFuncOp
GREP_PATTERNS: replaceFuncWithNewOrder, replaceCallOpWithNewOrder, replaceFuncWithNewMapping, deduplicateArgsOfFuncOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect adds BroadcastType enum and lane attribute to operations
OLD_API: GPU ops without BroadcastType and lane attribute
NEW_API: def GPU_BroadcastType, Optional<I32>:$lane
GREP_PATTERNS: GPU_BroadcastType, gpu.*lane, BroadcastType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect Transforms API changed for populateGpuPromoteShuffleToAMDGPUPatterns
OLD_API: void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet&)
NEW_API: void populateGpuPromoteShuffleToAMDGPUPatterns(...)
GREP_PATTERNS: populateGpuPromoteShuffleToAMDGPUPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IRDL dialect CMakeLists changed to use add_mlir_generic_tablegen_target
OLD_API: add_public_tablegen_target with add_dependencies(mlir-generic-headers)
NEW_API: add_mlir_generic_tablegen_target
GREP_PATTERNS: MLIRIRDLInterfacesIncGen, MLIRIRDLOpsIncGen, add_mlir_generic_tablegen_target
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR BasicPtxBuilderInterface API refactored with LogicalResult return and manual register mapping
OLD_API: void insertValue(Value, PTXRegisterMod), PtxBuilder(Operation*, PatternRewriter&)
NEW_API: LogicalResult insertValue(Value, PTXRegisterMod), PtxBuilder with needsManualRegisterMapping parameter
GREP_PATTERNS: insertValue, PtxBuilder, needsManualRegisterMapping, countPlaceholderNumbers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect adds target and mmra attributes to module
OLD_API: No target or mmra attributes on LLVM module
NEW_API: getTargetAttrName(), getMmraAttrName()
GREP_PATTERNS: llvm.target, llvm.mmra, getTargetAttrName, getMmraAttrName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMTypes adds isLoadableType and isTypeCompatibleWithAtomicOp functions
OLD_API: No isLoadableType or isTypeCompatibleWithAtomicOp
NEW_API: bool isLoadableType(Type), bool isTypeCompatibleWithAtomicOp(Type, const DataLayout&)
GREP_PATTERNS: isLoadableType, isTypeCompatibleWithAtomicOp, LLVMTypes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect memory space enum changed from kSharedMemorySpace to Shared
OLD_API: NVVM::NVVMMemorySpace::kSharedMemorySpace
NEW_API: NVVM::NVVMMemorySpace::Shared
GREP_PATTERNS: kSharedMemorySpace, NVVMMemorySpace::Shared, static_cast.*NVVMMemorySpace
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect adds new mbarrier and cluster operations
OLD_API: No mbarrier arrive/test/wait or cluster launch control operations
NEW_API: nvvm.mbarrier.arrive, nvvm.mbarrier.test.wait, nvvm.cluster.launch.control.try_cancel, etc.
GREP_PATTERNS: mbarrier, cluster.launch.control, CpAsyncBulkTensorGlobalToSharedClusterOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PrefetchOp API changed from getIntrinsicID to getIntrinsicIDAndArgs
OLD_API: static llvm::Intrinsic::ID getIntrinsicID(NVVM::PrefetchOp&)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(NVVM::PrefetchOp&, LLVM::ModuleTranslation&, ...)
GREP_PATTERNS: getIntrinsicID, getIntrinsicIDAndArgs, PrefetchOp, IDArgPair
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM CpAsyncBulkTensorPrefetchOp and CpAsyncBulkTensorReduceOp API changed to getIntrinsicIDAndArgs
OLD_API: static llvm::Intrinsic::ID getIntrinsicID(int, bool)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation&, LLVM::ModuleTranslation&, ...)
GREP_PATTERNS: CpAsyncBulkTensorPrefetchOp, CpAsyncBulkTensorReduceOp, getIntrinsicIDAndArgs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM Tcgen05GroupKind enum renamed to CTAGroupKind
OLD_API: NVVM::Tcgen05GroupKind::CTA_1
NEW_API: NVVM::CTAGroupKind::CTA_1
GREP_PATTERNS: Tcgen05GroupKind, CTAGroupKind, CTA_1
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM adds ClusterLaunchControlTryCancelOp and ClusterLaunchControlQueryCancelOp
OLD_API: No cluster launch control operations
NEW_API: nvvm.cluster.launch.control.try_cancel, nvvm.cluster.launch.control.query_cancel
GREP_PATTERNS: ClusterLaunchControlTryCancelOp, ClusterLaunchControlQueryCancelOp, getIntrinsicIDAndArgs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds vector type definitions for V2I32, V3I32, V8BF16, etc.
OLD_API: No concrete vector type definitions in ROCDL
NEW_API: def ROCDL_V2I32Type, def ROCDL_V3I32Type, def ROCDL_V8BF16Type, etc.
GREP_PATTERNS: ROCDL_V2I32Type, ROCDL_V3I32Type, ROCDL_ConcreteVector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg dialect adds requirePaddingValueStrict static method
OLD_API: No requirePaddingValueStrict method
NEW_API: static bool requirePaddingValueStrict(ArrayRef<int64_t>, ArrayRef<int64_t>, ...)
GREP_PATTERNS: requirePaddingValueStrict, LinalgRelayoutOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Passes reorganized with LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
OLD_API: Passes defined inline in Passes.td
NEW_API: Passes moved to separate definitions with proper inheritance
GREP_PATTERNS: LinalgMorphOpsPass, LinalgGeneralizeNamedOpsPass, LinalgSpecializeGenericOpsPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms API changed with new pattern population functions
OLD_API: populateLinalgNamedOpConversionPatterns
NEW_API: populateSimplifyDepthwiseConvPatterns, populateExtractSliceSinkingPatterns
GREP_PATTERNS: populateLinalgNamedOpConversionPatterns, populateSimplifyDepthwiseConvPatterns, populateExtractSliceSinkingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math dialect adds clampf operation
OLD_API: No clampf operation
NEW_API: math.clampf with min and max operands
GREP_PATTERNS: clampf, math.clampf, clamping
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math Transforms API consolidated with populateExpansionPatterns
OLD_API: populateExpandCtlzPattern, populateExpandTanPattern, populateExpandSinhPattern, etc.
NEW_API: void populateExpansionPatterns(RewritePatternSet&, ArrayRef<StringRef> opMnemonics)
GREP_PATTERNS: populateExpandCtlzPattern, populateExpandTanPattern, populateExpansionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math Transforms adds MathExpandOpsPass
OLD_API: No MathExpandOpsPass
NEW_API: def MathExpandOpsPass : Pass<"math-expand-ops">
GREP_PATTERNS: MathExpandOpsPass, math-expand-ops
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect includes MemOpInterfaces instead of CopyOpInterface
OLD_API: #include "mlir/Interfaces/CopyOpInterface.h"
NEW_API: #include "mlir/Interfaces/MemOpInterfaces.h"
GREP_PATTERNS: MemOpInterfaces, CopyOpInterface, MemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef ops alignment attribute changed to IntValidAlignment<I64Attr>
OLD_API: ConfinedAttr<OptionalAttr<I64Attr>, [IntMinValue<1>, IntMaxValue<...>]>
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>
GREP_PATTERNS: IntValidAlignment, alignment, MemRef.*Attr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect adds MemorySpaceCastOpInterface and related methods
OLD_API: No MemorySpaceCastOpInterface
NEW_API: bool isValidMemorySpaceCast, MemorySpaceCastOpInterface cloneMemorySpaceCastOp
GREP_PATTERNS: MemorySpaceCastOpInterface, isValidMemorySpaceCast, cloneMemorySpaceCastOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef Transforms adds populateFlattenVectorOpsOnMemrefPatterns and populateFlattenMemrefOpsPatterns
OLD_API: No flatten patterns for memref
NEW_API: void populateFlattenVectorOpsOnMemrefPatterns, void populateFlattenMemrefOpsPatterns
GREP_PATTERNS: populateFlattenVectorOpsOnMemrefPatterns, populateFlattenMemrefOpsPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect constant kMaxTMALastdimByte renamed to kTMALastdimByte with value change
OLD_API: constexpr unsigned kMaxTMALastdimByte = 128
NEW_API: constexpr unsigned kTMALastdimByte = 16
GREP_PATTERNS: kMaxTMALastdimByte, kTMALastdimByte, TMALastdimByte
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect adds reduction operation documentation and methods
OLD_API: ReductionOp without detailed bounds documentation
NEW_API: addReduction methods with bounds argument documentation
GREP_PATTERNS: addReduction, OpenACC, ReductionOp, bounds
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect AllocatorHandleAttr changed to Optional<I64>
OLD_API: OptionalAttr<AllocatorHandleAttr>:$allocator
NEW_API: Optional<I64>:$allocator
GREP_PATTERNS: AllocatorHandleAttr, Optional.*I64, allocator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect adds CollapseClauseSkip and TileSizesClauseSkip classes
OLD_API: No CollapseClauseSkip or TileSizesClauseSkip
NEW_API: class OpenMP_CollapseClauseSkip, class OpenMP_TileSizesClauseSkip
GREP_PATTERNS: CollapseClauseSkip, TileSizesClauseSkip, OpenMP
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect MemorySpaceInterfaces refactored with enum type changes
OLD_API: enum class AtomicBinOp : uint64_t, enum class AtomicOrdering : uint64_t
NEW_API: enum class AtomicBinOp : uint32_t, enum class AtomicOrdering : uint32_t
GREP_PATTERNS: AtomicBinOp, AtomicOrdering, uint64_t, uint32_t, MemorySpaceInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect PtrAttrs includes PtrEnums header
OLD_API: #include "mlir/Dialect/Ptr/IR/PtrOpsEnums.h.inc"
NEW_API: #include "mlir/Dialect/Ptr/IR/PtrEnums.h"
GREP_PATTERNS: PtrEnums, PtrOpsEnums, PtrAttrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect PtrOps includes InferTypeOpInterface
OLD_API: PtrOps without InferTypeOpInterface
NEW_API: #include "mlir/Interfaces/InferTypeOpInterface.h"
GREP_PATTERNS: PtrOps, InferTypeOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect adds new operations with alignment and syncscope attributes
OLD_API: Limited ptr operations
NEW_API: ptr.load, ptr.store with optional alignment and syncscope attributes
GREP_PATTERNS: ptr.load, ptr.store, alignment, syncscope, Ptr_ShapedValueType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface adds CustomLoopHeaderInfo and custom loop generation functions
OLD_API: SCFTilingOptions with only loopType and interchangeVector
NEW_API: CustomLoopHeaderInfo, GenerateLoopHeaderFn, GenerateLoopTerminatorFn, setCustomLoopGenerationFns
GREP_PATTERNS: CustomLoopHeaderInfo, GenerateLoopHeaderFn, GenerateLoopTerminatorFn, setCustomLoopGenerationFns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF Utils adds isPerfectlyNestedForLoops function
OLD_API: No isPerfectlyNestedForLoops function
NEW_API: bool isPerfectlyNestedForLoops(MutableArrayRef<LoopLikeOpInterface>)
GREP_PATTERNS: isPerfectlyNestedForLoops, SCF.*Utils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect adds ARM vendor operations and graph operations
OLD_API: No SPIRV_ArmVendorOp or graph operations
NEW_API: class SPIRV_ArmVendorOp, spirv.ARM.GraphARM, spirv.ARM.GraphEntryPoint
GREP_PATTERNS: SPIRV_ArmVendorOp, GraphARM, GraphEntryPoint, SPIRV_GraphARMOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV memory and cooperative matrix ops alignment attribute changed to IntValidAlignment
OLD_API: ConfinedAttr<OptionalAttr<I32Attr>, [IntMinValue<1>, IntMaxValue<...>]>
NEW_API: OptionalAttr<IntValidAlignment<I32Attr>>
GREP_PATTERNS: IntValidAlignment, alignment, SPIRV.*Attr, CooperativeMatrix
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect InParallelOpInterface replaces ParallelCombiningOpInterface
OLD_API: ParallelCombiningOpInterface getParallelCombiningParent()
NEW_API: InParallelOpInterface getParallelCombiningParent()
GREP_PATTERNS: ParallelCombiningOpInterface, InParallelOpInterface, getParallelCombiningParent
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor Transforms adds getCollapsedExtractSliceInfo and getExpandedExtractSliceInfo functions
OLD_API: No slice info extraction functions
NEW_API: LogicalResult getCollapsedExtractSliceInfo, LogicalResult getExpandedExtractSliceInfo
GREP_PATTERNS: getCollapsedExtractSliceInfo, getExpandedExtractSliceInfo, Tensor.*Transforms
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform dialect adds SMTExtension subdirectory and operations
OLD_API: No SMT extension for Transform dialect
NEW_API: mlir/Dialect/Transform/SMTExtension/ with SMTExtensionOps
GREP_PATTERNS: SMTExtension, registerSMTExtension, SMTExtensionOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect adds getSource deprecated method and changes getIndexVec to getIndices
OLD_API: getVector(), getRes(), getIndexVec()
NEW_API: getSource() with deprecated getVector(), getIndices()
GREP_PATTERNS: getSource, getVector, getRes, getIndices, getIndexVec
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector ops alignment attribute changed to IntValidAlignment<I64Attr>
OLD_API: ConfinedAttr<OptionalAttr<I64Attr>, [IntMinValue<1>, IntMaxValue<...>]>
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>
GREP_PATTERNS: IntValidAlignment, Vector.*alignment, vector.load, vector.store
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector Transforms adds populateVectorShuffleLoweringPatterns and unroll patterns
OLD_API: populateVectorFromElementsLoweringPatterns
NEW_API: populateVectorShuffleLoweringPatterns, populateVectorToElementsUnrollPatterns, populateVectorFromElementsUnrollPatterns
GREP_PATTERNS: populateVectorShuffleLoweringPatterns, populateVectorToElementsUnrollPatterns, populateVectorFromElementsUnrollPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector Utils unrollVectorValue API changed with optional padValue parameter
OLD_API: unrollVectorValue(TypedValue<VectorType>, Value padValue, ...)
NEW_API: unrollVectorValue(TypedValue<VectorType>, std::optional<Value> padValue = std::nullopt, ...)
GREP_PATTERNS: unrollVectorValue, padValue, std::optional, std::nullopt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect DistributeLayoutAttr methods refactored with Effective prefix
OLD_API: isWgLayout(), isSgLayout(), getSgLayoutAsInt(), getSgDataAsInt()
NEW_API: isForWorkgroup(), isForSubgroup(), getEffectiveSgLayoutAsInt(), getEffectiveSgDataAsInt()
GREP_PATTERNS: isWgLayout, isSgLayout, isForWorkgroup, isForSubgroup, getEffectiveSgLayoutAsInt, getEffectiveSgDataAsInt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect adds new Effective methods for inst, lane layout and data
OLD_API: No getEffectiveInstDataAsInt, getEffectiveLaneLayoutAsInt, getEffectiveLaneDataAsInt
NEW_API: SmallVector<int64_t> getEffectiveInstDataAsInt(), getEffectiveLaneLayoutAsInt(), getEffectiveLaneDataAsInt()
GREP_PATTERNS: getEffectiveInstDataAsInt, getEffectiveLaneLayoutAsInt, getEffectiveLaneDataAsInt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect SliceAttr adds dropSgLayoutAndData and