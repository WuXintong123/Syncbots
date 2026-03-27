# LLVM Upgrade Report
**Date:** 2026-03-18 21:08 UTC
**Target LLVM:**  (e56384ff540e)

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

- **[mlir]** Added DataFlow utility functions header with loadBaselineAnalyses helper
- **[mlir]** Enhanced DeadCodeAnalysis with debug logging and tracing
- **[llvm]** Simplified PointerIntPair updateInt implementation
- **[llvm]** Changed HashRecognize PolynomialInfo LHS from const Value* to Value
- **[llvm]** Added SYS_IOCTL_H detection to CMake configuration
- **[llvm]** Added BINARY_DIR parameter to add_lit_testsuites CMake function

*Full analysis: see `analysis.md`*