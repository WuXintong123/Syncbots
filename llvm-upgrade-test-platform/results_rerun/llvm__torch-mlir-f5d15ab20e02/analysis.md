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
- **[mlir]** Linalg transform pack operation parameter renamed from packPaddings to nofoldFlags
  - Old: `pack operation packPaddings parameter`
  - New: `pack operation nofoldFlags parameter`
  - Grep patterns: packPaddings, nofoldFlags
- **[mlir]** OpenMP dialect region argument accessors changed return type from Value to BlockArgument
  - Old: `getAllocMoldArg() returning Value`
  - New: `getAllocMoldArg() returning BlockArgument`
  - Grep patterns: getAllocMoldArg, getCopyMoldArg, getDeallocMoldArg, getInitializerMoldArg, getReductionLhsArg, getAtomicReductionLhsArg, getCleanupAllocArg
- **[mlir]** Dialect conversion materialization callback signature changed
  - Old: `materializeConversion(ArrayRef<MaterializationCallbackFn> materializations, OpBuilder &builder, Location loc, Type resultType, ValueRange inputs)`
  - New: `wrapTargetMaterialization with Type originalType parameter`
  - Grep patterns: materializeConversion, TargetMaterializationCallbackFn, wrapTargetMaterialization
- **[llvm]** Intrinsics API deprecated getDeclaration in favor of getOrInsertDeclaration
  - Old: `llvm::Intrinsic::getDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)`
  - New: `llvm::Intrinsic::getOrInsertDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)`
  - Grep patterns: getDeclaration, getOrInsertDeclaration, getDeclarationIfExists
- **[llvm]** OwningMemoryBlock constructor now uses std::move for MemoryBlock parameter
  - Old: `explicit OwningMemoryBlock(MemoryBlock M) : M(M) {}`
  - New: `explicit OwningMemoryBlock(MemoryBlock M) : M(std::move(M)) {}`
  - Grep patterns: OwningMemoryBlock
- **[llvm]** Attributes API added getParamRange method and changed typeIncompatible signature
  - Old: `AttributeMask typeIncompatible(Type *Ty, AttributeSafetyKind ASK = ASK_ALL)`
  - New: `AttributeMask typeIncompatible(Type *Ty, AttributeSet AS, AttributeSafetyKind ASK = ASK_ALL), std::optional<ConstantRange> getParamRange(unsigned ArgNo)`
  - Grep patterns: typeIncompatible, getParamRange
- **[cmake]** CMake CMP0114 policy setting removed
  - Old: `cmake_policy(SET CMP0114 OLD)`
  - New: `N/A (policy setting removed)`
  - Grep patterns: CMP0114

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
SUMMARY: Linalg transform pack operation parameter renamed from packPaddings to nofoldFlags
OLD_API: pack operation packPaddings parameter
NEW_API: pack operation nofoldFlags parameter
GREP_PATTERNS: packPaddings, nofoldFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect region argument accessors changed return type from Value to BlockArgument
OLD_API: getAllocMoldArg() returning Value
NEW_API: getAllocMoldArg() returning BlockArgument
GREP_PATTERNS: getAllocMoldArg, getCopyMoldArg, getDeallocMoldArg, getInitializerMoldArg, getReductionLhsArg, getAtomicReductionLhsArg, getCleanupAllocArg
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect intrinsic ops now require op_bundle_tags and op_bundle_sizes attributes
OLD_API: LLVM intrinsic ops without op_bundle attributes
NEW_API: LLVM intrinsic ops with OptionalAttr<ArrayAttr>:$op_bundle_tags
GREP_PATTERNS: op_bundle_tags, op_bundle_sizes, requiresOpBundles
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM store operation now supports dbg_exprs attribute for debug expressions
OLD_API: llvm.store without dbg_exprs
NEW_API: llvm.store with OptionalAttr<DIGlobalVariableExpressionArrayAttr>:$dbg_exprs
GREP_PATTERNS: dbg_exprs, DIGlobalVariableExpressionArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect conversion materialization callback signature changed
OLD_API: materializeConversion(ArrayRef<MaterializationCallbackFn> materializations, OpBuilder &builder, Location loc, Type resultType, ValueRange inputs)
NEW_API: wrapTargetMaterialization with Type originalType parameter
GREP_PATTERNS: materializeConversion, TargetMaterializationCallbackFn, wrapTargetMaterialization
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added populateUnsignedWhenEquivalentPatterns function
OLD_API: N/A
NEW_API: populateUnsignedWhenEquivalentPatterns(RewritePatternSet &patterns, DataFlowSolver &solver)
GREP_PATTERNS: populateUnsignedWhenEquivalentPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIRContext added getRegisteredOperationsByDialect method
OLD_API: N/A
NEW_API: getRegisteredOperationsByDialect(StringRef dialectName)
GREP_PATTERNS: getRegisteredOperationsByDialect
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: InferTypeOpInterface added reportFatalInferReturnTypesError function
OLD_API: N/A
NEW_API: reportFatalInferReturnTypesError(OperationState &state)
GREP_PATTERNS: reportFatalInferReturnTypesError
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StaticValueUtils added areAllConstantIntValue and areConstantIntValues functions
OLD_API: N/A
NEW_API: areAllConstantIntValue(ArrayRef<OpFoldResult> ofrs, int64_t value), areConstantIntValues(ArrayRef<OpFoldResult> ofrs, ArrayRef<int64_t> values)
GREP_PATTERNS: areAllConstantIntValue, areConstantIntValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP conversion interface registration function added
OLD_API: N/A
NEW_API: registerConvertOpenMPToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertOpenMPToLLVMInterface
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt constructor now validates 0-bit signed values
OLD_API: APInt(0, value, true) without validation
NEW_API: APInt(0, value, true) with assertion that value is 0 or -1
GREP_PATTERNS: APInt, 0-bit, signed
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics API deprecated getDeclaration in favor of getOrInsertDeclaration
OLD_API: llvm::Intrinsic::getDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)
NEW_API: llvm::Intrinsic::getOrInsertDeclaration(Module *M, ID id, ArrayRef<Type *> Tys)
GREP_PATTERNS: getDeclaration, getOrInsertDeclaration, getDeclarationIfExists
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics API added getDeclarationIfExists variants
OLD_API: N/A
NEW_API: getDeclarationIfExists(const Module *M, ID id), getDeclarationIfExists(Module *M, ID id, ArrayRef<Type *> Tys, FunctionType *FT)
GREP_PATTERNS: getDeclarationIfExists
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OwningMemoryBlock constructor now uses std::move for MemoryBlock parameter
OLD_API: explicit OwningMemoryBlock(MemoryBlock M) : M(M) {}
NEW_API: explicit OwningMemoryBlock(MemoryBlock M) : M(std::move(M)) {}
GREP_PATTERNS: OwningMemoryBlock
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Attributes API added getParamRange method and changed typeIncompatible signature
OLD_API: AttributeMask typeIncompatible(Type *Ty, AttributeSafetyKind ASK = ASK_ALL)
NEW_API: AttributeMask typeIncompatible(Type *Ty, AttributeSet AS, AttributeSafetyKind ASK = ASK_ALL), std::optional<ConstantRange> getParamRange(unsigned ArgNo)
GREP_PATTERNS: typeIncompatible, getParamRange
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Argument class added getAttributes method
OLD_API: N/A
NEW_API: AttributeSet getAttributes() const
GREP_PATTERNS: Argument::getAttributes
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstrTypes added getRetAttributes and getParamAttributes methods
OLD_API: N/A
NEW_API: AttributeSet getRetAttributes() const, AttributeSet getParamAttributes(unsigned ArgNo) const
GREP_PATTERNS: getRetAttributes, getParamAttributes
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instructions added SameSign flag and related methods
OLD_API: N/A
NEW_API: enum { SameSign = (1 << 0) }, setSameSign(bool B = true), hasSameSign()
GREP_PATTERNS: SameSign, setSameSign, hasSameSign
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instructions added setLoadStoreAlignment helper function
OLD_API: N/A
NEW_API: inline void setLoadStoreAlignment(Value *I, Align NewAlign)
GREP_PATTERNS: setLoadStoreAlignment
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConstrainedOps added atan2 constrained operation
OLD_API: N/A
NEW_API: DAG_FUNCTION(atan2, 2, 1, experimental_constrained_atan2, FATAN2)
GREP_PATTERNS: atan2, experimental_constrained_atan2
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls added atan2 library call definitions
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(ATAN2_F32, "atan2f"), HANDLE_LIBCALL(ATAN2_F64, "atan2"), HANDLE_LIBCALL(ATAN2_F80, "atan2l"), HANDLE_LIBCALL(ATAN2_F128, "atan2l"), HANDLE_LIBCALL(ATAN2_PPCF128, "atan2l")
GREP_PATTERNS: ATAN2_F32, ATAN2_F64, ATAN2_F80, ATAN2_F128, ATAN2_PPCF128
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch added m_OrdOrUnordFMax and m_OrdOrUnordFMin matchers
OLD_API: N/A
NEW_API: m_OrdOrUnordFMax(const LHS &L, const RHS &R), m_OrdOrUnordFMin(const LHS &L, const RHS &R)
GREP_PATTERNS: m_OrdOrUnordFMax, m_OrdOrUnordFMin
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras concat_iterator now has ReturnsByValue, reference_type, handle_type traits
OLD_API: concat_iterator without type traits
NEW_API: concat_iterator with static constexpr bool ReturnsByValue, using reference_type, using handle_type, getHelper<Index>()
GREP_PATTERNS: concat_iterator, ReturnsByValue, reference_type, handle_type, getHelper
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex added hasName method
OLD_API: N/A
NEW_API: bool hasName() const { return !haveGVs() || getValue(); }
GREP_PATTERNS: hasName
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake CMP0114 policy setting removed
OLD_API: cmake_policy(SET CMP0114 OLD)
NEW_API: N/A (policy setting removed)
GREP_PATTERNS: CMP0114
---