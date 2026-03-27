# LLVM Upgrade Report
**Date:** 2026-03-18 22:05 UTC
**Target LLVM:**  (8f264586d752)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** IRDL dialect adds new C API functions for VariadicityAttr and VariadicityArrayAttr
- **[mlir]** ExecutionEngine C API adds enablePIC parameter for position independent code generation
- **[mlir]** IntegerRangeAnalysis changes loop bound handling from optional to direct OpFoldResult
- **[llvm]** CrossCompile CMake fixes LLVM_TABLEGEN_FLAGS handling with semicolon escaping

*Full analysis: see `analysis.md`*