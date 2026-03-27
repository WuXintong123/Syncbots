# LLVM Changelog Analysis
**From:** 3963d2148292
**To:** 2619c2ed584c

## Breaking Changes

- **[mlir]** MLIR pattern rewrite API split into match and rewrite methods
  - Old: `RewritePattern::rewrite(Operation *op, PatternRewriter &rewriter)`
  - New: `RewritePattern::match(SourceOp op) + RewritePattern::rewrite(SourceOp op, PatternRewriter &rewriter)`
  - Grep patterns: RewritePattern, matchAndRewrite, SplitMatchAndRewrite
- **[mlir]** ConversionPattern rewrite API split into match and rewrite methods
  - Old: `ConversionPattern::rewrite(Operation *op, ArrayRef<Value> operands, ConversionPatternRewriter &rewriter)`
  - New: `ConversionPattern::match(SourceOp op) + ConversionPattern::rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter)`
  - Grep patterns: ConversionPattern, rewrite, OpAdaptor
- **[mlir]** NVGPU dialect split ops and types into separate TableGen files
  - Old: `mlir/Dialect/NVGPU/IR/NVGPU.td`
  - New: `mlir/Dialect/NVGPU/IR/NVGPUOps.td + mlir/Dialect/NVGPU/IR/NVGPUTypes.td`
  - Grep patterns: NVGPU.td, NVGPUOps.td, NVGPUTypes.td, NVGPUOps.h.inc, NVGPUTypeDefs.h.inc
- **[mlir]** NVGPU dialect header includes updated for split files
  - Old: `#include "mlir/Dialect/NVGPU/IR/NVGPU.h.inc"`
  - New: `#include "mlir/Dialect/NVGPU/IR/NVGPUOps.h.inc"`
  - Grep patterns: NVGPU.h.inc, NVGPUOps.h.inc, NVGPUTypes.h.inc, NVGPUTypeDefs.h.inc
- **[mlir]** TOSA zero-point API changed from attributes to computed values
  - Old: `OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getOutputZeroPoint()`
  - Grep patterns: getInputZeroPoint, getOutputZeroPoint, input_zp, output_zp
- **[mlir]** TOSA ConvOp zero-point API changed from attributes to computed values
  - Old: `LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()`
  - Grep patterns: getInputZeroPoint, getWeightZeroPoint, ConvOp, MatMulOp
- **[mlir]** TOSA ConstShapeOp helper function renamed
  - Old: `bool getConstShapeValue(Operation *op, llvm::SmallVector<int64_t> &result_shape)`
  - New: `bool getConstShapeValues(Operation *op, llvm::SmallVector<int64_t> &result_shape)`
  - Grep patterns: getConstShapeValue, getConstShapeValues
- **[mlir]** TOSA quantization multiplier/shift computation now returns bool
  - Old: `void computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)`
  - New: `bool computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)`
  - Grep patterns: computeMultiplierAndShift
- **[mlir]** TOSA CastOp documentation updated for FP16/BF16 conversions
  - Old: `Cast supports int8/int16/int32/bool conversions`
  - New: `Cast supports fp16/bf16/int8/int16/int32/bool conversions with expanded table`
  - Grep patterns: CastOp, float16
- **[mlir]** Affine MemRefRegion compute API extended with projection options
  - Old: `LogicalResult compute(Operation *op, unsigned loopDepth, const ComputationSliceState *sliceState = nullptr, bool addMemRefDimBounds = true)`
  - New: `LogicalResult compute(Operation *op, unsigned loopDepth, const ComputationSliceState *sliceState = nullptr, bool addMemRefDimBounds = true, bool dropLocalVars = true, bool dropOuterIVs = true)`
  - Grep patterns: MemRefRegion::compute, dropLocalVars, dropOuterIVs
- **[mlir]** Affine getConstantBoundOnDimSize API changed return type and parameters
  - Old: `LogicalResult getConstantBoundOnDimSize(unsigned pos, SmallVectorImpl<int64_t> *lb = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)`
  - New: `FailureOr<int64_t> getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr)`
  - Grep patterns: getConstantBoundOnDimSize, minLbPos, minUbPos
- **[mlir]** Affine getConstantBounds API changed return type and parameters
  - Old: `LogicalResult getConstantBounds(unsigned pos, std::vector<SmallVector<int64_t, 4>> *lbs = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)`
  - New: `FailureOr<SmallVector<int64_t, 4>> getConstantBounds(unsigned pos, SmallVectorImpl<AffineMap> *lbs = nullptr)`
  - Grep patterns: getConstantBounds, lbDivisors, AffineMap
- **[mlir]** LLVM IR Analysis preserve/abandon API removed
  - Old: `template <typename AnalysisT> void preserve(), void preserve(AnalysisKey *ID), template <typename AnalysisSetT> void preserveSet(), void abandon(AnalysisKey *ID)`
  - New: `Methods removed from IR/Analysis.h`
  - Grep patterns: preserve, abandon, AnalysisKey
- **[llvm]** Module TargetTriple changed from string to Triple type
  - Old: `std::string TargetTriple, void setTargetTriple(StringRef T)`
  - New: `Triple TargetTriple, void setTargetTriple(Triple T)`
  - Grep patterns: setTargetTriple, TargetTriple, getTargetABIFromMD
- **[llvm]** CachedFileStream destructor now requires commit() call
  - Old: `virtual ~CachedFileStream() = default`
  - New: `virtual Error commit(), bool Committed, virtual ~CachedFileStream() with commit check`
  - Grep patterns: CachedFileStream, commit, Committed
- **[mlir]** LLVMIR call op now supports arg_attrs and res_attrs
  - Old: `OptionalAttr<ArrayAttr>:$op_bundle_tags`
  - New: `OptionalAttr<ArrayAttr>:$op_bundle_tags, OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs`
  - Grep patterns: llvm.call, op_bundle_tags
- **[mlir]** GPU kernel outlining pass signature changed
  - Old: `std::unique_ptr<Pass> createGpuKernelOutliningPass(StringRef dataLayoutStr = StringRef())`
  - New: `Pass<"gpu-kernel-outlining", "ModuleOp"> GpuKernelOutliningPass`
  - Grep patterns: createGpuKernelOutliningPass, GpuKernelOutliningPass, gpu-kernel-outlining
- **[mlir]** Mesh ShardingInterface OpBuilder signature changed
  - Old: `OpBuilder<(ins "ArrayRef<int64_t>":$shape, "Value":$sharding, "Value":$device)>`
  - New: `OpBuilder<(ins "ArrayRef<int64_t>":$dims, "ArrayRef<Value>":$dims_dyn, "Value":$sharding, "ValueRange":$device)>`
  - Grep patterns: ShardingInterface, dims_dyn, device
- **[mlir]** TOSA Pad op signature changed
  - Old: `Optional<Tosa_ScalarTensor>:$pad_const, OptionalAttr<I32Attr>:$input_zp`
  - New: `Removed pad_const and input_zp attributes`
  - Grep patterns: pad_const, input_zp
- **[mlir]** IR OpAsmSupport header created with alias result types
  - Old: `enum class AliasResult, using OpAsmSetNameFn in OpImplementation.h`
  - New: `enum class OpAsmAliasResult in OpAsmSupport.h, using AliasResult = OpAsmAliasResult`
  - Grep patterns: OpAsmSupport.h, OpAsmAliasResult, AliasResult
- **[llvm]** APFloat DoubleAPFloat destructor now inline
  - Old: `~DoubleAPFloat() (implicit)`
  - New: `inline DoubleAPFloat::~DoubleAPFloat() { delete[] Floats; }`
  - Grep patterns: DoubleAPFloat, ~DoubleAPFloat
- **[mlir]** Conversion LLVMCommon Pattern API refactored with split match/rewrite
  - Old: `void rewrite(Operation *op, ArrayRef<Value> operands, ConversionPatternRewriter &rewriter), LogicalResult match(Operation *op)`
  - New: `virtual LogicalResult match(SourceOp op), virtual void rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter)`
  - Grep patterns: ConversionPattern, rewrite, OpAdaptor, SplitMatchAndRewrite
- **[mlir]** Transforms DialectConversion ConversionPattern API refactored
  - Old: `virtual void rewrite(Operation *op, ArrayRef<Value> operands, ConversionPatternRewriter &rewriter), virtual void rewrite(Operation *op, ArrayRef<ValueRange> operands, ConversionPatternRewriter &rewriter)`
  - New: `virtual void rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter), virtual void rewrite(SourceOp op, OneToNOpAdaptor adaptor, ConversionPatternRewriter &rewriter)`
  - Grep patterns: ConversionPattern, rewrite, OpAdaptor, OneToNOpAdaptor, ConversionSplitMatchAndRewriteImpl

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR pattern rewrite API split into match and rewrite methods
OLD_API: RewritePattern::rewrite(Operation *op, PatternRewriter &rewriter)
NEW_API: RewritePattern::match(SourceOp op) + RewritePattern::rewrite(SourceOp op, PatternRewriter &rewriter)
GREP_PATTERNS: RewritePattern, matchAndRewrite, SplitMatchAndRewrite
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConversionPattern rewrite API split into match and rewrite methods
OLD_API: ConversionPattern::rewrite(Operation *op, ArrayRef<Value> operands, ConversionPatternRewriter &rewriter)
NEW_API: ConversionPattern::match(SourceOp op) + ConversionPattern::rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter)
GREP_PATTERNS: ConversionPattern, rewrite, match, OpAdaptor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect split ops and types into separate TableGen files
OLD_API: mlir/Dialect/NVGPU/IR/NVGPU.td
NEW_API: mlir/Dialect/NVGPU/IR/NVGPUOps.td + mlir/Dialect/NVGPU/IR/NVGPUTypes.td
GREP_PATTERNS: NVGPU.td, NVGPUOps.td, NVGPUTypes.td, NVGPUOps.h.inc, NVGPUTypeDefs.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect header includes updated for split files
OLD_API: #include "mlir/Dialect/NVGPU/IR/NVGPU.h.inc"
NEW_API: #include "mlir/Dialect/NVGPU/IR/NVGPUOps.h.inc"
GREP_PATTERNS: NVGPU.h.inc, NVGPUOps.h.inc, NVGPUTypes.h.inc, NVGPUTypeDefs.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA zero-point API changed from attributes to computed values
OLD_API: OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getOutputZeroPoint()
GREP_PATTERNS: getInputZeroPoint, getOutputZeroPoint, input_zp, output_zp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConvOp zero-point API changed from attributes to computed values
OLD_API: LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp)
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getWeightZeroPoint()
GREP_PATTERNS: getInputZeroPoint, getWeightZeroPoint, ConvOp, MatMulOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConstShapeOp helper function renamed
OLD_API: bool getConstShapeValue(Operation *op, llvm::SmallVector<int64_t> &result_shape)
NEW_API: bool getConstShapeValues(Operation *op, llvm::SmallVector<int64_t> &result_shape)
GREP_PATTERNS: getConstShapeValue, getConstShapeValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA quantization multiplier/shift computation now returns bool
OLD_API: void computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)
NEW_API: bool computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)
GREP_PATTERNS: computeMultiplierAndShift
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA CastOp documentation updated for FP16/BF16 conversions
OLD_API: Cast supports int8/int16/int32/bool conversions
NEW_API: Cast supports fp16/bf16/int8/int16/int32/bool conversions with expanded table
GREP_PATTERNS: CastOp, fp16, bf16, float16
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine MemRefRegion compute API extended with projection options
OLD_API: LogicalResult compute(Operation *op, unsigned loopDepth, const ComputationSliceState *sliceState = nullptr, bool addMemRefDimBounds = true)
NEW_API: LogicalResult compute(Operation *op, unsigned loopDepth, const ComputationSliceState *sliceState = nullptr, bool addMemRefDimBounds = true, bool dropLocalVars = true, bool dropOuterIVs = true)
GREP_PATTERNS: MemRefRegion::compute, dropLocalVars, dropOuterIVs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine getConstantBoundOnDimSize API changed return type and parameters
OLD_API: LogicalResult getConstantBoundOnDimSize(unsigned pos, SmallVectorImpl<int64_t> *lb = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)
NEW_API: FailureOr<int64_t> getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr)
GREP_PATTERNS: getConstantBoundOnDimSize, minLbPos, minUbPos
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine getConstantBounds API changed return type and parameters
OLD_API: LogicalResult getConstantBounds(unsigned pos, std::vector<SmallVector<int64_t, 4>> *lbs = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)
NEW_API: FailureOr<SmallVector<int64_t, 4>> getConstantBounds(unsigned pos, SmallVectorImpl<AffineMap> *lbs = nullptr)
GREP_PATTERNS: getConstantBounds, lbDivisors, AffineMap
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Presburger IntegerRelation findEqualityToConstant method added
OLD_API: N/A
NEW_API: int findEqualityToConstant(unsigned pos, bool symbolic = false) const
GREP_PATTERNS: findEqualityToConstant
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IR Analysis preserve/abandon API removed
OLD_API: template <typename AnalysisT> void preserve(), void preserve(AnalysisKey *ID), template <typename AnalysisSetT> void preserveSet(), void abandon(AnalysisKey *ID)
NEW_API: Methods removed from IR/Analysis.h
GREP_PATTERNS: preserve, abandon, AnalysisKey
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module TargetTriple changed from string to Triple type
OLD_API: std::string TargetTriple, void setTargetTriple(StringRef T)
NEW_API: Triple TargetTriple, void setTargetTriple(Triple T)
GREP_PATTERNS: setTargetTriple, TargetTriple, getTargetABIFromMD
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CachedFileStream destructor now requires commit() call
OLD_API: virtual ~CachedFileStream() = default
NEW_API: virtual Error commit(), bool Committed, virtual ~CachedFileStream() with commit check
GREP_PATTERNS: CachedFileStream, commit, Committed
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR call op now supports arg_attrs and res_attrs
OLD_API: OptionalAttr<ArrayAttr>:$op_bundle_tags
NEW_API: OptionalAttr<ArrayAttr>:$op_bundle_tags, OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: llvm.call, arg_attrs, res_attrs, op_bundle_tags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds FP8/BF8 conversion operations
OLD_API: N/A
NEW_API: rocdl.mfma.f32.16x16x16.f16, rocdl.mfma.f32.16x16x16.bf16, rocdl.mfma.f32.16x16x16.bf8, rocdl.mfma.f32.16x16x16.fp8
GREP_PATTERNS: rocdl.mfma, fp8, bf8, stochastic rounding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect adds mangling mode support
OLD_API: N/A
NEW_API: StringAttr getManglingModeIdentifier(MLIRContext *context), Attribute getDefaultManglingMode(DataLayoutEntryInterface entry), Attribute getManglingMode()
GREP_PATTERNS: getManglingModeIdentifier, getDefaultManglingMode, getManglingMode
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU kernel outlining pass signature changed
OLD_API: std::unique_ptr<Pass> createGpuKernelOutliningPass(StringRef dataLayoutStr = StringRef())
NEW_API: Pass<"gpu-kernel-outlining", "ModuleOp"> GpuKernelOutliningPass
GREP_PATTERNS: createGpuKernelOutliningPass, GpuKernelOutliningPass, gpu-kernel-outlining
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization passes refactored with new pass definitions
OLD_API: createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass
NEW_API: LowerDeallocationsPass, BufferHoistingPass, BufferLoopHoistingPass, EmptyTensorToAllocTensorPass, OneShotBufferizePass, EmptyTensorEliminationPass
GREP_PATTERNS: LowerDeallocationsPass, BufferHoistingPass, BufferLoopHoistingPass, EmptyTensorToAllocTensorPass, OneShotBufferizePass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect adds elementtype attribute accessor
OLD_API: N/A
NEW_API: static StringRef getElementTypeAttrName() { return "llvm.elementtype"; }
GREP_PATTERNS: getElementTypeAttrName, llvm.elementtype
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh ShardingInterface OpBuilder signature changed
OLD_API: OpBuilder<(ins "ArrayRef<int64_t>":$shape, "Value":$sharding, "Value":$device)>
NEW_API: OpBuilder<(ins "ArrayRef<int64_t>":$dims, "ArrayRef<Value>":$dims_dyn, "Value":$sharding, "ValueRange":$device)>
GREP_PATTERNS: ShardingInterface, dims, dims_dyn, device
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA Pad op signature changed
OLD_API: Optional<Tosa_ScalarTensor>:$pad_const, OptionalAttr<I32Attr>:$input_zp
NEW_API: Removed pad_const and input_zp attributes
GREP_PATTERNS: PadOp, pad_const, input_zp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA createPadConstTensor helper function added
OLD_API: buildExplicitValuePadOpWithQuantInfo
NEW_API: Value createPadConstTensor(OpBuilder &builder, Location loc, Value src, ArrayRef<int64_t> padShape, Attribute padValue)
GREP_PATTERNS: createPadConstTensor, buildExplicitValuePadOpWithQuantInfo
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA QuantUtils getConstTensorInt template helper added
OLD_API: N/A
NEW_API: Value getConstTensorInt(OpBuilder &builder, Location loc, ArrayRef<IntType> vec)
GREP_PATTERNS: getConstTensorInt, QuantUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpAsmSupport header created with alias result types
OLD_API: enum class AliasResult, using OpAsmSetNameFn in OpImplementation.h
NEW_API: enum class OpAsmAliasResult in OpAsmSupport.h, using AliasResult = OpAsmAliasResult
GREP_PATTERNS: OpAsmSupport.h, OpAsmAliasResult, AliasResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributes IntegerSet alias result support added
OLD_API: let extraClassDeclaration = "using ValueType = IntegerSet;"
NEW_API: using ValueType = IntegerSet, ::mlir::OpAsmAliasResult getAlias(::llvm::raw_ostream &os)
GREP_PATTERNS: IntegerSet, getAlias, OpAsmAliasResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinTypeInterfaces includes OpAsmSupport
OLD_API: N/A
NEW_API: #include "mlir/IR/OpAsmSupport.h", #include "mlir/IR/OpAsmTypeInterface.h.inc"
GREP_PATTERNS: BuiltinTypeInterfaces, OpAsmSupport, OpAsmTypeInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinAttributeInterfaces includes OpAsmAttrInterface
OLD_API: N/A
NEW_API: #include "mlir/IR/OpAsmAttrInterface.h.inc"
GREP_PATTERNS: BuiltinAttributeInterfaces, OpAsmAttrInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces adds removeResultAttr method
OLD_API: N/A
NEW_API: ::mlir::Attribute removeResultAttr(unsigned index, ::llvm::StringRef name)
GREP_PATTERNS: removeResultAttr, FunctionInterfaces
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat DoubleAPFloat destructor now inline
OLD_API: ~DoubleAPFloat() (implicit)
NEW_API: inline DoubleAPFloat::~DoubleAPFloat() { delete[] Floats; }
GREP_PATTERNS: DoubleAPFloat, ~DoubleAPFloat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls adds BF16 conversion support
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(SINTTOFP_I64_BF16, "__floatdibf"), HANDLE_LIBCALL(UINTTOFP_I64_BF16, "__floatundibf")
GREP_PATTERNS: SINTTOFP_I64_BF16, UINTTOFP_I64_BF16, __floatdibf, __floatundibf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion LLVMCommon Pattern API refactored with split match/rewrite
OLD_API: void rewrite(Operation *op, ArrayRef<Value> operands, ConversionPatternRewriter &rewriter), LogicalResult match(Operation *op)
NEW_API: virtual LogicalResult match(SourceOp op), virtual void rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter)
GREP_PATTERNS: ConversionPattern, match, rewrite, OpAdaptor, SplitMatchAndRewrite
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion ConversionPattern API refactored
OLD_API: virtual void rewrite(Operation *op, ArrayRef<Value> operands, ConversionPatternRewriter &rewriter), virtual void rewrite(Operation *op, ArrayRef<ValueRange> operands, ConversionPatternRewriter &rewriter)
NEW_API: virtual void rewrite(SourceOp op, OpAdaptor adaptor, ConversionPatternRewriter &rewriter), virtual void rewrite(SourceOp op, OneToNOpAdaptor adaptor, ConversionPatternRewriter &rewriter)
GREP_PATTERNS: ConversionPattern, rewrite, OpAdaptor, OneToNOpAdaptor, ConversionSplitMatchAndRewriteImpl
---