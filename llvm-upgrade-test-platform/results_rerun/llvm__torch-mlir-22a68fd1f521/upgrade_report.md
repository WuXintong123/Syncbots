# LLVM Upgrade Report
**Date:** 2026-03-25 18:59 UTC
**Target LLVM:**  (03f616eb3acf)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-cmake]** LLVM_USE_STATIC_ZSTD CMake option handling improved
- **[llvm-cmake]** CMake variable quoting in CrossCompile.cmake for CMAKE_MAKE_PROGRAM
- **[mlir-dialect-armneon]** ArmNeon dialect now has TransformOps subdirectory
- **[mlir-dialect-armsve]** ArmSVE dialect now has TransformOps subdirectory
- **[mlir-bufferization]** DeallocationState constructor now requires SymbolTableCollection parameter
- **[mlir-bufferization]** BufferizableOpInterface methods now require BufferizationState parameter
- **[mlir-nvvm]** NVVM dialect renames CvtFloatToTF32Op to ConvertFloatToTF32Op
- **[mlir-nvvm]** NVVM dialect renames CVTFP6Type to ConvertFP6Type
- **[mlir-nvvm]** NVVM dialect renames DotAccumulate4WayType to DotAccumulateType
- **[mlir-tosa]** TOSA dialect VariableOp parser/printer methods renamed
- **[mlir-pass]** Pass pipeline printAsTextualPipeline now accepts pretty parameter
- **[mlir-ir]** OperationSupport.h updates LLVM_MARK_AS_BITMASK_ENUM largest value
- **[mlir-ir]** Properties.td adds interfaceTypeParam to Property class
- **[mlir-symboltable]** SymbolTableCollection methods now virtual

*Full analysis: see `analysis.md`*