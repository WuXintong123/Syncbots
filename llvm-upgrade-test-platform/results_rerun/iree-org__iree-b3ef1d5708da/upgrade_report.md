# LLVM Upgrade Report
**Date:** 2026-03-25 15:11 UTC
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

- **[mlir]** AffineLoopUnroll pass changed from OperationPass<func::FuncOp> to InterfacePass<FunctionOpInterface>
- **[mlir]** Removed buffer-deallocation pass from bufferization transforms
- **[mlir]** Complex dialect now uses generated enum declarations for ComplexRangeFlags
- **[mlir]** ComplexToLLVM and ComplexToStandard conversion pattern functions signature changed
- **[mlir]** TOSA FullyConnectedOp removed from dialect
- **[mlir]** TOSA removed input_zp and weight_zp optional attributes from quantized ops
- **[mlir]** TOSA removed populateTosaDecomposeConv2D function
- **[llvm]** Changed sys/auxv.h header detection from hardcoded to symbol-based check
- **[llvm]** DIBuilder insertDeclare, insertLabel, insertDbgValueIntrinsic signatures changed for BasicBlock insertion
- **[llvm]** DIBuilder insertDbgVariableRecord signature changed

*Full analysis: see `analysis.md`*