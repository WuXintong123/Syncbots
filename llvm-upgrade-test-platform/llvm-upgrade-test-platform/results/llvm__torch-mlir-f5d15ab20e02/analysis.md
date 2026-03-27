# LLVM Changelog Analysis
**From:** c13f806f17ac
**To:** f0b3b6d15b2c

## Breaking Changes

- **[mlir]** Linalg padding API renamed from packPaddings to nofoldFlags
  - Old: `LinalgPaddingOptions::setPackPaddings`
  - New: `LinalgPaddingOptions::setNofoldFlags`
  - Grep patterns: packPaddings, setPackPaddings, nofoldFlags
- **[mlir]** Linalg hoisting API signature changed to add verifyNonZeroTrip parameter
  - Old: `hoistRedundantVectorTransfers(Operation *root)`
  - New: `hoistRedundantVectorTransfers(Operation *root, bool verifyNonZeroTrip = false)`
  - Grep patterns: hoistRedundantVectorTransfers
- **[mlir]** Linalg transform ops packPaddings parameter renamed to nofoldFlags
  - Old: `LinalgTransformOps packPaddings`
  - New: `LinalgTransformOps nofoldFlags`
  - Grep patterns: packPaddings, nofoldFlags
- **[mlir]** OpenMP ops region argument accessors changed from Value to BlockArgument
  - Old: `Value getInitializerMoldArg()`
  - New: `BlockArgument getInitializerMoldArg()`
  - Grep patterns: getInitializerMoldArg, getInitializerAllocArg, getReductionLhsArg, getReductionRhsArg, getAtomicReductionLhsArg, getAtomicReductionRhsArg, getCleanupAllocArg, getAllocMoldArg, getCopyMoldArg, getCopyPrivateArg, getDeallocMoldArg
- **[llvm]** Intrinsics::getDeclaration deprecated in favor of getOrInsertDeclaration
  - Old: `llvm::Intrinsic::getDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)`
  - New: `llvm::Intrinsic::getOrInsertDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)`
  - Grep patterns: Intrinsic::getDeclaration, getOrInsertDeclaration, getDeclarationIfExists
- **[llvm]** typeIncompatible function signature changed to include AttributeSet parameter
  - Old: `AttributeMask typeIncompatible(Type *Ty, AttributeSafetyKind ASK = ASK_ALL)`
  - New: `AttributeMask typeIncompatible(Type *Ty, AttributeSet AS, AttributeSafetyKind ASK = ASK_ALL)`
  - Grep patterns: typeIncompatible
- **[llvm]** OwningMemoryBlock constructor now uses std::move for MemoryBlock
  - Old: `explicit OwningMemoryBlock(MemoryBlock M) : M(M) {}`
  - New: `explicit OwningMemoryBlock(MemoryBlock M) : M(std::move(M)) {}`
  - Grep patterns: OwningMemoryBlock
- **[cmake]** CMake CMP0114 policy setting removed
  - Old: `cmake_policy(SET CMP0114 OLD)`
  - New: `Policy setting removed from CMakePolicy.cmake`
  - Grep patterns: CMP0114
- **[mlir]** Linalg structured ops documentation changed from inits to outs
  - Old: `inits(%init:tensor<16x64xf32>)`
  - New: `outs(%init:tensor<16x64xf32>)`
- **[mlir]** BuiltinAttributes APInt construction now uses APInt constructor with additional parameter
  - Old: `APInt apValue(intTy.getWidth(), value, intTy.isSignedInteger())`
  - New: `APInt apValue(intTy.getWidth(), value, intTy.isSignedInteger(), /*isSigned=*/true)`
  - Grep patterns: apValue

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg padding API renamed from packPaddings to nofoldFlags
OLD_API: LinalgPaddingOptions::setPackPaddings
NEW_API: LinalgPaddingOptions::setNofoldFlags
GREP_PATTERNS: packPaddings, setPackPaddings, nofoldFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg hoisting API signature changed to add verifyNonZeroTrip parameter
OLD_API: hoistRedundantVectorTransfers(Operation *root)
NEW_API: hoistRedundantVectorTransfers(Operation *root, bool verifyNonZeroTrip = false)
GREP_PATTERNS: hoistRedundantVectorTransfers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform ops packPaddings parameter renamed to nofoldFlags
OLD_API: LinalgTransformOps packPaddings
NEW_API: LinalgTransformOps nofoldFlags
GREP_PATTERNS: packPaddings, nofoldFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP ops region argument accessors changed from Value to BlockArgument
OLD_API: Value getInitializerMoldArg()
NEW_API: BlockArgument getInitializerMoldArg()
GREP_PATTERNS: getInitializerMoldArg, getInitializerAllocArg, getReductionLhsArg, getReductionRhsArg, getAtomicReductionLhsArg, getAtomicReductionRhsArg, getCleanupAllocArg, getAllocMoldArg, getCopyMoldArg, getCopyPrivateArg, getDeallocMoldArg
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect ops now support op_bundle_tags and op_bundle_sizes attributes
OLD_API: LLVM ops without op_bundle support
NEW_API: LLVM ops with OptionalAttr<ArrayAttr>:$op_bundle_tags
GREP_PATTERNS: op_bundle_tags, op_bundle_sizes, OpBundleSizesAttrName, OpBundleTagsAttrName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM store op now supports dbg_exprs attribute for debug expressions
OLD_API: llvm.store without dbg_exprs
NEW_API: llvm.store with OptionalAttr<DIGlobalVariableExpressionArrayAttr>:$dbg_exprs
GREP_PATTERNS: dbg_exprs, DIGlobalVariableExpressionArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added populateUnsignedWhenEquivalentPatterns function
OLD_API: No populateUnsignedWhenEquivalentPatterns
NEW_API: void populateUnsignedWhenEquivalentPatterns(RewritePatternSet &patterns, DataFlowSolver &solver)
GREP_PATTERNS: populateUnsignedWhenEquivalentPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIRContext added getRegisteredOperationsByDialect method
OLD_API: No getRegisteredOperationsByDialect
NEW_API: ArrayRef<RegisteredOperationName> getRegisteredOperationsByDialect(StringRef dialectName)
GREP_PATTERNS: getRegisteredOperationsByDialect
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: InferTypeOpInterface added reportFatalInferReturnTypesError function
OLD_API: No reportFatalInferReturnTypesError
NEW_API: void reportFatalInferReturnTypesError(OperationState &state)
GREP_PATTERNS: reportFatalInferReturnTypesError
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion API refactored with new TargetMaterializationCallbackFn and wrapTargetMaterialization
OLD_API: materializeConversion with MaterializationCallbackFn
NEW_API: wrapTargetMaterialization with TargetMaterializationCallbackFn
GREP_PATTERNS: TargetMaterializationCallbackFn, wrapTargetMaterialization, materializeConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StaticValueUtils added areAllConstantIntValue and areConstantIntValues functions
OLD_API: No areAllConstantIntValue or areConstantIntValues
NEW_API: bool areAllConstantIntValue(ArrayRef<OpFoldResult> ofrs, int64_t value); bool areConstantIntValues(ArrayRef<OpFoldResult> ofrs, ArrayRef<int64_t> values)
GREP_PATTERNS: areAllConstantIntValue, areConstantIntValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP ConvertOpenMPToLLVM interface registration added
OLD_API: No registerConvertOpenMPToLLVMInterface
NEW_API: void registerConvertOpenMPToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertOpenMPToLLVMInterface, ConvertOpenMPToLLVM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt constructor now validates 0-bit signed values
OLD_API: APInt(0, val, true) without validation
NEW_API: APInt(0, val, true) with check that val is 0 or -1
GREP_PATTERNS: APInt, 0-bit, signed value
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics::getDeclaration deprecated in favor of getOrInsertDeclaration
OLD_API: llvm::Intrinsic::getDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)
NEW_API: llvm::Intrinsic::getOrInsertDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)
GREP_PATTERNS: Intrinsic::getDeclaration, getOrInsertDeclaration, getDeclarationIfExists
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New atan2 constrained operation and runtime libcalls added
OLD_API: No atan2 constrained operation
NEW_API: experimental_constrained_atan2 in ConstrainedOps.def; ATAN2_F32, ATAN2_F64, ATAN2_F80, ATAN2_F128, ATAN2_PPCF128 in RuntimeLibcalls.def
GREP_PATTERNS: atan2, experimental_constrained_atan2, ATAN2_F32, ATAN2_F64
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch added m_OrdOrUnordFMax and m_OrdOrUnordFMin matchers
OLD_API: No m_OrdOrUnordFMax or m_OrdOrUnordFMin
NEW_API: m_OrdOrUnordFMax and m_OrdOrUnordFMin pattern matchers
GREP_PATTERNS: m_OrdOrUnordFMax, m_OrdOrUnordFMin
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Attributes API added getParamRange method
OLD_API: No getParamRange
NEW_API: std::optional<ConstantRange> getParamRange(unsigned ArgNo) const
GREP_PATTERNS: getParamRange
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: typeIncompatible function signature changed to include AttributeSet parameter
OLD_API: AttributeMask typeIncompatible(Type *Ty, AttributeSafetyKind ASK = ASK_ALL)
NEW_API: AttributeMask typeIncompatible(Type *Ty, AttributeSet AS, AttributeSafetyKind ASK = ASK_ALL)
GREP_PATTERNS: typeIncompatible
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstrTypes added getRetAttributes and getParamAttributes methods
OLD_API: No getRetAttributes or getParamAttributes
NEW_API: AttributeSet getRetAttributes() const; AttributeSet getParamAttributes(unsigned ArgNo) const
GREP_PATTERNS: getRetAttributes, getParamAttributes
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Argument class added getAttributes method
OLD_API: No getAttributes on Argument
NEW_API: AttributeSet getAttributes() const
GREP_PATTERNS: Argument::getAttributes
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instructions added SameSign flag and related methods
OLD_API: No SameSign flag on instructions
NEW_API: enum { SameSign = (1 << 0) }; void setSameSign(bool B = true); bool hasSameSign() const
GREP_PATTERNS: SameSign, setSameSign, hasSameSign
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instructions added setLoadStoreAlignment helper function
OLD_API: No setLoadStoreAlignment
NEW_API: inline void setLoadStoreAlignment(Value *I, Align NewAlign)
GREP_PATTERNS: setLoadStoreAlignment
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OwningMemoryBlock constructor now uses std::move for MemoryBlock
OLD_API: explicit OwningMemoryBlock(MemoryBlock M) : M(M) {}
NEW_API: explicit OwningMemoryBlock(MemoryBlock M) : M(std::move(M)) {}
GREP_PATTERNS: OwningMemoryBlock
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex added hasName method
OLD_API: No hasName method
NEW_API: bool hasName() const { return !haveGVs() || getValue(); }
GREP_PATTERNS: hasName
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras concat_iterator now has ReturnsByValue, reference_type, handle_type and getHelper methods
OLD_API: concat_iterator without these members
NEW_API: static constexpr bool ReturnsByValue; using reference_type; using handle_type; template <size_t Index> handle_type getHelper() const
GREP_PATTERNS: concat_iterator, ReturnsByValue, reference_type, handle_type, getHelper
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake CMP0114 policy setting removed
OLD_API: cmake_policy(SET CMP0114 OLD)
NEW_API: Policy setting removed from CMakePolicy.cmake
GREP_PATTERNS: CMP0114
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops documentation changed from inits to outs
OLD_API: inits(%init:tensor<16x64xf32>)
NEW_API: outs(%init:tensor<16x64xf32>)
GREP_PATTERNS: inits, outs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSME intrinsic ops now require requiresOpBundles parameter
OLD_API: ArmSME_IntrOp without requiresOpBundles
NEW_API: ArmSME_IntrOp with /*bit requiresOpBundles=*/0
GREP_PATTERNS: requiresOpBundles, ArmSME_IntrOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AsmState added HeapAsmResourceBlob friend class declaration
OLD_API: No HeapAsmResourceBlob in AsmState
NEW_API: class HeapAsmResourceBlob; friend class HeapAsmResourceBlob
GREP_PATTERNS: HeapAsmResourceBlob
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributes APInt construction now uses APInt constructor with additional parameter
OLD_API: APInt apValue(intTy.getWidth(), value, intTy.isSignedInteger())
NEW_API: APInt apValue(intTy.getWidth(), value, intTy.isSignedInteger(), /*isSigned=*/true)
GREP_PATTERNS: APInt, apValue
---