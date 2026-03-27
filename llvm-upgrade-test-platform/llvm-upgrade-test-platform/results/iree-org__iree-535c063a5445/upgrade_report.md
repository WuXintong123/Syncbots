# LLVM Upgrade Report
**Date:** 2026-03-18 17:04 UTC
**Target LLVM:**  (8c7674b8b3d7)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add mlirModuleCreateParseFromFile function to MLIR C API
- **[mlir]** Add nanobind filesystem support to Python bindings
- **[mlir]** Add VectorToLLVM dialect interface registration
- **[mlir]** Refactor AsmParser optional parsing methods
- **[mlir]** Change resource handle parsing to use std::string
- **[llvm]** Optimize DFS traversal in GenericCycleImpl
- **[llvm]** Simplify stable name extraction using structured bindings

*Full analysis: see `analysis.md`*