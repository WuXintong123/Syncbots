# LLVM Upgrade Report
**Date:** 2026-03-21 18:51 UTC
**Target LLVM:**  (d9190f814166)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `include/circt/Dialect/SV/SVExpressions.td`
- `llvm`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ImplicitLocOpBuilder moved from separate header to Builders.h
- **[mlir]** MemRefAccess constructor parameter renamed and default initialization added
- **[llvm]** memcpy calls now use std::memcpy in SmallVector
- **[llvm]** StringTable API adds getCString method and operator[] delegates to it
- **[llvm]** Instruction navigation methods getNextNonDebugInstruction and getPrevNonDebugInstruction signature changed
- **[llvm]** RuntimeLibcallImplNames refactored to use StringTable
- **[llvm]** GCC minimum version requirement increased from 12.0 to 15.0
- **[llvm]** LLVM version bumped to 22.0.0
- **[mlir]** OpenMP dialect adds AlignClause and AllocatorClause
- **[mlir]** SPIRV ImageOps documentation and attributes updated for image operands
- **[mlir]** ControlFlowInterfaces documentation updated for successor weights interpretation

*Full analysis: see `analysis.md`*