# LLVM Changelog Analysis
**From:** 0729a74e66ae
**To:** 2eb709b95d8f

## Breaking Changes

- **[mlir]** RegionBranchOpInterface successor inputs refactored - inputs no longer passed to RegionSuccessor constructor
  - Old: `RegionSuccessor(Region *region, Block::BlockArgListType regionInputs)`
  - New: `RegionSuccessor(Region *region)`
  - Grep patterns: RegionSuccessor, getSuccessorRegions, getEntrySuccessorOperands
- **[mlir]** RegionBranchOpInterface now requires explicit getSuccessorOperands and getSuccessorInputs methods
  - Old: `getEntrySuccessorOperands(RegionBranchPoint)`
  - New: `getSuccessorOperands(RegionBranchPoint src, RegionSuccessor dest) + getSuccessorInputOperandMapping`
  - Grep patterns: getEntrySuccessorOperands, RegionBranchOpInterface, DeclareOpInterfaceMethods
- **[mlir]** Control flow verification function renamed
  - Old: `verifyTypesAlongControlFlowEdges`
  - New: `verifyRegionBranchOpInterface`
  - Grep patterns: verifyTypesAlongControlFlowEdges, verifyRegionBranchOpInterface
- **[mlir]** Affine dialect passes moved from mlir/Dialect/Affine to mlir/Dialect/Affine/Transforms
  - Old: `mlir/Dialect/Affine/Passes.h.inc`
  - New: `mlir/Dialect/Affine/Transforms/Passes.h.inc`
  - Grep patterns: Affine/Passes.h.inc, Affine/Transforms/Passes.h.inc
- **[mlir]** ArithToAPFloat conversion pass header reorganized
  - Old: `mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h`
  - New: `mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h`
  - Grep patterns: ArithToAPFloat, ArithAndMathToAPFloat
- **[mlir]** Linalg Conv decomposition patterns now work with generic LinalgOp interface instead of Conv2DOp
  - Old: `OpRewritePattern<Conv2DOp>`
  - New: `OpInterfaceRewritePattern<LinalgOp>`
  - Grep patterns: Conv2DOp, DepthwiseConv2DNhwcHwcOp, OpInterfaceRewritePattern, LinalgOp
- **[mlir]** Linalg convolution utility function signature changed
  - Old: `bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)`
  - New: `struct DilationsAndStrides { SmallVector<int64_t> dilations; SmallVector<int64_t> strides; }; bool isaConvolutionOpOfType(LinalgOp op)`
  - Grep patterns: isaConvolutionOpOfType, DilationsAndStrides
- **[mlir]** MemRef shape resolution functions changed return type from LogicalResult to void
  - Old: `LogicalResult resolveSourceIndicesExpandShape(SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)`
  - New: `void resolveSourceIndicesExpandShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)`
  - Grep patterns: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
- **[mlir]** TOSA dialect trait verification simplified
  - Old: `class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> { static LogicalResult verifyTrait(Operation *op) { ... } }`
  - New: `class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> {}`
  - Grep patterns: TosaShapeOperator, verifyTosaShapeOperator
- **[mlir]** TOSA pass name changed from TosaOpt to Tosa
  - Old: `mlir_tablegen(Passes.h.inc -gen-pass-decls -name TosaOpt)`
  - New: `mlir_tablegen(Passes.h.inc -gen-pass-decls -name Tosa)`
  - Grep patterns: TosaOpt, Passes.h.inc
- **[mlir]** XeGPU layout utility functions renamed and refactored
  - Old: `std::string getLayoutName(const OpOperand &operand); AttrTy getDistributeLayoutAttrOfType(const Value value)`
  - New: `std::string getTemporaryLayoutName(const OpOperand &operand); DistributeLayoutAttr getDistributeLayoutAttr(const Value value)`
  - Grep patterns: getLayoutName, getTemporaryLayoutName, getDistributeLayoutAttrOfType, setDistributeLayoutAttr
- **[mlir]** XeGPU optimization pass renamed
  - Old: `populateXeGPUOptimizeBlockLoadsPatterns`
  - New: `populateXeGPUPeepHoleOptimizerPatterns`
  - Grep patterns: populateXeGPUOptimizeBlockLoadsPatterns, populateXeGPUPeepHoleOptimizerPatterns
- **[mlir]** Tensor reshape operations now use ArrayRef instead of SmallVector for reassociation
  - Old: `SmallVector<ReassociationIndices> reassociation`
  - New: `ArrayRef<ReassociationIndices> reassociation`
  - Grep patterns: ReassociationIndices, SmallVector.*reassociation
- **[mlir]** NVVM intrinsic operations refactored with base classes
  - Old: `Individual getIntrinsicIDAndArgs implementations per operation`
  - New: `NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp base classes`
  - Grep patterns: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, getIntrinsicIDAndArgs
- **[mlir]** ROCDL WMMA operation class renamed
  - Old: `class ROCDL_WMMA_ModsAB_IntrOp`
  - New: `class ROCDL_WMMA_ModsABClamp_IntrOp`
  - Grep patterns: ROCDL_WMMA_ModsAB_IntrOp, ROCDL_WMMA_ModsABClamp_IntrOp
- **[mlir]** AMDGPU SME FP8 intrinsic class renamed
  - Old: `class SME_FP8_ZA_SINGLE_VGx1_Intrinsic`
  - New: `class SME_FP8_ZA_VGx1_Intrinsic`
  - Grep patterns: SME_FP8_ZA_SINGLE_VGx1_Intrinsic, SME_FP8_ZA_VGx1_Intrinsic
- **[mlir]** AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
  - Old: `def int_amdgcn_class : DefaultAttrsIntrinsic<...>`
  - New: `def int_amdgcn_class : PureIntrinsic<...>`
  - Grep patterns: DefaultAttrsIntrinsic, PureIntrinsic, int_amdgcn_class, AMDGPUCvtScale
- **[mlir]** NVVM PureIntrinsic class renamed to NVVMPureIntrinsic
  - Old: `class PureIntrinsic<list<LLVMType> ret_types, ...>`
  - New: `class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>`
  - Grep patterns: NVVMPureIntrinsic, PureIntrinsic
- **[mlir]** NVVM PTXReadSRegIntrinsicNB_r32 class signature changed
  - Old: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>`
  - New: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">`
  - Grep patterns: PTXReadSRegIntrinsicNB_r32
- **[mlir]** SPIRV type cast changed from llvm::cast to cast
  - Old: `operator ShapedType() const { return llvm::cast<ShapedType>(*this); }`
  - New: `operator ShapedType() const { return cast<ShapedType>(*this); }`
  - Grep patterns: llvm::cast, cast<ShapedType>
- **[mlir]** SPIRV documentation formatting updated
  - Old: `Result <id> of an OpGraphARM instruction`
  - New: `Result `<id>` of an OpGraphARM instruction`
  - Grep patterns: OpGraphARM, OpEntryPoint, OpFunction
- **[mlir]** OpImplementation print methods now have default implementations
  - Old: `virtual void printNewline() = 0; virtual void increaseIndent() = 0; virtual void decreaseIndent() = 0`
  - New: `virtual void printNewline(); virtual void increaseIndent(); virtual void decreaseIndent()`
  - Grep patterns: printNewline, increaseIndent, decreaseIndent
- **[mlir]** LoopLikeInterface documentation updated
  - Old: `(documentation change only)`
  - New: `(documentation change only)`
  - Grep patterns: LoopLikeInterface, IndexType
- **[mlir]** DataFlow analysis framework ProgramPoint refactored
  - Old: `ProgramPoint(const ProgramPoint &point) { this->point = point.getPoint(); }`
  - New: `ProgramPoint(const ProgramPoint &point) : block(point.getBlock()), point(point.getPoint()), op(point.getOperation()) {}`
  - Grep patterns: ProgramPoint, getBlock, getPoint, getOperation
- **[mlir]** SparseAnalysis setAllToEntryStates signature changed
  - Old: `setAllToEntryStates(argLattices.drop_front(...))`
  - New: `setAllToEntryStates(ValueRange successorInputs, ArrayRef<AbstractSparseLattice *> argLattices, ...)`
  - Grep patterns: setAllToEntryStates, successorInputs
- **[mlir]** Presburger IntegerRelation iterVarKind made const
  - Old: `auto iterVarKind(VarKind kind)`
  - New: `auto iterVarKind(VarKind kind) const`
  - Grep patterns: iterVarKind
- **[llvm]** LLVM version bumped from 22 to 23
  - Old: `LLVM_VERSION_MAJOR 22`
  - New: `LLVM_VERSION_MAJOR 23`
  - Grep patterns: LLVM_VERSION_MAJOR
- **[llvm]** APFloat fltSemantics struct exposed in public API
  - Old: `(internal struct)`
  - New: `struct fltSemantics with public members: maxExponent, minExponent, precision, sizeInBits, hasZero, hasSignedRepr, hasSignBitInMSB`
  - Grep patterns: fltSemantics, fltNonfiniteBehavior, fltNanEncoding
- **[llvm]** Bitset operator< formatting changed
  - Old: `bool operator < (const Bitset &Other) const`
  - New: `bool operator<(const Bitset &Other) const`
  - Grep patterns: operator<, Bitset
- **[llvm]** ScopeExit make_scope_exit deprecated
  - Old: `auto make_scope_exit(Callable &&F)`
  - New: `LLVM_DEPRECATED("Prefer calling the constructor of llvm::scope_exit directly.", "scope_exit") auto make_scope_exit(Callable &&F)`
  - Grep patterns: make_scope_exit, scope_exit
- **[llvm]** StringExtras StrInStrNoCase function removed
  - Old: `LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)`
  - New: `(removed)`
  - Grep patterns: StrInStrNoCase
- **[llvm]** Constant operator new/delete changed to use global operators
  - Old: `void *operator new(size_t S) { return User::operator new(S, AllocMarker); } void operator delete(void *Ptr) { User::operator delete(Ptr); }`
  - New: `void *operator new(size_t S) { return ::operator new(S); } void operator delete(void *Ptr) { ::operator delete(Ptr); }`
  - Grep patterns: Constant, operator new, operator delete, AllocMarker
- **[llvm]** ConstantInt getSigned ImplicitTrunc default changed to false
  - Old: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V) with ImplicitTrunc = true`
  - New: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = false)`
  - Grep patterns: getSigned, ImplicitTrunc
- **[llvm]** Constant getSigned ImplicitTrunc default changed to false
  - Old: `static Constant *getSigned(Type *Ty, int64_t V) with ImplicitTrunc = true`
  - New: `static Constant *getSigned(Type *Ty, int64_t V, bool ImplicitTrunc = false)`
  - Grep patterns: getSigned, ImplicitTrunc

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionBranchOpInterface successor inputs refactored - inputs no longer passed to RegionSuccessor constructor
OLD_API: RegionSuccessor(Region *region, Block::BlockArgListType regionInputs)
NEW_API: RegionSuccessor(Region *region)
GREP_PATTERNS: RegionSuccessor, getSuccessorRegions, getEntrySuccessorOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionBranchOpInterface now requires explicit getSuccessorOperands and getSuccessorInputs methods
OLD_API: getEntrySuccessorOperands(RegionBranchPoint)
NEW_API: getSuccessorOperands(RegionBranchPoint src, RegionSuccessor dest) + getSuccessorInputOperandMapping
GREP_PATTERNS: getEntrySuccessorOperands, RegionBranchOpInterface, DeclareOpInterfaceMethods
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Control flow verification function renamed
OLD_API: verifyTypesAlongControlFlowEdges
NEW_API: verifyRegionBranchOpInterface
GREP_PATTERNS: verifyTypesAlongControlFlowEdges, verifyRegionBranchOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect passes moved from mlir/Dialect/Affine to mlir/Dialect/Affine/Transforms
OLD_API: mlir/Dialect/Affine/Passes.h.inc
NEW_API: mlir/Dialect/Affine/Transforms/Passes.h.inc
GREP_PATTERNS: Affine/Passes.h.inc, Affine/Transforms/Passes.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAPFloat conversion pass header reorganized
OLD_API: mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h
NEW_API: mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h
GREP_PATTERNS: ArithToAPFloat, ArithAndMathToAPFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MathToAPFloat conversion pass header added
OLD_API: (no previous header)
NEW_API: mlir/Conversion/ArithAndMathToAPFloat/MathToAPFloat.h
GREP_PATTERNS: MathToAPFloat, ArithAndMathToAPFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Conv decomposition patterns now work with generic LinalgOp interface instead of Conv2DOp
OLD_API: OpRewritePattern<Conv2DOp>
NEW_API: OpInterfaceRewritePattern<LinalgOp>
GREP_PATTERNS: Conv2DOp, DepthwiseConv2DNhwcHwcOp, OpInterfaceRewritePattern, LinalgOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg convolution utility function signature changed
OLD_API: bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)
NEW_API: struct DilationsAndStrides { SmallVector<int64_t> dilations; SmallVector<int64_t> strides; }; bool isaConvolutionOpOfType(LinalgOp op)
GREP_PATTERNS: isaConvolutionOpOfType, DilationsAndStrides
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef shape resolution functions changed return type from LogicalResult to void
OLD_API: LogicalResult resolveSourceIndicesExpandShape(SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)
NEW_API: void resolveSourceIndicesExpandShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC support utilities reorganized and new loop conversion utilities added
OLD_API: mlir/Dialect/OpenACC/Analysis/OpenACCSupport.h
NEW_API: mlir/Dialect/OpenACC/OpenACCUtils.h + mlir/Dialect/OpenACC/OpenACCUtilsLoop.h
GREP_PATTERNS: OpenACCSupport, OpenACCUtils, OpenACCUtilsLoop, convertACCLoopToSCFFor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC specialization patterns moved to new header
OLD_API: (no previous header)
NEW_API: mlir/Dialect/OpenACC/Transforms/ACCSpecializePatterns.h
GREP_PATTERNS: ACCSpecializePatterns, ACCOpReplaceWithVarConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect trait verification simplified
OLD_API: class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> { static LogicalResult verifyTrait(Operation *op) { ... } }
NEW_API: class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> {}
GREP_PATTERNS: TosaShapeOperator, verifyTosaShapeOperator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA pass name changed from TosaOpt to Tosa
OLD_API: mlir_tablegen(Passes.h.inc -gen-pass-decls -name TosaOpt)
NEW_API: mlir_tablegen(Passes.h.inc -gen-pass-decls -name Tosa)
GREP_PATTERNS: TosaOpt, Tosa, Passes.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout utility functions renamed and refactored
OLD_API: std::string getLayoutName(const OpOperand &operand); AttrTy getDistributeLayoutAttrOfType(const Value value)
NEW_API: std::string getTemporaryLayoutName(const OpOperand &operand); DistributeLayoutAttr getDistributeLayoutAttr(const Value value)
GREP_PATTERNS: getLayoutName, getTemporaryLayoutName, getDistributeLayoutAttrOfType, setDistributeLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU optimization pass renamed
OLD_API: populateXeGPUOptimizeBlockLoadsPatterns
NEW_API: populateXeGPUPeepHoleOptimizerPatterns
GREP_PATTERNS: populateXeGPUOptimizeBlockLoadsPatterns, populateXeGPUPeepHoleOptimizerPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor reshape operations now use ArrayRef instead of SmallVector for reassociation
OLD_API: SmallVector<ReassociationIndices> reassociation
NEW_API: ArrayRef<ReassociationIndices> reassociation
GREP_PATTERNS: ReassociationIndices, SmallVector.*reassociation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg fold unit extent dims canonicalization patterns added
OLD_API: (no previous function)
NEW_API: void populateFoldUnitExtentDimsCanonicalizationPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFoldUnitExtentDimsCanonicalizationPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg collapse and expand value functions added with custom callbacks
OLD_API: (no previous API)
NEW_API: using CollapseFnTy = std::function<FailureOr<Value>(RewriterBase &, Location, Value, ArrayRef<int64_t>, ArrayRef<ReassociationIndices>, const ControlDropUnitDims &)>
GREP_PATTERNS: CollapseFnTy, ExpandFnTy, collapseValue, expandValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith control flow values narrowing patterns added
OLD_API: (no previous function)
NEW_API: void populateControlFlowValuesNarrowingPatterns(ArrayRef<unsigned> bitwidthsSupported)
GREP_PATTERNS: populateControlFlowValuesNarrowingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect utility functions for creating and looking up function declarations
OLD_API: (no previous API)
NEW_API: FuncOp createFnDecl(OpBuilder &b, SymbolOpInterface symTable, StringRef name, FunctionType funcT, bool setPrivate, ...); FailureOr<FuncOp> lookupOrCreateFnDecl(...)
GREP_PATTERNS: createFnDecl, lookupOrCreateFnDecl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect cluster size hint added to operations
OLD_API: GPU_OptionalDimSizeHintAttr:$known_grid_size
NEW_API: GPU_OptionalDimSizeHintAttr:$known_grid_size, GPU_OptionalDimSizeHintAttr:$known_cluster_size
GREP_PATTERNS: known_cluster_size, GPU_OptionalDimSizeHintAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsic operations refactored with base classes
OLD_API: Individual getIntrinsicIDAndArgs implementations per operation
NEW_API: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp base classes
GREP_PATTERNS: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, getIntrinsicIDAndArgs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL WMMA operation class renamed
OLD_API: class ROCDL_WMMA_ModsAB_IntrOp
NEW_API: class ROCDL_WMMA_ModsABClamp_IntrOp
GREP_PATTERNS: ROCDL_WMMA_ModsAB_IntrOp, ROCDL_WMMA_ModsABClamp_IntrOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU SME FP8 intrinsic class renamed
OLD_API: class SME_FP8_ZA_SINGLE_VGx1_Intrinsic
NEW_API: class SME_FP8_ZA_VGx1_Intrinsic
GREP_PATTERNS: SME_FP8_ZA_SINGLE_VGx1_Intrinsic, SME_FP8_ZA_VGx1_Intrinsic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU SVE2 crypto lane intrinsic classes added
OLD_API: (no previous classes)
NEW_API: class SVE2_Crypto_LANE_X2_Intrinsic; class SVE2_Crypto_LANE_X4_Intrinsic
GREP_PATTERNS: SVE2_Crypto_LANE_X2_Intrinsic, SVE2_Crypto_LANE_X4_Intrinsic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
OLD_API: def int_amdgcn_class : DefaultAttrsIntrinsic<...>
NEW_API: def int_amdgcn_class : PureIntrinsic<...>
GREP_PATTERNS: DefaultAttrsIntrinsic, PureIntrinsic, int_amdgcn_class, AMDGPUCvtScale
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PureIntrinsic class renamed to NVVMPureIntrinsic
OLD_API: class PureIntrinsic<list<LLVMType> ret_types, ...>
NEW_API: class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>
GREP_PATTERNS: NVVMPureIntrinsic, PureIntrinsic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM barrier CTA intrinsic multiclass added
OLD_API: (no previous multiclass)
NEW_API: multiclass BarrierCTAIntrinsic<list<LLVMType> ret_types = [], ...>
GREP_PATTERNS: BarrierCTAIntrinsic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PTXReadSRegIntrinsicNB_r32 class signature changed
OLD_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>
NEW_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">
GREP_PATTERNS: PTXReadSRegIntrinsicNB_r32
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM tensor map utility enums and functions added
OLD_API: (no previous API)
NEW_API: enum class TensormapElemType; enum class TensormapInterleaveLayout; void printTensormapElemType(raw_ostream &OS, const Constant *ImmArgVal)
GREP_PATTERNS: TensormapElemType, TensormapInterleaveLayout, TensormapSwizzleMode, printTensormap
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV type cast changed from llvm::cast to cast
OLD_API: operator ShapedType() const { return llvm::cast<ShapedType>(*this); }
NEW_API: operator ShapedType() const { return cast<ShapedType>(*this); }
GREP_PATTERNS: llvm::cast, cast<ShapedType>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV documentation formatting updated
OLD_API: Result <id> of an OpGraphARM instruction
NEW_API: Result `<id>` of an OpGraphARM instruction
GREP_PATTERNS: OpGraphARM, OpEntryPoint, OpFunction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector BF16 to FMA emulation patterns added
OLD_API: (no previous function)
NEW_API: void populateVectorContractBF16ToFMAPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateVectorContractBF16ToFMAPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector utilities header added
OLD_API: (no previous header)
NEW_API: mlir/Dialect/X86Vector/Utils/X86VectorUtils.h with bool isInVnniLayout(Operation *op, llvm::ArrayRef<AffineMap> indexingMaps, ...)
GREP_PATTERNS: X86VectorUtils, isInVnniLayout
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU operation interface generation added
OLD_API: (no previous interface)
NEW_API: mlir/Dialect/XeGPU/IR/XeGPUOpInterface.h.inc generated from XeGPUAttrs.td
GREP_PATTERNS: XeGPUOpInterface, XeGPUAttrs.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU DistributeLayoutAttr dropSliceDims method added
OLD_API: (no previous method)
NEW_API: SliceAttr dropSliceDims(ArrayRef<int64_t> sliceDimsToDrop)
GREP_PATTERNS: dropSliceDims, DistributeLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU operations now have getAnchorLayout and setAnchorLayout methods
OLD_API: (no previous methods)
NEW_API: xegpu::DistributeLayoutAttr getAnchorLayout(); void setAnchorLayout(xegpu::DistributeLayoutAttr anchorLayout)
GREP_PATTERNS: getAnchorLayout, setAnchorLayout
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect verification utilities header added
OLD_API: (no previous header)
NEW_API: mlir/Dialect/Utils/VerificationUtils.h with LogicalResult verifyDynamicDimensionCount(Operation *op, ShapedType type, ...)
GREP_PATTERNS: VerificationUtils, verifyDynamicDimensionCount
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Static value utilities extended with zero checking functions
OLD_API: (no previous functions)
NEW_API: bool isZeroFloat(OpFoldResult v); bool isZeroIntegerOrFloat(OpFoldResult v)
GREP_PATTERNS: isZeroFloat, isZeroIntegerOrFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Block number computation function added
OLD_API: (no previous function)
NEW_API: unsigned computeBlockNumber()
GREP_PATTERNS: computeBlockNumber
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpImplementation print methods now have default implementations
OLD_API: virtual void printNewline() = 0; virtual void increaseIndent() = 0; virtual void decreaseIndent() = 0
NEW_API: virtual void printNewline(); virtual void increaseIndent(); virtual void decreaseIndent()
GREP_PATTERNS: printNewline, increaseIndent, decreaseIndent
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch utility to erase operation results added
OLD_API: (no previous function)
NEW_API: Operation *eraseOpResults(Operation *op, const BitVector &eraseIndices)
GREP_PATTERNS: eraseOpResults
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces refactored with new successor mapping types
OLD_API: verifyTypesAlongControlFlowEdges; RegionSuccessor with inputs parameter
NEW_API: verifyRegionBranchOpInterface; RegionBranchSuccessorMapping; RegionBranchInverseSuccessorMapping
GREP_PATTERNS: RegionBranchSuccessorMapping, RegionBranchInverseSuccessorMapping, getSuccessorOperandInputMapping
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces canonicalization patterns added
OLD_API: (no previous function)
NEW_API: void populateRegionBranchOpInterfaceCanonicalizationPatterns(RewritePatternSet &patterns, StringRef opName, PatternBenefit benefit = 1)
GREP_PATTERNS: populateRegionBranchOpInterfaceCanonicalizationPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LoopLikeInterface documentation updated
OLD_API: (documentation change only)
NEW_API: (documentation change only)
GREP_PATTERNS: LoopLikeInterface, IndexType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: InferIntRangeCommon utilities for affine expressions added
OLD_API: (no previous function)
NEW_API: ConstantIntRanges inferAffineExpr(AffineExpr expr, ArrayRef<ConstantIntRanges> dimRanges, ArrayRef<ConstantIntRanges> symbolRanges)
GREP_PATTERNS: inferAffineExpr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework ProgramPoint refactored
OLD_API: ProgramPoint(const ProgramPoint &point) { this->point = point.getPoint(); }
NEW_API: ProgramPoint(const ProgramPoint &point) : block(point.getBlock()), point(point.getPoint()), op(point.getOperation()) {}
GREP_PATTERNS: ProgramPoint, getBlock, getPoint, getOperation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis visitNonControlFlowArguments method added
OLD_API: (no previous method)
NEW_API: virtual void visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments) = 0
GREP_PATTERNS: visitNonControlFlowArguments
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis setAllToEntryStates signature changed
OLD_API: setAllToEntryStates(argLattices.drop_front(...))
NEW_API: setAllToEntryStates(ValueRange successorInputs, ArrayRef<AbstractSparseLattice *> argLattices, ...)
GREP_PATTERNS: setAllToEntryStates, successorInputs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LivenessAnalysis visitNonControlFlowArguments method added
OLD_API: (no previous method)
NEW_API: void visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments) override
GREP_PATTERNS: visitNonControlFlowArguments
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Presburger IntegerRelation iterVarKind made const
OLD_API: auto iterVarKind(VarKind kind)
NEW_API: auto iterVarKind(VarKind kind) const
GREP_PATTERNS: iterVarKind
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM version bumped from 22 to 23
OLD_API: LLVM_VERSION_MAJOR 22
NEW_API: LLVM_VERSION_MAJOR 23
GREP_PATTERNS: LLVM_VERSION_MAJOR
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat fltSemantics struct exposed in public API
OLD_API: (internal struct)
NEW_API: struct fltSemantics with public members: maxExponent, minExponent, precision, sizeInBits, hasZero, hasSignedRepr, hasSignBitInMSB
GREP_PATTERNS: fltSemantics, fltNonfiniteBehavior, fltNanEncoding
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat arbitrary format validation function added
OLD_API: (no previous function)
NEW_API: LLVM_ABI static bool isValidArbitraryFPFormat(StringRef Format)
GREP_PATTERNS: isValidArbitraryFPFormat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt truncSSatU saturation truncation function added
OLD_API: (no previous function)
NEW_API: LLVM_ABI APInt truncSSatU(unsigned width) const
GREP_PATTERNS: truncSSatU
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FloatingPointMode zero and ordering query methods added
OLD_API: (no previous methods)
NEW_API: constexpr bool inputsMayBeZero() const; constexpr bool outputsMayBeZero() const; constexpr bool inputsMayBePositiveZero() const; constexpr bool outputsMayBePositiveZero() const
GREP_PATTERNS: inputsMayBeZero, outputsMayBeZero, inputsMayBePositiveZero, outputsMayBePositiveZero
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FloatingPointMode ordering comparison functions added
OLD_API: (no previous functions)
NEW_API: LLVM_ABI bool cannotOrderStrictlyGreater(FPClassTest LHS, FPClassTest RHS, bool OrderedZeroSign = false); cannotOrderStrictlyGreaterEq; cannotOrderStrictlyLess; cannotOrderStrictlyLessEq
GREP_PATTERNS: cannotOrderStrictly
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
SUMMARY: STLExtras range algorithms added
OLD_API: (no previous functions)
NEW_API: template <typename R1, typename R2> auto search(R1 &&Range1, R2 &&Range2); auto adjacent_find(R &&Range); template <typename T> constexpr auto equal_to(T &&Arg); template <typename T> constexpr auto not_equal_to(T &&Arg)
GREP_PATTERNS: search, adjacent_find, equal_to, not_equal_to
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLForwardCompat invoke and bind functions added
OLD_API: (no previous functions)
NEW_API: constexpr std::invoke_result_t<FnT, ArgsT...> invoke(FnT &&Fn, ArgsT &&...Args); constexpr auto bind_front(FnT &&Fn, ...); constexpr auto bind_back(FnT &&Fn, ...)
GREP_PATTERNS: invoke, bind_front, bind_back, FnHolder, BindStorage
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopeExit make_scope_exit deprecated
OLD_API: auto make_scope_exit(Callable &&F)
NEW_API: LLVM_DEPRECATED("Prefer calling the constructor of llvm::scope_exit directly.", "scope_exit") auto make_scope_exit(Callable &&F)
GREP_PATTERNS: make_scope_exit, scope_exit
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringExtras StrInStrNoCase function removed
OLD_API: LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)
NEW_API: (removed)
GREP_PATTERNS: StrInStrNoCase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef consume_front char overload added
OLD_API: (no previous overload)
NEW_API: bool consume_front(char Prefix)
GREP_PATTERNS: consume_front
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TypeSwitch LogicalResult support added
OLD_API: (no previous support)
NEW_API: std::enable_if_t<std::is_constructible_v<ArgT, LogicalResult> && !std::is_same_v<ArgT, LogicalResult>> [[nodiscard]] ResultT Default(LogicalResult result)
GREP_PATTERNS: TypeSwitch, LogicalResult, Default
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Iterator random access template parameter added
OLD_API: (no previous template parameter)
NEW_API: template <bool Enabled = BaseT::IsRandomAccess, ...>
GREP_PATTERNS: IsRandomAccess
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock hasInsertionPt method added
OLD_API: (no previous method)
NEW_API: bool hasInsertionPt() const
GREP_PATTERNS: hasInsertionPt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constant operator new/delete changed to use global operators
OLD_API: void *operator new(size_t S) { return User::operator new(S, AllocMarker); } void operator delete(void *Ptr) { User::operator delete(Ptr); }
NEW_API: void *operator new(size_t S) { return ::operator new(S); } void operator delete(void *Ptr) { ::operator delete(Ptr); }
GREP_PATTERNS: Constant, operator new, operator delete, AllocMarker
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConstantInt getSigned ImplicitTrunc default changed to false
OLD_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V) with ImplicitTrunc = true
NEW_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = false)
GREP_PATTERNS: getSigned, ImplicitTrunc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constant getSigned ImplicitTrunc default changed to false
OLD_API: static Constant *getSigned(Type *Ty, int64_t V) with ImplicitTrunc = true
NEW_API: static Constant *getSigned(Type *Ty, int64_t V, bool ImplicitTrunc = false)
GREP_PATTERNS: getSigned, ImplicitTrunc
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfoFlags NameIsSimplified flag added
OLD_API: HANDLE_DI_FLAG((1 << 29), Largest)
NEW_API: HANDLE_DI_FLAG((1 << 30), NameIsSimplified); HANDLE_DI_FLAG((1 << 30), Largest)
GREP_PATTERNS: NameIsSimplified, FlagNameIsSimplified
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfoMetadata isNameSimplified methods added
OLD_API: (no previous methods)
NEW_API: bool isNameSimplified() const { return getFlags() & FlagNameIsSimplified; }
GREP_PATTERNS: isNameSimplified, FlagNameIsSimplified
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FixedMetadataKinds MD_implicit_ref added
OLD_API: (no previous kind)
NEW_API: LLVM_FIXED_MD_KIND(MD_implicit_ref, "implicit.ref", 46)
GREP_PATTERNS: MD_implicit_ref, implicit.ref
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FunctionProperties.def macro-based property definitions added
OLD_API: (no previous definitions)
NEW_API: #define FUNCTION_PROPERTY(Name, Description); #define DETAILED_FUNCTION_PROPERTY(Name, Description); with 50+ property definitions
GREP_PATTERNS: FUNCTION_PROPERTY, DETAILED_FUNCTION_PROPERTY, BasicBlockCount, BlocksReachedFromConditionalInstruction
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateSelectFMFWithUnknownProfile method added
OLD_API: (no previous method)
NEW_API: LLVM_ABI Value *CreateSelectFMFWithUnknownProfile(Value *C, Value *True, Value *False, StringRef PassName, ...)
GREP_PATTERNS: CreateSelectFMFWithUnknownProfile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction isCommutableOperand method added
OLD_API: (no previous method)
NEW_API: LLVM_ABI bool isCommutableOperand(unsigned Op) const LLVM_READONLY
GREP_PATTERNS: isCommutableOperand
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst isCommutableOperand and NumCommutativeOps added
OLD_API: (no previous members)
NEW_API: bool isCommutableOperand(unsigned Op) const; constexpr unsigned NumCommutativeOps = 2
GREP_PATTERNS: isCommutableOperand, NumCommutativeOps
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td PureIntrinsic class added
OLD_API: (no previous class)
NEW_API: class PureIntrinsic<list<LLVMType> ret_types, ...>
GREP_PATTERNS: PureIntrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MatrixBuilder column/row major index creation methods added
OLD_API: (no previous methods)
NEW_API: Value *CreateColumnMajorIndex(Value *RowIdx, Value *ColumnIdx, Value *NumRowsV, Twine const &Name); Value *CreateRowMajorIndex(Value *