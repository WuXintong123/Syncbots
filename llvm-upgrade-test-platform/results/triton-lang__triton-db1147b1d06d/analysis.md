# LLVM Changelog Analysis
**From:** adba14acea99
**To:** 1cec5fffd8fd

## Breaking Changes

- **[mlir]** EquivalenceClasses refactored from std::set to DenseMap-based implementation
  - Old: `llvm::EquivalenceClasses<ElemTy, Compare>`
  - New: `llvm::EquivalenceClasses<ElemTy>`
  - Grep patterns: EquivalenceClasses, ECValueComparator
- **[mlir]** Vector dialect insert operation parameter renamed from source to valueToStore
  - Old: `vector.insert source parameter`
  - New: `vector.insert valueToStore parameter`
  - Grep patterns: getSource\(\), getSourceType\(\)
- **[mlir]** LLVM dialect vector type helper functions removed
  - Old: `getVectorElementType, getFixedVectorType, getScalableVectorType`
  - New: `Use VectorType methods directly or llvm::VectorType::get`
  - Grep patterns: getVectorElementType, getFixedVectorType, getScalableVectorType
- **[mlir]** Diagnostic verification handler now supports verification levels
  - Old: `SourceMgrDiagnosticVerifierHandler(srcMgr, ctx)`
  - New: `SourceMgrDiagnosticVerifierHandler(srcMgr, ctx, level)`
  - Grep patterns: SourceMgrDiagnosticVerifierHandler, verifyDiagnostics
- **[mlir]** Diagnostic handler process method signature changed to use LocationAttr
  - Old: `process(FileLineColLoc loc, StringRef msg, DiagnosticSeverity kind)`
  - New: `process(LocationAttr loc, StringRef msg, DiagnosticSeverity kind)`
  - Grep patterns: process\(FileLineColLoc, process\(LocationAttr
- **[mlir]** TOSA pass factory functions renamed with Pass suffix
  - Old: `createTosaLayerwiseConstantFoldPass, createTosaOptionalDecompositions`
  - New: `createTosaLayerwiseConstantFoldPass, createTosaOptionalDecompositionsPass`
  - Grep patterns: createTosaOptionalDecompositions, TosaOptionalDecompositions
- **[mlir]** Affine dialect normalizeMemRef parameter changed from pointer to value
  - Old: `normalizeMemRef(AllocLikeOp *op)`
  - New: `normalizeMemRef(AllocLikeOp op)`
  - Grep patterns: normalizeMemRef
- **[mlir]** X86Vector dialect refactored with interface generation
  - Old: `X86VectorConversions.inc generation via mlir_tablegen`
  - New: `X86VectorInterfaces.h.inc generation via add_mlir_interface`
  - Grep patterns: X86VectorConversions, add_public_tablegen_target, MLIRX86VectorConversionsIncGen
- **[mlir]** XeGPU dialect SGMapAttr renamed to LayoutAttr with parameter changes
  - Old: `XeGPU_SGMapAttr, getSGMapAttr, sg_map_a/b/c parameters`
  - New: `XeGPU_LayoutAttr, getLayoutAttr, a_layout/b_layout/c_layout parameters`
  - Grep patterns: SGMapAttr, getSGMapAttr, sg_map_a, sg_map_b, sg_map_c
- **[mlir]** XeGPU TensorDescAttr layout parameters changed from ArrayRef to DenseI32ArrayAttr
  - Old: `ArrayRefParameter<uint32_t> for wi_layout, wi_data`
  - New: `OptionalParameter<DenseI32ArrayAttr> for sg_layout, sg_data, inst_data, lane_layout, lane_data, order`
  - Grep patterns: wi_layout, wi_data, XeGPU_TensorDescAttr
- **[mlir]** ROCM ABI version default changed from 500 to 600
  - Old: `StringRefParameter default "500"`
  - New: `StringRefParameter default "600"`
  - Grep patterns: abi.*500, abiVersion.*500
- **[mlir]** OpenMP TargetRegionFlags type changed from llvm::omp to mlir::omp
  - Old: `llvm::omp::OMPTgtExecModeFlags`
  - New: `::mlir::omp::TargetRegionFlags`
  - Grep patterns: OMPTgtExecModeFlags, TargetRegionFlags
- **[mlir]** LLVM intrinsic ops refactored to use getIntrinsicOperands method
  - Old: `Direct operand access in intrinsic ops`
  - New: `SmallVector<Value> getIntrinsicOperands(RewriterBase&)`
  - Grep patterns: getIntrinsicOperands, AVX512_IntrOp, AVX_IntrOp
- **[mlir]** Builtin vector type element type constraint changed to use interface
  - Old: `Builtin_VectorTypeElementType : AnyTypeOf<[AnyInteger, Index, AnyFloat]>`
  - New: `Builtin_VectorTypeElementType : AnyTypeOf<[VectorElementTypeInterface]>`
  - Grep patterns: Builtin_VectorTypeElementType, VectorElementTypeInterface
- **[mlir]** DataLayout interfaces changed from DenseMap to MapVector for determinism
  - Old: `llvm::DenseMap<StringAttr, DataLayoutEntryInterface>`
  - New: `llvm::MapVector<StringAttr, DataLayoutEntryInterface>`
  - Grep patterns: DataLayoutEntryInterface, DenseMap.*StringAttr
- **[mlir]** Inlining utilities signature formatting changed
  - Old: `inlineRegion(interface, src, inlinePoint, mapper, shouldClone)`
  - New: `inlineRegion(interface, src, inlinePoint, mapper, shouldClone) with reformatted signature`
  - Grep patterns: inlineRegion, inlineCall
- **[mlir]** Pattern matching infrastructure refactored for split match and rewrite
  - Old: `detail::SplitMatchAndRewriteImpl, detail::ConversionSplitMatchAndRewriteImpl`
  - New: `Simplified pattern base classes with integrated match/rewrite`
  - Grep patterns: SplitMatchAndRewrite, ConversionSplitMatchAndRewrite
- **[mlir]** PatternMatch m_ImmConstant refactored with struct-based matchers
  - Old: `m_ImmConstant() returning match_combine_and, m_ImmConstant(Constant*&C)`
  - New: `immconstant_ty, match_immconstant_ty, bind_immconstant_ty structs`
  - Grep patterns: m_ImmConstant, immconstant_ty, match_immconstant_ty
- **[llvm]** Clang compiler warning for unnecessary virtual specifier removed
  - Old: `-Wno-unnecessary-virtual-specifier flag for Clang 21.0+`
  - New: `Flag removed from CMake configuration`
  - Grep patterns: Wno-unnecessary-virtual-specifier, CMAKE_CXX_COMPILER_VERSION
- **[llvm]** IR Instructions defaultDestUndefined renamed to defaultDestUnreachable
  - Old: `bool defaultDestUndefined() const`
  - New: `bool defaultDestUnreachable() const`
  - Grep patterns: defaultDestUndefined, defaultDestUnreachable
- **[llvm]** IR ModuleSummaryIndex hash function changed to use hash_value
  - Old: `static unsigned getHashValue(ValueInfo I) { return (uintptr_t)I.getRef(); }`
  - New: `static unsigned getHashValue(ValueInfo I) { return hash_value(I.getRef()); }`
  - Grep patterns: getHashValue.*ValueInfo, hash_value
- **[llvm]** IR IntrinsicsAMDGPU AMDGPURawPtrBufferLoadLDS formatting changed
  - Old: `class AMDGPURawPtrBufferLoadLDS : Intrinsic <`
  - New: `class AMDGPURawPtrBufferLoadLDS :`
  - Grep patterns: AMDGPURawPtrBufferLoadLDS
- **[llvm]** ADT DenseMap init method formatting changed
  - Old: `void init(unsigned InitNumEntries) with specific formatting`
  - New: `void init(unsigned InitNumEntries) with reformatted code`
  - Grep patterns: DenseMap.*init

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EquivalenceClasses refactored from std::set to DenseMap-based implementation
OLD_API: llvm::EquivalenceClasses<ElemTy, Compare>
NEW_API: llvm::EquivalenceClasses<ElemTy>
GREP_PATTERNS: EquivalenceClasses, ECValueComparator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect insert operation parameter renamed from source to valueToStore
OLD_API: vector.insert source parameter
NEW_API: vector.insert valueToStore parameter
GREP_PATTERNS: getSource\(\), getSourceType\(\)
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect vector type helper functions removed
OLD_API: getVectorElementType, getFixedVectorType, getScalableVectorType
NEW_API: Use VectorType methods directly or llvm::VectorType::get
GREP_PATTERNS: getVectorElementType, getFixedVectorType, getScalableVectorType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Diagnostic verification handler now supports verification levels
OLD_API: SourceMgrDiagnosticVerifierHandler(srcMgr, ctx)
NEW_API: SourceMgrDiagnosticVerifierHandler(srcMgr, ctx, level)
GREP_PATTERNS: SourceMgrDiagnosticVerifierHandler, verifyDiagnostics
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Diagnostic handler process method signature changed to use LocationAttr
OLD_API: process(FileLineColLoc loc, StringRef msg, DiagnosticSeverity kind)
NEW_API: process(LocationAttr loc, StringRef msg, DiagnosticSeverity kind)
GREP_PATTERNS: process\(FileLineColLoc, process\(LocationAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA pass factory functions renamed with Pass suffix
OLD_API: createTosaLayerwiseConstantFoldPass, createTosaOptionalDecompositions
NEW_API: createTosaLayerwiseConstantFoldPass, createTosaOptionalDecompositionsPass
GREP_PATTERNS: createTosaOptionalDecompositions, TosaOptionalDecompositions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect normalizeMemRef parameter changed from pointer to value
OLD_API: normalizeMemRef(AllocLikeOp *op)
NEW_API: normalizeMemRef(AllocLikeOp op)
GREP_PATTERNS: normalizeMemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect added computeProduct function
OLD_API: N/A
NEW_API: OpFoldResult computeProduct(Location loc, OpBuilder &builder, ArrayRef<OpFoldResult> terms)
GREP_PATTERNS: computeProduct
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect refactored with interface generation
OLD_API: X86VectorConversions.inc generation via mlir_tablegen
NEW_API: X86VectorInterfaces.h.inc generation via add_mlir_interface
GREP_PATTERNS: X86VectorConversions, add_public_tablegen_target, MLIRX86VectorConversionsIncGen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect SGMapAttr renamed to LayoutAttr with parameter changes
OLD_API: XeGPU_SGMapAttr, getSGMapAttr, sg_map_a/b/c parameters
NEW_API: XeGPU_LayoutAttr, getLayoutAttr, a_layout/b_layout/c_layout parameters
GREP_PATTERNS: SGMapAttr, getSGMapAttr, sg_map_a, sg_map_b, sg_map_c
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU TensorDescAttr layout parameters changed from ArrayRef to DenseI32ArrayAttr
OLD_API: ArrayRefParameter<uint32_t> for wi_layout, wi_data
NEW_API: OptionalParameter<DenseI32ArrayAttr> for sg_layout, sg_data, inst_data, lane_layout, lane_data, order
GREP_PATTERNS: wi_layout, wi_data, XeGPU_TensorDescAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCM ABI version default changed from 500 to 600
OLD_API: StringRefParameter default "500"
NEW_API: StringRefParameter default "600"
GREP_PATTERNS: abi.*500, abiVersion.*500
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP TargetRegionFlags type changed from llvm::omp to mlir::omp
OLD_API: llvm::omp::OMPTgtExecModeFlags
NEW_API: ::mlir::omp::TargetRegionFlags
GREP_PATTERNS: OMPTgtExecModeFlags, TargetRegionFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect added BlockAddressAttr and related operations
OLD_API: N/A
NEW_API: BlockAddressAttr, getFunction(SymbolTableCollection), getBlockTagOp()
GREP_PATTERNS: BlockAddressAttr, getFunction, getBlockTagOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect added dependent libraries attribute
OLD_API: N/A
NEW_API: getDependentLibrariesAttrName(), libs parameter in LLVMModuleAttr
GREP_PATTERNS: getDependentLibrariesAttrName, dependent_libraries
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic ops refactored to use getIntrinsicOperands method
OLD_API: Direct operand access in intrinsic ops
NEW_API: SmallVector<Value> getIntrinsicOperands(RewriterBase&)
GREP_PATTERNS: getIntrinsicOperands, AVX512_IntrOp, AVX_IntrOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect vote sync intrinsic ID retrieval added
OLD_API: N/A
NEW_API: getVoteSyncIntrinsicId($kind)
GREP_PATTERNS: getVoteSyncIntrinsicId
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect control flow ops documentation updated for merge semantics
OLD_API: N/A
NEW_API: spirv.mlir.merge op for yielding results
GREP_PATTERNS: spirv.mlir.merge, selection op
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV non-uniform ops extended with cluster operations
OLD_API: N/A
NEW_API: clustersize operation with cluster_size parameter
GREP_PATTERNS: clustersize, cluster_size, SPIRV_SignlessOrUnsignedInt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added gather_to_lds operation
OLD_API: N/A
NEW_API: AMDGPU_GatherToLDSOp with src/dst indices and transferType
GREP_PATTERNS: gather_to_lds, AMDGPU_GatherToLDSOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Builtin vector type element type constraint changed to use interface
OLD_API: Builtin_VectorTypeElementType : AnyTypeOf<[AnyInteger, Index, AnyFloat]>
NEW_API: Builtin_VectorTypeElementType : AnyTypeOf<[VectorElementTypeInterface]>
GREP_PATTERNS: Builtin_VectorTypeElementType, VectorElementTypeInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataLayout interfaces changed from DenseMap to MapVector for determinism
OLD_API: llvm::DenseMap<StringAttr, DataLayoutEntryInterface>
NEW_API: llvm::MapVector<StringAttr, DataLayoutEntryInterface>
GREP_PATTERNS: DataLayoutEntryInterface, DenseMap.*StringAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Inliner interface extended with clone callback support
OLD_API: InlinerInterface without clone callback
NEW_API: setCloneCallback(CloneCallbackTy), setCanHandleMultipleBlocks(bool)
GREP_PATTERNS: setCloneCallback, setCanHandleMultipleBlocks, CloneCallbackTy
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Inlining utilities signature formatting changed
OLD_API: inlineRegion(interface, src, inlinePoint, mapper, shouldClone)
NEW_API: inlineRegion(interface, src, inlinePoint, mapper, shouldClone) with reformatted signature
GREP_PATTERNS: inlineRegion, inlineCall
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pattern matching infrastructure refactored for split match and rewrite
OLD_API: detail::SplitMatchAndRewriteImpl, detail::ConversionSplitMatchAndRewriteImpl
NEW_API: Simplified pattern base classes with integrated match/rewrite
GREP_PATTERNS: SplitMatchAndRewrite, ConversionSplitMatchAndRewrite
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch m_ImmConstant refactored with struct-based matchers
OLD_API: m_ImmConstant() returning match_combine_and, m_ImmConstant(Constant*&C)
NEW_API: immconstant_ty, match_immconstant_ty, bind_immconstant_ty structs
GREP_PATTERNS: m_ImmConstant, immconstant_ty, match_immconstant_ty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Clang compiler warning for unnecessary virtual specifier removed
OLD_API: -Wno-unnecessary-virtual-specifier flag for Clang 21.0+
NEW_API: Flag removed from CMake configuration
GREP_PATTERNS: Wno-unnecessary-virtual-specifier, CMAKE_CXX_COMPILER_VERSION
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Instructions defaultDestUndefined renamed to defaultDestUnreachable
OLD_API: bool defaultDestUndefined() const
NEW_API: bool defaultDestUnreachable() const
GREP_PATTERNS: defaultDestUndefined, defaultDestUnreachable
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Attributes added getNoFPClass method
OLD_API: N/A
NEW_API: FPClassTest getNoFPClass() const
GREP_PATTERNS: getNoFPClass
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR CmpPredicate added dropSameSign method
OLD_API: N/A
NEW_API: CmpInst::Predicate dropSameSign() const
GREP_PATTERNS: dropSameSign
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR IRBuilder added CreateAggregateCast method
OLD_API: N/A
NEW_API: Value *CreateAggregateCast(Value *V, Type *DestTy)
GREP_PATTERNS: CreateAggregateCast
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR ModuleSummaryIndex hash function changed to use hash_value
OLD_API: static unsigned getHashValue(ValueInfo I) { return (uintptr_t)I.getRef(); }
NEW_API: static unsigned getHashValue(ValueInfo I) { return hash_value(I.getRef()); }
GREP_PATTERNS: getHashValue.*ValueInfo, hash_value
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR IntrinsicsAMDGPU AMDGPURawPtrBufferLoadLDS formatting changed
OLD_API: class AMDGPURawPtrBufferLoadLDS : Intrinsic <
NEW_API: class AMDGPURawPtrBufferLoadLDS :
GREP_PATTERNS: AMDGPURawPtrBufferLoadLDS
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT DenseMap init method formatting changed
OLD_API: void init(unsigned InitNumEntries) with specific formatting
NEW_API: void init(unsigned InitNumEntries) with reformatted code
GREP_PATTERNS: DenseMap.*init
---