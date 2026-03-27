# LLVM Upgrade Report
**Date:** 2026-03-18 21:40 UTC
**Target LLVM:**  (d78ff5f6a9c1)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DataFlowSolver load method pointer access fix
- **[mlir]** TOSA zero point handling refactored with proper bitwidth calculation
- **[llvm]** APInt setBits function parameter validation relaxed
- **[llvm]** APInt absolute difference functions return by value instead of const reference
- **[llvm]** ArrayRef copy method uses llvm::uninitialized_copy instead of std::uninitialized_copy

*Full analysis: see `analysis.md`*