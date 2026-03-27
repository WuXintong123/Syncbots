# LLVM Upgrade Report
**Date:** 2026-03-18 21:35 UTC
**Target LLVM:**  (eda3e96b401a)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Remove redundant return statements in virtual functions
- **[mlir]** Remove redundant return statements in virtual functions
- **[llvm]** Add LLVM_ABI annotations to APFixedPoint methods

*Full analysis: see `analysis.md`*