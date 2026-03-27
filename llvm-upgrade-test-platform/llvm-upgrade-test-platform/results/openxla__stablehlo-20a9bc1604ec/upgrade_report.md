# LLVM Upgrade Report
**Date:** 2026-03-22 04:06 UTC
**Target LLVM:**  (842377882a3f)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** Argument.h methods now marked with LLVM_ABI
- **[llvm-ir]** Attributes.h API marked with LLVM_ABI for stability
- **[llvm-ir]** Constants.h API marked with LLVM_ABI
- **[llvm-ir]** ConstantRange API marked with LLVM_ABI
- **[llvm-ir]** BasicBlock.h API marked with LLVM_ABI
- **[llvm-ir]** DataLayout API marked with LLVM_ABI
- **[llvm-ir]** DIBuilder API marked with LLVM_ABI
- **[llvm-ir]** AutoUpgrade API marked with LLVM_ABI
- **[llvm-cmake]** CrossCompile.cmake CMAKE_MAKE_PROGRAM quoting fixed
- **[mlir-dataflow]** buildOperationEquivalentLatticeAnchor empty body syntax
- **[mlir-dataflow]** initializeEquivalentLatticeAnchor empty body syntax
- **[mlir-amx]** AMX dialect refactored to use AMXIntrinsicOpInterface
- **[mlir-amx]** AMX CMakeLists.txt refactored to use add_mlir_interface
- **[mlir-arith]** Arith dialect adds scaling_extf and scaling_truncf operations
- **[mlir-arith]** Arith dialect adds F8E8M0 expansion patterns
- **[mlir-armsve]** ArmSVE adds populateLowerContractionToSVEI8MMPatternPatterns
- **[mlir-bufferization]** DeallocationState constructor now requires SymbolTableCollection
- **[mlir-bufferization]** BufferizableOpInterface adds BufferizationState parameter
- **[mlir-bufferization]** Bufferization adds removeSymbol and insertSymbol utilities
- **[mlir-bufferization]** deallocateBuffersOwnershipBased now returns LogicalResult
- **[mlir-bufferization]** insertTensorCopies signature changed
- **[mlir-dlti]** DLTI dialect adds function pointer alignment and legal int widths
- **[mlir-gpu]** GPU dialect documentation clarified for lowering targets
- **[mlir-nvvm]** NVVM CvtFloatToTF32Op renamed to ConvertFloatToTF32Op
- **[mlir-nvvm]** NVVM CVTFP6Type renamed to ConvertFP6Type
- **[mlir-nvvm]** NVVM CvtF32x2ToF6x2Op renamed to ConvertF32x2ToF6x2Op
- **[mlir-nvvm]** NVVM CVTFP8Type renamed to ConvertFP8Type
- **[mlir-nvvm]** NVVM CvtF32x2ToF8x2Op renamed to ConvertF32x2ToF8x2Op
- **[mlir-nvvm]** NVVM CvtF16x2ToF8x2Op renamed to ConvertF16x2ToF8x2Op
- **[mlir-nvvm]** NVVM CvtBF16x2ToF8x2Op renamed to ConvertBF16x2ToF8x2Op
- **[mlir-nvvm]** NVVM adds CpAsyncBulkPrefetchOp with evictPriority and l2CacheHint
- **[mlir-nvvm]** NVVM DotAccumulate4WayType renamed to DotAccumulateType
- **[mlir-nvvm]** NVVM dot operations refactored to use getIntrinsicIDAndArgs
- **[mlir-scf]** TileUsingInterface parameter renamed from tileSize to tileSizes
- **[mlir-spirv]** SPIRV GL operations documentation improved
- **[mlir-spirv]** SPIRV NonUniform operations documentation improved
- **[mlir-tensor]** Tensor dialect adds populateFoldCollapseExtractPatterns
- **[mlir-tensor]** Tensor dialect adds runtime operation verification
- **[mlir-tensor]** Tensor utilities add dropGivenUnitDims for CollapseShapeOp
- **[mlir-tosa]** TOSA VariableOp refactored with parseVariableOpTypeOrInitialValue
- **[mlir-tosa]** TOSA VariableOp adds getVariableType utility
- **[mlir-transform]** Transform dialect applyToOne signature changed
- **[mlir-xegpu]** XeGPU utilities add layout and extraction functions
- **[mlir-xegpu]** XeGPU adds structural type conversion for tensor types
- **[mlir-ir]** Builders add getF8E8M0Type() method
- **[mlir-ir]** Constraints.td adds PropConstraint class
- **[mlir-ir]** Location.h adds findInstanceOfOrUnknown template method
- **[mlir-ir]** OperationSupport.h LLVM_MARK_AS_BITMASK_ENUM updated
- **[mlir-ir]** Properties.td refactored with interfaceTypeParam
- **[mlir-ir]** Properties.td StringProp uses interfaceTypeParam
- **[mlir-ir]** Properties.td ArrayProperty uses interfaceTypeParam
- **[mlir-ir]** Properties.td OptionalProperty uses interfaceTypeParam
- **[mlir-ir]** SymbolTable now uses virtual methods in SymbolTableCollection
- **[mlir-ir]** Value adds getNumUses, hasNUses, hasNUsesOrMore methods
- **[mlir-interfaces]** DataLayoutInterfaces adds function pointer alignment and legal int widths
- **[mlir-pass]** Pass::printAsTextualPipeline adds pretty parameter
- **[mlir-pass]** PassManager::printAsTextualPipeline adds pretty parameter
- **[mlir-lsp]** MLIR LSP server adds MlirLspRegistryFunction header
- **[mlir-cmake]** MLIR CMake adds MLIR_CONFIG_IRDL_TO_CPP_EXE
- **[mlir-cmake]** MLIR CMake adds IRDLToCpp.cmake module
- **[mlir-linalg]** Linalg Transforms adds BufferizationState forward declaration
- **[mlir-llvm]** LLVM conversion pattern adds getStridedElementPtr method

*Full analysis: see `analysis.md`*