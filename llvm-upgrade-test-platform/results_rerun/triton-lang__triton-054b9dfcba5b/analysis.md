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
- **[mlir]** ControlFlowInterfaces verification function renamed
  - Old: `verifyTypesAlongControlFlowEdges`
  - New: `verifyRegionBranchOpInterface`
  - Grep patterns: verifyTypesAlongControlFlowEdges, verifyRegionBranchOpInterface
- **[mlir]** Affine dialect passes moved from mlir/Dialect/Affine to mlir/Dialect/Affine/Transforms
  - Old: `mlir/Dialect/Affine/Passes.h.inc`
  - New: `mlir/Dialect/Affine/Transforms/Passes.h.inc`
  - Grep patterns: Affine/Passes.h.inc, Affine/Transforms/Passes.h.inc
- **[mlir]** ArithToAPFloat conversion pass header reorganized to ArithAndMathToAPFloat
  - Old: `mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h`
  - New: `mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h`
  - Grep patterns: ArithToAPFloat, ArithAndMathToAPFloat
- **[mlir]** Linalg Conv decomposition patterns now use LinalgOp interface instead of Conv2DOp
  - Old: `OpRewritePattern<Conv2DOp>`
  - New: `OpInterfaceRewritePattern<LinalgOp>`
  - Grep patterns: Conv2DOp, LinalgOp, OpRewritePattern, OpInterfaceRewritePattern
- **[mlir]** Linalg convolution utility function signature changed
  - Old: `bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)`
  - New: `bool isaConvolutionOpOfType(LinalgOp op) returning DilationsAndStrides struct`
  - Grep patterns: isaConvolutionOpOfType, DilationsAndStrides
- **[mlir]** MemRef shape resolution functions changed return type from LogicalResult to void
  - Old: `LogicalResult resolveSourceIndicesExpandShape(...)`
  - New: `void resolveSourceIndicesExpandShape(Location loc, PatternRewriter &rewriter, ...)`
  - Grep patterns: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
- **[mlir]** OpenACC support utilities reorganized into separate headers
  - Old: `mlir/Dialect/OpenACC/Analysis/OpenACCSupport.h (with inline functions)`
  - New: `mlir/Dialect/OpenACC/OpenACCUtils.h + mlir/Dialect/OpenACC/OpenACCUtilsLoop.h`
  - Grep patterns: OpenACCSupport.h, OpenACCUtils.h, OpenACCUtilsLoop.h
- **[mlir]** OpenACC loop conversion utilities moved to dedicated header
  - Old: `(inline in OpenACCSupport.h)`
  - New: `mlir/Dialect/OpenACC/OpenACCUtilsLoop.h with convertACCLoopToSCFFor, convertACCLoopToSCFParallel`
  - Grep patterns: convertACCLoopToSCFFor, convertACCLoopToSCFParallel, OpenACCUtilsLoop
- **[mlir]** OpenACC specialization patterns moved to dedicated header
  - Old: `(inline in Passes.h)`
  - New: `mlir/Dialect/OpenACC/Transforms/ACCSpecializePatterns.h`
  - Grep patterns: ACCSpecializePatterns, ACCOpReplaceWithVarConversion
- **[mlir]** SCF ForOp getEntrySuccessorOperands removed - use new RegionBranchOpInterface methods
  - Old: `OperandRange getEntrySuccessorOperands(RegionSuccessor successor)`
  - New: `Use getSuccessorOperands and getSuccessorInputOperandMapping instead`
  - Grep patterns: getEntrySuccessorOperands, SCFOps.td
- **[mlir]** SPIRV dialect cast operations changed from llvm::cast to cast
  - Old: `llvm::cast<ShapedType>`
  - New: `cast<ShapedType>`
  - Grep patterns: llvm::cast, SPIRVTypes.h
- **[mlir]** Tensor dialect reassociation parameter changed from SmallVector to ArrayRef
  - Old: `SmallVector<ReassociationIndices> reassociation`
  - New: `ArrayRef<ReassociationIndices> reassociation`
  - Grep patterns: ReassociationIndices, TensorOps.td
- **[mlir]** TOSA TosaShapeOperator trait simplified - removed verifyTrait implementation
  - Old: `class TosaShapeOperator with verifyTrait method`
  - New: `class TosaShapeOperator as empty trait`
  - Grep patterns: TosaShapeOperator, verifyTosaShapeOperator
- **[mlir]** TOSA pass generation renamed from TosaOpt to Tosa
  - Old: `mlir_tablegen(Passes.h.inc -gen-pass-decls -name TosaOpt)`
  - New: `mlir_tablegen(Passes.h.inc -gen-pass-decls -name Tosa)`
  - Grep patterns: TosaOpt, Passes.h.inc
- **[mlir]** XeGPU layout utility functions renamed from getLayoutName to getTemporaryLayoutName
  - Old: `std::string getLayoutName(const OpOperand &operand)`
  - New: `std::string getTemporaryLayoutName(const OpOperand &operand)`
  - Grep patterns: getLayoutName, getTemporaryLayoutName, XeGPUUtils
- **[mlir]** XeGPU peephole optimizer pattern function renamed
  - Old: `populateXeGPUOptimizeBlockLoadsPatterns`
  - New: `populateXeGPUPeepHoleOptimizerPatterns`
  - Grep patterns: populateXeGPUOptimizeBlockLoadsPatterns, populateXeGPUPeepHoleOptimizerPatterns
- **[mlir]** GPU dialect operations now have known_cluster_size attribute
  - Old: `GPU_OptionalDimSizeHintAttr:$known_grid_size`
  - New: `GPU_OptionalDimSizeHintAttr:$known_grid_size, GPU_OptionalDimSizeHintAttr:$known_cluster_size`
  - Grep patterns: known_cluster_size, GPUOps.td
- **[mlir]** NVVM intrinsic operations refactored with base classes
  - Old: `Individual getIntrinsicIDAndArgs implementations per operation`
  - New: `NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp base classes`
  - Grep patterns: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, NVVMOps.td
- **[mlir]** NVVM PTXReadSRegIntrinsicNB_r32 now takes optional name parameter
  - Old: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>`
  - New: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">`
  - Grep patterns: PTXReadSRegIntrinsicNB_r32, NVVMOps.td
- **[mlir]** NVVM PureIntrinsic class renamed to NVVMPureIntrinsic to avoid conflicts
  - Old: `class PureIntrinsic<list<LLVMType> ret_types, ...>`
  - New: `class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>`
  - Grep patterns: NVVMPureIntrinsic, PureIntrinsic, IntrinsicsNVVM.td
- **[mlir]** ROCDL WMMA intrinsic class renamed to include Clamp
  - Old: `class ROCDL_WMMA_ModsAB_IntrOp`
  - New: `class ROCDL_WMMA_ModsABClamp_IntrOp`
  - Grep patterns: ROCDL_WMMA_ModsABClamp_IntrOp, ROCDLOps.td
- **[mlir]** AMDGPU WMMA intrinsic class renamed to include Clamp
  - Old: `class AMDGPUWmmaIntrinsicModsAB`
  - New: `class AMDGPUWmmaIntrinsicModsABClamp`
  - Grep patterns: AMDGPUWmmaIntrinsicModsABClamp, IntrinsicsAMDGPU.td
- **[mlir]** AMDGPU SME intrinsic class renamed from SINGLE_VGx1 to VGx1
  - Old: `class SME_FP8_ZA_SINGLE_VGx1_Intrinsic`
  - New: `class SME_FP8_ZA_VGx1_Intrinsic`
  - Grep patterns: SME_FP8_ZA_VGx1_Intrinsic, IntrinsicsAArch64.td
- **[mlir]** AMDGPU int_amdgcn_class intrinsic changed from DefaultAttrsIntrinsic to PureIntrinsic
  - Old: `def int_amdgcn_class : DefaultAttrsIntrinsic<`
  - New: `def int_amdgcn_class : PureIntrinsic<`
  - Grep patterns: int_amdgcn_class, PureIntrinsic, IntrinsicsAMDGPU.td
- **[mlir]** AMDGPU conversion scale intrinsic classes changed to PureIntrinsic
  - Old: `class AMDGPUCvtScaleF32Intrinsic : DefaultAttrsIntrinsic<`
  - New: `class AMDGPUCvtScaleF32Intrinsic : PureIntrinsic<`
  - Grep patterns: AMDGPUCvtScale, PureIntrinsic, IntrinsicsAMDGPU.td
- **[mlir]** IR MatrixBuilder constructor now takes IsMatrixRowMajor parameter
  - Old: `MatrixBuilder(..., unsigned NumCols)`
  - New: `MatrixBuilder(..., unsigned NumCols, bool IsMatrixRowMajor = false, Value *NumColsV = ...)`
  - Grep patterns: MatrixBuilder, IsMatrixRowMajor, MatrixBuilder.h
- **[mlir]** IR Constants operator new/delete changed to use global operators
  - Old: `return User::operator new(S, AllocMarker)`
  - New: `return ::operator new(S)`
  - Grep patterns: operator new, operator delete, Constants.h
- **[mlir]** IR Constants getSigned methods now have ImplicitTrunc parameter defaulting to false
  - Old: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V)`
  - New: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = false)`
  - Grep patterns: getSigned, ImplicitTrunc, Constants.h
- **[mlir]** IR Type isTokenLikeTy method now has LLVM_ABI annotation
  - Old: `bool isTokenLikeTy() const`
  - New: `LLVM_ABI bool isTokenLikeTy() const`
  - Grep patterns: isTokenLikeTy, Type.h
- **[mlir]** IR PatternMatch match_fn function simplified to auto return type
  - Old: `template <typename Val, typename Pattern> struct MatchFunctor with match_fn factory`
  - New: `auto match_fn(const Pattern &P)`
  - Grep patterns: match_fn, MatchFunctor, PatternMatch.h
- **[mlir]** IR OptBisect refactored to use IntegerInclusiveInterval
  - Old: `int BisectLimit with setLimit(int Limit)`
  - New: `IntegerInclusiveIntervalUtils::IntervalList BisectIntervals with setIntervals`
  - Grep patterns: BisectLimit, BisectIntervals, setLimit, setIntervals, OptBisect.h
- **[mlir]** IR PassManager uses ListSeparator for formatting
  - Old: `bool First = true pattern`
  - New: `ListSeparator LS(",")`
  - Grep patterns: ListSeparator, PassManager.h
- **[mlir]** IR ModuleSummaryIndex uses ListSeparator for formatting
  - Old: `bool First = true, bool FirstInfo = true`
  - New: `ListSeparator LS`
  - Grep patterns: ListSeparator, ModuleSummaryIndex.h
- **[llvm]** ADT Bitset operator< formatting changed
  - Old: `bool operator < (const Bitset &Other)`
  - New: `bool operator<(const Bitset &Other)`
  - Grep patterns: operator<, Bitset.h
- **[llvm]** ADT FoldingSet formatting changed (spacing in class declaration)
  - Old: `class FoldingSetBase { (with specific spacing)`
  - New: `class FoldingSetBase { (reformatted)`
  - Grep patterns: FoldingSetBase, FoldingSet.h
- **[llvm]** ADT GenericCycleInfo uses ListSeparator instead of bool First
  - Old: `bool First = true`
  - New: `ListSeparator LS(" ")`
  - Grep patterns: ListSeparator, GenericCycleInfo.h
- **[llvm]** ADT ScopeExit make_scope_exit deprecated in favor of direct constructor
  - Old: `auto scope = make_scope_exit(callable)`
  - New: `auto scope = scope_exit(callable) or scope_exit<callable>()`
  - Grep patterns: make_scope_exit, scope_exit, ScopeExit.h
- **[llvm]** ADT StringExtras removed StrInStrNoCase function
  - Old: `LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)`
  - New: `(removed - use StringRef::find_insensitive or equivalent)`
  - Grep patterns: StrInStrNoCase, StringExtras.h
- **[llvm]** Support CommandLine changed OptionsMap from StringMap to DenseMap
  - Old: `StringMap<Option *> OptionsMap`
  - New: `DenseMap<StringRef, Option *> OptionsMap`
  - Grep patterns: OptionsMap, CommandLine.h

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
SUMMARY: ControlFlowInterfaces verification function renamed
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
SUMMARY: ArithToAPFloat conversion pass header reorganized to ArithAndMathToAPFloat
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
SUMMARY: Linalg Conv decomposition patterns now use LinalgOp interface instead of Conv2DOp
OLD_API: OpRewritePattern<Conv2DOp>
NEW_API: OpInterfaceRewritePattern<LinalgOp>
GREP_PATTERNS: Conv2DOp, LinalgOp, OpRewritePattern, OpInterfaceRewritePattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg convolution utility function signature changed
OLD_API: bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)
NEW_API: bool isaConvolutionOpOfType(LinalgOp op) returning DilationsAndStrides struct
GREP_PATTERNS: isaConvolutionOpOfType, DilationsAndStrides
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef shape resolution functions changed return type from LogicalResult to void
OLD_API: LogicalResult resolveSourceIndicesExpandShape(...)
NEW_API: void resolveSourceIndicesExpandShape(Location loc, PatternRewriter &rewriter, ...)
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC support utilities reorganized into separate headers
OLD_API: mlir/Dialect/OpenACC/Analysis/OpenACCSupport.h (with inline functions)
NEW_API: mlir/Dialect/OpenACC/OpenACCUtils.h + mlir/Dialect/OpenACC/OpenACCUtilsLoop.h
GREP_PATTERNS: OpenACCSupport.h, OpenACCUtils.h, OpenACCUtilsLoop.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC loop conversion utilities moved to dedicated header
OLD_API: (inline in OpenACCSupport.h)
NEW_API: mlir/Dialect/OpenACC/OpenACCUtilsLoop.h with convertACCLoopToSCFFor, convertACCLoopToSCFParallel
GREP_PATTERNS: convertACCLoopToSCFFor, convertACCLoopToSCFParallel, OpenACCUtilsLoop
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC specialization patterns moved to dedicated header
OLD_API: (inline in Passes.h)
NEW_API: mlir/Dialect/OpenACC/Transforms/ACCSpecializePatterns.h
GREP_PATTERNS: ACCSpecializePatterns, ACCOpReplaceWithVarConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF ForOp getEntrySuccessorOperands removed - use new RegionBranchOpInterface methods
OLD_API: OperandRange getEntrySuccessorOperands(RegionSuccessor successor)
NEW_API: Use getSuccessorOperands and getSuccessorInputOperandMapping instead
GREP_PATTERNS: getEntrySuccessorOperands, SCFOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect cast operations changed from llvm::cast to cast
OLD_API: llvm::cast<ShapedType>
NEW_API: cast<ShapedType>
GREP_PATTERNS: llvm::cast, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect reassociation parameter changed from SmallVector to ArrayRef
OLD_API: SmallVector<ReassociationIndices> reassociation
NEW_API: ArrayRef<ReassociationIndices> reassociation
GREP_PATTERNS: ReassociationIndices, TensorOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA TosaShapeOperator trait simplified - removed verifyTrait implementation
OLD_API: class TosaShapeOperator with verifyTrait method
NEW_API: class TosaShapeOperator as empty trait
GREP_PATTERNS: TosaShapeOperator, verifyTosaShapeOperator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA pass generation renamed from TosaOpt to Tosa
OLD_API: mlir_tablegen(Passes.h.inc -gen-pass-decls -name TosaOpt)
NEW_API: mlir_tablegen(Passes.h.inc -gen-pass-decls -name Tosa)
GREP_PATTERNS: TosaOpt, Tosa, Passes.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout utility functions renamed from getLayoutName to getTemporaryLayoutName
OLD_API: std::string getLayoutName(const OpOperand &operand)
NEW_API: std::string getTemporaryLayoutName(const OpOperand &operand)
GREP_PATTERNS: getLayoutName, getTemporaryLayoutName, XeGPUUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout utilities refactored with new helper functions
OLD_API: getDistributeLayoutAttrOfType, setDistributeLayoutAttrs
NEW_API: dropSgLayoutAndDataOnAttrs, dropInstDataOnAttrs, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts
GREP_PATTERNS: getDistributeLayoutAttrOfType, setDistributeLayoutAttrs, XeGPUUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU peephole optimizer pattern function renamed
OLD_API: populateXeGPUOptimizeBlockLoadsPatterns
NEW_API: populateXeGPUPeepHoleOptimizerPatterns
GREP_PATTERNS: populateXeGPUOptimizeBlockLoadsPatterns, populateXeGPUPeepHoleOptimizerPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU operations now have getAnchorLayout and setAnchorLayout methods
OLD_API: (no anchor layout methods)
NEW_API: xegpu::DistributeLayoutAttr getAnchorLayout(), void setAnchorLayout(xegpu::DistributeLayoutAttr)
GREP_PATTERNS: getAnchorLayout, setAnchorLayout, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU DistributeLayoutAttr now has dropSliceDims method
OLD_API: (no dropSliceDims)
NEW_API: SliceAttr dropSliceDims(ArrayRef<int64_t> sliceDimsToDrop)
GREP_PATTERNS: dropSliceDims, DistributeLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector BF16 to FMA pattern population function added
OLD_API: (no BF16 to FMA patterns)
NEW_API: void populateVectorContractBF16ToFMAPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateVectorContractBF16ToFMAPatterns, X86Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector utilities header created with VNNI layout detection
OLD_API: (no X86VectorUtils.h)
NEW_API: mlir/Dialect/X86Vector/Utils/X86VectorUtils.h with isInVnniLayout
GREP_PATTERNS: X86VectorUtils.h, isInVnniLayout
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg fold unit extent dims canonicalization patterns added
OLD_API: (no populateFoldUnitExtentDimsCanonicalizationPatterns)
NEW_API: void populateFoldUnitExtentDimsCanonicalizationPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFoldUnitExtentDimsCanonicalizationPatterns, Linalg
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg collapse and expand value functions added with custom callbacks
OLD_API: (no collapseValue/expandValue with custom callbacks)
NEW_API: using CollapseFnTy and ExpandFnTy function types with custom rewrite logic
GREP_PATTERNS: CollapseFnTy, ExpandFnTy, collapseValue, expandValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect utility functions for function declaration creation added
OLD_API: (no createFnDecl/lookupOrCreateFnDecl)
NEW_API: FuncOp createFnDecl(...), FailureOr<FuncOp> lookupOrCreateFnDecl(...)
GREP_PATTERNS: createFnDecl, lookupOrCreateFnDecl, Func/Utils/Utils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect operations now have known_cluster_size attribute
OLD_API: GPU_OptionalDimSizeHintAttr:$known_grid_size
NEW_API: GPU_OptionalDimSizeHintAttr:$known_grid_size, GPU_OptionalDimSizeHintAttr:$known_cluster_size
GREP_PATTERNS: known_cluster_size, GPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsic operations refactored with base classes
OLD_API: Individual getIntrinsicIDAndArgs implementations per operation
NEW_API: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp base classes
GREP_PATTERNS: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM barrier intrinsic operations added with multiclass
OLD_API: (no BarrierCTAIntrinsic multiclass)
NEW_API: multiclass BarrierCTAIntrinsic<list<LLVMType> ret_types = [], ...>
GREP_PATTERNS: BarrierCTAIntrinsic, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PTXReadSRegIntrinsicNB_r32 now takes optional name parameter
OLD_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>
NEW_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">
GREP_PATTERNS: PTXReadSRegIntrinsicNB_r32, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PureIntrinsic class renamed to NVVMPureIntrinsic to avoid conflicts
OLD_API: class PureIntrinsic<list<LLVMType> ret_types, ...>
NEW_API: class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>
GREP_PATTERNS: NVVMPureIntrinsic, PureIntrinsic, IntrinsicsNVVM.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL WMMA intrinsic class renamed to include Clamp
OLD_API: class ROCDL_WMMA_ModsAB_IntrOp
NEW_API: class ROCDL_WMMA_ModsABClamp_IntrOp
GREP_PATTERNS: ROCDL_WMMA_ModsABClamp_IntrOp, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU WMMA intrinsic class renamed to include Clamp
OLD_API: class AMDGPUWmmaIntrinsicModsAB
NEW_API: class AMDGPUWmmaIntrinsicModsABClamp
GREP_PATTERNS: AMDGPUWmmaIntrinsicModsABClamp, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU SME intrinsic class renamed from SINGLE_VGx1 to VGx1
OLD_API: class SME_FP8_ZA_SINGLE_VGx1_Intrinsic
NEW_API: class SME_FP8_ZA_VGx1_Intrinsic
GREP_PATTERNS: SME_FP8_ZA_VGx1_Intrinsic, IntrinsicsAArch64.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU new SVE2 crypto intrinsic classes added
OLD_API: (no SVE2_Crypto_LANE_X2/X4 classes)
NEW_API: class SVE2_Crypto_LANE_X2_Intrinsic, class SVE2_Crypto_LANE_X4_Intrinsic
GREP_PATTERNS: SVE2_Crypto_LANE_X2_Intrinsic, SVE2_Crypto_LANE_X4_Intrinsic, IntrinsicsAArch64.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU int_amdgcn_class intrinsic changed from DefaultAttrsIntrinsic to PureIntrinsic
OLD_API: def int_amdgcn_class : DefaultAttrsIntrinsic<
NEW_API: def int_amdgcn_class : PureIntrinsic<
GREP_PATTERNS: int_amdgcn_class, PureIntrinsic, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU conversion scale intrinsic classes changed to PureIntrinsic
OLD_API: class AMDGPUCvtScaleF32Intrinsic : DefaultAttrsIntrinsic<
NEW_API: class AMDGPUCvtScaleF32Intrinsic : PureIntrinsic<
GREP_PATTERNS: AMDGPUCvtScale, PureIntrinsic, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU SWmmac intrinsic class added
OLD_API: (no AMDGPUSWmmacIntrinsicABIdxClamp)
NEW_API: class AMDGPUSWmmacIntrinsicABIdxClamp<LLVMType A, LLVMType B, LLVMType CD, LLVMType Index>
GREP_PATTERNS: AMDGPUSWmmacIntrinsicABIdxClamp, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR PureIntrinsic class added to Intrinsics.td
OLD_API: (no PureIntrinsic in Intrinsics.td)
NEW_API: class PureIntrinsic<list<LLVMType> ret_types, list<LLVMType> param_types, list<IntrinsicProperty> properties = []>
GREP_PATTERNS: PureIntrinsic, Intrinsics.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR MatrixBuilder column/row major index creation methods added
OLD_API: (no CreateColumnMajorIndex/CreateRowMajorIndex)
NEW_API: Value *CreateColumnMajorIndex(...), Value *CreateRowMajorIndex(...)
GREP_PATTERNS: CreateColumnMajorIndex, CreateRowMajorIndex, MatrixBuilder.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR MatrixBuilder constructor now takes IsMatrixRowMajor parameter
OLD_API: MatrixBuilder(..., unsigned NumCols)
NEW_API: MatrixBuilder(..., unsigned NumCols, bool IsMatrixRowMajor = false, Value *NumColsV = ...)
GREP_PATTERNS: MatrixBuilder, IsMatrixRowMajor, MatrixBuilder.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Instruction isCommutableOperand method added
OLD_API: (no isCommutableOperand)
NEW_API: LLVM_ABI bool isCommutableOperand(unsigned Op) const
GREP_PATTERNS: isCommutableOperand, Instruction.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR IntrinsicInst now declares commutative operand count
OLD_API: (no NumCommutativeOps)
NEW_API: constexpr unsigned NumCommutativeOps = 2
GREP_PATTERNS: NumCommutativeOps, IntrinsicInst.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR DebugInfoFlags added NameIsSimplified flag
OLD_API: HANDLE_DI_FLAG((1 << 29), Largest)
NEW_API: HANDLE_DI_FLAG((1 << 30), NameIsSimplified), HANDLE_DI_FLAG((1 << 30), Largest)
GREP_PATTERNS: NameIsSimplified, DebugInfoFlags.def
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR DebugInfoMetadata isNameSimplified method added
OLD_API: (no isNameSimplified)
NEW_API: bool isNameSimplified() const
GREP_PATTERNS: isNameSimplified, DebugInfoMetadata.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR FixedMetadataKinds added MD_implicit_ref
OLD_API: (no MD_implicit_ref)
NEW_API: LLVM_FIXED_MD_KIND(MD_implicit_ref, "implicit.ref", 46)
GREP_PATTERNS: MD_implicit_ref, FixedMetadataKinds.def
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR FunctionProperties.def created with comprehensive property definitions
OLD_API: (no FunctionProperties.def)
NEW_API: FUNCTION_PROPERTY and DETAILED_FUNCTION_PROPERTY macros with 40+ properties
GREP_PATTERNS: FUNCTION_PROPERTY, DETAILED_FUNCTION_PROPERTY, FunctionProperties.def
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR IRBuilder CreateSelectFMFWithUnknownProfile method added
OLD_API: (no CreateSelectFMFWithUnknownProfile)
NEW_API: LLVM_ABI Value *CreateSelectFMFWithUnknownProfile(Value *C, Value *True, Value *False, StringRef PassName, ...)
GREP_PATTERNS: CreateSelectFMFWithUnknownProfile, IRBuilder.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Constants operator new/delete changed to use global operators
OLD_API: return User::operator new(S, AllocMarker)
NEW_API: return ::operator new(S)
GREP_PATTERNS: operator new, operator delete, Constants.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Constants getSigned methods now have ImplicitTrunc parameter defaulting to false
OLD_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V)
NEW_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = false)
GREP_PATTERNS: getSigned, ImplicitTrunc, Constants.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Type isTokenLikeTy method now has LLVM_ABI annotation
OLD_API: bool isTokenLikeTy() const
NEW_API: LLVM_ABI bool isTokenLikeTy() const
GREP_PATTERNS: isTokenLikeTy, Type.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR PatternMatch match_fn function simplified to auto return type
OLD_API: template <typename Val, typename Pattern> struct MatchFunctor with match_fn factory
NEW_API: auto match_fn(const Pattern &P)
GREP_PATTERNS: match_fn, MatchFunctor, PatternMatch.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OptBisect refactored to use IntegerInclusiveInterval
OLD_API: int BisectLimit with setLimit(int Limit)
NEW_API: IntegerInclusiveIntervalUtils::IntervalList BisectIntervals with setIntervals
GREP_PATTERNS: BisectLimit, BisectIntervals, setLimit, setIntervals, OptBisect.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR PassManager uses ListSeparator for formatting
OLD_API: bool First = true pattern
NEW_API: ListSeparator LS(",")
GREP_PATTERNS: ListSeparator, PassManager.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR ModuleSummaryIndex uses ListSeparator for formatting
OLD_API: bool First = true, bool FirstInfo = true
NEW_API: ListSeparator LS
GREP_PATTERNS: ListSeparator, ModuleSummaryIndex.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR NVVMIntrinsicUtils added tensormap enum types and print functions
OLD_API: (no tensormap enums)
NEW_API: TensormapElemType, TensormapInterleaveLayout, TensormapSwizzleMode, TensormapSwizzleAtomicity, TensormapFillMode enums with print functions
GREP_PATTERNS: TensormapElemType, printTensormapElemType, NVVMIntrinsicUtils.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT APFloat added fltSemantics struct and related enums
OLD_API: (no fltSemantics struct)
NEW_API: struct fltSemantics with precision, sizeInBits, hasZero, hasSignedRepr, hasSignBitInMSB
GREP_PATTERNS: fltSemantics, fltNonfiniteBehavior, fltNanEncoding, APFloat.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT APFloat added isValidArbitraryFPFormat static method
OLD_API: (no isValidArbitraryFPFormat)
NEW_API: LLVM_ABI static bool isValidArbitraryFPFormat(StringRef Format)
GREP_PATTERNS: isValidArbitraryFPFormat, APFloat.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT APInt added truncSSatU method
OLD_API: (no truncSSatU)
NEW_API: LLVM_ABI APInt truncSSatU(unsigned width) const
GREP_PATTERNS: truncSSatU, APInt.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT Bitset operator< formatting changed
OLD_API: bool operator < (const Bitset &Other)
NEW_API: bool operator<(const Bitset &Other)
GREP_PATTERNS: operator<, Bitset.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT FloatingPointMode added zero/positive zero query methods
OLD_API: (no inputsMayBeZero, outputsMayBeZero, etc.)
NEW_API: constexpr bool inputsMayBeZero(), outputsMayBeZero(), inputsMayBePositiveZero(), outputsMayBePositiveZero()
GREP_PATTERNS: inputsMayBeZero, outputsMayBeZero, FloatingPointMode.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT FloatingPointMode added cannotOrder comparison methods
OLD_API: (no cannotOrderStrictly* methods)
NEW_API: LLVM_ABI bool cannotOrderStrictlyGreater/Less/GreaterEq/LessEq(FPClassTest, FPClassTest, bool OrderedZeroSign)
GREP_PATTERNS: cannotOrderStrictly, FloatingPointMode.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT FoldingSet formatting changed (spacing in class declaration)
OLD_API: class FoldingSetBase { (with specific spacing)
NEW_API: class FoldingSetBase { (reformatted)
GREP_PATTERNS: FoldingSetBase, FoldingSet.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT GenericCycleInfo uses ListSeparator instead of bool First
OLD_API: bool First = true
NEW_API: ListSeparator LS(" ")
GREP_PATTERNS: ListSeparator, GenericCycleInfo.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT STLExtras added search, adjacent_find, and comparison function templates
OLD_API: (no range-based search/adjacent_find)
NEW_API: template search(R1 &&Range1, R2 &&Range2), adjacent_find(R &&Range), equal_to(T &&Arg), not_equal_to(T &&Arg)
GREP_PATTERNS: search, adjacent_find, equal_to, not_equal_to, STLExtras.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT STLForwardCompat added invoke, bind_front, bind_back with constexpr support
OLD_API: (no invoke/bind_front/bind_back in STLForwardCompat)
NEW_API: constexpr invoke, bind_front, bind_back with FnHolder and BindStorage classes
GREP_PATTERNS: invoke, bind_front, bind_back, STLForwardCompat.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT ScopeExit make_scope_exit deprecated in favor of direct constructor
OLD_API: auto scope = make_scope_exit(callable)
NEW_API: auto scope = scope_exit(callable) or scope_exit<callable>()
GREP_PATTERNS: make_scope_exit, scope_exit, ScopeExit.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT StringExtras removed StrInStrNoCase function
OLD_API: LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)
NEW_API: (removed - use StringRef::find_insensitive or equivalent)
GREP_PATTERNS: StrInStrNoCase, StringExtras.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT StringRef added consume_front(char) method
OLD_API: (no consume_front(char))
NEW_API: bool consume_front(char Prefix)
GREP_PATTERNS: consume_front, StringRef.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT TypeSwitch added LogicalResult support
OLD_API: (no LogicalResult specialization)
NEW_API: std::enable_if_t<std::is_constructible_v<ArgT, LogicalResult>> [[nodiscard]] ResultT Default(LogicalResult result)
GREP_PATTERNS: LogicalResult, TypeSwitch.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT iterator added template parameter for random access check
OLD_API: (no Enabled template parameter)
NEW_API: template <bool Enabled = BaseT::IsRandomAccess, ...>
GREP_PATTERNS: IsRandomAccess, iterator.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR BasicBlock added hasInsertionPt method
OLD_API: (no hasInsertionPt)
NEW_API: bool hasInsertionPt() const
GREP_PATTERNS: hasInsertionPt, BasicBlock.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support AMDGPUAddrSpace added getNullPointerValue function
OLD_API: (no getNullPointerValue)
NEW_API: constexpr int64_t getNullPointerValue(unsigned AS)
GREP_PATTERNS: getNullPointerValue, AMDGPUAddrSpace.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support CommandLine changed OptionsMap from StringMap to DenseMap
OLD_API: StringMap<Option *> OptionsMap
NEW_API: DenseMap<StringRef, Option *> OptionsMap
GREP_PATTERNS: OptionsMap, CommandLine.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Compiler added LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT macros
OLD_API: (no LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT_*)
NEW_API: LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT_PUSH, LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT_POP
GREP_PATTERNS: LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT, Compiler.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Compiler added LLVM_NO_UNIQUE_ADDRESS macro
OLD_API: (no LLVM_NO_UNIQUE_ADDRESS)
NEW_API: #define LLVM_NO_UNIQUE_ADDRESS [[no_unique_address]]
GREP_PATTERNS: LLVM_NO_UNIQUE_ADDRESS, Compiler.h
---

CATEGORY: breaking