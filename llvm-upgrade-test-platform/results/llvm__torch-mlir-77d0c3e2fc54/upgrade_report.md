# LLVM Upgrade Report
**Date:** 2026-03-18 20:18 UTC
**Target LLVM:**  (7bfdaa51f155)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `lib/Dialect/TorchConversion/Transforms/CMakeLists.txt`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`
- `test/Dialect/TorchConversion/func-backend-type-conversion.mlir`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added new C API functions for LLVM dialect type IDs
- **[mlir]** Added new Linalg C API function for contraction dimensions inference from maps
- **[mlir]** Added AffineMap include to Linalg C API header
- **[mlir]** Dense dataflow analysis visitBlock now calls visitBlockTransfer instead of direct join/meet
- **[llvm]** APFloat typedef changed to using declaration
- **[llvm]** APFloat getExactInverse marked with LLVM_ABI
- **[llvm]** APInt typedef changed to using declaration
- **[cmake]** Added ALIAS target handling in export_executable_symbols
- **[cmake]** Added set_unittest_link_flags function for LTO optimization control

*Full analysis: see `analysis.md`*