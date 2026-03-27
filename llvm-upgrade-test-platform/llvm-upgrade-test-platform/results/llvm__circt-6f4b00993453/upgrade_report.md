# LLVM Upgrade Report
**Date:** 2026-03-18 18:39 UTC
**Target LLVM:**  (e700f157026b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add visitBlockTransfer hook to dense dataflow analyses for customizing block-to-block lattice propagation
- **[llvm]** Deprecate APInt constructor taking raw array pointer in favor of ArrayRef-based constructors
- **[mlir]** Fix APInt construction in MLIR parser to use ArrayRef instead of raw pointer
- **[llvm]** Replace typedef with using declarations in APFloat and APInt classes

*Full analysis: see `analysis.md`*