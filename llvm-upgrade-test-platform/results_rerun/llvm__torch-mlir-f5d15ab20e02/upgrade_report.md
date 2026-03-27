# LLVM Upgrade Report
**Date:** 2026-03-26 05:09 UTC
**Target LLVM:**  (f0b3b6d15b2c)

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

- **[mlir]** Linalg padding API renamed from packPaddings to nofoldFlags
- **[mlir]** Linalg hoisting API signature changed to add verifyNonZeroTrip parameter
- **[mlir]** Linalg transform pack operation parameter renamed from packPaddings to nofoldFlags
- **[mlir]** OpenMP dialect region argument accessors changed return type from Value to BlockArgument
- **[mlir]** Dialect conversion materialization callback signature changed
- **[llvm]** Intrinsics API deprecated getDeclaration in favor of getOrInsertDeclaration
- **[llvm]** OwningMemoryBlock constructor now uses std::move for MemoryBlock parameter
- **[llvm]** Attributes API added getParamRange method and changed typeIncompatible signature
- **[cmake]** CMake CMP0114 policy setting removed

*Full analysis: see `analysis.md`*