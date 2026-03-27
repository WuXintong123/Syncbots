# LLVM Upgrade Report
**Date:** 2026-03-18 16:16 UTC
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

- **[mlir]** MLIR C API adds mlirModuleCreateParseFromFile function
- **[mlir]** Arith dialect adds ShardingInterfaceImpl registration
- **[mlir]** Integer range analysis fixes loop bound calculation with block context
- **[llvm]** DependenceAnalysis depends method removes PossiblyLoopIndependent parameter
- **[llvm]** CMake adds HAVE_SYS_AUXV_H configuration check
- **[llvm]** CMake install targets now include PDB files when LLVM_ENABLE_PDB is set

*Full analysis: see `analysis.md`*