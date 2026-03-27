# LLVM Upgrade Report
**Date:** 2026-03-18 16:01 UTC
**Target LLVM:**  (a57e58dbfaae)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `tests/e2e/regression/BUILD.bazel`
- `tests/e2e/regression/CMakeLists.txt`
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `tests/e2e/tosa_ops/BUILD.bazel`
- `tests/e2e/tosa_ops/CMakeLists.txt`
- `tests/e2e/tosa_ops/fully_connected.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add C API for Index dialect
- **[mlir]** Add ComplexCommon conversion utilities for complex division
- **[llvm]** Add errnomem memory location keyword
- **[llvm]** Simplify DXContainer root signature validation
- **[llvm]** Remove HAVE_SYS_AUXV_H cmake check, add HAVE_GETAUXVAL

*Full analysis: see `analysis.md`*