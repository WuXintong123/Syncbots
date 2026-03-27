# LLVM Upgrade Report
**Date:** 2026-03-22 06:48 UTC
**Target LLVM:**  (3833fdcdb01b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/test/bufferize_copy_only_dispatches.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/fold_tensor_extract_op.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/iree_comprehensive_bufferize.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/tile_and_distribute_to_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/Dialect/GPU/IR/IREEGPUDialect.td`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_x86_64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/gpu_set_num_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/config_default_linalg_ext_ops.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/tile_and_promote_cooperative_matrix.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/IR/FlowOps.td`
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALBase.td`
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALOps.td`
- `compiler/src/iree/compiler/Dialect/LinalgExt/IR/TilingInterfaceImpl.cpp`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamOps.td`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputOps.td`
- `third_party/llvm-project`
- `third_party/pybind11/`

*17 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Vector type constraints renamed to enforce non-zero rank
- **[mlir]** Vector type constraint classes renamed for clarity on rank requirements
- **[mlir]** Fixed and scalable vector type constraints renamed to indicate any rank support
- **[mlir]** Scalable vector type constraint renamed to indicate any rank support
- **[mlir]** AffineMap concatenation function signature changed to require MLIRContext
- **[mlir]** BufferizationTypeConverter and related APIs removed from public headers
- **[mlir]** Bufferization header reorganization - Bufferize.h split into IR and Transforms
- **[mlir]** Func dialect no longer re-exports BufferizationTypeConverter
- **[mlir]** ARM SME and Vector dialect mask operands now require non-zero rank vectors
- **[mlir]** Vector dialect mask constraints updated to use non-zero rank type

*Full analysis: see `analysis.md`*