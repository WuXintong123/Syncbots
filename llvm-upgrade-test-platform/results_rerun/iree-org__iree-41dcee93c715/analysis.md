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
  - Grep patterns: getDefaultIndexingMaps
- **[mlir]** Linalg pattern names changed from Generalize to Decompose for pack/unpack
  - Old: `GeneralizeOuterUnitDimsPackOpPattern, GeneralizeOuterUnitDimsUnPackOpPattern, populateGeneralizePatterns`
  - New: `DecomposeOuterUnitDimsPackOpPattern, DecomposeOuterUnitDimsUnPackOpPattern, populateDecomposePackUnpackPatterns`
  - Grep patterns: GeneralizeOuterUnitDims, populateGeneralizePatterns, DecomposeOuterUnitDims, populateDecomposePackUnpackPatterns
- **[mlir]** TilingInterface method signatures updated with fully qualified type names
  - Old: `ArrayRef<OpFoldResult>, SmallVector<OpFoldResult>, SmallVectorImpl<OpFoldResult>`
  - New: `::mlir::ArrayRef<::mlir::OpFoldResult>, ::mlir::SmallVector<::mlir::OpFoldResult>, ::mlir::SmallVectorImpl<::mlir::OpFoldResult>`
  - Grep patterns: TilingInterface, ArrayRef<OpFoldResult>, SmallVector<OpFoldResult>
- **[mlir]** XeGPU prefetch operation builder signature updated
  - Old: `XeGPU prefetch with implicit offset/shape/stride types`
  - New: `XeGPU prefetch with explicit llvm::ArrayRef<OpFoldResult> for offsets, shape, strides`
  - Grep patterns: prefetch, OpFoldResult
- **[llvm]** ICmpInst predicate methods moved from InstrTypes to Instructions
  - Old: `ICmpInst::getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate in InstrTypes.h`
  - New: `ICmpInst::getFlippedSignednessPredicate in Instructions.h; getSignedPredicate and getUnsignedPredicate removed`
  - Grep patterns: getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate, ICmpInst
- **[llvm]** ModuleSummaryIndex TypeIdMap refactored with GUID keys
  - Old: `TypeIdMap with StringRef keys`
  - New: `TypeIdMap with GlobalValue::GUID keys; TypeIdSaver added for string management`
  - Grep patterns: TypeIdMap, TypeIdSaver, GlobalValue::getGUID, TypeIdSummary
- **[llvm]** ModuleSummaryIndex bitcode version incremented
  - Old: `BitcodeSummaryVersion = 11`
  - New: `BitcodeSummaryVersion = 12`
  - Grep patterns: BitcodeSummaryVersion
- **[llvm]** CMake _GNU_SOURCE definition moved earlier in config-ix.cmake
  - Old: `_GNU_SOURCE defined after include checks`
  - New: `_GNU_SOURCE defined before include checks for proper POSIX function availability`
  - Grep patterns: _GNU_SOURCE, _FILE_OFFSET_BITS, LLVM_USING_GLIBC, config-ix.cmake
- **[clang]** Multiple diagnostic, attribute, and builtin definitions updated
  - Old: `Various diagnostic IDs, attribute definitions, and builtin declarations`
  - New: `Updated diagnostic groups, attribute documentation, and builtin signatures`
  - Grep patterns: DiagnosticCommonKinds.td, DiagnosticDriverKinds.td, Attr.td, Builtins.td
- **[clang-tools-extra]** clangd Protocol and refactoring tweaks updated for call hierarchy
  - Old: `CallHierarchyItem and related protocol structures`
  - New: `Updated CallHierarchyItem with additional fields and DefineOutline tweaks`
  - Grep patterns: CallHierarchyItem, DefineOutline, Protocol.h, XRefs.cpp
- **[bolt]** BOLT eh-frame handling updated for section rewriting
  - Old: `EH frame section handling in BinarySection and BinaryEmitter`
  - New: `Updated EH frame rewrite logic in RewriteInstance`
  - Grep patterns: eh-frame, BinarySection, BinaryEmitter, RewriteInstance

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
GREP_PATTERNS: MatmulOp, getRegionBuilder, MatmulOp::create
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg getDefaultIndexingMaps changed to static method requiring MLIRContext
OLD_API: SmallVector<AffineMap> getDefaultIndexingMaps()
NEW_API: static SmallVector<AffineMap> getDefaultIndexingMaps(MLIRContext *context)
GREP_PATTERNS: getDefaultIndexingMaps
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
SUMMARY: GPU compilation interface callbacks added for LLVM IR inspection
OLD_API: GPUModuleToObjectOptions without LLVM IR callbacks
NEW_API: GPUModuleToObjectOptions with initialLlvmIRCallback, linkedLlvmIRCallback, optimizedLlvmIRCallback, isaCallback
GREP_PATTERNS: GPUModuleToObjectOptions, initialLlvmIRCallback, linkedLlvmIRCallback, optimizedLlvmIRCallback, isaCallback
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM cluster dimension attributes added
OLD_API: No cluster dimension support in NVVM ops
NEW_API: getClusterDimAttrName, getClusterDimXName, getClusterDimYName, getClusterDimZName, getClusterMaxBlocksAttrName
GREP_PATTERNS: getClusterDimAttrName, getClusterDimXName, getClusterDimYName, getClusterDimZName, getClusterMaxBlocksAttrName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TilingInterface method signatures updated with fully qualified type names
OLD_API: ArrayRef<OpFoldResult>, SmallVector<OpFoldResult>, SmallVectorImpl<OpFoldResult>
NEW_API: ::mlir::ArrayRef<::mlir::OpFoldResult>, ::mlir::SmallVector<::mlir::OpFoldResult>, ::mlir::SmallVectorImpl<::mlir::OpFoldResult>
GREP_PATTERNS: TilingInterface, ArrayRef<OpFoldResult>, SmallVector<OpFoldResult>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect added getDefaultDialect static method
OLD_API: EmitC dialect without getDefaultDialect
NEW_API: static StringRef getDefaultDialect() in EmitC dialect
GREP_PATTERNS: EmitC, getDefaultDialect
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP workshare construct added as single region operation
OLD_API: OpenMP workshare without singleRegion constraint
NEW_API: OpenMP workshare with singleRegion = true
GREP_PATTERNS: omp.workshare, singleRegion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV Intel split barrier operation added
OLD_API: No split barrier support in SPIRV Intel extensions
NEW_API: SPIRV_IntelSplitBarrierOp for control and memory barrier separation
GREP_PATTERNS: SPIRV_IntelSplitBarrierOp, split_barrier
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU prefetch operation builder signature updated
OLD_API: XeGPU prefetch with implicit offset/shape/stride types
NEW_API: XeGPU prefetch with explicit llvm::ArrayRef<OpFoldResult> for offsets, shape, strides
GREP_PATTERNS: XeGPU, prefetch, OpFoldResult
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type system added containsNonGlobalTargetExtType checking
OLD_API: Type without containsNonGlobalTargetExtType method
NEW_API: Type::containsNonGlobalTargetExtType() and DerivedTypes with SCDB_ContainsNonGlobalTargetExtType flags
GREP_PATTERNS: containsNonGlobalTargetExtType, SCDB_ContainsNonGlobalTargetExtType, SCDB_NotContainsNonGlobalTargetExtType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ICmpInst predicate methods moved from InstrTypes to Instructions
OLD_API: ICmpInst::getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate in InstrTypes.h
NEW_API: ICmpInst::getFlippedSignednessPredicate in Instructions.h; getSignedPredicate and getUnsignedPredicate removed
GREP_PATTERNS: getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate, ICmpInst
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex TypeIdMap refactored with GUID keys
OLD_API: TypeIdMap with StringRef keys
NEW_API: TypeIdMap with GlobalValue::GUID keys; TypeIdSaver added for string management
GREP_PATTERNS: TypeIdMap, TypeIdSaver, GlobalValue::getGUID, TypeIdSummary
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex bitcode version incremented
OLD_API: BitcodeSummaryVersion = 11
NEW_API: BitcodeSummaryVersion = 12
GREP_PATTERNS: BitcodeSummaryVersion
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManager added isPassRegistered template method
OLD_API: PassManager without isPassRegistered
NEW_API: template <typename PassT> bool isPassRegistered() const
GREP_PATTERNS: isPassRegistered, PassManager
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake _GNU_SOURCE definition moved earlier in config-ix.cmake
OLD_API: _GNU_SOURCE defined after include checks
NEW_API: _GNU_SOURCE defined before include checks for proper POSIX function availability
GREP_PATTERNS: _GNU_SOURCE, _FILE_OFFSET_BITS, LLVM_USING_GLIBC, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: clang
SUMMARY: Multiple diagnostic, attribute, and builtin definitions updated
OLD_API: Various diagnostic IDs, attribute definitions, and builtin declarations
NEW_API: Updated diagnostic groups, attribute documentation, and builtin signatures
GREP_PATTERNS: DiagnosticCommonKinds.td, DiagnosticDriverKinds.td, Attr.td, Builtins.td
---

CATEGORY: breaking
COMPONENT: clang-tools-extra
SUMMARY: clangd Protocol and refactoring tweaks updated for call hierarchy
OLD_API: CallHierarchyItem and related protocol structures
NEW_API: Updated CallHierarchyItem with additional fields and DefineOutline tweaks
GREP_PATTERNS: CallHierarchyItem, DefineOutline, Protocol.h, XRefs.cpp
---

CATEGORY: breaking
COMPONENT: bolt
SUMMARY: BOLT eh-frame handling updated for section rewriting
OLD_API: EH frame section handling in BinarySection and BinaryEmitter
NEW_API: Updated EH frame rewrite logic in RewriteInstance
GREP_PATTERNS: eh-frame, BinarySection, BinaryEmitter, RewriteInstance
---