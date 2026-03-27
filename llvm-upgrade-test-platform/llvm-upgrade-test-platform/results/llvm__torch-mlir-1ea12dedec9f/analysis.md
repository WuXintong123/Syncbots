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
  - Old: `mlir/Dialect/NVGPU/IR/NVGPU.td, mlir/Dialect/NVGPU/IR/NVGPUTypes.h.inc, mlir/Dialect/NVGPU/IR/NVGPU.h.inc`
  - New: `mlir/Dialect/NVGPU/IR/NVGPUOps.td, mlir/Dialect/NVGPU/IR/NVGPUTypes.td, mlir/Dialect/NVGPU/IR/NVGPUTypeDefs.h.inc, mlir/Dialect/NVGPU/IR/NVGPUOps.h.inc`
  - Grep patterns: NVGPUOps.td, NVGPUTypes.td, NVGPUTypeDefs.h.inc, NVGPUOps.h.inc, NVGPU.h.inc
- **[mlir]** ConversionPattern refactored with SplitMatchAndRewrite support in DialectConversion
  - Old: `ConvertToLLVMPattern::rewrite(Operation *op, ArrayRef<Value> operands, ...)`
  - New: `ConvertToLLVMPattern::rewrite(SourceOp op, OpAdaptor adaptor, ...) with SplitMatchAndRewrite`
  - Grep patterns: ConvertToLLVMPattern, SplitMatchAndRewrite, ConversionSplitMatchAndRewriteImpl
- **[mlir]** RewritePattern refactored with SplitMatchAndRewrite support
  - Old: `RewritePattern::match(Operation *op), RewritePattern::rewrite(Operation *op, PatternRewriter &)`
  - New: `RewritePattern with SplitMatchAndRewrite detail::SplitMatchAndRewriteImpl<RewritePattern>`
  - Grep patterns: RewritePattern, SplitMatchAndRewrite, detail::SplitMatchAndRewriteImpl
- **[mlir]** Affine dialect analysis API changed for addInductionVarOrTerminalSymbol return type
  - Old: `void addInductionVarOrTerminalSymbol(Value val)`
  - New: `LogicalResult addInductionVarOrTerminalSymbol(Value val)`
  - Grep patterns: addInductionVarOrTerminalSymbol
- **[mlir]** Affine analysis utility function signatures changed for bounds computation
  - Old: `getConstantBoundOnDimSize(unsigned pos, SmallVectorImpl<int64_t> *lb = nullptr, ...)`
  - New: `getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr)`
  - Grep patterns: getConstantBoundOnDimSize, getConstantBound
- **[mlir]** Affine analysis utility function signature changed for lower bounds
  - Old: `getLowerAndUpperBounds(..., std::vector<SmallVector<int64_t, 4>> *lbs = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)`
  - New: `getLowerAndUpperBounds(..., SmallVectorImpl<AffineMap> *lbs = nullptr)`
  - Grep patterns: getLowerAndUpperBounds, lbDivisors
- **[mlir]** Affine analysis utility function signature extended with dropLocalVars and dropOuterIVs parameters
  - Old: `getAffineForIVReplacements(..., bool addMemRefDimBounds = true)`
  - New: `getAffineForIVReplacements(..., bool addMemRefDimBounds = true, bool dropLocalVars = true, bool dropOuterIVs = true)`
  - Grep patterns: getAffineForIVReplacements, dropLocalVars, dropOuterIVs
- **[mlir]** Bufferization pass creation functions removed from public API
  - Old: `createOwnershipBasedBufferDeallocationPass(), createBufferResultsToOutParamsPass(), createPromoteBuffersToStackPass()`
  - New: `Passes defined in Passes.td with Pass<> definitions`
  - Grep patterns: createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass, LowerDeallocationsPass, BufferHoistingPass
- **[mlir]** GPU kernel outlining pass signature changed
  - Old: `createGpuKernelOutliningPass(StringRef dataLayoutStr = StringRef())`
  - New: `GpuKernelOutliningPass : Pass<"gpu-kernel-outlining", "ModuleOp">`
  - Grep patterns: createGpuKernelOutliningPass, GpuKernelOutliningPass
- **[mlir]** LLVMIR call operation extended with arg_attrs and res_attrs optional attributes
  - Old: `llvm.call with op_bundle_tags only`
  - New: `llvm.call with op_bundle_tags, arg_attrs, res_attrs`
  - Grep patterns: op_bundle_tags
- **[mlir]** AMDGPU dialect extended to support F8E4M3FN and F8E5M2 types in packed fp8 operations
  - Old: `FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ]>`
  - New: `FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ, F8E4M3FN, F8E5M2]>`
  - Grep patterns: F8E4M3FN, F8E5M2, ExtPackedFp8Op, PackedTrunc2xFp8Op, PackedStochRoundFp8Op
- **[mlir]** Mesh dialect ShardingInterface changed dims parameter from single Value to ArrayRef<Value>
  - Old: `OpBuilder<(ins "ArrayRef<int64_t>":$shape, "Value":$sharding, "Value":$device)>`
  - New: `OpBuilder<(ins "ArrayRef<int64_t>":$dims, "ArrayRef<Value>":$dims_dyn, "Value":$sharding, "ValueRange":$device)>`
  - Grep patterns: ShardingInterface, dims_dyn, device
- **[mlir]** TOSA dialect zero-point attributes changed from optional to required with getter methods
  - Old: `OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp`
  - New: `FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getOutputZeroPoint()`
  - Grep patterns: getInputZeroPoint, getOutputZeroPoint, getWeightZeroPoint, getAZeroPoint, getBZeroPoint
- **[mlir]** TOSA PadOp signature changed removing pad_const and input_zp attributes
  - Old: `Optional<Tosa_ScalarTensor>:$pad_const, OptionalAttr<I32Attr>:$input_zp`
  - New: `Attributes removed, use createPadConstTensor helper`
  - Grep patterns: pad_const, input_zp, createPadConstTensor
- **[mlir]** TOSA utility function renamed from getConstShapeValue to getConstShapeValues
  - Old: `bool getConstShapeValue(Operation *op, llvm::SmallVector<int64_t> &result_shape)`
  - New: `bool getConstShapeValues(Operation *op, llvm::SmallVector<int64_t> &result_shape)`
  - Grep patterns: getConstShapeValue, getConstShapeValues
- **[mlir]** TOSA quantization utility computeMultiplierAndShift return type changed to bool
  - Old: `void computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)`
  - New: `bool computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)`
  - Grep patterns: computeMultiplierAndShift
- **[mlir]** Vector dialect transpose lowering patterns API changed
  - Old: `void populateVectorTransposeLoweringPatterns(RewritePatternSet &patterns, VectorTransposeLowering lowering)`
  - New: `void populateVectorTransposeLoweringPatterns(RewritePatternSet &patterns, VectorTransposeLowering lowering, ...) with additional parameters`
  - Grep patterns: populateVectorTransposeLoweringPatterns
- **[mlir]** Vector dialect lowering patterns header reorganized
  - Old: `mlir/Dialect/Vector/Transforms/LoweringPatterns.h includes internal implementation`
  - New: `mlir/Dialect/Vector/Transforms/LoweringPatterns.h includes VectorRewritePatterns.h`
  - Grep patterns: LoweringPatterns.h, VectorRewritePatterns.h
- **[mlir]** IR OpDefinition EmptyProperties now has equality operators
  - Old: `struct EmptyProperties {}`
  - New: `struct EmptyProperties { bool operator==(const EmptyProperties &) const { return true; } bool operator!=(const EmptyProperties &) const { return false; } }`
  - Grep patterns: EmptyProperties, operator==, operator!=
- **[mlir]** IR OpImplementation refactored to use OpAsmSupport header
  - Old: `OpAsmSetNameFn, OpAsmSetValueNameFn, OpAsmSetBlockNameFn, AliasResult defined in OpImplementation.h`
  - New: `Moved to OpAsmSupport.h, OpAsmAliasResult replaces AliasResult`
  - Grep patterns: OpAsmSupport.h, OpAsmAliasResult, AliasResult
- **[mlir]** IR BuiltinAttributes IntegerSet now has ValueType typedef and getAlias method
  - Old: `let extraClassDeclaration = "using ValueType = IntegerSet;"`
  - New: `using ValueType = IntegerSet; ::mlir::OpAsmAliasResult getAlias(::llvm::raw_ostream &os) const`
  - Grep patterns: IntegerSet, ValueType, getAlias
- **[llvm]** STLExtras changed to use adl_begin/adl_end instead of std::begin/std::end
  - Old: `auto B = std::begin(C), E = std::end(C)`
  - New: `auto B = adl_begin(C), E = adl_end(C)`
  - Grep patterns: adl_begin, adl_end, std::begin, std::end
- **[llvm]** IR Analysis removed preserve/abandon template methods
  - Old: `template <typename AnalysisT> void preserve(), template <typename AnalysisSetT> void preserveSet(), template <typename AnalysisT> void abandon()`
  - New: `Methods removed, use preserve(AnalysisKey *ID) directly`
  - Grep patterns: preserve, preserveSet, abandon, AnalysisKey
- **[llvm]** Support ELFAttributeParser refactored to pure virtual base class
  - Old: `class ELFAttributeParser with concrete implementation`
  - New: `class ELFAttributeParser with virtual methods, concrete implementations in subclasses`
  - Grep patterns: ELFAttributeParser, getAttributeValue, getAttributeString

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
OLD_API: mlir/Dialect/NVGPU/IR/NVGPU.td, mlir/Dialect/NVGPU/IR/NVGPUTypes.h.inc, mlir/Dialect/NVGPU/IR/NVGPU.h.inc
NEW_API: mlir/Dialect/NVGPU/IR/NVGPUOps.td, mlir/Dialect/NVGPU/IR/NVGPUTypes.td, mlir/Dialect/NVGPU/IR/NVGPUTypeDefs.h.inc, mlir/Dialect/NVGPU/IR/NVGPUOps.h.inc
GREP_PATTERNS: NVGPUOps.td, NVGPUTypes.td, NVGPUTypeDefs.h.inc, NVGPUOps.h.inc, NVGPU.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU CMakeLists.txt updated to use new TableGen target names
OLD_API: add_mlir_doc(NVGPU ...), set(LLVM_TARGET_DEFINITIONS NVGPU.td)
NEW_API: add_mlir_doc(NVGPUOps ...), set(LLVM_TARGET_DEFINITIONS NVGPUOps.td), set(LLVM_TARGET_DEFINITIONS NVGPUTypes.td)
GREP_PATTERNS: add_mlir_doc, LLVM_TARGET_DEFINITIONS, NVGPUOps, NVGPUTypes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConversionPattern refactored with SplitMatchAndRewrite support in DialectConversion
OLD_API: ConvertToLLVMPattern::rewrite(Operation *op, ArrayRef<Value> operands, ...)
NEW_API: ConvertToLLVMPattern::rewrite(SourceOp op, OpAdaptor adaptor, ...) with SplitMatchAndRewrite
GREP_PATTERNS: ConvertToLLVMPattern, SplitMatchAndRewrite, ConversionSplitMatchAndRewriteImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RewritePattern refactored with SplitMatchAndRewrite support
OLD_API: RewritePattern::match(Operation *op), RewritePattern::rewrite(Operation *op, PatternRewriter &)
NEW_API: RewritePattern with SplitMatchAndRewrite detail::SplitMatchAndRewriteImpl<RewritePattern>
GREP_PATTERNS: RewritePattern, SplitMatchAndRewrite, detail::SplitMatchAndRewriteImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect analysis API changed for addInductionVarOrTerminalSymbol return type
OLD_API: void addInductionVarOrTerminalSymbol(Value val)
NEW_API: LogicalResult addInductionVarOrTerminalSymbol(Value val)
GREP_PATTERNS: addInductionVarOrTerminalSymbol
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis utility function signatures changed for bounds computation
OLD_API: getConstantBoundOnDimSize(unsigned pos, SmallVectorImpl<int64_t> *lb = nullptr, ...)
NEW_API: getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr)
GREP_PATTERNS: getConstantBoundOnDimSize, getConstantBound
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis utility function signature changed for lower bounds
OLD_API: getLowerAndUpperBounds(..., std::vector<SmallVector<int64_t, 4>> *lbs = nullptr, SmallVectorImpl<int64_t> *lbDivisors = nullptr)
NEW_API: getLowerAndUpperBounds(..., SmallVectorImpl<AffineMap> *lbs = nullptr)
GREP_PATTERNS: getLowerAndUpperBounds, lbDivisors
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis utility function signature extended with dropLocalVars and dropOuterIVs parameters
OLD_API: getAffineForIVReplacements(..., bool addMemRefDimBounds = true)
NEW_API: getAffineForIVReplacements(..., bool addMemRefDimBounds = true, bool dropLocalVars = true, bool dropOuterIVs = true)
GREP_PATTERNS: getAffineForIVReplacements, dropLocalVars, dropOuterIVs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New function getAffineAnalysisScope added to Affine dialect
OLD_API: N/A
NEW_API: Region *getAffineAnalysisScope(Operation *op)
GREP_PATTERNS: getAffineAnalysisScope
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization pass creation functions removed from public API
OLD_API: createOwnershipBasedBufferDeallocationPass(), createBufferResultsToOutParamsPass(), createPromoteBuffersToStackPass()
NEW_API: Passes defined in Passes.td with Pass<> definitions
GREP_PATTERNS: createOwnershipBasedBufferDeallocationPass, createBufferResultsToOutParamsPass, createPromoteBuffersToStackPass, LowerDeallocationsPass, BufferHoistingPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU kernel outlining pass signature changed
OLD_API: createGpuKernelOutliningPass(StringRef dataLayoutStr = StringRef())
NEW_API: GpuKernelOutliningPass : Pass<"gpu-kernel-outlining", "ModuleOp">
GREP_PATTERNS: createGpuKernelOutliningPass, GpuKernelOutliningPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR dialect added elementtype attribute name accessor
OLD_API: N/A
NEW_API: static StringRef getElementTypeAttrName() { return "llvm.elementtype"; }
GREP_PATTERNS: getElementTypeAttrName, llvm.elementtype
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR call operation extended with arg_attrs and res_attrs optional attributes
OLD_API: llvm.call with op_bundle_tags only
NEW_API: llvm.call with op_bundle_tags, arg_attrs, res_attrs
GREP_PATTERNS: op_bundle_tags, arg_attrs, res_attrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect extended to support F8E4M3FN and F8E5M2 types in packed fp8 operations
OLD_API: FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ]>
NEW_API: FixedVectorOfLengthAndType<[4], [F8E4M3FNUZ, F8E5M2FNUZ, F8E4M3FN, F8E5M2]>
GREP_PATTERNS: F8E4M3FN, F8E5M2, ExtPackedFp8Op, PackedTrunc2xFp8Op, PackedStochRoundFp8Op
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added hasOcpFp8 utility function
OLD_API: N/A
NEW_API: inline bool hasOcpFp8(const Chipset &chipset)
GREP_PATTERNS: hasOcpFp8
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect ShardingInterface changed dims parameter from single Value to ArrayRef<Value>
OLD_API: OpBuilder<(ins "ArrayRef<int64_t>":$shape, "Value":$sharding, "Value":$device)>
NEW_API: OpBuilder<(ins "ArrayRef<int64_t>":$dims, "ArrayRef<Value>":$dims_dyn, "Value":$sharding, "ValueRange":$device)>
GREP_PATTERNS: ShardingInterface, dims, dims_dyn, device
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect added scale and convert packed FP8/BF8 operations for GFX950
OLD_API: N/A
NEW_API: rocdl.scale_cvt_f16_to_fp8, rocdl.scale_cvt_f16_to_bf8, rocdl.scale_cvt_bf16_to_fp8, rocdl.scale_cvt_bf16_to_bf8
GREP_PATTERNS: scale_cvt_f16_to_fp8, scale_cvt_f16_to_bf8, scale_cvt_bf16_to_fp8, scale_cvt_bf16_to_bf8
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect zero-point attributes changed from optional to required with getter methods
OLD_API: OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp
NEW_API: FailureOr<int64_t> getInputZeroPoint(), FailureOr<int64_t> getOutputZeroPoint()
GREP_PATTERNS: getInputZeroPoint, getOutputZeroPoint, getWeightZeroPoint, getAZeroPoint, getBZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect zero-point verification methods added
OLD_API: N/A
NEW_API: LogicalResult verifyInputZeroPoint(int64_t zp), LogicalResult verifyOutputZeroPoint(int64_t zp), LogicalResult verifyAZeroPoint(int64_t zp), LogicalResult verifyBZeroPoint(int64_t zp)
GREP_PATTERNS: verifyInputZeroPoint, verifyOutputZeroPoint, verifyAZeroPoint, verifyBZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA CastOp documentation updated to include FP16 conversions
OLD_API: CastOp conversion table without FP16
NEW_API: CastOp conversion table with FP16 to/from int8/int16/int32 conversions
GREP_PATTERNS: CastOp, fp16, float16
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA PadOp signature changed removing pad_const and input_zp attributes
OLD_API: Optional<Tosa_ScalarTensor>:$pad_const, OptionalAttr<I32Attr>:$input_zp
NEW_API: Attributes removed, use createPadConstTensor helper
GREP_PATTERNS: PadOp, pad_const, input_zp, createPadConstTensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA utility function renamed from getConstShapeValue to getConstShapeValues
OLD_API: bool getConstShapeValue(Operation *op, llvm::SmallVector<int64_t> &result_shape)
NEW_API: bool getConstShapeValues(Operation *op, llvm::SmallVector<int64_t> &result_shape)
GREP_PATTERNS: getConstShapeValue, getConstShapeValues
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA quantization utility computeMultiplierAndShift return type changed to bool
OLD_API: void computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)
NEW_API: bool computeMultiplierAndShift(double scale, int32_t &multiplier, int32_t &shift)
GREP_PATTERNS: computeMultiplierAndShift
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA quantization utility added getConstTensorInt template helper
OLD_API: N/A
NEW_API: template<typename IntType> Value getConstTensorInt(OpBuilder &builder, Location loc, ArrayRef<IntType> vec)
GREP_PATTERNS: getConstTensorInt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect added createPadConstTensor helper function
OLD_API: buildExplicitValuePadOpWithQuantInfo
NEW_API: Value createPadConstTensor(OpBuilder &builder, Location loc, Value src, ...)
GREP_PATTERNS: createPadConstTensor, buildExplicitValuePadOpWithQuantInfo
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect transpose lowering patterns API changed
OLD_API: void populateVectorTransposeLoweringPatterns(RewritePatternSet &patterns, VectorTransposeLowering lowering)
NEW_API: void populateVectorTransposeLoweringPatterns(RewritePatternSet &patterns, VectorTransposeLowering lowering, ...) with additional parameters
GREP_PATTERNS: populateVectorTransposeLoweringPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect lowering patterns header reorganized
OLD_API: mlir/Dialect/Vector/Transforms/LoweringPatterns.h includes internal implementation
NEW_API: mlir/Dialect/Vector/Transforms/LoweringPatterns.h includes VectorRewritePatterns.h
GREP_PATTERNS: LoweringPatterns.h, VectorRewritePatterns.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect added populateBubbleUpExtractSliceOpPatterns function
OLD_API: N/A
NEW_API: void populateBubbleUpExtractSliceOpPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateBubbleUpExtractSliceOpPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion passes extended with vector contract and transpose lowering options
OLD_API: N/A
NEW_API: clEnumValN for VectorContractLowering (Dot, Matmul, OuterProduct, ParallelArith) and VectorTransposeLowering (EltWise, Flat, Shuffle1D, Shuffle16x16)
GREP_PATTERNS: VectorContractLowering, VectorTransposeLowering, clEnumValN
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect added getManglingModeIdentifier method
OLD_API: N/A
NEW_API: StringAttr getManglingModeIdentifier(MLIRContext *context) const
GREP_PATTERNS: getManglingModeIdentifier
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect added constexpr StringLiteral for mangling mode
OLD_API: N/A
NEW_API: constexpr const static ::llvm::StringLiteral (in DLTIBase.td)
GREP_PATTERNS: StringLiteral, mangling
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect added numHasDeviceAddrBlockArgs method
OLD_API: N/A
NEW_API: unsigned numHasDeviceAddrBlockArgs()
GREP_PATTERNS: numHasDeviceAddrBlockArgs, HAS_DEVICE_ADDR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FlatLinearValueConstraints added getConstantBoundOnDimSize method
OLD_API: N/A
NEW_API: FailureOr<int64_t> getConstantBoundOnDimSize(MLIRContext *context, unsigned pos, unsigned *minLbPos = nullptr, unsigned *minUbPos = nullptr) const
GREP_PATTERNS: getConstantBoundOnDimSize
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation added findEqualityToConstant method
OLD_API: N/A
NEW_API: int findEqualityToConstant(unsigned pos, bool symbolic = false) const
GREP_PATTERNS: findEqualityToConstant
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpDefinition EmptyProperties now has equality operators
OLD_API: struct EmptyProperties {}
NEW_API: struct EmptyProperties { bool operator==(const EmptyProperties &) const { return true; } bool operator!=(const EmptyProperties &) const { return false; } }
GREP_PATTERNS: EmptyProperties, operator==, operator!=
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpImplementation refactored to use OpAsmSupport header
OLD_API: OpAsmSetNameFn, OpAsmSetValueNameFn, OpAsmSetBlockNameFn, AliasResult defined in OpImplementation.h
NEW_API: Moved to OpAsmSupport.h, OpAsmAliasResult replaces AliasResult
GREP_PATTERNS: OpAsmSupport.h, OpAsmAliasResult, AliasResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OperationSupport added useProperties method and printNameLocAsPrefix method
OLD_API: N/A
NEW_API: void useProperties(T &newProperties), OpPrintingFlags &printNameLocAsPrefix(bool enable = true)
GREP_PATTERNS: useProperties, printNameLocAsPrefix
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinAttributeInterfaces now includes OpAsmAttrInterface
OLD_API: N/A
NEW_API: #include "mlir/IR/OpAsmAttrInterface.h.inc"
GREP_PATTERNS: OpAsmAttrInterface.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinAttributes IntegerSet now has ValueType typedef and getAlias method
OLD_API: let extraClassDeclaration = "using ValueType = IntegerSet;"
NEW_API: using ValueType = IntegerSet; ::mlir::OpAsmAliasResult getAlias(::llvm::raw_ostream &os) const
GREP_PATTERNS: IntegerSet, ValueType, getAlias
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinTypeInterfaces now includes OpAsmSupport and OpAsmTypeInterface
OLD_API: N/A
NEW_API: #include "mlir/IR/OpAsmSupport.h", #include "mlir/IR/OpAsmTypeInterface.h.inc"
GREP_PATTERNS: OpAsmSupport.h, OpAsmTypeInterface.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Types added isFloat methods
OLD_API: N/A
NEW_API: bool isFloat() const, bool isFloat(unsigned width) const
GREP_PATTERNS: isFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataLayoutInterfaces added getDefaultManglingMode and getManglingMode methods
OLD_API: N/A
NEW_API: Attribute getDefaultManglingMode(DataLayoutEntryInterface entry), Attribute getManglingMode() const
GREP_PATTERNS: getDefaultManglingMode, getManglingMode
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionInterfaces added removeResultAttr method
OLD_API: N/A
NEW_API: ::mlir::Attribute removeResultAttr(unsigned index, ::llvm::StringRef name)
GREP_PATTERNS: removeResultAttr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls added BF16 conversion libcalls
OLD_API: N/A
NEW_API: HANDLE_LIBCALL(SINTTOFP_I64_BF16, "__floatdibf"), HANDLE_LIBCALL(UINTTOFP_I64_BF16, "__floatundibf")
GREP_PATTERNS: SINTTOFP_I64_BF16, UINTTOFP_I64_BF16, __floatdibf, __floatundibf
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras changed to use adl_begin/adl_end instead of std::begin/std::end
OLD_API: auto B = std::begin(C), E = std::end(C)
NEW_API: auto B = adl_begin(C), E = adl_end(C)
GREP_PATTERNS: adl_begin, adl_end, std::begin, std::end
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: bit.h header now includes cstddef for std::size_t
OLD_API: N/A
NEW_API: #include <cstddef> // for std::size_t
GREP_PATTERNS: bit.h, cstddef
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat DoubleAPFloat destructor now inline
OLD_API: N/A
NEW_API: inline DoubleAPFloat::~DoubleAPFloat() { delete[] Floats; }
GREP_PATTERNS: DoubleAPFloat, ~DoubleAPFloat
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat added IEEEFloatUnitTestHelper friend class
OLD_API: N/A
NEW_API: friend class IEEEFloatUnitTestHelper
GREP_PATTERNS: IEEEFloatUnitTestHelper
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Analysis removed preserve/abandon template methods
OLD_API: template <typename AnalysisT> void preserve(), template <typename AnalysisSetT> void preserveSet(), template <typename AnalysisT> void abandon()
NEW_API: Methods removed, use preserve(AnalysisKey *ID) directly
GREP_PATTERNS: preserve, preserveSet, abandon, AnalysisKey
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorOr header now includes functional for std::reference_wrapper
OLD_API: N/A
NEW_API: #include <functional> // for std::reference_wrapper
GREP_PATTERNS: ErrorOr.h, reference_wrapper
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: thread.h header now includes tuple and utility
OLD_API: N/A
NEW_API: #include <tuple>, #include <utility>
GREP_PATTERNS: thread.h, tuple, utility
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support AArch64AttributeParser created as new class
OLD_API: N/A
NEW_API: class AArch64AttributeParser : public ELFExtendedAttrParser
GREP_PATTERNS: AArch64AttributeParser, ELFExtendedAttrParser
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ELFAttributes added BuildAttributeItem and BuildAttributeSubSection structs
OLD_API: N/A
NEW_API: struct BuildAttributeItem, struct BuildAttributeSubSection, struct SubsectionAndTagToTagName
GREP_PATTERNS: BuildAttributeItem, BuildAttributeSubSection, SubsectionAndTagToTagName
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ELFCompactAttrParser created as new class extending ELFAttributeParser
OLD_API: N/A
NEW_API: class ELFCompactAttrParser : public ELFAttributeParser
GREP_PATTERNS: ELFCompactAttrParser
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ELFExtendedAttrParser created as new class extending ELFAttributeParser
OLD_API: N/A
NEW_API: class ELFExtendedAttrParser : public ELFAttributeParser
GREP_PATTERNS: ELFExtendedAttrParser
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support ELFAttributeParser refactored to pure virtual base class
OLD_API: class ELFAttributeParser with concrete implementation
NEW_API: class ELFAttributeParser with virtual methods, concrete implementations in subclasses
GREP_PATTERNS: ELFAttributeParser, virtual, parse, getAttributeValue, getAttributeString
---