# LLVM Upgrade Report
**Date:** 2026-03-18 22:13 UTC
**Target LLVM:**  (0c2701fe7fa0)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added TypeID getters for LLVM dialect pointer and struct types
- **[mlir]** Added Linalg contraction dimension inference from affine maps
- **[llvm]** Added LLVM_ABI annotation to APFloat getExactInverse method
- **[llvm]** Added carry-less multiply operations to APInt
- **[cmake]** Fixed alias target handling in export_executable_symbols
- **[cmake]** Added default_gtest target support for unittest linking
- **[mlir]** Replaced std::transform with llvm::transform in FlatLinearValueConstraints

*Full analysis: see `analysis.md`*