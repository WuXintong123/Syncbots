# LLVM Changelog Analysis
**From:** 7bfdaa51f155
**To:** bb1f220d534b

## Breaking Changes

- **[mlir]** ProgramPoint constructor signature changed to initialize all members
  - Old: `ProgramPoint(const ProgramPoint &point) { this->point = point.getPoint(); }`
  - New: `ProgramPoint(const ProgramPoint &point) : block(point.getBlock()), point(point.getPoint()), op(point.getOperation()) {}`
  - Grep patterns: ProgramPoint, getBlock, getOperation
- **[mlir]** IntegerRelation::iterVarKind now const-qualified
  - Old: `auto iterVarKind(VarKind kind)`
  - New: `auto iterVarKind(VarKind kind) const`
  - Grep patterns: iterVarKind, IntegerRelation
- **[mlir]** AMDGPU dialect conversion API reorganized with common type conversions
  - Old: `populateAMDGPUMemorySpaceAttributeConversions`
  - New: `populateCommonGPUTypeAndAttributeConversions, populateAMDGPUTypeAndAttributeConversions`
  - Grep patterns: populateAMDGPUMemorySpaceAttributeConversions, populateCommonGPUTypeAndAttributeConversions, populateAMDGPUTypeAndAttributeConversions
- **[mlir]** ArithToAPFloat header directory renamed to ArithAndMathToAPFloat
  - Old: `mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h`
  - New: `mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h`
  - Grep patterns: ArithToAPFloat, ArithAndMathToAPFloat
- **[mlir]** LLVMCommon pattern utilities reorganized for floating point type checking
  - Old: `isUnsupportedFloatingPointType in VectorPattern.h`
  - New: `isUnsupportedFloatingPointType and opHasUnsupportedFloatingPointTypes in Pattern.h`
  - Grep patterns: isUnsupportedFloatingPointType, opHasUnsupportedFloatingPointTypes, VectorPattern, Pattern
- **[mlir]** NVVM intrinsic ops refactored with base classes and helper methods
  - Old: `Individual NVVM ops with inline getIntrinsicIDAndArgs implementations`
  - New: `NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp base classes`
  - Grep patterns: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, getIntrinsicIDAndArgs
- **[mlir]** MemRef utilities change return type from LogicalResult to void
  - Old: `LogicalResult resolveSourceIndicesExpandShape(...), LogicalResult resolveSourceIndicesCollapseShape(...)`
  - New: `void resolveSourceIndicesExpandShape(...), void resolveSourceIndicesCollapseShape(...)`
  - Grep patterns: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape, MemRefUtils
- **[mlir]** SPIRV types use mlir::cast instead of llvm::cast
  - Old: `llvm::cast<ShapedType>(*this)`
  - New: `cast<ShapedType>(*this)`
  - Grep patterns: llvm::cast, cast<ShapedType>, SPIRVTypes
- **[mlir]** Tensor ops reassociation parameter changed from SmallVector to ArrayRef
  - Old: `SmallVector<ReassociationIndices> reassociation`
  - New: `ArrayRef<ReassociationIndices> reassociation`
  - Grep patterns: ReassociationIndices, reassociation, TensorOps
- **[mlir]** Vector ops remove deprecated getVector accessors
  - Old: `[[deprecated("Use getSource instead!")]] ::mlir::Value getVector()`
  - New: `(removed, use getSource instead)`
  - Grep patterns: getVector, getSource, VectorOps
- **[mlir]** XeGPU utilities refactored with temporary layout support
  - Old: `getLayoutName, getDistributeLayoutAttrOfType, setDistributeLayoutAttrs`
  - New: `getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts, recoverTemporaryLayoutsDeprecated`
  - Grep patterns: getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts, XeGPUUtils
- **[llvm]** Bitset operator< formatting changed
  - Old: `bool operator < (const Bitset &Other) const`
  - New: `bool operator<(const Bitset &Other) const`
  - Grep patterns: operator<, Bitset
- **[llvm]** FoldingSetBase class visibility changed
  - Old: `class FoldingSetBase (private)`
  - New: `class FoldingSetBase (public)`
  - Grep patterns: FoldingSetBase, FoldingSet
- **[llvm]** ScopeExit make_scope_exit deprecated in favor of direct constructor
  - Old: `make_scope_exit(Callable &&F)`
  - New: `[[deprecated]] make_scope_exit(Callable &&F), prefer scope_exit constructor`
  - Grep patterns: make_scope_exit, scope_exit, ScopeExit
- **[llvm]** StringExtras removes StrInStrNoCase declaration
  - Old: `LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)`
  - New: `(removed)`
  - Grep patterns: StrInStrNoCase, StringExtras
- **[llvm]** Constants operator new/delete changed to use global operators
  - Old: `void *operator new(size_t S) { return User::operator new(S, AllocMarker); }`
  - New: `void *operator new(size_t S) { return ::operator new(S); }`
  - Grep patterns: operator new, operator delete, Constants, AllocMarker
- **[llvm]** ConstantInt::get adds ImplicitTrunc parameter
  - Old: `static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false)`
  - New: `static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false, bool ImplicitTrunc = true)`
  - Grep patterns: ConstantInt::get, ImplicitTrunc, Constants
- **[llvm]** ConstantInt::getSigned adds ImplicitTrunc parameter
  - Old: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V), static Constant *getSigned(Type *Ty, int64_t V)`
  - New: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = true), static Constant *getSigned(Type *Ty, int64_t V, bool ImplicitTrunc = true)`
  - Grep patterns: getSigned, ImplicitTrunc, ConstantInt
- **[llvm]** SwitchInst getNumCases and getNumSuccessors formulas changed
  - Old: `unsigned getNumCases() const { ... }, unsigned getNumSuccessors() const { return getNumOperands()/2; }`
  - New: `unsigned getNumCases() const { return getNumOperands() - 2; }, unsigned getNumSuccessors() const { return getNumOperands() - 1; }`
  - Grep patterns: getNumCases, getNumSuccessors, SwitchInst
- **[llvm]** AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
  - Old: `def int_amdgcn_class : DefaultAttrsIntrinsic<...>`
  - New: `def int_amdgcn_class : PureIntrinsic<...>`
  - Grep patterns: PureIntrinsic, DefaultAttrsIntrinsic, int_amdgcn, IntrinsicsAMDGPU
- **[llvm]** Hexagon intrinsics moved to separate Dep file
  - Old: `Hexagon intrinsic classes in IntrinsicsHexagon.td`
  - New: `Hexagon intrinsic classes moved to IntrinsicsHexagonDep.td`
  - Grep patterns: Hexagon_custom_v16i32v64i1, Hexagon_widenvec, IntrinsicsHexagon, IntrinsicsHexagonDep
- **[llvm]** NVVM PureIntrinsic renamed to NVVMPureIntrinsic
  - Old: `class PureIntrinsic<list<LLVMType> ret_types, ...>`
  - New: `class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>`
  - Grep patterns: NVVMPureIntrinsic, PureIntrinsic, IntrinsicsNVVM
- **[llvm]** NVVM PTXReadSRegIntrinsicNB_r32 adds name parameter
  - Old: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>`
  - New: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">`
  - Grep patterns: PTXReadSRegIntrinsicNB_r32, IntrinsicsNVVM

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionBranchOpInterface API expanded with new methods for successor operand mapping
OLD_API: RegionBranchOpInterface (without getSuccessorOperands and getSuccessorOperandInputMapping)
NEW_API: RegionBranchOpInterface with getSuccessorOperands and getSuccessorOperandInputMapping methods
GREP_PATTERNS: getSuccessorOperands, getSuccessorOperandInputMapping, RegionBranchOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ProgramPoint constructor signature changed to initialize all members
OLD_API: ProgramPoint(const ProgramPoint &point) { this->point = point.getPoint(); }
NEW_API: ProgramPoint(const ProgramPoint &point) : block(point.getBlock()), point(point.getPoint()), op(point.getOperation()) {}
GREP_PATTERNS: ProgramPoint, getBlock, getOperation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis adds visitNonControlFlowArguments virtual method
OLD_API: SparseAnalysis (without visitNonControlFlowArguments)
NEW_API: SparseAnalysis with virtual visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments)
GREP_PATTERNS: visitNonControlFlowArguments, SparseAnalysis, LivenessAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LivenessAnalysis implements new visitNonControlFlowArguments method
OLD_API: LivenessAnalysis (without visitNonControlFlowArguments override)
NEW_API: LivenessAnalysis with visitNonControlFlowArguments override
GREP_PATTERNS: visitNonControlFlowArguments, LivenessAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation::iterVarKind now const-qualified
OLD_API: auto iterVarKind(VarKind kind)
NEW_API: auto iterVarKind(VarKind kind) const
GREP_PATTERNS: iterVarKind, IntegerRelation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect conversion API reorganized with common type conversions
OLD_API: populateAMDGPUMemorySpaceAttributeConversions
NEW_API: populateCommonGPUTypeAndAttributeConversions, populateAMDGPUTypeAndAttributeConversions
GREP_PATTERNS: populateAMDGPUMemorySpaceAttributeConversions, populateCommonGPUTypeAndAttributeConversions, populateAMDGPUTypeAndAttributeConversions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAPFloat header directory renamed to ArithAndMathToAPFloat
OLD_API: mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h
NEW_API: mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h
GREP_PATTERNS: ArithToAPFloat, ArithAndMathToAPFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MathToAPFloat conversion pass header added
OLD_API: (no MathToAPFloat.h)
NEW_API: mlir/Conversion/ArithAndMathToAPFloat/MathToAPFloat.h
GREP_PATTERNS: MathToAPFloat, ArithAndMathToAPFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon pattern utilities reorganized for floating point type checking
OLD_API: isUnsupportedFloatingPointType in VectorPattern.h
NEW_API: isUnsupportedFloatingPointType and opHasUnsupportedFloatingPointTypes in Pattern.h
GREP_PATTERNS: isUnsupportedFloatingPointType, opHasUnsupportedFloatingPointTypes, VectorPattern, Pattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPUToNVVM conversion adds common GPU type conversions
OLD_API: NVGPUToNVVM.h (without populateCommonGPUTypeAndAttributeConversions)
NEW_API: NVGPUToNVVM.h with populateCommonGPUTypeAndAttributeConversions and TypeConverter forward declaration
GREP_PATTERNS: populateCommonGPUTypeAndAttributeConversions, NVGPUToNVVM, TypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect adds FoldMemRefAliasOps pass
OLD_API: (no populateAffineFoldMemRefAliasOpPatterns)
NEW_API: populateAffineFoldMemRefAliasOpPatterns in Affine/Passes.h
GREP_PATTERNS: populateAffineFoldMemRefAliasOpPatterns, AffineFoldMemRefAliasOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization pipeline adds buildBufferDeallocationPipeline function
OLD_API: (no buildBufferDeallocationPipeline)
NEW_API: buildBufferDeallocationPipeline in Bufferization/Pipelines/Passes.h
GREP_PATTERNS: buildBufferDeallocationPipeline, BufferDeallocationPipeline
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect utilities add createFnDecl and lookupOrCreateFnDecl functions
OLD_API: (no createFnDecl or lookupOrCreateFnDecl)
NEW_API: createFnDecl and lookupOrCreateFnDecl in Func/Utils/Utils.h
GREP_PATTERNS: createFnDecl, lookupOrCreateFnDecl, FuncOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsic ops refactored with base classes and helper methods
OLD_API: Individual NVVM ops with inline getIntrinsicIDAndArgs implementations
NEW_API: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp base classes
GREP_PATTERNS: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, getIntrinsicIDAndArgs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM MMA block scale operations added with new intrinsic support
OLD_API: (no MmaBlockScaleOp or MmaSpBlockScaleOp)
NEW_API: MmaBlockScaleOp and MmaSpBlockScaleOp with block scale intrinsic support
GREP_PATTERNS: MmaBlockScaleOp, MmaSpBlockScaleOp, MMA_BLOCK_SCALE, getIntrinsicID
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds getAccessedOperands method to memory ops
OLD_API: ROCDL memory ops without getAccessedOperands
NEW_API: ROCDL memory ops with SmallVector<Value> getAccessedOperands() method
GREP_PATTERNS: getAccessedOperands, ROCDL, rocdl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect adds UseDefaultVisibilityPass
OLD_API: (no UseDefaultVisibilityPass)
NEW_API: LLVM::UseDefaultVisibilityPass in Dialect/LLVMIR/Transforms/UseDefaultVisibilityPass.h
GREP_PATTERNS: UseDefaultVisibilityPass, LLVMUSEDEFAULTVISIBILITYPASS
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transforms add CollapseFnTy and ExpandFnTy function types for unit dim folding
OLD_API: populateFoldUnitExtentDimsCanonicalizationPatterns (without custom collapse/expand functions)
NEW_API: populateFoldUnitExtentDimsCanonicalizationPatterns with CollapseFnTy and ExpandFnTy callbacks
GREP_PATTERNS: CollapseFnTy, ExpandFnTy, collapseValue, expandValue, populateFoldUnitExtentDimsCanonicalizationPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef utilities change return type from LogicalResult to void
OLD_API: LogicalResult resolveSourceIndicesExpandShape(...), LogicalResult resolveSourceIndicesCollapseShape(...)
NEW_API: void resolveSourceIndicesExpandShape(...), void resolveSourceIndicesCollapseShape(...)
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape, MemRefUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC support infrastructure adds remark emission and value use validation
OLD_API: OpenACCSupport (without emitRemark and isValidValueUse)
NEW_API: OpenACCSupport with emitRemark and isValidValueUse virtual methods
GREP_PATTERNS: emitRemark, isValidValueUse, OpenACCSupport, InFlightRemark
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC utilities add loop conversion and tiling functions
OLD_API: (no convertACCLoopToSCFFor, convertACCLoopToSCFParallel, etc.)
NEW_API: convertACCLoopToSCFFor, convertACCLoopToSCFParallel, convertUnstructuredACCLoopToSCFExecuteRegion in OpenACCUtilsLoop.h
GREP_PATTERNS: convertACCLoopToSCFFor, convertACCLoopToSCFParallel, convertUnstructuredACCLoopToSCFExecuteRegion, OpenACCUtilsLoop
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC utilities add loop uncollapse and tiling functions
OLD_API: (no uncollapseLoops or tileACCLoops)
NEW_API: uncollapseLoops and tileACCLoops in OpenACCUtilsTiling.h
GREP_PATTERNS: uncollapseLoops, tileACCLoops, OpenACCUtilsTiling
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC specialization patterns added for device-specific lowering
OLD_API: (no ACCSpecializePatterns.h)
NEW_API: ACCOpReplaceWithVarConversion, ACCOpEraseConversion, ACCRegionUnwrapConversion, ACCDeclareEnterOpConversion in ACCSpecializePatterns.h
GREP_PATTERNS: ACCSpecializePatterns, ACCOpReplaceWithVarConversion, ACCOpEraseConversion, ACCRegionUnwrapConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC transforms add specialization, orphan-to-host, and host fallback patterns
OLD_API: (no populateACCSpecializeForDevicePatterns, populateACCOrphanToHostPatterns, populateACCHostFallbackPatterns)
NEW_API: populateACCSpecializeForDevicePatterns, populateACCOrphanToHostPatterns, populateACCHostFallbackPatterns in Transforms/Passes.h
GREP_PATTERNS: populateACCSpecializeForDevicePatterns, populateACCOrphanToHostPatterns, populateACCHostFallbackPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV types use mlir::cast instead of llvm::cast
OLD_API: llvm::cast<ShapedType>(*this)
NEW_API: cast<ShapedType>(*this)
GREP_PATTERNS: llvm::cast, cast<ShapedType>, SPIRVTypes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor ops reassociation parameter changed from SmallVector to ArrayRef
OLD_API: SmallVector<ReassociationIndices> reassociation
NEW_API: ArrayRef<ReassociationIndices> reassociation
GREP_PATTERNS: ReassociationIndices, reassociation, TensorOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA adds NarrowF64ToF32 pass for narrowing double precision operations
OLD_API: (no TosaNarrowF64ToF32Pass)
NEW_API: TosaNarrowF64ToF32Pass in Tosa/Transforms/Passes.td
GREP_PATTERNS: TosaNarrowF64ToF32Pass, tosa-narrow-f64-to-f32
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect utilities add isZeroFloat and isZeroIntegerOrFloat helpers
OLD_API: (no isZeroFloat or isZeroIntegerOrFloat)
NEW_API: isZeroFloat and isZeroIntegerOrFloat in StaticValueUtils.h
GREP_PATTERNS: isZeroFloat, isZeroIntegerOrFloat, StaticValueUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector ops remove deprecated getVector accessors
OLD_API: [[deprecated("Use getSource instead!")]] ::mlir::Value getVector()
NEW_API: (removed, use getSource instead)
GREP_PATTERNS: getVector, getSource, VectorOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector transforms add BF16 to FMA and vector producer sink patterns
OLD_API: (no populateVectorContractBF16ToFMAPatterns or populateSinkVectorProducerOpsPatterns)
NEW_API: populateVectorContractBF16ToFMAPatterns and populateSinkVectorProducerOpsPatterns in X86Vector/Transforms.h
GREP_PATTERNS: populateVectorContractBF16ToFMAPatterns, populateSinkVectorProducerOpsPatterns, X86VectorTransforms
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector utilities add VNNI layout checking
OLD_API: (no isInVnniLayout)
NEW_API: isInVnniLayout in X86Vector/Utils/X86VectorUtils.h
GREP_PATTERNS: isInVnniLayout, X86VectorUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect adds op interface generation infrastructure
OLD_API: (no XeGPUOpInterface.h.inc generation)
NEW_API: XeGPUOpInterface.h.inc and XeGPUOpInterface.cpp.inc generated from XeGPUAttrs.td
GREP_PATTERNS: XeGPUOpInterface, mlir_tablegen, gen-op-interface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU attributes add layout manipulation methods
OLD_API: DistributeLayoutAttr (without setUnitDimData, setUnitDimLayout, isEqualTo)
NEW_API: DistributeLayoutAttr with setUnitDimData, setUnitDimLayout, isEqualTo methods
GREP_PATTERNS: setUnitDimData, setUnitDimLayout, isEqualTo, DistributeLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU ops add anchor layout accessors
OLD_API: XeGPU ops without getAnchorLayout and setAnchorLayout
NEW_API: XeGPU ops with getAnchorLayout and setAnchorLayout methods
GREP_PATTERNS: getAnchorLayout, setAnchorLayout, XeGPUOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU types add integer and float type constraints
OLD_API: (no XeGPU_IntType or XeGPU_FloatType constraints)
NEW_API: XeGPU_IntType and XeGPU_FloatType type constraints in XeGPUTypes.td
GREP_PATTERNS: XeGPU_IntType, XeGPU_FloatType, XeGPUTypes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU utilities refactored with temporary layout support
OLD_API: getLayoutName, getDistributeLayoutAttrOfType, setDistributeLayoutAttrs
NEW_API: getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts, recoverTemporaryLayoutsDeprecated
GREP_PATTERNS: getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts, XeGPUUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Block adds computeBlockNumber method
OLD_API: (no computeBlockNumber)
NEW_API: unsigned computeBlockNumber() in Block.h
GREP_PATTERNS: computeBlockNumber, Block
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR adds SymbolInterfacesAttrInterface generation
OLD_API: (no SymbolInterfacesAttrInterface.h.inc)
NEW_API: SymbolInterfacesAttrInterface.h.inc and SymbolInterfacesAttrInterface.cpp.inc generated from SymbolInterfaces.td
GREP_PATTERNS: SymbolInterfacesAttrInterface, SymbolInterfaces, gen-attr-interface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CommonTypeConstraints adds vector length predicates and constraints
OLD_API: (no IsVectorOfMinLengthPred, IsVectorOfMaxLengthPred, VectorOfMinLength, VectorOfMaxLength, VectorOfMinMaxLengthAndType)
NEW_API: IsVectorOfMinLengthPred, IsVectorOfMaxLengthPred, VectorOfMinLength, VectorOfMaxLength, VectorOfMinMaxLengthAndType in CommonTypeConstraints.td
GREP_PATTERNS: IsVectorOfMinLengthPred, IsVectorOfMaxLengthPred, VectorOfMinLength, VectorOfMaxLength, VectorOfMinMaxLengthAndType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EnumAttr adds DefaultValuedEnumAttr class
OLD_API: (no DefaultValuedEnumAttr)
NEW_API: DefaultValuedEnumAttr in EnumAttr.td
GREP_PATTERNS: DefaultValuedEnumAttr, EnumAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch adds eraseOpResults convenience helper
OLD_API: (no eraseOpResults)
NEW_API: Operation *eraseOpResults(Operation *op, const BitVector &eraseIndices) in PatternMatch.h
GREP_PATTERNS: eraseOpResults, PatternMatch
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolInterfaces adds verifySymbolUses interface method
OLD_API: SymbolInterfaces (without verifySymbolUses)
NEW_API: SymbolInterfaces with verifySymbolUses method in SymbolInterfaces.td
GREP_PATTERNS: verifySymbolUses, SymbolInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SymbolTable includes SymbolInterfacesAttrInterface header
OLD_API: SymbolTable.h (without SymbolInterfacesAttrInterface.h.inc)
NEW_API: SymbolTable.h includes SymbolInterfacesAttrInterface.h.inc
GREP_PATTERNS: SymbolInterfacesAttrInterface, SymbolTable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces adds RegionBranchSuccessorMapping type alias
OLD_API: (no RegionBranchSuccessorMapping)
NEW_API: using RegionBranchSuccessorMapping = DenseMap<OpOperand *, SmallVector<Value>> in ControlFlowInterfaces.h
GREP_PATTERNS: RegionBranchSuccessorMapping, ControlFlowInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces adds getSuccessorOperands and getSuccessorOperandInputMapping methods
OLD_API: ControlFlowInterfaces (without getSuccessorOperands and getSuccessorOperandInputMapping)
NEW_API: ControlFlowInterfaces with getSuccessorOperands and getSuccessorOperandInputMapping in ControlFlowInterfaces.td
GREP_PATTERNS: getSuccessorOperands, getSuccessorOperandInputMapping, ControlFlowInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pass adds PassInstrumentation friend class declaration
OLD_API: Pass (without PassInstrumentation friend)
NEW_API: Pass with friend class PassInstrumentation in Pass.h
GREP_PATTERNS: PassInstrumentation, friend class, Pass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PassInstrumentation adds signalPassFailure method
OLD_API: (no signalPassFailure)
NEW_API: void signalPassFailure(Pass *pass) in PassInstrumentation.h
GREP_PATTERNS: signalPassFailure, PassInstrumentation
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitVector adds subsetOf method
OLD_API: (no subsetOf)
NEW_API: bool subsetOf(const BitVector &RHS) const in BitVector.h
GREP_PATTERNS: subsetOf, BitVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Bitset operator< formatting changed
OLD_API: bool operator < (const Bitset &Other) const
NEW_API: bool operator<(const Bitset &Other) const
GREP_PATTERNS: operator<, Bitset
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FoldingSetBase class visibility changed
OLD_API: class FoldingSetBase (private)
NEW_API: class FoldingSetBase (public)
GREP_PATTERNS: FoldingSetBase, FoldingSet
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras adds reverse_conditionally, search, and adjacent_find range algorithms
OLD_API: (no reverse_conditionally, search, adjacent_find)
NEW_API: reverse_conditionally, search, adjacent_find in STLExtras.h
GREP_PATTERNS: reverse_conditionally, search, adjacent_find, STLExtras
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopeExit make_scope_exit deprecated in favor of direct constructor
OLD_API: make_scope_exit(Callable &&F)
NEW_API: [[deprecated]] make_scope_exit(Callable &&F), prefer scope_exit constructor
GREP_PATTERNS: make_scope_exit, scope_exit, ScopeExit
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallBitVector adds subsetOf method
OLD_API: (no subsetOf)
NEW_API: bool subsetOf(const SmallBitVector &RHS) const in SmallBitVector.h
GREP_PATTERNS: subsetOf, SmallBitVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringExtras removes StrInStrNoCase declaration
OLD_API: LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)
NEW_API: (removed)
GREP_PATTERNS: StrInStrNoCase, StringExtras
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef adds consume_front method
OLD_API: (no consume_front)
NEW_API: bool consume_front(char Prefix) in StringRef.h
GREP_PATTERNS: consume_front, StringRef
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TypeSwitch adds LogicalResult support in Default method
OLD_API: TypeSwitch::Default (without LogicalResult support)
NEW_API: TypeSwitch::Default with std::enable_if_t for LogicalResult in TypeSwitch.h
GREP_PATTERNS: TypeSwitch, Default, LogicalResult
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: iterator adds random access template parameter
OLD_API: (no template parameter for random access)
NEW_API: template <bool Enabled = BaseT::IsRandomAccess, ...> in iterator.h
GREP_PATTERNS: IsRandomAccess, iterator
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constants operator new/delete changed to use global operators
OLD_API: void *operator new(size_t S) { return User::operator new(S, AllocMarker); }
NEW_API: void *operator new(size_t S) { return ::operator new(S); }
GREP_PATTERNS: operator new, operator delete, Constants, AllocMarker
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConstantInt::get adds ImplicitTrunc parameter
OLD_API: static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false)
NEW_API: static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false, bool ImplicitTrunc = true)
GREP_PATTERNS: ConstantInt::get, ImplicitTrunc, Constants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConstantInt::getSigned adds ImplicitTrunc parameter
OLD_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V), static Constant *getSigned(Type *Ty, int64_t V)
NEW_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = true), static Constant *getSigned(Type *Ty, int64_t V, bool ImplicitTrunc = true)
GREP_PATTERNS: getSigned, ImplicitTrunc, ConstantInt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout adds address space naming support
OLD_API: DataLayout (without address space names)
NEW_API: DataLayout with getAddressSpaceName, getNamedAddressSpace, and AddrSpaceName parameters
GREP_PATTERNS: getAddressSpaceName, getNamedAddressSpace, AddrSpaceName, DataLayout
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder adds CreateSelectFMFWithUnknownProfile method
OLD_API: (no CreateSelectFMFWithUnknownProfile)
NEW_API: Value *CreateSelectFMFWithUnknownProfile(Value *C, Value *True, Value *False, StringRef PassName, ...) in IRBuilder.h
GREP_PATTERNS: CreateSelectFMFWithUnknownProfile, IRBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction adds isCommutableOperand method
OLD_API: (no isCommutableOperand)
NEW_API: bool isCommutableOperand(unsigned Op) const in Instruction.h
GREP_PATTERNS: isCommutableOperand, Instruction
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SwitchInst getNumCases and getNumSuccessors formulas changed
OLD_API: unsigned getNumCases() const { ... }, unsigned getNumSuccessors() const { return getNumOperands()/2; }
NEW_API: unsigned getNumCases() const { return getNumOperands() - 2; }, unsigned getNumSuccessors() const { return getNumOperands() - 1; }
GREP_PATTERNS: getNumCases, getNumSuccessors, SwitchInst
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst adds isCommutableOperand method
OLD_API: (no isCommutableOperand)
NEW_API: bool isCommutableOperand(unsigned Op) const with NumCommutativeOps = 2 in IntrinsicInst.h
GREP_PATTERNS: isCommutableOperand, IntrinsicInst, NumCommutativeOps
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics adds PureIntrinsic class
OLD_API: (no PureIntrinsic)
NEW_API: class PureIntrinsic<list<LLVMType> ret_types, ...> in Intrinsics.td
GREP_PATTERNS: PureIntrinsic, Intrinsics
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
OLD_API: def int_amdgcn_class : DefaultAttrsIntrinsic<...>
NEW_API: def int_amdgcn_class : PureIntrinsic<...>
GREP_PATTERNS: PureIntrinsic, DefaultAttrsIntrinsic, int_amdgcn, IntrinsicsAMDGPU
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ARM intrinsics add MVESimpleUnary and MVE_cmp classes
OLD_API: (no MVESimpleUnary or MVE_cmp)
NEW_API: class MVESimpleUnary and class MVE_cmp in IntrinsicsARM.td
GREP_PATTERNS: MVESimpleUnary, MVE_cmp, IntrinsicsARM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hexagon intrinsics moved to separate Dep file
OLD_API: Hexagon intrinsic classes in IntrinsicsHexagon.td
NEW_API: Hexagon intrinsic classes moved to IntrinsicsHexagonDep.td
GREP_PATTERNS: Hexagon_custom_v16i32v64i1, Hexagon_widenvec, IntrinsicsHexagon, IntrinsicsHexagonDep
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM PureIntrinsic renamed to NVVMPureIntrinsic
OLD_API: class PureIntrinsic<list<LLVMType> ret_types, ...>
NEW_API: class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>
GREP_PATTERNS: NVVMPureIntrinsic, PureIntrinsic, IntrinsicsNVVM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM adds BarrierCTAIntrinsic multiclass
OLD_API: (no BarrierCTAIntrinsic)
NEW_API: multiclass BarrierCTAIntrinsic<list<LLVMType> ret_types = [], ...> in IntrinsicsNVVM.td
GREP_PATTERNS: BarrierCTAIntrinsic, IntrinsicsNVVM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM PTXReadSRegIntrinsicNB_r32 adds name parameter
OLD_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>
NEW_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">
GREP_PATTERNS: PTXReadSRegIntrinsicNB_r32, IntrinsicsNVVM
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MatrixBuilder adds row/column major index creation methods
OLD_API: (no CreateColumnMajorIndex or CreateRowMajorIndex)
NEW_API: Value *CreateColumnMajorIndex(...) and Value *CreateRowMajorIndex(...) in MatrixBuilder.h
GREP_PATTERNS: CreateColumnMajorIndex, CreateRowMajorIndex, MatrixBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVMIntrinsicUtils adds tensormap enum types and print functions
OLD_API: (no TensormapElemType, TensormapInterleaveLayout, etc.)
NEW_API: enum class TensormapElemType, TensormapInterleaveLayout, TensormapSwizzleMode, TensormapSwizzleAtomicity, TensormapFillMode and print functions in NVVMIntrinsicUtils.h
GREP_PATTERNS: TensormapElemType, TensormapInterleaveLayout, TensormapSwizzleMode, TensormapSwizzleAtomicity, T