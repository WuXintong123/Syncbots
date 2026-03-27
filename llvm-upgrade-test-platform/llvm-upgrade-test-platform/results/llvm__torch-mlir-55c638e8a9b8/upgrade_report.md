# LLVM Upgrade Report
**Date:** 2026-03-18 21:14 UTC
**Target LLVM:**  (1506ba95d7c3)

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

- **[mlir]** Add ConvertOpInterfaceToLLVMPattern template class for interface-based LLVM conversions
- **[mlir]** Replace insert with try_emplace in IRNumbering for attributes and types
- **[mlir]** Fix GatherToLDSOp destination memref type extraction bug
- **[llvm]** Remove PURE_WINDOWS macro in favor of direct WIN32 checks

*Full analysis: see `analysis.md`*