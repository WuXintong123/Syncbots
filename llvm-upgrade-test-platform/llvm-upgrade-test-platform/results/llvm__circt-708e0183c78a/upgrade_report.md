# LLVM Upgrade Report
**Date:** 2026-03-18 19:40 UTC
**Target LLVM:**  (681ecae9133b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`
- `tools/arcilator/arcilator.cpp`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ExecutionEngine initialization split from constructor into explicit method
- **[mlir]** Added addLocalModulo method to IntegerRelation for modular arithmetic
- **[mlir]** Added iterVarKind method to IntegerRelation for variable iteration
- **[llvm]** Removed LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS compile definition
- **[llvm]** Removed __SHORT_FILE__ compile definitions from source processing
- **[llvm]** Removed getExactLog2 method from APFloat, kept getExactLog2Abs
- **[cmake]** Added LIBC_THREAD_MODE definition when threads disabled in libcxx

*Full analysis: see `analysis.md`*