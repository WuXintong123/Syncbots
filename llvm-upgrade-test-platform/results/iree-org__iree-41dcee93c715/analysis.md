# LLVM Changelog Analysis
**From:** b851fe938f68
**To:** 58f1b107d7a3

## Breaking Changes

- **[mlir]** AffineDelinearizeIndexOp signature changed to support optional outer bound
  - Old: `AffineDelinearizeIndexOp with N basis elements`
  - New: `AffineDelinearizeIndexOp with N or N-1 basis elements and hasOuterBound parameter`
  - Grep patterns: AffineDelinearizeIndexOp, delinearize_index, getEffectiveBasis
- **[mlir]** Affine delinearize index builder signatures updated with hasOuterBound parameter
  - Old: `delinearizeIndex(Value linear_index, ArrayRef<OpFoldResult> basis)`
  - New: `delinearizeIndex(Value linear_index, ArrayRef<OpFoldResult> basis, bool hasOuterBound = true)`
  - Grep patterns: delinearizeIndex, hasOuterBound
- **[mlir]** Linalg getDefaultIndexingMaps changed to static method requiring MLIRContext
  - Old: `SmallVector<AffineMap> getDefaultIndexingMaps()`
  - New: `static SmallVector<AffineMap> getDefaultIndexingMaps(MLIRContext *context)`
  - Grep patterns: getDefaultIndexingMaps, LinalgStructuredOps
- **[mlir]** Linalg pattern names changed from Generalize to Decompose for pack/unpack
  - Old: `GeneralizeOuterUnitDimsPackOpPattern, GeneralizeOuterUnitDimsUnPackOpPattern, populateGeneralizePatterns`
  - New: `DecomposeOuterUnitDimsPackOpPattern, DecomposeOuterUnitDimsUnPackOpPattern, populateDecomposePackUnpackPatterns`
  - Grep patterns: GeneralizeOuterUnitDims, populateGeneralizePatterns, DecomposeOuterUnitDims, populateDecomposePackUnpackPatterns
- **[mlir]** TilingInterface method signatures updated with fully qualified MLIR type names
  - Old: `ArrayRef<OpFoldResult>, SmallVector<OpFoldResult>, SmallVectorImpl<OpFoldResult>`
  - New: `::mlir::ArrayRef<::mlir::OpFoldResult>, ::mlir::SmallVector<::mlir::OpFoldResult>, ::mlir::SmallVectorImpl<::mlir::OpFoldResult>`
  - Grep patterns: TilingInterface, OpFoldResult, getSlice, getSliceTarget
- **[mlir]** XeGPU prefetch operation builder signature updated
  - Old: `XeGPU prefetch with basic parameters`
  - New: `XeGPU prefetch with OpFoldResult offsets, shape, and strides`
  - Grep patterns: prefetch, OpFoldResult, XeGPUOps
- **[llvm]** ICmpInst predicate methods moved from InstrTypes to Instructions header
  - Old: `ICmpInst::getSignedPredicate, ICmpInst::getUnsignedPredicate, ICmpInst::getFlippedSignednessPredicate in InstrTypes.h`
  - New: `ICmpInst::getFlippedSignednessPredicate in Instructions.h; getSignedPredicate and getUnsignedPredicate removed`
  - Grep patterns: getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate, ICmpInst
- **[llvm]** ModuleSummaryIndex TypeIdMap refactored with GUID keys and TypeIdSaver
  - Old: `TypeIdMap with StringRef keys, no TypeIdSaver`
  - New: `TypeIdMap with GlobalValue::GUID keys, TypeIdSaver member, BitcodeSummaryVersion = 12`
  - Grep patterns: TypeIdMap, TypeIdSaver, GlobalValue::getGUID, BitcodeSummaryVersion
- **[llvm]** CMake _GNU_SOURCE and _FILE_OFFSET_BITS definitions moved earlier in config-ix.cmake
  - Old: `_GNU_SOURCE and _FILE_OFFSET_BITS checks after include checks`
  - New: `_GNU_SOURCE and _FILE_OFFSET_BITS checks before include checks`
  - Grep patterns: _GNU_SOURCE, _FILE_OFFSET_BITS, config-ix.cmake, LLVM_USING_GLIBC

## Other Changes

- **[iree]** Review IREE's usage of ICmpInst predicate methods for compatibility
- **[iree]** Review IREE's MLIR Affine dialect usage for delinearize_index compatibility
- **[iree]** Review IREE's Linalg matmul usage for builder changes
- **[iree]** Review IREE's TilingInterface implementations for type qualification changes

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineDelinearizeIndexOp signature changed to support optional outer bound
OLD_API: AffineDelinearizeIndexOp with N basis elements
NEW_API: AffineDelinearizeIndexOp with N or N-1 basis elements and hasOuterBound parameter
GREP_PATTERNS: AffineDelinearizeIndexOp, delinearize_index, getEffectiveBasis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine delinearize index builder signatures updated with hasOuterBound parameter
OLD_API: delinearizeIndex(Value linear_index, ArrayRef<OpFoldResult> basis)
NEW_API: delinearizeIndex(Value linear_index, ArrayRef<OpFoldResult> basis, bool hasOuterBound = true)
GREP_PATTERNS: delinearizeIndex, hasOuterBound
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg matmul operation builders refactored with region builder parameter
OLD_API: MatmulOp builder without region builder
NEW_API: MatmulOp builder with MatmulOp::getRegionBuilder() parameter
GREP_PATTERNS: MatmulOp, getRegionBuilder, LinalgStructuredOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg getDefaultIndexingMaps changed to static method requiring MLIRContext
OLD_API: SmallVector<AffineMap> getDefaultIndexingMaps()
NEW_API: static SmallVector<AffineMap> getDefaultIndexingMaps(MLIRContext *context)
GREP_PATTERNS: getDefaultIndexingMaps, LinalgStructuredOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pattern names changed from Generalize to Decompose for pack/unpack
OLD_API: GeneralizeOuterUnitDimsPackOpPattern, GeneralizeOuterUnitDimsUnPackOpPattern, populateGeneralizePatterns
NEW_API: DecomposeOuterUnitDimsPackOpPattern, DecomposeOuterUnitDimsUnPackOpPattern, populateDecomposePackUnpackPatterns
GREP_PATTERNS: GeneralizeOuterUnitDims, populateGeneralizePatterns, DecomposeOuterUnitDims, populateDecomposePackUnpackPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface method signatures updated with fully qualified MLIR type names
OLD_API: ArrayRef<OpFoldResult>, SmallVector<OpFoldResult>, SmallVectorImpl<OpFoldResult>
NEW_API: ::mlir::ArrayRef<::mlir::OpFoldResult>, ::mlir::SmallVector<::mlir::OpFoldResult>, ::mlir::SmallVectorImpl<::mlir::OpFoldResult>
GREP_PATTERNS: TilingInterface, OpFoldResult, getSlice, getSliceTarget
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU CompilationInterface callbacks added for LLVM IR inspection
OLD_API: CompilationInfo without LLVM IR callbacks
NEW_API: CompilationInfo with initialLlvmIRCallback, linkedLlvmIRCallback, optimizedLlvmIRCallback, isaCallback
GREP_PATTERNS: CompilationInfo, initialLlvmIRCallback, linkedLlvmIRCallback, optimizedLlvmIRCallback, isaCallback
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM cluster dimension attributes added
OLD_API: No cluster dimension support
NEW_API: getClusterDimAttrName, getClusterDimXName, getClusterDimYName, getClusterDimZName, getClusterMaxBlocksAttrName
GREP_PATTERNS: getClusterDimAttrName, getClusterDimXName, getClusterDimYName, getClusterDimZName, getClusterMaxBlocksAttrName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect default dialect method added
OLD_API: EmitC dialect without getDefaultDialect
NEW_API: static StringRef getDefaultDialect() method in EmitC dialect
GREP_PATTERNS: EmitC, getDefaultDialect
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP workshare construct region requirement added
OLD_API: OpenMP workshare without singleRegion constraint
NEW_API: OpenMP workshare with singleRegion = true constraint
GREP_PATTERNS: workshare, singleRegion, OpenMPOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV Intel split barrier operation added
OLD_API: No split barrier support
NEW_API: SPIRV_IntelSplitBarrierOp for control and memory barrier separation
GREP_PATTERNS: SPIRV_IntelSplitBarrierOp, split_barrier, SPIRVIntelExtOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU prefetch operation builder signature updated
OLD_API: XeGPU prefetch with basic parameters
NEW_API: XeGPU prefetch with OpFoldResult offsets, shape, and strides
GREP_PATTERNS: XeGPU, prefetch, OpFoldResult, XeGPUOps
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ICmpInst predicate methods moved from InstrTypes to Instructions header
OLD_API: ICmpInst::getSignedPredicate, ICmpInst::getUnsignedPredicate, ICmpInst::getFlippedSignednessPredicate in InstrTypes.h
NEW_API: ICmpInst::getFlippedSignednessPredicate in Instructions.h; getSignedPredicate and getUnsignedPredicate removed
GREP_PATTERNS: getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate, ICmpInst
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type system extended with containsNonGlobalTargetExtType method
OLD_API: Type without containsNonGlobalTargetExtType
NEW_API: Type::containsNonGlobalTargetExtType() and DerivedTypes with SCDB_ContainsNonGlobalTargetExtType flags
GREP_PATTERNS: containsNonGlobalTargetExtType, SCDB_ContainsNonGlobalTargetExtType, SCDB_NotContainsNonGlobalTargetExtType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex TypeIdMap refactored with GUID keys and TypeIdSaver
OLD_API: TypeIdMap with StringRef keys, no TypeIdSaver
NEW_API: TypeIdMap with GlobalValue::GUID keys, TypeIdSaver member, BitcodeSummaryVersion = 12
GREP_PATTERNS: TypeIdMap, TypeIdSaver, GlobalValue::getGUID, BitcodeSummaryVersion
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManager isPassRegistered template method added
OLD_API: PassManager without isPassRegistered
NEW_API: template<typename PassT> bool isPassRegistered() const
GREP_PATTERNS: isPassRegistered, PassManager
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake _GNU_SOURCE and _FILE_OFFSET_BITS definitions moved earlier in config-ix.cmake
OLD_API: _GNU_SOURCE and _FILE_OFFSET_BITS checks after include checks
NEW_API: _GNU_SOURCE and _FILE_OFFSET_BITS checks before include checks
GREP_PATTERNS: _GNU_SOURCE, _FILE_OFFSET_BITS, config-ix.cmake, LLVM_USING_GLIBC
---

CATEGORY: info
COMPONENT: iree
SUMMARY: Review IREE's usage of ICmpInst predicate methods for compatibility
OLD_API: ICmpInst::getSignedPredicate, ICmpInst::getUnsignedPredicate
NEW_API: Check if IREE uses these methods; may need to update or remove usage
GREP_PATTERNS: getSignedPredicate, getUnsignedPredicate, ICmpInst
---

CATEGORY: info
COMPONENT: iree
SUMMARY: Review IREE's MLIR Affine dialect usage for delinearize_index compatibility
OLD_API: affine.delinearize_index with N basis elements
NEW_API: affine.delinearize_index with N or N-1 basis elements and hasOuterBound parameter
GREP_PATTERNS: delinearize_index, AffineDelinearizeIndexOp
---

CATEGORY: info
COMPONENT: iree
SUMMARY: Review IREE's Linalg matmul usage for builder changes
OLD_API: MatmulOp builders without region builder parameter
NEW_API: MatmulOp builders with region builder parameter
GREP_PATTERNS: MatmulOp, linalg.matmul
---

CATEGORY: info
COMPONENT: iree
SUMMARY: Review IREE's TilingInterface implementations for type qualification changes
OLD_API: TilingInterface methods with unqualified ArrayRef<OpFoldResult>
NEW_API: TilingInterface methods with ::mlir::ArrayRef<::mlir::OpFoldResult>
GREP_PATTERNS: TilingInterface, OpFoldResult, getSlice
---