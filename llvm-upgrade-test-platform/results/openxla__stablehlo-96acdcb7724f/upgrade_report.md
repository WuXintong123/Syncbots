# LLVM Upgrade Report
**Date:** 2026-03-18 22:20 UTC
**Target LLVM:**  (2bc22ea02edd)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add visitBlockTransfer hook to dense dataflow analyses for customizing block-to-block lattice propagation
- **[mlir]** Migrate from deprecated APInt constructor to ArrayRef-based constructor
- **[llvm]** Replace typedef with using declarations in APFloat and APInt classes
- **[llvm]** Deprecate APInt constructor with raw array parameter

*Full analysis: see `analysis.md`*