# LLVM Changelog Analysis
**From:** 9deb08a30196
**To:** f87109f018fa

## Breaking Changes

- **[mlir]** OneToNTypeConversion header removed and merged into DialectConversion
  - Old: `mlir/Transforms/OneToNTypeConversion.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNTypeConversion.h, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, OneToNPatternRewriter, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
- **[mlir]** AllocLikeConversion.h header removed and helpers moved to MemRefToLLVM.cpp
  - Old: `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h`
  - New: `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`
  - Grep patterns: AllocLikeConversion.h, AllocationOpLLVMLowering, AllocLikeOpLLVMLowering
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
  - Old: `lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - New: `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
- **[mlir]** Func dialect OneToNFuncConversions header removed
  - Old: `mlir/Dialect/Func/Transforms/OneToNFuncConversions.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNFuncConversions.h, populateFuncTypeConversionPatterns
- **[mlir]** LLVM intrinsic ops extended with vector support and type parameters
  - Old: `class LLVM_IntRoundIntrOpBase<string func>`
  - New: `class LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>, class LLVM_ScalarOrVectorIntRoundIntrOpBase<string func>`
  - Grep patterns: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
- **[mlir]** SMT dialect declare operation renamed to declare_fun
  - Old: `smt.declare`
  - New: `smt.declare_fun`
  - Grep patterns: smt.declare, declare_fun
- **[mlir]** SCF structural one-to-N type conversion patterns removed
  - Old: `populateSCFStructuralOneToNTypeConversions`
  - New: `N/A`
  - Grep patterns: populateSCFStructuralOneToNTypeConversions
- **[mlir]** SPIRV conversion no longer includes OneToNTypeConversion
  - Old: `#include "mlir/Transforms/OneToNTypeConversion.h"`
  - New: `#include "mlir/Transforms/DialectConversion.h"`
  - Grep patterns: OneToNTypeConversion.h
- **[mlir]** Vector shape cast folding patterns removed
  - Old: `populateShapeCastFoldingPatterns`
  - New: `N/A`
  - Grep patterns: populateShapeCastFoldingPatterns
- **[mlir]** Vector padValue parameter renamed to inputVectorSizes with default value
  - Old: `ArrayRef<int64_t> readShape, Value padValue, bool useInBoundsInsteadOfMasking`
  - New: `ArrayRef<int64_t> inputVectorSizes, Value padValue, bool useInBoundsInsteadOfMasking = false`
  - Grep patterns: readShape, inputVectorSizes
- **[mlir]** XeGPU DPAS operation type constraints changed
  - Old: `XeGPU_DpasOpType, Optional<XeGPU_Vector2DType>`
  - New: `XeGPU_DpasOprType, Optional<XeGPU_DpasResType>`
  - Grep patterns: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_Vector2DType, XeGPU_DpasResType
- **[mlir]** AMDGPU DPP operation marked as Pure and formatting adjusted
  - Old: `def AMDGPU_DPPOp : AMDGPU_Op<"dpp", [SameTypeOperands, ...]>`
  - New: `def AMDGPU_DPPOp : AMDGPU_Op<"dpp", [Pure, SameTypeOperands, ...]>`
  - Grep patterns: AMDGPU_DPPOp
- **[mlir]** DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
  - Old: `ProgramPoint, FlatSymbolRefProgramPoint`
  - New: `LatticeAnchor, FlatSymbolRefLatticeAnchor`
  - Grep patterns: ProgramPoint, LatticeAnchor, FlatSymbolRefProgramPoint, FlatSymbolRefLatticeAnchor
- **[mlir]** DenseAnalysis getLatticeFor methods now virtual
  - Old: `const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)`
  - New: `virtual const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)`
  - Grep patterns: getLatticeFor, buildOperationEquivalentLatticeAnchor, initializeEquivalentLatticeAnchor
- **[mlir]** DialectConversion argumentMaterializations removed
  - Old: `addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations`
  - New: `N/A`
  - Grep patterns: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
- **[llvm]** Intrinsics getAttributes signature changed to include FunctionType parameter
  - Old: `AttributeList getAttributes(LLVMContext &C, ID id)`
  - New: `AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)`
  - Grep patterns: getAttributes, Intrinsics.h
- **[llvm]** AMDGPU intrinsic class signatures updated with template parameters
  - Old: `class AMDGPUReadPreloadRegisterIntrinsic, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz`
  - New: `class AMDGPUReadPreloadRegisterIntrinsic<...>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz<...>`
  - Grep patterns: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsicNamed
- **[llvm]** ErrorOr compareThisIfSameType parameters changed to unnamed
  - Old: `static bool compareThisIfSameType(const T1 &a, const T2 &b)`
  - New: `static bool compareThisIfSameType(const T1 &, const T2 &)`
  - Grep patterns: compareThisIfSameType
- **[llvm]** UnicodeCharRanges contains method inlined
  - Old: `bool contains(uint32_t C) const;`
  - New: `bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }`
  - Grep patterns: UnicodeCharRanges, contains

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneToNTypeConversion header removed and merged into DialectConversion
OLD_API: mlir/Transforms/OneToNTypeConversion.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNTypeConversion.h, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, OneToNPatternRewriter, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AllocLikeConversion.h header removed and helpers moved to MemRefToLLVM.cpp
OLD_API: mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h
NEW_API: mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp
GREP_PATTERNS: AllocLikeConversion.h, AllocationOpLLVMLowering, AllocLikeOpLLVMLowering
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
SUMMARY: MemRefToLLVM pattern decomposeValue and composeValue functions added
OLD_API: N/A
NEW_API: decomposeValue(OpBuilder &builder, Location loc, Value src, Type dstType), composeValue(OpBuilder &builder, Location loc, ValueRange src, Type dstType)
GREP_PATTERNS: decomposeValue, composeValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization type interfaces added as new header and tablegen target
OLD_API: N/A
NEW_API: mlir/Dialect/Bufferization/IR/BufferizationTypeInterfaces.h, BufferizationTypeInterfaces.td
GREP_PATTERNS: BufferizationTypeInterfaces, TensorType, BufferType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect OneToNFuncConversions header removed
OLD_API: mlir/Dialect/Func/Transforms/OneToNFuncConversions.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNFuncConversions.h, populateFuncTypeConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic ops extended with vector support and type parameters
OLD_API: class LLVM_IntRoundIntrOpBase<string func>
NEW_API: class LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>, class LLVM_ScalarOrVectorIntRoundIntrOpBase<string func>
GREP_PATTERNS: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM ops uwtable_kind attribute added
OLD_API: OptionalAttr<I32Attr>:$intel_reqd_sub_group_size
NEW_API: OptionalAttr<I32Attr>:$intel_reqd_sub_group_size, OptionalAttr<UWTableKindAttr>:$uwtable_kind
GREP_PATTERNS: uwtable_kind, UWTableKindAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SMT dialect declare operation renamed to declare_fun
OLD_API: smt.declare
NEW_API: smt.declare_fun
GREP_PATTERNS: smt.declare, declare_fun
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF structural one-to-N type conversion patterns removed
OLD_API: populateSCFStructuralOneToNTypeConversions
NEW_API: N/A
GREP_PATTERNS: populateSCFStructuralOneToNTypeConversions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV conversion no longer includes OneToNTypeConversion
OLD_API: #include "mlir/Transforms/OneToNTypeConversion.h"
NEW_API: #include "mlir/Transforms/DialectConversion.h"
GREP_PATTERNS: OneToNTypeConversion.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector shape cast folding patterns removed
OLD_API: populateShapeCastFoldingPatterns
NEW_API: N/A
GREP_PATTERNS: populateShapeCastFoldingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector padValue parameter renamed to inputVectorSizes with default value
OLD_API: ArrayRef<int64_t> readShape, Value padValue, bool useInBoundsInsteadOfMasking
NEW_API: ArrayRef<int64_t> inputVectorSizes, Value padValue, bool useInBoundsInsteadOfMasking = false
GREP_PATTERNS: readShape, inputVectorSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU DPAS operation type constraints changed
OLD_API: XeGPU_DpasOpType, Optional<XeGPU_Vector2DType>
NEW_API: XeGPU_DpasOprType, Optional<XeGPU_DpasResType>
GREP_PATTERNS: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_Vector2DType, XeGPU_DpasResType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU DPP operation marked as Pure and formatting adjusted
OLD_API: def AMDGPU_DPPOp : AMDGPU_Op<"dpp", [SameTypeOperands, ...]>
NEW_API: def AMDGPU_DPPOp : AMDGPU_Op<"dpp", [Pure, SameTypeOperands, ...]>
GREP_PATTERNS: AMDGPU_DPPOp, Pure
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
OLD_API: ProgramPoint, FlatSymbolRefProgramPoint
NEW_API: LatticeAnchor, FlatSymbolRefLatticeAnchor
GREP_PATTERNS: ProgramPoint, LatticeAnchor, FlatSymbolRefProgramPoint, FlatSymbolRefLatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DenseAnalysis getLatticeFor methods now virtual
OLD_API: const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)
NEW_API: virtual const AbstractDenseLattice *getLatticeFor(ProgramPoint *dependent, ...)
GREP_PATTERNS: getLatticeFor, buildOperationEquivalentLatticeAnchor, initializeEquivalentLatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowSolver equivalence anchor tracking added
OLD_API: DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>, DenseMapInfo<LatticeAnchor::ParentTy>>
NEW_API: DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>>, DenseMap<TypeID, llvm::EquivalenceClasses<LatticeAnchor>> equivalentAnchorMap
GREP_PATTERNS: equivalentAnchorMap, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion argumentMaterializations removed
OLD_API: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
NEW_API: N/A
GREP_PATTERNS: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics getAttributes signature changed to include FunctionType parameter
OLD_API: AttributeList getAttributes(LLVMContext &C, ID id)
NEW_API: AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)
GREP_PATTERNS: getAttributes, Intrinsics.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td Range property added for argument constraints
OLD_API: N/A
NEW_API: class Range<AttrIndex idx, int lower, int upper> : IntrinsicProperty
GREP_PATTERNS: Range, IntrinsicProperty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsic class signatures updated with template parameters
OLD_API: class AMDGPUReadPreloadRegisterIntrinsic, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz
NEW_API: class AMDGPUReadPreloadRegisterIntrinsic<...>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz<...>
GREP_PATTERNS: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsicNamed
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsic classes added for float conversions
OLD_API: N/A
NEW_API: class CVT_FF_TO_I16, class CVT_I16_TO_F16X2, class CVT_BF16X2_TO_I16
GREP_PATTERNS: CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorOr compareThisIfSameType parameters changed to unnamed
OLD_API: static bool compareThisIfSameType(const T1 &a, const T2 &b)
NEW_API: static bool compareThisIfSameType(const T1 &, const T2 &)
GREP_PATTERNS: compareThisIfSameType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InterleavedRange utility class added to Support
OLD_API: N/A
NEW_API: llvm/Support/InterleavedRange.h, template class InterleavedRange, interleaved function
GREP_PATTERNS: InterleavedRange, interleaved, interleaved_array
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: UnicodeCharRanges contains method inlined
OLD_API: bool contains(uint32_t C) const;
NEW_API: bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }
GREP_PATTERNS: UnicodeCharRanges, contains
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hashing.h includes ADL header and adds hash_combine_range template
OLD_API: N/A
NEW_API: #include "llvm/ADT/ADL.h", template hash_code hash_combine_range(RangeT &&R)
GREP_PATTERNS: hash_combine_range, ADL.h
---