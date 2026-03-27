# LLVM Changelog Analysis
**From:** 0078cf79adc2
**To:** c60f24dca96d

## Breaking Changes

- **[mlir]** OneToNTypeConversion header removed and functionality merged into DialectConversion
  - Old: `mlir/Transforms/OneToNTypeConversion.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNTypeConversion, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, OneToNPatternRewriter, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
- **[mlir]** MemRefToLLVM AllocLikeConversion header removed and helpers moved to implementation
  - Old: `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h`
  - New: `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`
  - Grep patterns: AllocLikeConversion, AllocationOpLLVMLowering, AllocLikeOpLLVMLowering
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
  - Old: `lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - New: `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
- **[mlir]** Func dialect OneToNFuncConversions header removed
  - Old: `mlir/Dialect/Func/Transforms/OneToNFuncConversions.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNFuncConversions, populateFuncTypeConversionPatterns
- **[mlir]** SCF dialect populateSCFStructuralOneToNTypeConversions removed
  - Old: `populateSCFStructuralOneToNTypeConversions`
  - New: `Use standard DialectConversion patterns`
  - Grep patterns: populateSCFStructuralOneToNTypeConversions
- **[mlir]** Vector dialect populateShapeCastFoldingPatterns removed
  - Old: `populateShapeCastFoldingPatterns`
  - New: `Use standard pattern rewriting infrastructure`
  - Grep patterns: populateShapeCastFoldingPatterns
- **[mlir]** SPIRV dialect no longer includes OneToNTypeConversion header
  - Old: `mlir/Transforms/OneToNTypeConversion.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNTypeConversion
- **[mlir]** Vector dialect readShape parameter renamed to inputVectorSizes
  - Old: `ArrayRef<int64_t> readShape`
  - New: `ArrayRef<int64_t> inputVectorSizes`
  - Grep patterns: readShape, inputVectorSizes
- **[mlir]** SMT dialect smt.declare operation renamed to smt.declare_fun
  - Old: `smt.declare`
  - New: `smt.declare_fun`
  - Grep patterns: smt.declare, declare_fun
- **[mlir]** XeGPU dialect dpas operation type constraints changed
  - Old: `XeGPU_DpasOpType, XeGPU_Vector2DType`
  - New: `XeGPU_DpasOprType, XeGPU_DpasResType`
  - Grep patterns: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_DpasResType, XeGPU_Vector2DType
- **[mlir]** LLVM intrinsic operations extended for vector support
  - Old: `LLVM_IntRoundIntrOpBase<string func>`
  - New: `LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>`
  - Grep patterns: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
- **[mlir]** IR builder tryFold now accepts optional materializedConstants parameter
  - Old: `tryFold(Operation *op, SmallVectorImpl<Value> &results)`
  - New: `tryFold(Operation *op, SmallVectorImpl<Value> &results, SmallVectorImpl<Operation *> *materializedConstants = nullptr)`
  - Grep patterns: tryFold
- **[mlir]** CommonTypeConstraints adds TensorOrMemRef constraint
  - Old: `No TensorOrMemRef constraint`
  - New: `TensorOrMemRef<list<Type> allowedTypes> constraint`
  - Grep patterns: TensorOrMemRef
- **[mlir]** AttrTypeBase adds APIntParameter
  - Old: `No APIntParameter`
  - New: `APIntParameter<string desc> for APInt attributes`
  - Grep patterns: APIntParameter
- **[mlir]** DataFlow analysis framework renames ProgramPoint to LatticeAnchor
  - Old: `ProgramPoint, DenseAnalysis::getLatticeFor(ProgramPoint *dependent, ...)`
  - New: `LatticeAnchor, virtual methods for equivalent lattice anchor handling`
  - Grep patterns: ProgramPoint, LatticeAnchor, initializeEquivalentLatticeAnchor, buildOperationEquivalentLatticeAnchor, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent
- **[mlir]** DataFlowSolver adds equivalence class support for lattice anchors
  - Old: `analysisStates map with custom DenseMapInfo`
  - New: `analysisStates with standard DenseMapInfo, equivalentAnchorMap for equivalence classes`
  - Grep patterns: equivalentAnchorMap, EquivalenceClasses, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent
- **[mlir]** LLVMCommon Pattern adds value decomposition/composition utilities
  - Old: `No decomposeValue/composeValue functions`
  - New: `decomposeValue and composeValue helper functions`
  - Grep patterns: decomposeValue, composeValue
- **[mlir]** EmitC dialect removes Operation *def assignment in td file
  - Old: `Operation *def = operand.getDefiningOp();`
  - New: `Removed from td file`
  - Grep patterns: EmitC.td, getDefiningOp
- **[llvm]** Intrinsics.h getAttributes now requires FunctionType parameter
  - Old: `AttributeList getAttributes(LLVMContext &C, ID id)`
  - New: `AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)`
  - Grep patterns: getAttributes, Intrinsics.h
- **[llvm]** Intrinsics.td adds Range property for parameter constraints
  - Old: `No Range property`
  - New: `Range<AttrIndex idx, int lower, int upper> property`
  - Grep patterns: AttrIndex, IntrinsicProperty
- **[llvm]** AArch64 intrinsics rename SME2 classes to SVE2 for vector operations
  - Old: `SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, etc.`
  - New: `SVE2_VG2_Multi_Imm_Intrinsic, SVE2_VG4_Multi_Imm_Intrinsic, SVE2_CVT_VG2_SINGLE_Intrinsic, etc.`
  - Grep patterns: SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, SME2_CVT_VG2_SINGLE_BF16_Intrinsic, SME2_CVT_WIDENING_VG2_Intrinsic, SME2_CVT_VG4_SINGLE_Intrinsic, SME2_CVT_X2_Intrinsic, SME2_CVT_X4_Intrinsic, SME2_BFMLS_Intrinsic, SME2_BFMLS_Lane_Intrinsic, SME2_VG2_Multi_Single_Single_Intrinsic, SME2_VG4_Multi_Single_Single_Intrinsic, SME2_VG2_Unpk_Intrinsic, SME2_VG4_Unpk_Intrinsic, SME2_FP8_CVT_X2_Single_Intrinsic, SME2_FP8_CVT_Single_X4_Intrinsic
- **[llvm]** AArch64 intrinsics add SME2 Add/Sub Write operations
  - Old: `No SME2_Add_Sub_Write_* classes`
  - New: `SME2_Add_Sub_Write_VG2_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG2_Multi_Multi_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Multi_Intrinsic`
  - Grep patterns: SME2_Add_Sub_Write_VG2_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG2_Multi_Multi_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Multi_Intrinsic
- **[llvm]** AArch64 intrinsics add SME outer product TMOP operation
  - Old: `No SME_OuterProduct_TMOP_Intrinsic`
  - New: `SME_OuterProduct_TMOP_Intrinsic class`
  - Grep patterns: SME_OuterProduct_TMOP_Intrinsic
- **[llvm]** AMDGPU intrinsics refactor preload register intrinsic classes
  - Old: `AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsicNamed<string name>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz`
  - New: `AMDGPUReadPreloadRegisterIntrinsic<...>, AMDGPUReadPreloadRegisterIntrinsicNamed<...>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz<...>`
  - Grep patterns: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsic_xyz
- **[llvm]** NVVM intrinsics add CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16 classes
  - Old: `No CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16 classes`
  - New: `CVT_FF_TO_I16<string type, string suffix>, CVT_I16_TO_F16X2<string type, string suffix>, CVT_BF16X2_TO_I16<string type, string suffix>`
  - Grep patterns: CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16
- **[llvm]** PowerPC intrinsics add MMA_DMR multiclass
  - Old: `No PowerPC_MMA_DMR_Intrinsic multiclass`
  - New: `multiclass PowerPC_MMA_DMR_Intrinsic<list<LLVMType> args>`
  - Grep patterns: PowerPC_MMA_DMR_Intrinsic
- **[llvm]** Support Caching CachedFileStream now requires commit() implementation
  - Old: `virtual ~CachedFileStream() = default;`
  - New: `virtual Error commit() { ... }, bool Committed, virtual ~CachedFileStream() { ... }`
  - Grep patterns: CachedFileStream, commit
- **[llvm]** Support ELFAttributes removes Name field
  - Old: `StringRef Name;`
  - New: `Name field removed`
  - Grep patterns: ELFAttributes
- **[llvm]** Support ErrorOr compareThisIfSameType parameters changed to unnamed
  - Old: `static bool compareThisIfSameType(const T1 &a, const T2 &b)`
  - New: `static bool compareThisIfSameType(const T1 &, const T2 &)`
  - Grep patterns: compareThisIfSameType
- **[llvm]** Support UnicodeCharRanges contains method inlined
  - Old: `bool contains(uint32_t C) const; (separate implementation)`
  - New: `bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); } (inlined)`
  - Grep patterns: UnicodeCharRanges, contains
- **[llvm]** ADT Hashing adds hash_combine_range template function
  - Old: `No hash_combine_range function`
  - New: `template <typename RangeT> hash_code hash_combine_range(RangeT &&R)`
  - Grep patterns: hash_combine_range, Hashing.h
- **[llvm]** ADT Hashing includes ADL header
  - Old: `No ADL.h include`
  - New: `#include "llvm/ADT/ADL.h"`
  - Grep patterns: Hashing.h
- **[amdgpu]** AMDGPU dialect adds AnyIntegerOrFloat and AnyIntegerOrFloatOr1DVector type constraints
  - Old: `No AnyIntegerOrFloat constraint`
  - New: `AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector type constraints`
  - Grep patterns: AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneToNTypeConversion header removed and functionality merged into DialectConversion
OLD_API: mlir/Transforms/OneToNTypeConversion.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNTypeConversion, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, OneToNPatternRewriter, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefToLLVM AllocLikeConversion header removed and helpers moved to implementation
OLD_API: mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h
NEW_API: mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp
GREP_PATTERNS: AllocLikeConversion, AllocationOpLLVMLowering, AllocLikeOpLLVMLowering
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM FunctionCallUtils functions now require OpBuilder parameter
OLD_API: lookupOrCreatePrintI64Fn(Operation *moduleOp)
NEW_API: lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect OneToNFuncConversions header removed
OLD_API: mlir/Dialect/Func/Transforms/OneToNFuncConversions.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNFuncConversions, populateFuncTypeConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF dialect populateSCFStructuralOneToNTypeConversions removed
OLD_API: populateSCFStructuralOneToNTypeConversions
NEW_API: Use standard DialectConversion patterns
GREP_PATTERNS: populateSCFStructuralOneToNTypeConversions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect populateShapeCastFoldingPatterns removed
OLD_API: populateShapeCastFoldingPatterns
NEW_API: Use standard pattern rewriting infrastructure
GREP_PATTERNS: populateShapeCastFoldingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect no longer includes OneToNTypeConversion header
OLD_API: mlir/Transforms/OneToNTypeConversion.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNTypeConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect readShape parameter renamed to inputVectorSizes
OLD_API: ArrayRef<int64_t> readShape
NEW_API: ArrayRef<int64_t> inputVectorSizes
GREP_PATTERNS: readShape, inputVectorSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SMT dialect smt.declare operation renamed to smt.declare_fun
OLD_API: smt.declare
NEW_API: smt.declare_fun
GREP_PATTERNS: smt.declare, declare_fun
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect dpas operation type constraints changed
OLD_API: XeGPU_DpasOpType, XeGPU_Vector2DType
NEW_API: XeGPU_DpasOprType, XeGPU_DpasResType
GREP_PATTERNS: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_DpasResType, XeGPU_Vector2DType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect indirectbr operation now supports successor operands
OLD_API: indirectbr without successors operands
NEW_API: indirectbr with optional succOperands parameter
GREP_PATTERNS: indirectbr, successors, succOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect func operation now supports uwtable_kind attribute
OLD_API: func without uwtable_kind
NEW_API: func with optional uwtable_kind attribute
GREP_PATTERNS: uwtable_kind, UWTableKindAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic operations extended for vector support
OLD_API: LLVM_IntRoundIntrOpBase<string func>
NEW_API: LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>
GREP_PATTERNS: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization type interfaces added
OLD_API: No type interfaces for bufferization
NEW_API: BufferizationTypeInterfaces.td with tensor/buffer type interfaces
GREP_PATTERNS: BufferizationTypeInterfaces, BufferizationTypeInterfaces.h.inc, BufferizationTypeInterfaces.cpp.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect conversion allowPatternRollback flag added
OLD_API: Implicit rollback behavior
NEW_API: allowPatternRollback = true flag in ConversionConfig
GREP_PATTERNS: allowPatternRollback, ConversionConfig
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR builder tryFold now accepts optional materializedConstants parameter
OLD_API: tryFold(Operation *op, SmallVectorImpl<Value> &results)
NEW_API: tryFold(Operation *op, SmallVectorImpl<Value> &results, SmallVectorImpl<Operation *> *materializedConstants = nullptr)
GREP_PATTERNS: tryFold
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CommonTypeConstraints adds TensorOrMemRef constraint
OLD_API: No TensorOrMemRef constraint
NEW_API: TensorOrMemRef<list<Type> allowedTypes> constraint
GREP_PATTERNS: TensorOrMemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AttrTypeBase adds APIntParameter
OLD_API: No APIntParameter
NEW_API: APIntParameter<string desc> for APInt attributes
GREP_PATTERNS: APIntParameter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework renames ProgramPoint to LatticeAnchor
OLD_API: ProgramPoint, DenseAnalysis::getLatticeFor(ProgramPoint *dependent, ...)
NEW_API: LatticeAnchor, virtual methods for equivalent lattice anchor handling
GREP_PATTERNS: ProgramPoint, LatticeAnchor, initializeEquivalentLatticeAnchor, buildOperationEquivalentLatticeAnchor, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowSolver adds equivalence class support for lattice anchors
OLD_API: analysisStates map with custom DenseMapInfo
NEW_API: analysisStates with standard DenseMapInfo, equivalentAnchorMap for equivalence classes
GREP_PATTERNS: equivalentAnchorMap, EquivalenceClasses, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern adds value decomposition/composition utilities
OLD_API: No decomposeValue/composeValue functions
NEW_API: decomposeValue and composeValue helper functions
GREP_PATTERNS: decomposeValue, composeValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect removes Operation *def assignment in td file
OLD_API: Operation *def = operand.getDefiningOp();
NEW_API: Removed from td file
GREP_PATTERNS: EmitC.td, getDefiningOp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.h getAttributes now requires FunctionType parameter
OLD_API: AttributeList getAttributes(LLVMContext &C, ID id)
NEW_API: AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)
GREP_PATTERNS: getAttributes, Intrinsics.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td adds Range property for parameter constraints
OLD_API: No Range property
NEW_API: Range<AttrIndex idx, int lower, int upper> property
GREP_PATTERNS: Range, AttrIndex, IntrinsicProperty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64 intrinsics rename SME2 classes to SVE2 for vector operations
OLD_API: SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, etc.
NEW_API: SVE2_VG2_Multi_Imm_Intrinsic, SVE2_VG4_Multi_Imm_Intrinsic, SVE2_CVT_VG2_SINGLE_Intrinsic, etc.
GREP_PATTERNS: SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, SME2_CVT_VG2_SINGLE_BF16_Intrinsic, SME2_CVT_WIDENING_VG2_Intrinsic, SME2_CVT_VG4_SINGLE_Intrinsic, SME2_CVT_X2_Intrinsic, SME2_CVT_X4_Intrinsic, SME2_BFMLS_Intrinsic, SME2_BFMLS_Lane_Intrinsic, SME2_VG2_Multi_Single_Single_Intrinsic, SME2_VG4_Multi_Single_Single_Intrinsic, SME2_VG2_Unpk_Intrinsic, SME2_VG4_Unpk_Intrinsic, SME2_FP8_CVT_X2_Single_Intrinsic, SME2_FP8_CVT_Single_X4_Intrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64 intrinsics add SME2 Add/Sub Write operations
OLD_API: No SME2_Add_Sub_Write_* classes
NEW_API: SME2_Add_Sub_Write_VG2_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG2_Multi_Multi_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Multi_Intrinsic
GREP_PATTERNS: SME2_Add_Sub_Write_VG2_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Single_Intrinsic, SME2_Add_Sub_Write_VG2_Multi_Multi_Intrinsic, SME2_Add_Sub_Write_VG4_Multi_Multi_Intrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64 intrinsics add SME outer product TMOP operation
OLD_API: No SME_OuterProduct_TMOP_Intrinsic
NEW_API: SME_OuterProduct_TMOP_Intrinsic class
GREP_PATTERNS: SME_OuterProduct_TMOP_Intrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsics refactor preload register intrinsic classes
OLD_API: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsicNamed<string name>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz
NEW_API: AMDGPUReadPreloadRegisterIntrinsic<...>, AMDGPUReadPreloadRegisterIntrinsicNamed<...>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz<...>
GREP_PATTERNS: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsic_xyz
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsics add CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16 classes
OLD_API: No CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16 classes
NEW_API: CVT_FF_TO_I16<string type, string suffix>, CVT_I16_TO_F16X2<string type, string suffix>, CVT_BF16X2_TO_I16<string type, string suffix>
GREP_PATTERNS: CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PowerPC intrinsics add MMA_DMR multiclass
OLD_API: No PowerPC_MMA_DMR_Intrinsic multiclass
NEW_API: multiclass PowerPC_MMA_DMR_Intrinsic<list<LLVMType> args>
GREP_PATTERNS: PowerPC_MMA_DMR_Intrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Caching CachedFileStream now requires commit() implementation
OLD_API: virtual ~CachedFileStream() = default;
NEW_API: virtual Error commit() { ... }, bool Committed, virtual ~CachedFileStream() { ... }
GREP_PATTERNS: CachedFileStream, commit
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ELFAttributes removes Name field
OLD_API: StringRef Name;
NEW_API: Name field removed
GREP_PATTERNS: ELFAttributes, Name
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ErrorOr compareThisIfSameType parameters changed to unnamed
OLD_API: static bool compareThisIfSameType(const T1 &a, const T2 &b)
NEW_API: static bool compareThisIfSameType(const T1 &, const T2 &)
GREP_PATTERNS: compareThisIfSameType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support InterleavedRange header added with new utility class
OLD_API: No InterleavedRange header
NEW_API: llvm/Support/InterleavedRange.h with InterleavedRange<Range> class
GREP_PATTERNS: InterleavedRange, interleaved, interleaved_array
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support UnicodeCharRanges contains method inlined
OLD_API: bool contains(uint32_t C) const; (separate implementation)
NEW_API: bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); } (inlined)
GREP_PATTERNS: UnicodeCharRanges, contains
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT Hashing adds hash_combine_range template function
OLD_API: No hash_combine_range function
NEW_API: template <typename RangeT> hash_code hash_combine_range(RangeT &&R)
GREP_PATTERNS: hash_combine_range, Hashing.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT Hashing includes ADL header
OLD_API: No ADL.h include
NEW_API: #include "llvm/ADT/ADL.h"
GREP_PATTERNS: ADL.h, Hashing.h
---

CATEGORY: breaking
COMPONENT: amdgpu
SUMMARY: AMDGPU dialect DPPOp marked as Pure operation
OLD_API: AMDGPU_DPPOp without Pure trait
NEW_API: AMDGPU_DPPOp with [Pure, SameTypeOperands, ...] traits
GREP_PATTERNS: AMDGPU_DPPOp, Pure
---

CATEGORY: breaking
COMPONENT: amdgpu
SUMMARY: AMDGPU dialect adds AnyIntegerOrFloat and AnyIntegerOrFloatOr1DVector type constraints
OLD_API: No AnyIntegerOrFloat constraint
NEW_API: AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector type constraints
GREP_PATTERNS: AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector
---