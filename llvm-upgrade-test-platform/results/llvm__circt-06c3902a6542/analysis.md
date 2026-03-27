# LLVM Changelog Analysis
**From:** 9deb08a30196
**To:** f87109f018fa

## Breaking Changes

- **[mlir]** OneToNTypeConversion header removed and merged into DialectConversion
  - Old: `mlir/Transforms/OneToNTypeConversion.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNTypeConversion.h, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
- **[mlir]** AllocLikeConversion.h header removed and helpers moved to MemRefToLLVM.cpp
  - Old: `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h`
  - New: `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`
  - Grep patterns: AllocLikeConversion.h, AllocationOpLLVMLowering, AllocLikeOpLLVMLowering
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
  - Old: `lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - New: `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
- **[mlir]** DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
  - Old: `ProgramPoint`
  - New: `LatticeAnchor`
  - Grep patterns: ProgramPoint, FlatSymbolRefProgramPoint, getLatticeFor, initializeEquivalentLatticeAnchor, buildOperationEquivalentLatticeAnchor, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent, equivalentAnchorMap
- **[mlir]** SCF structural one-to-N type conversion patterns removed
  - Old: `populateSCFStructuralOneToNTypeConversions`
  - New: `(removed - use DialectConversion patterns instead)`
  - Grep patterns: populateSCFStructuralOneToNTypeConversions
- **[mlir]** Vector shape cast folding patterns removed
  - Old: `populateShapeCastFoldingPatterns`
  - New: `(removed)`
  - Grep patterns: populateShapeCastFoldingPatterns
- **[mlir]** Vector pad operation parameter renamed from readShape to inputVectorSizes
  - Old: `readShape`
  - New: `inputVectorSizes`
  - Grep patterns: readShape, inputVectorSizes
- **[mlir]** SPIRV conversion no longer includes OneToNTypeConversion header
  - Old: `mlir/Transforms/OneToNTypeConversion.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNTypeConversion.h, SPIRVConversion.h
- **[mlir]** Func dialect OneToNFuncConversions header removed
  - Old: `mlir/Dialect/Func/Transforms/OneToNFuncConversions.h`
  - New: `mlir/Dialect/Func/Transforms/OneToNTypeConversion.h (or DialectConversion.h)`
  - Grep patterns: OneToNFuncConversions.h, populateFuncTypeConversionPatterns
- **[mlir]** TypeConverter argumentMaterializations removed from DialectConversion
  - Old: `addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations`
  - New: `(removed - use result materializations only)`
  - Grep patterns: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
- **[mlir]** LLVM intrinsic getAttributes signature changed to require FunctionType
  - Old: `AttributeList getAttributes(LLVMContext &C, ID id)`
  - New: `AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)`
  - Grep patterns: Intrinsics.h, getAttributes
- **[mlir]** LLVM IntRoundIntrOpBase now supports element type parameter
  - Old: `class LLVM_IntRoundIntrOpBase<string func>`
  - New: `class LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>`
  - Grep patterns: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
- **[mlir]** XeGPU DPAS operation operand types renamed
  - Old: `XeGPU_DpasOpType, XeGPU_Vector2DType`
  - New: `XeGPU_DpasOprType, XeGPU_DpasResType`
  - Grep patterns: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_Vector2DType, XeGPU_DpasResType
- **[mlir]** SMT dialect declare operation renamed to declare_fun
  - Old: `smt.declare`
  - New: `smt.declare_fun`
  - Grep patterns: smt.declare, smt.declare_fun
- **[llvm]** UnicodeCharRanges contains method inlined
  - Old: `bool contains(uint32_t C) const;`
  - New: `bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }`
  - Grep patterns: UnicodeCharRanges.h, contains
- **[llvm]** ErrorOr compareThisIfSameType parameters changed to unnamed
  - Old: `static bool compareThisIfSameType(const T1 &a, const T2 &b)`
  - New: `static bool compareThisIfSameType(const T1 &, const T2 &)`
  - Grep patterns: compareThisIfSameType

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneToNTypeConversion header removed and merged into DialectConversion
OLD_API: mlir/Transforms/OneToNTypeConversion.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNTypeConversion.h, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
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
SUMMARY: DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
OLD_API: ProgramPoint
NEW_API: LatticeAnchor
GREP_PATTERNS: ProgramPoint, FlatSymbolRefProgramPoint, getLatticeFor, initializeEquivalentLatticeAnchor, buildOperationEquivalentLatticeAnchor, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent, equivalentAnchorMap
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization type interfaces added as new header and tablegen target
OLD_API: (no previous API)
NEW_API: mlir/Dialect/Bufferization/IR/BufferizationTypeInterfaces.h
GREP_PATTERNS: BufferizationTypeInterfaces.h, BufferizationTypeInterfaces.td, MLIRBufferizationTypeInterfacesIncGen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF structural one-to-N type conversion patterns removed
OLD_API: populateSCFStructuralOneToNTypeConversions
NEW_API: (removed - use DialectConversion patterns instead)
GREP_PATTERNS: populateSCFStructuralOneToNTypeConversions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector shape cast folding patterns removed
OLD_API: populateShapeCastFoldingPatterns
NEW_API: (removed)
GREP_PATTERNS: populateShapeCastFoldingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector pad operation parameter renamed from readShape to inputVectorSizes
OLD_API: readShape
NEW_API: inputVectorSizes
GREP_PATTERNS: readShape, inputVectorSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV conversion no longer includes OneToNTypeConversion header
OLD_API: mlir/Transforms/OneToNTypeConversion.h
NEW_API: mlir/Transforms/DialectConversion.h
GREP_PATTERNS: OneToNTypeConversion.h, SPIRVConversion.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect OneToNFuncConversions header removed
OLD_API: mlir/Dialect/Func/Transforms/OneToNFuncConversions.h
NEW_API: mlir/Dialect/Func/Transforms/OneToNTypeConversion.h (or DialectConversion.h)
GREP_PATTERNS: OneToNFuncConversions.h, populateFuncTypeConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeConverter argumentMaterializations removed from DialectConversion
OLD_API: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
NEW_API: (removed - use result materializations only)
GREP_PATTERNS: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic getAttributes signature changed to require FunctionType
OLD_API: AttributeList getAttributes(LLVMContext &C, ID id)
NEW_API: AttributeList getAttributes(LLVMContext &C, ID id, FunctionType *FT)
GREP_PATTERNS: Intrinsics.h, getAttributes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IntRoundIntrOpBase now supports element type parameter
OLD_API: class LLVM_IntRoundIntrOpBase<string func>
NEW_API: class LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>
GREP_PATTERNS: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM ops uwtable_kind attribute added
OLD_API: (no uwtable_kind attribute)
NEW_API: OptionalAttr<UWTableKindAttr>:$uwtable_kind
GREP_PATTERNS: uwtable_kind, UWTableKindAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU DPAS operation operand types renamed
OLD_API: XeGPU_DpasOpType, XeGPU_Vector2DType
NEW_API: XeGPU_DpasOprType, XeGPU_DpasResType
GREP_PATTERNS: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_Vector2DType, XeGPU_DpasResType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SMT dialect declare operation renamed to declare_fun
OLD_API: smt.declare
NEW_API: smt.declare_fun
GREP_PATTERNS: smt.declare, smt.declare_fun
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU DPP operation now marked as Pure
OLD_API: AMDGPU_DPPOp without Pure trait
NEW_API: AMDGPU_DPPOp with Pure trait
GREP_PATTERNS: AMDGPU_DPPOp, Pure
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support header InterleavedRange added for formatted output
OLD_API: (no previous API)
NEW_API: llvm/Support/InterleavedRange.h
GREP_PATTERNS: InterleavedRange, interleaved, interleaved_array
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hashing header now includes ADL support
OLD_API: (no ADL include)
NEW_API: #include "llvm/ADT/ADL.h" in Hashing.h
GREP_PATTERNS: hash_combine_range
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: UnicodeCharRanges contains method inlined
OLD_API: bool contains(uint32_t C) const;
NEW_API: bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }
GREP_PATTERNS: UnicodeCharRanges.h, contains
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorOr compareThisIfSameType parameters changed to unnamed
OLD_API: static bool compareThisIfSameType(const T1 &a, const T2 &b)
NEW_API: static bool compareThisIfSameType(const T1 &, const T2 &)
GREP_PATTERNS: compareThisIfSameType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR type constraints TensorOrMemRef added
OLD_API: (no previous API)
NEW_API: class TensorOrMemRef<list<Type> allowedTypes>
GREP_PATTERNS: TensorOrMemRef, CommonTypeConstraints.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR attribute APIntParameter added
OLD_API: (no previous API)
NEW_API: class APIntParameter<string desc>
GREP_PATTERNS: APIntParameter, AttrTypeBase.td
---