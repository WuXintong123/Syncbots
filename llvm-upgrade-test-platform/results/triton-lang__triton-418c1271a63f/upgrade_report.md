# LLVM Upgrade Report
**Date:** 2026-03-22 09:32 UTC
**Target LLVM:**  (8957e64a20fc)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `lib/Analysis/Utility.cpp`
- `lib/Dialect/Triton/Transforms/LoopAwareCSE.cpp`
- `lib/Dialect/TritonGPU/Transforms/AccelerateMatmul.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/ScheduleLoops.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/WGMMAPipeline.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/Utility.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/BlockPingpong.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/ReorderInstructions.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSCodePartition.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSDataPartition.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSTaskPartition.cpp`

*12 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** Attribute API requires LLVM_ABI annotations
- **[llvm-ir]** ConstantRange API requires LLVM_ABI annotations
- **[llvm-ir]** Constants API requires LLVM_ABI annotations
- **[llvm-ir]** BasicBlock API requires LLVM_ABI annotations
- **[llvm-ir]** DataLayout API requires LLVM_ABI annotations
- **[llvm-ir]** DIBuilder API requires LLVM_ABI annotations
- **[llvm-cmake]** LLVM_USE_STATIC_ZSTD CMake option handling changed
- **[llvm-cmake]** CrossCompile.cmake CMAKE_MAKE_PROGRAM quoting changed
- **[mlir-dialect-amx]** AMX dialect refactored to use interfaces instead of separate IntrOp class
- **[mlir-dialect-amx]** AMX dialect CMakeLists.txt changed to use add_mlir_interface
- **[mlir-bufferization]** BufferizableOpInterface requires BufferizationState parameter
- **[mlir-bufferization]** DeallocationState constructor requires SymbolTableCollection parameter
- **[mlir-bufferization]** insertTensorCopies signature changed to use BufferizationState
- **[mlir-bufferization]** deallocateBuffersOwnershipBased return type changed
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtFloatToTF32Op to ConvertFloatToTF32Op
- **[mlir-dialect-llvmir]** NVVM dialect renamed CVTFP6Type to ConvertFP6Type
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtF32x2ToF6x2Op to ConvertF32x2ToF6x2Op
- **[mlir-dialect-llvmir]** NVVM dialect renamed CVTFP8Type to ConvertFP8Type
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtF32x2ToF8x2Op to ConvertF32x2ToF8x2Op
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtF16x2ToF8x2Op to ConvertF16x2ToF8x2Op
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtBF16x2ToF8x2Op to ConvertBF16x2ToF8x2Op
- **[mlir-dialect-llvmir]** NVVM dialect renamed DotAccumulate4WayType to DotAccumulateType
- **[mlir-dialect-llvmir]** NVVM dialect DotAccumulate ops now use getIntrinsicIDAndArgs
- **[mlir-dialect-rocdl]** ROCDL dialect refactored vector type definitions to use ROCDL_ConcreteVector
- **[mlir-dialect-rocdl]** ROCDL dialect refactored scale and convert operations with ScaleArgInfo
- **[mlir-dialect-tosa]** TOSA dialect refactored VariableOp parsing and printing
- **[mlir-ir]** MLIR IR Properties system refactored with interfaceType parameter
- **[mlir-ir]** MLIR IR StringProp now uses interfaceType parameter
- **[mlir-ir]** MLIR IR ArrayProperty now uses interfaceType parameter
- **[mlir-ir]** MLIR IR OptionalProperty now uses interfaceType parameter
- **[mlir-ir]** MLIR SymbolTableCollection made virtual with override methods
- **[mlir-interfaces]** FunctionInterfaces eraseResult now returns LogicalResult
- **[mlir-lsp]** MLIR LSP server main function signature changed
- **[mlir-dataflow]** DataFlow analysis framework virtual methods return empty instead of void
- **[mlir-dataflow]** DataFlowFramework initializeEquivalentLatticeAnchor returns void instead of void
- **[mlir-analysis]** SliceAnalysis getBackwardSlice now returns LogicalResult
- **[mlir-ir]** MLIR IR OperationSupport changed LLVM_MARK_AS_BITMASK_ENUM largest value

*Full analysis: see `analysis.md`*