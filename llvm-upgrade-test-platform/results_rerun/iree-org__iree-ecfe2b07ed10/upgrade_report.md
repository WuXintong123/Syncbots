# LLVM Upgrade Report
**Date:** 2026-03-25 15:28 UTC
**Target LLVM:**  (3e223e3a202c)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/plugins/input/TOSA/InputConversion/test/apply_pdl_patterns_tosa.mlir`
- `compiler/plugins/input/TOSA/InputConversion/test/tosa.pdl.mlir`
- `samples/custom_dispatch/cpu/mlp_plugin/mlp_tosa.mlir`
- `samples/custom_dispatch/cpu/mlp_plugin/mlp_tosa_spec.pdl.mlir`
- `tests/e2e/regression/dynamic_tosa_clamp.mlir`
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `tests/e2e/tosa_ops/clamp.mlir`
- `tests/e2e/tosa_ops/reshape.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*10 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DLTI query interface now supports StringRef keys in addition to DataLayoutEntryKey
- **[mlir]** Mesh dialect getMesh() now returns empty string instead of asserting when mesh is null
- **[mlir]** Mesh dialect ShardingInterface constructor now requires closing brace
- **[mlir]** OpenACC dialect builders refactored to use PointerLikeType casting
- **[mlir]** TOSA dialect ZeroPointTensor type replaced with ScalarTensor
- **[mlir]** TOSA dialect shift parameter changed from optional rank-1 tensor to required
- **[mlir]** TOSA dialect pad_const changed from ScalarTensor to Rank0Tensor
- **[mlir]** Tensor dialect now exports hasFoldableTensorCastOperand and getUpdatedOperandsAfterCastOpFolding utilities
- **[mlir]** MLIRConfig.cmake no longer exports MLIR_INCLUDE_DIR and MLIR_MAIN_SRC_DIR variables
- **[llvm]** IRBuilder template constructor signature changed to remove default parameter

*Full analysis: see `analysis.md`*