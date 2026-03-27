# LLVM Upgrade Report
**Date:** 2026-03-21 17:43 UTC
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
- **[mlir]** Linalg transform ops packPaddings parameter renamed to nofoldFlags
- **[mlir]** OpenMP ops region argument accessors changed from Value to BlockArgument
- **[llvm]** Intrinsics::getDeclaration deprecated in favor of getOrInsertDeclaration
- **[llvm]** typeIncompatible function signature changed to include AttributeSet parameter
- **[llvm]** OwningMemoryBlock constructor now uses std::move for MemoryBlock
- **[cmake]** CMake CMP0114 policy setting removed
- **[mlir]** Linalg structured ops documentation changed from inits to outs
- **[mlir]** BuiltinAttributes APInt construction now uses APInt constructor with additional parameter

*Full analysis: see `analysis.md`*