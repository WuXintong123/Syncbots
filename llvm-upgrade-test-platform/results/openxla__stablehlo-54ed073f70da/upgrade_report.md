# LLVM Upgrade Report
**Date:** 2026-03-18 23:12 UTC
**Target LLVM:**  (fc44a4fcd3c5)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DataFlowSolver::eraseState method moved outside class definition
- **[mlir]** GPU to SPIRV conversion now checks targets attribute for TargetEnvAttr
- **[llvm]** Bitset class made StorageType protected and Bits private
- **[llvm]** DenseMap clear method uses range-based for loop instead of pointer iteration
- **[cmake]** LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS compile definition removed
- **[cmake]** __SHORT_FILE__ compile definition generation removed from LLVMProcessSources
- **[cmake]** LibcCommonUtils adds thread mode definition when threads disabled

*Full analysis: see `analysis.md`*