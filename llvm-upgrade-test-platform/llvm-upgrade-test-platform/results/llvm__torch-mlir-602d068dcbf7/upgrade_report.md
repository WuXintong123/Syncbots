# LLVM Upgrade Report
**Date:** 2026-03-21 15:34 UTC
**Target LLVM:**  (6d847b1aada5)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** IntegerRelation::findConstraintWithNonZeroAt now returns std::optional instead of bool with out parameter
- **[mlir]** AMDGPUToROCDL conversion patterns now take non-const LLVMTypeConverter reference
- **[mlir]** TOSA conv ops zero point operands replaced with getter methods
- **[mlir]** TOSA PadOp pad_const type changed from Rank0Tensor to ScalarTensor
- **[mlir]** XeGPU load/store ops getValueType now returns VectorType instead of Type
- **[mlir]** XeGPU matrix multiply op now has sg_map attributes for subgroup mapping
- **[mlir]** OpenMP clause attributes now use typed enum attributes for grainsize and num_tasks
- **[mlir]** SPIRV image operand attribute renamed from imageoperands to image_operands
- **[mlir]** SPIRV image ops now have predicate traits for operand validation
- **[llvm]** AlignOf header now uses std::algorithm instead of std::aligned_union_t
- **[llvm]** CMake variable LLVM_BUILD_TELEMETRY renamed to LLVM_ENABLE_TELEMETRY
- **[mlir]** MLIR CMake package configuration refactored with separate build and install versions
- **[mlir]** NVVM redux intrinsic now requires abs and nan parameters

*Full analysis: see `analysis.md`*