# LLVM Upgrade Report
**Date:** 2026-03-18 19:22 UTC
**Target LLVM:**  (580860e8b734)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added hash and equality functions for MLIR modules and operations
- **[mlir]** Added mlirApplyPatternsAndFoldGreedilyWithOp function for operation-level pattern application
- **[mlir]** Added hasSymbolTable flag tracking in DeadCodeAnalysis for symbol table operations
- **[llvm]** Deprecated APInt constructor with numWords parameter
- **[llvm]** Made find_prev_unset method const in BitVector
- **[llvm]** Removed next_unset_in_word private method from BitVector
- **[llvm]** Added llvm-ml64 to LLVM toolchain tools list
- **[llvm]** Added SKIP parameter to add_lit_testsuites CMake function
- **[llvm]** Fixed AIX system name detection in CMake host triple detection

*Full analysis: see `analysis.md`*