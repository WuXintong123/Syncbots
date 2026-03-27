# LLVM Changelog Analysis
**From:** 0078cf79adc2
**To:** c60f24dca96d

## Breaking Changes

- **[mlir]** OneToNTypeConversion header removed and merged into DialectConversion
  - Old: `mlir/Transforms/OneToNTypeConversion.h`
  - New: `mlir/Transforms/DialectConversion.h`
  - Grep patterns: OneToNTypeConversion.h, OneToNTypeMapping, OneToNConversionPattern, OneToNOpConversionPattern, applyPartialOneToNConversion, populateOneToNFunctionOpInterfaceTypeConversionPattern
- **[mlir]** MemRefToLLVM AllocLikeConversion header removed and helpers moved to implementation
  - Old: `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h`
  - New: `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`
  - Grep patterns: AllocLikeConversion.h, AllocationOpLLVMLowering, AllocLikeOpLLVMLowering
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
  - Old: `lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - New: `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintStringFn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
- **[mlir]** Intrinsics getAttributes signature changed to include FunctionType parameter
  - Old: `llvm::Intrinsic::getAttributes(LLVMContext &C, ID id)`
  - New: `llvm::Intrinsic::getAttributes(LLVMContext &C, ID id, FunctionType *FT)`
  - Grep patterns: Intrinsics::getAttributes
- **[mlir]** AArch64 intrinsic class names changed from SME2 to SVE2 for vector operations
  - Old: `SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, SME2_FP8_CVT_X2_Single_Intrinsic`
  - New: `SVE2_VG2_Multi_Imm_Intrinsic, SVE2_VG4_Multi_Imm_Intrinsic, SVE2_CVT_VG2_SINGLE_Intrinsic, SVE2_FP8_CVT_X2_Single_Intrinsic`
  - Grep patterns: SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, SME2_FP8_CVT_X2_Single_Intrinsic
- **[mlir]** DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
  - Old: `ProgramPoint, FlatSymbolRefProgramPoint`
  - New: `LatticeAnchor, FlatSymbolRefLatticeAnchor`
  - Grep patterns: ProgramPoint, LatticeAnchor, getLatticeFor, initializeEquivalentLatticeAnchor, buildOperationEquivalentLatticeAnchor, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent, equivalentAnchorMap
- **[mlir]** DialectConversion removed argumentMaterializations API and added allowPatternRollback flag
  - Old: `addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations`
  - New: `allowPatternRollback`
  - Grep patterns: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations, allowPatternRollback
- **[mlir]** LLVM intrinsic round operations extended to support vector types
  - Old: `LLVM_IntRoundIntrOpBase<string func>`
  - New: `LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>, LLVM_ScalarOrVectorIntRoundIntrOpBase<string func>`
  - Grep patterns: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
- **[mlir]** Vector utils readShape parameter renamed to inputVectorSizes
  - Old: `readShape parameter in vector utility functions`
  - New: `inputVectorSizes parameter`
  - Grep patterns: readShape, inputVectorSizes
- **[mlir]** XeGPU dpas operation type constraints changed
  - Old: `XeGPU_DpasOpType, XeGPU_Vector2DType`
  - New: `XeGPU_DpasOprType, XeGPU_DpasResType`
  - Grep patterns: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_DpasResType, XeGPU_Vector2DType
- **[mlir]** SMT dialect smt.declare operation renamed to smt.declare_fun
  - Old: `smt.declare`
  - New: `smt.declare_fun`
  - Grep patterns: smt.declare, smt.declare_fun
- **[mlir]** IR builder tryFold method signature changed to include materializedConstants parameter
  - Old: `tryFold(Operation *op, SmallVectorImpl<Value> &results)`
  - New: `tryFold(Operation *op, SmallVectorImpl<Value> &results, SmallVectorImpl<Operation *> *materializedConstants = nullptr)`
  - Grep patterns: tryFold
- **[llvm]** CachedFileStream virtual destructor changed to call commit method
  - Old: `virtual ~CachedFileStream() = default`
  - New: `virtual Error commit(), virtual ~CachedFileStream() with commit check`
  - Grep patterns: CachedFileStream, commit
- **[llvm]** ELFAttributes header removed StringRef Name member
  - Old: `StringRef Name in ELFAttributes`
  - New: `(removed)`
  - Grep patterns: ELFAttributes, StringRef Name
- **[llvm]** ErrorOr compareThisIfSameType parameters changed to unnamed
  - Old: `compareThisIfSameType(const T1 &a, const T2 &b)`
  - New: `compareThisIfSameType(const T1 &, const T2 &)`
  - Grep patterns: compareThisIfSameType
- **[llvm]** UnicodeCharRanges contains method implementation changed
  - Old: `bool contains(uint32_t C) const with separate implementation`
  - New: `bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }`
  - Grep patterns: UnicodeCharRanges, contains
- **[llvm]** AMDGPU intrinsic class signatures changed for preload register operations
  - Old: `AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsicNamed, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz`
  - New: `AMDGPUReadPreloadRegisterIntrinsic<...>, AMDGPUReadPreloadRegisterIntrinsicNamed<...>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz<...>`
  - Grep patterns: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsic_xyz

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
SUMMARY: MemRefToLLVM AllocLikeConversion header removed and helpers moved to implementation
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
SUMMARY: Intrinsics getAttributes signature changed to include FunctionType parameter
OLD_API: llvm::Intrinsic::getAttributes(LLVMContext &C, ID id)
NEW_API: llvm::Intrinsic::getAttributes(LLVMContext &C, ID id, FunctionType *FT)
GREP_PATTERNS: Intrinsics::getAttributes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AArch64 intrinsic class names changed from SME2 to SVE2 for vector operations
OLD_API: SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, SME2_FP8_CVT_X2_Single_Intrinsic
NEW_API: SVE2_VG2_Multi_Imm_Intrinsic, SVE2_VG4_Multi_Imm_Intrinsic, SVE2_CVT_VG2_SINGLE_Intrinsic, SVE2_FP8_CVT_X2_Single_Intrinsic
GREP_PATTERNS: SME2_VG2_Multi_Imm_Intrinsic, SME2_VG4_Multi_Imm_Intrinsic, SME2_CVT_VG2_SINGLE_Intrinsic, SME2_FP8_CVT_X2_Single_Intrinsic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
OLD_API: ProgramPoint, FlatSymbolRefProgramPoint
NEW_API: LatticeAnchor, FlatSymbolRefLatticeAnchor
GREP_PATTERNS: ProgramPoint, LatticeAnchor, getLatticeFor, initializeEquivalentLatticeAnchor, buildOperationEquivalentLatticeAnchor, getLeaderAnchorOrSelf, unionLatticeAnchors, isEquivalent, equivalentAnchorMap
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion removed argumentMaterializations API and added allowPatternRollback flag
OLD_API: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations
NEW_API: allowPatternRollback
GREP_PATTERNS: addArgumentMaterialization, materializeArgumentConversion, argumentMaterializations, allowPatternRollback
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization type interfaces added as new header and TableGen definitions
OLD_API: (no previous API)
NEW_API: mlir/Dialect/Bufferization/IR/BufferizationTypeInterfaces.h, BufferizationTypeInterfaces.td
GREP_PATTERNS: BufferizationTypeInterfaces.h, BufferizationTypeInterfaces.td, isTensorType, isBufferType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic round operations extended to support vector types
OLD_API: LLVM_IntRoundIntrOpBase<string func>
NEW_API: LLVM_IntRoundIntrOpBase<string func, Type element = LLVM_AnyFloat>, LLVM_ScalarOrVectorIntRoundIntrOpBase<string func>
GREP_PATTERNS: LLVM_IntRoundIntrOpBase, LLVM_ScalarOrVectorIntRoundIntrOpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM indirectbr operation added with successor operands support
OLD_API: (no previous indirectbr support)
NEW_API: llvm.indirectbr with succOperands parameter
GREP_PATTERNS: indirectbr, succOperands, successors
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM func.func operation added uwtable_kind attribute
OLD_API: func.func without uwtable_kind
NEW_API: func.func with OptionalAttr<UWTableKindAttr>:$uwtable_kind
GREP_PATTERNS: uwtable_kind, UWTableKindAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector utils readShape parameter renamed to inputVectorSizes
OLD_API: readShape parameter in vector utility functions
NEW_API: inputVectorSizes parameter
GREP_PATTERNS: readShape, inputVectorSizes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dpas operation type constraints changed
OLD_API: XeGPU_DpasOpType, XeGPU_Vector2DType
NEW_API: XeGPU_DpasOprType, XeGPU_DpasResType
GREP_PATTERNS: XeGPU_DpasOpType, XeGPU_DpasOprType, XeGPU_DpasResType, XeGPU_Vector2DType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SMT dialect smt.declare operation renamed to smt.declare_fun
OLD_API: smt.declare
NEW_API: smt.declare_fun
GREP_PATTERNS: smt.declare, smt.declare_fun
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR builder tryFold method signature changed to include materializedConstants parameter
OLD_API: tryFold(Operation *op, SmallVectorImpl<Value> &results)
NEW_API: tryFold(Operation *op, SmallVectorImpl<Value> &results, SmallVectorImpl<Operation *> *materializedConstants = nullptr)
GREP_PATTERNS: tryFold
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CommonTypeConstraints added TensorOrMemRef type constraint
OLD_API: (no previous TensorOrMemRef constraint)
NEW_API: TensorOrMemRef<list<Type> allowedTypes>
GREP_PATTERNS: TensorOrMemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AttrTypeBase added APIntParameter for attribute definitions
OLD_API: (no previous APIntParameter)
NEW_API: APIntParameter<string desc>
GREP_PATTERNS: APIntParameter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added type constraints and Pure trait to dpp operation
OLD_API: AMDGPU_DPPOp without Pure trait
NEW_API: AMDGPU_DPPOp with Pure trait, AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector type constraints
GREP_PATTERNS: AMDGPU_DPPOp, AnyIntegerOrFloat, AnyIntegerOrFloatOr1DVector, Pure
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hashing header added hash_combine_range template function
OLD_API: (no previous hash_combine_range)
NEW_API: hash_combine_range<RangeT>(RangeT &&R)
GREP_PATTERNS: hash_combine_range, ADL.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support header InterleavedRange added for formatted range output
OLD_API: (no previous InterleavedRange)
NEW_API: InterleavedRange<Range>, interleaved, interleaved_array
GREP_PATTERNS: InterleavedRange, interleaved, interleaved_array
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CachedFileStream virtual destructor changed to call commit method
OLD_API: virtual ~CachedFileStream() = default
NEW_API: virtual Error commit(), virtual ~CachedFileStream() with commit check
GREP_PATTERNS: CachedFileStream, commit
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ELFAttributes header removed StringRef Name member
OLD_API: StringRef Name in ELFAttributes
NEW_API: (removed)
GREP_PATTERNS: ELFAttributes, StringRef Name
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorOr compareThisIfSameType parameters changed to unnamed
OLD_API: compareThisIfSameType(const T1 &a, const T2 &b)
NEW_API: compareThisIfSameType(const T1 &, const T2 &)
GREP_PATTERNS: compareThisIfSameType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: UnicodeCharRanges contains method implementation changed
OLD_API: bool contains(uint32_t C) const with separate implementation
NEW_API: bool contains(uint32_t C) const { return llvm::binary_search(Ranges, C); }
GREP_PATTERNS: UnicodeCharRanges, contains
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td added Range property for attribute constraints
OLD_API: (no previous Range property)
NEW_API: Range<AttrIndex idx, int lower, int upper>
GREP_PATTERNS: Range, AttrIndex, IntrinsicProperty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsic class signatures changed for preload register operations
OLD_API: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsicNamed, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz
NEW_API: AMDGPUReadPreloadRegisterIntrinsic<...>, AMDGPUReadPreloadRegisterIntrinsicNamed<...>, multiclass AMDGPUReadPreloadRegisterIntrinsic_xyz<...>
GREP_PATTERNS: AMDGPUReadPreloadRegisterIntrinsic, AMDGPUReadPreloadRegisterIntrinsic_xyz
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsic classes added for FP8 conversion operations
OLD_API: (no previous FP8 conversion intrinsics)
NEW_API: CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16
GREP_PATTERNS: CVT_FF_TO_I16, CVT_I16_TO_F16X2, CVT_BF16X2_TO_I16
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PowerPC MMA intrinsic multiclass added with args parameter
OLD_API: (no previous PowerPC_MMA_DMR_Intrinsic multiclass)
NEW_API: multiclass PowerPC_MMA_DMR_Intrinsic<list<LLVMType> args>
GREP_PATTERNS: PowerPC_MMA_DMR_Intrinsic
---