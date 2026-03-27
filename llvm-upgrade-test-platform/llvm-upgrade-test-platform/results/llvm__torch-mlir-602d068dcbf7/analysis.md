# LLVM Changelog Analysis
**From:** 65e44b4301eb
**To:** 6d847b1aada5

## Breaking Changes

- **[mlir]** IntegerRelation::findConstraintWithNonZeroAt now returns std::optional instead of bool with out parameter
  - Old: `bool findConstraintWithNonZeroAt(unsigned colIdx, bool isEq, unsigned *rowIdx) const`
  - New: `std::optional<unsigned> findConstraintWithNonZeroAt(unsigned colIdx, bool isEq) const`
  - Grep patterns: findConstraintWithNonZeroAt
- **[mlir]** AMDGPUToROCDL conversion patterns now take non-const LLVMTypeConverter reference
  - Old: `void populateAMDGPUToROCDLConversionPatterns(const LLVMTypeConverter &converter, RewritePatternSet &patterns)`
  - New: `void populateAMDGPUToROCDLConversionPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns)`
  - Grep patterns: populateAMDGPUToROCDLConversionPatterns
- **[mlir]** TOSA conv ops zero point operands replaced with getter methods
  - Old: `Optional<Tosa_ScalarTensor>:$input_zp, Optional<Tosa_ScalarTensor>:$weight_zp operands`
  - New: `LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp) methods`
  - Grep patterns: input_zp, weight_zp, getInputZeroPoint, getWeightZeroPoint
- **[mlir]** TOSA PadOp pad_const type changed from Rank0Tensor to ScalarTensor
  - Old: `Optional<Tosa_Rank0Tensor>:$pad_const`
  - New: `Optional<Tosa_ScalarTensor>:$pad_const`
  - Grep patterns: pad_const, Tosa_Rank0Tensor, Tosa_ScalarTensor
- **[mlir]** XeGPU load/store ops getValueType now returns VectorType instead of Type
  - Old: `Type getValueType()`
  - New: `VectorType getValueType()`
  - Grep patterns: getValueType, XeGPU_Vector2DType
- **[mlir]** XeGPU matrix multiply op now has sg_map attributes for subgroup mapping
  - Old: `Optional<XeGPU_Vector2DType>: $acc`
  - New: `Optional<XeGPU_Vector2DType>: $acc, OptionalAttr<XeGPU_SGMapAttr>:$sg_map_a, OptionalAttr<XeGPU_SGMapAttr>:$sg_map_b, OptionalAttr<XeGPU_SGMapAttr>:$sg_map_c`
  - Grep patterns: sg_map_a, sg_map_b, sg_map_c, XeGPU_SGMapAttr
- **[mlir]** OpenMP clause attributes now use typed enum attributes for grainsize and num_tasks
  - Old: `Optional<IntLikeType>:$grainsize, Optional<IntLikeType>:$num_tasks`
  - New: `OptionalAttr<GrainsizeTypeAttr>:$grainsize_mod with Optional<IntLikeType>:$grainsize, OptionalAttr<NumTasksTypeAttr>:$num_tasks_mod with Optional<IntLikeType>:$num_tasks`
  - Grep patterns: grainsize_mod, num_tasks_mod, GrainsizeTypeAttr, NumTasksTypeAttr
- **[mlir]** SPIRV image operand attribute renamed from imageoperands to image_operands
  - Old: `OptionalAttr<SPIRV_ImageOperandsAttr>:$imageoperands`
  - New: `OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands`
  - Grep patterns: imageoperands, image_operands
- **[mlir]** SPIRV image ops now have predicate traits for operand validation
  - Old: `Manual operand validation in op definitions`
  - New: `SPIRV_ValuesAreContained, SPIRV_SampledOperandIs, SPIRV_MSOperandIs, SPIRV_DimIs, SPIRV_DimIsNot, SPIRV_NoneOrElementMatchImage predicate traits`
  - Grep patterns: SPIRV_ValuesAreContained, SPIRV_SampledOperandIs, SPIRV_MSOperandIs, SPIRV_DimIs
- **[llvm]** AlignOf header now uses std::algorithm instead of std::aligned_union_t
  - Old: `using AlignedUnion = std::aligned_union_t<1, T, Ts...>`
  - New: `static constexpr std::size_t Align = std::max({alignof(T), alignof(Ts)...})`
  - Grep patterns: AlignedUnion, aligned_union_t
- **[llvm]** CMake variable LLVM_BUILD_TELEMETRY renamed to LLVM_ENABLE_TELEMETRY
  - Old: `set(LLVM_BUILD_TELEMETRY @LLVM_BUILD_TELEMETRY@)`
  - New: `set(LLVM_ENABLE_TELEMETRY @LLVM_ENABLE_TELEMETRY@)`
  - Grep patterns: LLVM_BUILD_TELEMETRY, LLVM_ENABLE_TELEMETRY
- **[mlir]** MLIR CMake package configuration refactored with separate build and install versions
  - Old: `Single MLIRConfig.cmake generation`
  - New: `Separate canonical build directory version and installable version with relative paths`
  - Grep patterns: MLIR_INSTALL_PACKAGE_DIR, mlir_cmake_builddir
- **[mlir]** NVVM redux intrinsic now requires abs and nan parameters
  - Old: `auto intId = getReduxIntrinsicId($_resultType, $kind)`
  - New: `auto intId = getReduxIntrinsicId($_resultType, $kind, $abs, $nan)`
  - Grep patterns: getReduxIntrinsicId

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation::findConstraintWithNonZeroAt now returns std::optional instead of bool with out parameter
OLD_API: bool findConstraintWithNonZeroAt(unsigned colIdx, bool isEq, unsigned *rowIdx) const
NEW_API: std::optional<unsigned> findConstraintWithNonZeroAt(unsigned colIdx, bool isEq) const
GREP_PATTERNS: findConstraintWithNonZeroAt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPUToROCDL conversion patterns now take non-const LLVMTypeConverter reference
OLD_API: void populateAMDGPUToROCDLConversionPatterns(const LLVMTypeConverter &converter, RewritePatternSet &patterns)
NEW_API: void populateAMDGPUToROCDLConversionPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns)
GREP_PATTERNS: populateAMDGPUToROCDLConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New AMDGPU dialect address space attributes and fat pointer support added
OLD_API: N/A
NEW_API: AMDGPU_AddressSpace enum, AMDGPU_AddressSpaceAttr, fat_raw_buffer/buffer_rsrc/fat_structured_buffer address spaces
GREP_PATTERNS: AMDGPU_AddressSpace, fat_raw_buffer, buffer_rsrc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DISubrangeType metadata node added for debug info subrange types
OLD_API: N/A
NEW_API: DISubrangeType class with createSubrangeType factory method in DIBuilder
GREP_PATTERNS: DISubrangeType, createSubrangeType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA conv ops zero point operands replaced with getter methods
OLD_API: Optional<Tosa_ScalarTensor>:$input_zp, Optional<Tosa_ScalarTensor>:$weight_zp operands
NEW_API: LogicalResult getInputZeroPoint(int64_t &zp), LogicalResult getWeightZeroPoint(int64_t &zp) methods
GREP_PATTERNS: input_zp, weight_zp, getInputZeroPoint, getWeightZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA PadOp pad_const type changed from Rank0Tensor to ScalarTensor
OLD_API: Optional<Tosa_Rank0Tensor>:$pad_const
NEW_API: Optional<Tosa_ScalarTensor>:$pad_const
GREP_PATTERNS: pad_const, Tosa_Rank0Tensor, Tosa_ScalarTensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU load/store ops getValueType now returns VectorType instead of Type
OLD_API: Type getValueType()
NEW_API: VectorType getValueType()
GREP_PATTERNS: getValueType, XeGPU_Vector2DType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU matrix multiply op now has sg_map attributes for subgroup mapping
OLD_API: Optional<XeGPU_Vector2DType>: $acc
NEW_API: Optional<XeGPU_Vector2DType>: $acc, OptionalAttr<XeGPU_SGMapAttr>:$sg_map_a, OptionalAttr<XeGPU_SGMapAttr>:$sg_map_b, OptionalAttr<XeGPU_SGMapAttr>:$sg_map_c
GREP_PATTERNS: sg_map_a, sg_map_b, sg_map_c, XeGPU_SGMapAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU distributed vector type now has getDistributedVectorType method
OLD_API: N/A
NEW_API: FailureOr<VectorType> getDistributedVectorType()
GREP_PATTERNS: getDistributedVectorType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RankedTensorType now has dropEncoding and cloneWithEncoding methods
OLD_API: N/A
NEW_API: RankedTensorType dropEncoding(), RankedTensorType cloneWithEncoding(::mlir::Attribute encoding)
GREP_PATTERNS: dropEncoding, cloneWithEncoding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LoopLikeInterface methods now use fully qualified namespace types
OLD_API: Block*, Operation*, BlockArgument, OpResult, OpOperand types without namespace
NEW_API: ::mlir::Block*, ::mlir::Operation*, ::mlir::BlockArgument, ::mlir::OpResult, ::mlir::OpOperand with full namespace qualification
GREP_PATTERNS: LoopLikeInterface, blockIsInLoop, getTiedLoopRegionIterArg, getTiedLoopResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP clause attributes now use typed enum attributes for grainsize and num_tasks
OLD_API: Optional<IntLikeType>:$grainsize, Optional<IntLikeType>:$num_tasks
NEW_API: OptionalAttr<GrainsizeTypeAttr>:$grainsize_mod with Optional<IntLikeType>:$grainsize, OptionalAttr<NumTasksTypeAttr>:$num_tasks_mod with Optional<IntLikeType>:$num_tasks
GREP_PATTERNS: grainsize_mod, num_tasks_mod, GrainsizeTypeAttr, NumTasksTypeAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP BlockArgOpenMPClause interface refactored with new method signatures
OLD_API: Multiple interface methods with direct iface casting and manual argument handling
NEW_API: Consolidated interface with ::llvm::MutableArrayRef<::mlir::BlockArgument> return type
GREP_PATTERNS: BlockArgOpenMPClause, BlockArgOpenMPOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV image operand attribute renamed from imageoperands to image_operands
OLD_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$imageoperands
NEW_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands
GREP_PATTERNS: imageoperands, image_operands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV image ops now have predicate traits for operand validation
OLD_API: Manual operand validation in op definitions
NEW_API: SPIRV_ValuesAreContained, SPIRV_SampledOperandIs, SPIRV_MSOperandIs, SPIRV_DimIs, SPIRV_DimIsNot, SPIRV_NoneOrElementMatchImage predicate traits
GREP_PATTERNS: SPIRV_ValuesAreContained, SPIRV_SampledOperandIs, SPIRV_MSOperandIs, SPIRV_DimIs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg RelayoutOpInterface added for layout transformation operations
OLD_API: N/A
NEW_API: RelayoutOpInterface in mlir/Dialect/Linalg/IR/RelayoutOpInterface.td
GREP_PATTERNS: RelayoutOpInterface, add_mlir_interface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU resolve strided metadata pass added
OLD_API: N/A
NEW_API: AmdgpuResolveStridedMetadataPass, populateAmdgpuResolveStridedMetadataPatterns
GREP_PATTERNS: AmdgpuResolveStridedMetadataPass, amdgpu-resolve-strided-metadata, populateAmdgpuResolveStridedMetadataPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Shape to shape lowering pass added
OLD_API: N/A
NEW_API: ShapeToShapeLoweringPass for func::FuncOp
GREP_PATTERNS: ShapeToShapeLoweringPass, shape-to-shape-lowering
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine loop analysis now has hasCyclicDependence method
OLD_API: N/A
NEW_API: bool hasCyclicDependence(AffineForOp root)
GREP_PATTERNS: hasCyclicDependence
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM tensor core generation 05 load/store intrinsics added
OLD_API: N/A
NEW_API: NVVM_TCGEN05_LDST_NAME, NVVM_TCGEN05_LDST_ACCESS_SIZE, NVVM_TCGEN05_LD, NVVM_TCGEN05_ST classes
GREP_PATTERNS: NVVM_TCGEN05, TCGEN05_LD, TCGEN05_ST
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat now has isIEEELikeFP static method
OLD_API: N/A
NEW_API: static bool isIEEELikeFP(const fltSemantics &)
GREP_PATTERNS: isIEEELikeFP
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstrTypes now has hasArgumentWithAdditionalReturnCaptureComponents method
OLD_API: N/A
NEW_API: bool hasArgumentWithAdditionalReturnCaptureComponents() const
GREP_PATTERNS: hasArgumentWithAdditionalReturnCaptureComponents
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModRef CaptureInfo now has retOnly and isRetOnly methods
OLD_API: N/A
NEW_API: static CaptureInfo retOnly(CaptureComponents RetComponents = CaptureComponents::All), bool isRetOnly() const, inline bool capturesAll(CaptureComponents CC)
GREP_PATTERNS: retOnly, isRetOnly, capturesAll
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AlignOf header now uses std::algorithm instead of std::aligned_union_t
OLD_API: using AlignedUnion = std::aligned_union_t<1, T, Ts...>
NEW_API: static constexpr std::size_t Align = std::max({alignof(T), alignof(Ts)...})
GREP_PATTERNS: AlignedUnion, aligned_union_t
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake variable LLVM_BUILD_TELEMETRY renamed to LLVM_ENABLE_TELEMETRY
OLD_API: set(LLVM_BUILD_TELEMETRY @LLVM_BUILD_TELEMETRY@)
NEW_API: set(LLVM_ENABLE_TELEMETRY @LLVM_ENABLE_TELEMETRY@)
GREP_PATTERNS: LLVM_BUILD_TELEMETRY, LLVM_ENABLE_TELEMETRY
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR CMake package configuration refactored with separate build and install versions
OLD_API: Single MLIRConfig.cmake generation
NEW_API: Separate canonical build directory version and installable version with relative paths
GREP_PATTERNS: MLIR_INSTALL_PACKAGE_DIR, mlir_cmake_builddir
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM redux intrinsic now requires abs and nan parameters
OLD_API: auto intId = getReduxIntrinsicId($_resultType, $kind)
NEW_API: auto intId = getReduxIntrinsicId($_resultType, $kind, $abs, $nan)
GREP_PATTERNS: getReduxIntrinsicId
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC verbatim operation documentation updated with example
OLD_API: N/A
NEW_API: emitc.verbatim "typedef float f32;" example added
GREP_PATTERNS: emitc.verbatim
---