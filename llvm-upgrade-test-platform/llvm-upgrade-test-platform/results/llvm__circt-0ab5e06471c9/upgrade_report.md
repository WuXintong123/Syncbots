# LLVM Upgrade Report
**Date:** 2026-03-21 19:31 UTC
**Target LLVM:**  (945ce1aa3d29)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** Attributes.h API marked with LLVM_ABI for stability
- **[llvm-ir]** Constants.h API marked with LLVM_ABI for stability
- **[llvm-ir]** BasicBlock.h API marked with LLVM_ABI for stability
- **[llvm-ir]** ConstantRange.h API marked with LLVM_ABI for stability
- **[llvm-ir]** DataLayout.h API marked with LLVM_ABI for stability
- **[llvm-ir]** DIBuilder.h API marked with LLVM_ABI for stability
- **[llvm-cmake]** PURE_WINDOWS CMake variable removed, use WIN32 instead
- **[mlir]** ArrayRef(std::nullopt) replaced with ArrayRef({}) throughout MLIR
- **[mlir]** SymbolTableCollection methods made virtual for extensibility
- **[mlir]** BufferizableOpInterface getBufferType returns BufferLikeType instead of BaseMemRefType
- **[mlir]** EmitC dialect replaced traits with interfaces
- **[mlir]** Tosa VariableOp parsing API changed
- **[mlir]** Transform dialect attributes moved to separate TableGen file
- **[mlir]** DataFlow analysis framework adds visitCallOperation and visitCallableOperation methods
- **[mlir]** Pass printAsTextualPipeline API adds optional pretty parameter
- **[mlir]** LLVMIR dialect llvm.call op adds no_inline and reciprocal_estimates attributes
- **[mlir]** NVVM dialect adds PrefetchOp with cache eviction priority
- **[mlir]** ArmNeon and ArmSVE dialects add TransformOps subdirectories
- **[mlir]** Mesh dialect adds TraversalOrder enum for sharding propagation
- **[mlir]** Bufferization DeallocationState constructor requires SymbolTableCollection
- **[mlir]** SCF TileUsingInterface parameter renamed from tileSize to tileSizes
- **[mlir]** Tensor dialect adds populateFoldCollapseExtractPatterns
- **[mlir]** Tensor dialect adds RuntimeOpVerification registration
- **[mlir]** XeGPU dialect adds utility functions for layout and value extraction
- **[mlir]** Linalg Transforms adds LinalgPaddingOptions and PadTilingInterfaceOptions
- **[mlir]** Builders.h adds getF8E8M0Type and changes default parameters from std::nullopt to {}
- **[mlir]** BuiltinTypes getShape() returns empty ArrayRef instead of std::nullopt
- **[mlir]** IR Location.h adds findInstanceOfOrUnknown template method
- **[mlir]** OperationSupport.h LLVM_MARK_AS_BITMASK_ENUM updated to IgnoreProperties
- **[mlir]** PatternMatch.h mergeBlocks adds default empty ValueRange parameter
- **[mlir]** Region.h RegionRange constructor default parameter changed from std::nullopt to {}
- **[mlir]** TypeRange constructor default parameter changed from std::nullopt to {}
- **[mlir]** ValueRange constructor default parameter changed from std::nullopt to {}
- **[mlir]** BlockSupport.h BlockRange constructor default parameter changed from std::nullopt to {}
- **[mlir]** ControlFlowInterfaces adds branch weight verification functions
- **[mlir]** FrozenRewritePatternSet constructor adds default empty ArrayRef parameters
- **[mlir]** Transforms passes add default empty ArrayRef parameters
- **[mlir]** PDLL TupleType::get adds default empty ArrayRef parameter
- **[mlir]** LSP server adds workDoneProgress capability
- **[mlir]** LSP server adds MlirLspRegistryFunction header
- **[mlir]** Arith dialect adds F4E2M1FN support and scaling operations
- **[mlir]** Arith Transforms adds populateExpandF4E2M1Patterns and populateExpandScalingExtTruncPatterns
- **[mlir]** AMDGPU dialect adds ScaledExtPackedOp
- **[mlir]** AMDGPU Transforms adds populateAmdgpuResolveStridedMetadataPatterns and populateAmdgpuTransferReadToLoadPatterns with TypeConverter parameter
- **[mlir]** AMX dialect adds registerConvertAMXToLLVMInterface
- **[mlir]** Affine Transforms adds lowerAffineDelinearizeIndexOp and lowerAffineLinearizeIndexOp
- **[mlir]** ArmSVE Transforms adds populateLowerContractionToSVEI8MMPatternPatterns
- **[mlir]** Linalg Utils padding parameter renamed from pad to padding
- **[mlir]** Mesh IR removes maybeInsertTargetShardingAnnotation function
- **[mlir]** Bufferization Transforms deallocateBuffersOwnershipBased returns FailureOr
- **[mlir]** OpenACC dialect adds getEnclosingComputeOp function
- **[mlir]** OpenACC dialect adds hasParallelismFlag and hasDefaultGangWorkerVector methods
- **[mlir]** SPIRV dialect CooperativeMatrixType adds cloneWith method
- **[mlir]** SPIRV dialect adds getShape method to shaped types
- **[mlir]** SPIRV dialect adds operator ShapedType conversion
- **[mlir]** Tosa dialect adds hasUniqueConstantScatterIndices utility
- **[mlir]** Tosa dialect VariableOp adds getVariableType helper
- **[mlir]** Vector dialect deprecates getRes in favor of getResult
- **[mlir]** Linalg LinalgInterfaces indexing maps iteration order changed
- **[mlir]** Linalg TransformOps adds pad operation with padding dimensions and sizes
- **[mlir]** Tensor Utils dynOutDims parameter removed
- **[mlir]** Constraints.td AttrTypeConstraint and AttrConstraint updated
- **[mlir]** OpBase.td adds ShapedTypeMatchesElementCountAndTypes constraint
- **[mlir]** Conversion LLVMCommon Pattern adds ConvertOpInterfaceToLLVMPattern
- **[mlir]** XeGPU dialect fixes variable name in memrefType.getStridesAndOffset
- **[mlir]** XeGPU Transforms adds block operation summary
- **[mlir]** ReshapeOpsUtils fixes variable name in shape comparison

*Full analysis: see `analysis.md`*