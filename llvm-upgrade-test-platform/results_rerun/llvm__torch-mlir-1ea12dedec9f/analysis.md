# LLVM Changelog Analysis
**From:** 6d847b1aada5
**To:** 8885b5c06260

## Breaking Changes

- **[mlir]** ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
  - Old: `llvm::ELFAttributeParser`
  - New: `llvm::ELFAttributeParser (base), llvm::ELFCompactAttrParser, llvm::ELFExtendedAttrParser`
  - Grep patterns: ELFAttributeParser, ARMAttributeParser, CSKYAttributeParser, HexagonAttributeParser, MSP430AttributeParser, RISCVAttributeParser
- **[mlir]** AArch64BuildAttrs namespace renamed to AArch64BuildAttributes
  - Old: `AArch64BuildAttrs`
  - New: `AArch64BuildAttributes`
  - Grep patterns: AArch64BuildAttrs, AArch64BuildAttributes
- **[mlir]** Module::TargetTriple changed from std::string to Triple type with move semantics
  - Old: `Module::setTargetTriple(StringRef T)`
  - New: `Module::setTargetTriple(Triple T)`
  - Grep patterns: setTargetTriple, TargetTriple, getTargetABIFromMD
- **[mlir]** ModuleSummaryIndex CfiFunctionDefs/CfiFunctionDecls wrapped in CfiFunctionIndex class
  - Old: `index.CfiFunctionDefs, index.CfiFunctionDecls`
  - New: `index.CfiFunctionDefs.symbols(), index.CfiFunctionDecls.symbols()`
  - Grep patterns: CfiFunctionDefs, CfiFunctionDecls, CfiFunctionIndex, symbols()
- **[mlir]** IRBuilder CreateMinNum/CreateMaxNum signature changed to use FMFSource parameter
  - Old: `CreateMinNum(Value *LHS, Value *RHS, const Twine &Name = "")`
  - New: `CreateMinNum(Value *LHS, Value *RHS, FMFSource FMFSource = {}, const Twine &Name = "")`
  - Grep patterns: CreateMinNum, CreateMaxNum, FMFSource
- **[mlir]** NVGPU dialect TableGen files reorganized from NVGPU.td to NVGPUOps.td and NVGPUTypes.td
  - Old: `NVGPU.td, NVGPUAttrTypes.h.inc, NVGPU.h.inc`
  - New: `NVGPUOps.td, NVGPUTypes.td, NVGPUOps.h.inc, NVGPUTypeDefs.h.inc`
  - Grep patterns: NVGPU.td, NVGPUOps.td, NVGPUTypes.td, NVGPUAttrTypes.h.inc, NVGPUTypeDefs.h.inc
- **[mlir]** AMDGPU dialect extended to support F8E4M3FN and F8E5M2 types in addition to FNUZ variants
  - Old: `FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ]>`
  - New: `FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ, F8E4M3FN, F8E5M2]>`
  - Grep patterns: F8E4M3FNUZ, F8E5M2FNUZ, F8E4M3FN, F8E5M2, ExtPackedFp8Op, PackedTrunc2xFp8Op
- **[mlir]** Bufferization pass names and registration functions changed
  - Old: `createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass`
  - New: `LowerDeallocationsPass, BufferHoistingPass, BufferLoopHoistingPass, EmptyTensorToAllocTensorPass, OneShotBufferizePass, EmptyTensorEliminationPass`
  - Grep patterns: createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass, LowerDeallocationsPass, BufferHoistingPass
- **[mlir]** GPU kernel outlining pass moved from function to module scope
  - Old: `createGpuKernelOutliningPass(StringRef dataLayoutStr = StringRef())`
  - New: `GpuKernelOutliningPass : Pass<"gpu-kernel-outlining", "ModuleOp">`
  - Grep patterns: createGpuKernelOutliningPass, GpuKernelOutliningPass, gpu-kernel-outlining
- **[mlir]** ConvertToLLVMPattern refactored with split match and rewrite methods
  - Old: `ConvertToLLVMPattern::rewrite(Operation *op, ArrayRef<Value> operands, PatternRewriter &rewriter)`
  - New: `ConvertToLLVMPattern::rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter)`
  - Grep patterns: ConvertToLLVMPattern, SplitMatchAndRewrite, ConversionSplitMatchAndRewriteImpl
- **[mlir]** RewritePattern refactored with split match and rewrite virtual methods
  - Old: `RewritePattern::match(Operation *op), RewritePattern::rewrite(Operation *op, PatternRewriter &rewriter)`
  - New: `SplitMatchAndRewriteImpl<RewritePattern>::match(Operation *op), SplitMatchAndRewriteImpl<RewritePattern>::rewrite(Operation *op, PatternRewriter &rewriter)`
  - Grep patterns: RewritePattern, SplitMatchAndRewrite, SplitMatchAndRewriteImpl
- **[mlir]** Affine analysis API changed to return LogicalResult for addInductionVarOrTerminalSymbol
  - Old: `void addInductionVarOrTerminalSymbol(Value val)`
  - New: `LogicalResult addInductionVarOrTerminalSymbol(Value val)`
  - Grep patterns: addInductionVarOrTerminalSymbol, AffineStructures
- **[mlir]** Affine analysis getConstantBoundOnDimSize signature changed to use SmallVectorImpl<AffineMap>
  - Old: `getConstantBoundOnDimSize(unsigned pos, SmallVectorImpl<int64_t> *lb = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)`
  - New: `getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr)`
  - Grep patterns: getConstantBoundOnDimSize, FlatLinearValueConstraints, IntegerRelation
- **[mlir]** Affine analysis utility functions signature expanded with dropLocalVars and dropOuterIVs parameters
  - Old: `getAffineForLoopBounds(AffineForOp forOp, SmallVectorImpl<int64_t> *lbs = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)`
  - New: `getAffineForLoopBounds(AffineForOp forOp, SmallVectorImpl<AffineMap> *lbs = nullptr, bool dropLocalVars = true, bool dropOuterIVs = true)`
  - Grep patterns: getAffineForLoopBounds, dropLocalVars, dropOuterIVs, AffineUtils
- **[mlir]** TOSA dialect zero-point attributes changed from OptionalAttr<I32Attr> to FailureOr<int64_t> methods
  - Old: `OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getOutputZeroPoint()`
  - Grep patterns: input_zp, output_zp, getInputZeroPoint, getOutputZeroPoint, verifyInputZeroPoint, verifyOutputZeroPoint
- **[mlir]** TOSA ConvOp and MatMulOp zero-point API changed to FailureOr methods
  - Old: `LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()`
  - Grep patterns: getInputZeroPoint, getWeightZeroPoint, ConvOp, MatMulOp, TosaOps.td
- **[mlir]** TOSA MatMulOp zero-point API changed to FailureOr methods
  - Old: `LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()`
  - Grep patterns: MatMulOp, getInputZeroPoint, getWeightZeroPoint
- **[mlir]** TOSA FullyConnectedOp zero-point API changed to FailureOr methods
  - Old: `LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()`
  - Grep patterns: FullyConnectedOp, getInputZeroPoint, getWeightZeroPoint
- **[mlir]** TOSA ArithmeticRightShiftOp zero-point API changed to FailureOr methods
  - Old: `LogicalResult getAZeroPoint(int64_t &zp), LogicalResult getBZeroPoint(int64_t &zp)`
  - New: `FailureOr<int64_t> getAZeroPoint(), FailureOr<int64_t> getBZeroPoint()`
  - Grep patterns: ArithmeticRightShiftOp, getAZeroPoint, getBZeroPoint, verifyAZeroPoint, verifyBZeroPoint
- **[mlir]** TOSA CastOp documentation updated to include fp16 conversions
  - Old: `Cast documentation with limited type conversions`
  - New: `Cast documentation expanded with fp16 to/from int conversions and bf16 conversions`
  - Grep patterns: CastOp, float16, float32
- **[mlir]** TOSA PadOp signature changed removing pad_const and input_zp attributes
  - Old: `Optional<Tosa_ScalarTensor>:$pad_const, OptionalAttr<I32Attr>:$input_zp`
  - New: `Attributes removed, pad_const handled differently`
  - Grep patterns: pad_const, input_zp
- **[mlir]** TOSA ConversionUtils getConstShapeValue renamed to getConstShapeValues
  - Old: `bool getConstShapeValue(Operation *op, llvm::SmallVector<int64_t> &result_shape)`
  - New: `bool getConstShapeValues(Operation *op, llvm::SmallVector<int64_t> &result_shape)`
  - Grep patterns: getConstShapeValue, getConstShapeValues, ConversionUtils
- **[mlir]** TOSA QuantUtils computeMultiplierAndShift return type changed from void to bool
  - Old: `void computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)`
  - New: `bool computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)`
  - Grep patterns: computeMultiplierAndShift, QuantUtils
- **[mlir]** Vector dialect LoweringPatterns header reorganized
  - Old: `mlir/Dialect/Vector/Transforms/LoweringPatterns.h with populateVectorTransposeLoweringPatterns`
  - New: `mlir/Dialect/Vector/Transforms/LoweringPatterns.h includes VectorRewritePatterns.h`
  - Grep patterns: populateVectorTransposeLoweringPatterns, LoweringPatterns, VectorRewritePatterns
- **[mlir]** Mesh dialect ShardingInterface changed dims parameter from ArrayRef<int64_t> to ArrayRef<Value> with dynamic support
  - Old: `OpBuilder<(ins "ArrayRef<int64_t>":$shape, "Value":$sharding, "Value":$device)>`
  - New: `OpBuilder<(ins "ArrayRef<int64_t>":$dims, "ArrayRef<Value>":$dims_dyn, "Value":$sharding, "ValueRange":$device)>`
  - Grep patterns: ShardingInterface, dims_dyn, device
- **[mlir]** ROCDL dialect extended vector types to include V2F16Type and V2BF16Type
  - Old: `ROCDL_V2I16Type only`
  - New: `ROCDL_V2I16Type, ROCDL_V2F16Type, ROCDL_V2BF16Type`
  - Grep patterns: ROCDL_V2I16Type, ROCDL_V2F16Type, ROCDL_V2BF16Type, ROCDLOps.td
- **[mlir]** IR OpImplementation moved OpAsm type definitions to OpAsmSupport.h
  - Old: `OpAsmSetNameFn, OpAsmSetValueNameFn, OpAsmSetBlockNameFn, AliasResult in OpImplementation.h`
  - New: `Definitions moved to OpAsmSupport.h, OpAsmAliasResult replaces AliasResult`
  - Grep patterns: OpAsmSetNameFn, OpAsmSetValueNameFn, OpAsmSetBlockNameFn, AliasResult, OpAsmAliasResult, OpAsmSupport.h
- **[llvm]** STLExtras changed std::begin/std::end to adl_begin/adl_end in range-based loops
  - Old: `auto B = std::begin(C), E = std::end(C)`
  - New: `auto B = adl_begin(C), E = adl_end(C)`
  - Grep patterns: std::begin, std::end, adl_begin, adl_end, STLExtras.h
- **[llvm]** IR Analysis removed template preserve/abandon methods in favor of non-template versions
  - Old: `template <typename AnalysisT> void preserve(), template <typename AnalysisSetT> void preserveSet(), template <typename AnalysisT> void abandon()`
  - New: `void preserve(AnalysisKey *ID), void preserveSet(AnalysisSetKey *ID), void abandon(AnalysisKey *ID)`
  - Grep patterns: preserve, preserveSet, abandon, Analysis.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
OLD_API: llvm::ELFAttributeParser
NEW_API: llvm::ELFAttributeParser (base), llvm::ELFCompactAttrParser, llvm::ELFExtendedAttrParser
GREP_PATTERNS: ELFAttributeParser, ARMAttributeParser, CSKYAttributeParser, HexagonAttributeParser, MSP430AttributeParser, RISCVAttributeParser
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AArch64BuildAttrs namespace renamed to AArch64BuildAttributes
OLD_API: AArch64BuildAttrs
NEW_API: AArch64BuildAttributes
GREP_PATTERNS: AArch64BuildAttrs, AArch64BuildAttributes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Module::TargetTriple changed from std::string to Triple type with move semantics
OLD_API: Module::setTargetTriple(StringRef T)
NEW_API: Module::setTargetTriple(Triple T)
GREP_PATTERNS: setTargetTriple, TargetTriple, getTargetABIFromMD
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ModuleSummaryIndex CfiFunctionDefs/CfiFunctionDecls wrapped in CfiFunctionIndex class
OLD_API: index.CfiFunctionDefs, index.CfiFunctionDecls
NEW_API: index.CfiFunctionDefs.symbols(), index.CfiFunctionDecls.symbols()
GREP_PATTERNS: CfiFunctionDefs, CfiFunctionDecls, CfiFunctionIndex, symbols()
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IRBuilder CreateMinNum/CreateMaxNum signature changed to use FMFSource parameter
OLD_API: CreateMinNum(Value *LHS, Value *RHS, const Twine &Name = "")
NEW_API: CreateMinNum(Value *LHS, Value *RHS, FMFSource FMFSource = {}, const Twine &Name = "")
GREP_PATTERNS: CreateMinNum, CreateMaxNum, FMFSource
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect TableGen files reorganized from NVGPU.td to NVGPUOps.td and NVGPUTypes.td
OLD_API: NVGPU.td, NVGPUAttrTypes.h.inc, NVGPU.h.inc
NEW_API: NVGPUOps.td, NVGPUTypes.td, NVGPUOps.h.inc, NVGPUTypeDefs.h.inc
GREP_PATTERNS: NVGPU.td, NVGPUOps.td, NVGPUTypes.td, NVGPUAttrTypes.h.inc, NVGPUTypeDefs.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect extended to support F8E4M3FN and F8E5M2 types in addition to FNUZ variants
OLD_API: FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ]>
NEW_API: FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ, F8E4M3FN, F8E5M2]>
GREP_PATTERNS: F8E4M3FNUZ, F8E5M2FNUZ, F8E4M3FN, F8E5M2, ExtPackedFp8Op, PackedTrunc2xFp8Op
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization pass names and registration functions changed
OLD_API: createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass
NEW_API: LowerDeallocationsPass, BufferHoistingPass, BufferLoopHoistingPass, EmptyTensorToAllocTensorPass, OneShotBufferizePass, EmptyTensorEliminationPass
GREP_PATTERNS: createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass, LowerDeallocationsPass, BufferHoistingPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU kernel outlining pass moved from function to module scope
OLD_API: createGpuKernelOutliningPass(StringRef dataLayoutStr = StringRef())
NEW_API: GpuKernelOutliningPass : Pass<"gpu-kernel-outlining", "ModuleOp">
GREP_PATTERNS: createGpuKernelOutliningPass, GpuKernelOutliningPass, gpu-kernel-outlining
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConvertToLLVMPattern refactored with split match and rewrite methods
OLD_API: ConvertToLLVMPattern::rewrite(Operation *op, ArrayRef<Value> operands, PatternRewriter &rewriter)
NEW_API: ConvertToLLVMPattern::rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter)
GREP_PATTERNS: ConvertToLLVMPattern, SplitMatchAndRewrite, ConversionSplitMatchAndRewriteImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RewritePattern refactored with split match and rewrite virtual methods
OLD_API: RewritePattern::match(Operation *op), RewritePattern::rewrite(Operation *op, PatternRewriter &rewriter)
NEW_API: SplitMatchAndRewriteImpl<RewritePattern>::match(Operation *op), SplitMatchAndRewriteImpl<RewritePattern>::rewrite(Operation *op, PatternRewriter &rewriter)
GREP_PATTERNS: RewritePattern, SplitMatchAndRewrite, SplitMatchAndRewriteImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis API changed to return LogicalResult for addInductionVarOrTerminalSymbol
OLD_API: void addInductionVarOrTerminalSymbol(Value val)
NEW_API: LogicalResult addInductionVarOrTerminalSymbol(Value val)
GREP_PATTERNS: addInductionVarOrTerminalSymbol, AffineStructures
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis getConstantBoundOnDimSize signature changed to use SmallVectorImpl<AffineMap>
OLD_API: getConstantBoundOnDimSize(unsigned pos, SmallVectorImpl<int64_t> *lb = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)
NEW_API: getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr)
GREP_PATTERNS: getConstantBoundOnDimSize, FlatLinearValueConstraints, IntegerRelation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis utility functions signature expanded with dropLocalVars and dropOuterIVs parameters
OLD_API: getAffineForLoopBounds(AffineForOp forOp, SmallVectorImpl<int64_t> *lbs = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)
NEW_API: getAffineForLoopBounds(AffineForOp forOp, SmallVectorImpl<AffineMap> *lbs = nullptr, bool dropLocalVars = true, bool dropOuterIVs = true)
GREP_PATTERNS: getAffineForLoopBounds, dropLocalVars, dropOuterIVs, AffineUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine IR added getAffineAnalysisScope function
OLD_API: N/A
NEW_API: Region *getAffineAnalysisScope(Operation *op)
GREP_PATTERNS: getAffineAnalysisScope, AffineOps.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect zero-point attributes changed from OptionalAttr<I32Attr> to FailureOr<int64_t> methods
OLD_API: OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getOutputZeroPoint()
GREP_PATTERNS: input_zp, output_zp, getInputZeroPoint, getOutputZeroPoint, verifyInputZeroPoint, verifyOutputZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConvOp and MatMulOp zero-point API changed to FailureOr methods
OLD_API: LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()
GREP_PATTERNS: getInputZeroPoint, getWeightZeroPoint, ConvOp, MatMulOp, TosaOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA MatMulOp zero-point API changed to FailureOr methods
OLD_API: LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()
GREP_PATTERNS: MatMulOp, getInputZeroPoint, getWeightZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA FullyConnectedOp zero-point API changed to FailureOr methods
OLD_API: LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()
GREP_PATTERNS: FullyConnectedOp, getInputZeroPoint, getWeightZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ArithmeticRightShiftOp zero-point API changed to FailureOr methods
OLD_API: LogicalResult getAZeroPoint(int64_t &zp), LogicalResult getBZeroPoint(int64_t &zp)
NEW_API: FailureOr<int64_t> getAZeroPoint(), FailureOr<int64_t> getBZeroPoint()
GREP_PATTERNS: ArithmeticRightShiftOp, getAZeroPoint, getBZeroPoint, verifyAZeroPoint, verifyBZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA CastOp documentation updated to include fp16 conversions
OLD_API: Cast documentation with limited type conversions
NEW_API: Cast documentation expanded with fp16 to/from int conversions and bf16 conversions
GREP_PATTERNS: CastOp, fp16, bf16, float16, float32
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA PadOp signature changed removing pad_const and input_zp attributes
OLD_API: Optional<Tosa_ScalarTensor>:$pad_const, OptionalAttr<I32Attr>:$input_zp
NEW_API: Attributes removed, pad_const handled differently
GREP_PATTERNS: PadOp, pad_const, input_zp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConversionUtils getConstShapeValue renamed to getConstShapeValues
OLD_API: bool getConstShapeValue(Operation *op, llvm::SmallVector<int64_t> &result_shape)
NEW_API: bool getConstShapeValues(Operation *op, llvm::SmallVector<int64_t> &result_shape)
GREP_PATTERNS: getConstShapeValue, getConstShapeValues, ConversionUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA QuantUtils computeMultiplierAndShift return type changed from void to bool
OLD_API: void computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)
NEW_API: bool computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)
GREP_PATTERNS: computeMultiplierAndShift, QuantUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA QuantUtils added getConstTensorInt template helper function
OLD_API: N/A
NEW_API: Value getConstTensorInt(OpBuilder &builder, Location loc, ArrayRef<IntType> vec)
GREP_PATTERNS: getConstTensorInt, QuantUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA TosaOps added createPadConstTensor helper function
OLD_API: N/A
NEW_API: Value createPadConstTensor(OpBuilder &builder, Location loc, Value src, ...)
GREP_PATTERNS: createPadConstTensor, TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect LoweringPatterns header reorganized
OLD_API: mlir/Dialect/Vector/Transforms/LoweringPatterns.h with populateVectorTransposeLoweringPatterns
NEW_API: mlir/Dialect/Vector/Transforms/LoweringPatterns.h includes VectorRewritePatterns.h
GREP_PATTERNS: populateVectorTransposeLoweringPatterns, LoweringPatterns, VectorRewritePatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect ShardingInterface changed dims parameter from ArrayRef<int64_t> to ArrayRef<Value> with dynamic support
OLD_API: OpBuilder<(ins "ArrayRef<int64_t>":$shape, "Value":$sharding, "Value":$device)>
NEW_API: OpBuilder<(ins "ArrayRef<int64_t>":$dims, "ArrayRef<Value>":$dims_dyn, "Value":$sharding, "ValueRange":$device)>
GREP_PATTERNS: ShardingInterface, dims, dims_dyn, device, Mesh
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect added arg_attrs and res_attrs optional attributes to call operations
OLD_API: OptionalAttr<ArrayAttr>:$op_bundle_tags
NEW_API: OptionalAttr<ArrayAttr>:$op_bundle_tags, OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: arg_attrs, res_attrs, op_bundle_tags, LLVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect added getElementTypeAttrName static method
OLD_API: N/A
NEW_API: static StringRef getElementTypeAttrName() { return "llvm.elementtype"; }
GREP_PATTERNS: getElementTypeAttrName, LLVMDialect.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect added new scale and convert operations for FP8/BF8 types
OLD_API: N/A
NEW_API: rocdl.mfma.scale.f16.f8, rocdl.mfma.scale.bf16.f8, rocdl.mfma.scale.bf16.bf8, rocdl.mfma.scale.f16.bf8
GREP_PATTERNS: scale_f16_f8, scale_bf16_f8, scale_bf16_bf8, scale_f16_bf8, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect extended vector types to include V2F16Type and V2BF16Type
OLD_API: ROCDL_V2I16Type only
NEW_API: ROCDL_V2I16Type, ROCDL_V2F16Type, ROCDL_V2BF16Type
GREP_PATTERNS: ROCDL_V2I16Type, ROCDL_V2F16Type, ROCDL_V2BF16Type, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect added getManglingModeIdentifier method
OLD_API: N/A
NEW_API: StringAttr getManglingModeIdentifier(MLIRContext *context) const
GREP_PATTERNS: getManglingModeIdentifier, DLTIAttrs.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect added constexpr StringLiteral in base definition
OLD_API: N/A
NEW_API: constexpr const static ::llvm::StringLiteral
GREP_PATTERNS: StringLiteral, DLTIBase.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect added numHasDeviceAddrBlockArgs method
OLD_API: N/A
NEW_API: unsigned numHasDeviceAddrBlockArgs()
GREP_PATTERNS: numHasDeviceAddrBlockArgs, OpenMPClauses.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect added populateBubbleUpExtractSliceOpPatterns function
OLD_API: N/A
NEW_API: void populateBubbleUpExtractSliceOpPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateBubbleUpExtractSliceOpPatterns, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion passes added vector contract and transpose lowering options
OLD_API: N/A
NEW_API: clEnumValN for Dot, Matmul, OuterProduct, ParallelArith, EltWise, Flat, Shuffle1D, Shuffle16x16
GREP_PATTERNS: VectorContractLowering, VectorTransposeLowering, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpDefinition EmptyProperties added equality operators
OLD_API: struct EmptyProperties {}
NEW_API: struct EmptyProperties { bool operator==(const EmptyProperties &) const { return true; } bool operator!=(const EmptyProperties &) const { return false; } }
GREP_PATTERNS: EmptyProperties, operator==, operator!=
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpImplementation moved OpAsm type definitions to OpAsmSupport.h
OLD_API: OpAsmSetNameFn, OpAsmSetValueNameFn, OpAsmSetBlockNameFn, AliasResult in OpImplementation.h
NEW_API: Definitions moved to OpAsmSupport.h, OpAsmAliasResult replaces AliasResult
GREP_PATTERNS: OpAsmSetNameFn, OpAsmSetValueNameFn, OpAsmSetBlockNameFn, AliasResult, OpAsmAliasResult, OpAsmSupport.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinAttributes added OpAsmAliasResult getAlias method
OLD_API: N/A
NEW_API: ::mlir::OpAsmAliasResult getAlias(::llvm::raw_ostream &os) const
GREP_PATTERNS: getAlias, OpAsmAliasResult, BuiltinAttributes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinTypeInterfaces now includes OpAsmSupport.h and OpAsmTypeInterface.h.inc
OLD_API: N/A
NEW_API: #include "mlir/IR/OpAsmSupport.h", #include "mlir/IR/OpAsmTypeInterface.h.inc"
GREP_PATTERNS: OpAsmSupport.h, OpAsmTypeInterface.h.inc, BuiltinTypeInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinAttributeInterfaces now includes OpAsmAttrInterface.h.inc
OLD_API: N/A
NEW_API: #include "mlir/IR/OpAsmAttrInterface.h.inc"
GREP_PATTERNS: OpAsmAttrInterface.h.inc, BuiltinAttributeInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OperationSupport added useProperties method and printNameLocAsPrefix method
OLD_API: N/A
NEW_API: void useProperties(T &newProperties), OpPrintingFlags &printNameLocAsPrefix(bool enable = true)
GREP_PATTERNS: useProperties, printNameLocAsPrefix, OperationSupport.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Types added isFloat methods
OLD_API: N/A
NEW_API: bool isFloat() const, bool isFloat(unsigned width) const
GREP_PATTERNS: isFloat, Types.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataLayout interfaces added getDefaultManglingMode and getManglingMode methods
OLD_API: N/A
NEW_API: Attribute getDefaultManglingMode(DataLayoutEntryInterface entry), Attribute getManglingMode() const
GREP_PATTERNS: getDefaultManglingMode, getManglingMode, DataLayoutInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces added removeResultAttr method
OLD_API: N/A
NEW_API: ::mlir::Attribute removeResultAttr(unsigned index, ::llvm::StringRef name)
GREP_PATTERNS: removeResultAttr, FunctionInterfaces.td
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras changed std::begin/std::end to adl_begin/adl_end in range-based loops
OLD_API: auto B = std::begin(C), E = std::end(C)
NEW_API: auto B = adl_begin(C), E = adl_end(C)
GREP_PATTERNS: std::begin, std::end, adl_begin, adl_end, STLExtras.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: bit.h added include for std::size_t
OLD_API: N/A
NEW_API: #include <cstddef> // for std::size_t
GREP_PATTERNS: cstddef, bit.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Analysis removed template preserve/abandon methods in favor of non-template versions
OLD_API: template <typename AnalysisT> void preserve(), template <typename AnalysisSetT> void preserveSet(), template <typename AnalysisT> void abandon()
NEW_API: void preserve(AnalysisKey *ID), void preserveSet(AnalysisSetKey *ID), void abandon(AnalysisKey *ID)
GREP_PATTERNS: preserve, preserveSet, abandon, Analysis.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat added friend class IEEEFloatUnitTestHelper and inline DoubleAPFloat destructor
OLD_API: N/A
NEW_API: friend class IEEEFloatUnitTestHelper, inline DoubleAPFloat::~DoubleAPFloat() { delete[] Floats; }
GREP_PATTERNS: IEEEFloatUnitTestHelper, DoubleAPFloat, APFloat.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls added BF16 conversion libcalls
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(SINTTOFP_I64_BF16, "__floatdibf"), HANDLE_LIBCALL(UINTTOFP_I64_BF16, "__floatundibf")
GREP_PATTERNS: SINTTOFP_I64_BF16, UINTTOFP_I64_BF16, __floatdibf, __floatundibf, RuntimeLibcalls.def
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ErrorOr added include for std::reference_wrapper
OLD_API: N/A
NEW_API: #include <functional> // for std::reference_wrapper
GREP_PATTERNS: reference_wrapper, ErrorOr.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support thread.h added includes for tuple and utility
OLD_API: N/A
NEW_API: #include <tuple>, #include <utility>
GREP_PATTERNS: tuple, utility, thread.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support AArch64AttributeParser created as new class extending ELFExtendedAttrParser
OLD_API: N/A
NEW_API: class AArch64AttributeParser : public ELFExtendedAttrParser
GREP_PATTERNS: AArch64AttributeParser, ELFExtendedAttrParser, AArch64AttributeParser.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ELFAttributes added BuildAttributeItem and BuildAttributeSubSection structures
OLD_API: N/A
NEW_API: struct BuildAttributeItem, struct BuildAttributeSubSection, struct SubsectionAndTagToTagName
GREP_PATTERNS: BuildAttributeItem, BuildAttributeSubSection, SubsectionAndTagToTagName, ELFAttributes.h
---