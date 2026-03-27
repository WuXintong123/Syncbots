# LLVM Upgrade Report
**Date:** 2026-03-22 07:09 UTC
**Target LLVM:**  (534730273092)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensionsOps.td`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/transform_dialect_vector_distribution.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** LLVMStructType moved from header to ODS definition
- **[mlir]** GPU warp distribution moved from Vector dialect to GPU dialect
- **[mlir]** VectorDistribution header updated to use gpu::WarpExecuteOnLane0Op
- **[mlir]** FileLineColLoc location attribute refactored to support ranges
- **[mlir]** pybind11 minimum version requirement increased to 2.10
- **[llvm]** Type system extended with containsNonLocalTargetExtType checks
- **[llvm]** Instruction class extended with isFPDivRem methods
- **[llvm]** Module class now has move assignment operator
- **[llvm]** AMDGPU intrinsics extended with AMDGPUMfmaScaleIntrinsic class
- **[mlir]** BuiltinDialectBytecode updated with FileLineColRange encoding
- **[mlir]** Location.h extended with FileLineColLoc class and FileLineColRange support

*Full analysis: see `analysis.md`*