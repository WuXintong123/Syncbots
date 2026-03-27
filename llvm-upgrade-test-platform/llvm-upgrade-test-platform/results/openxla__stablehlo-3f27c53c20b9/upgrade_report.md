# LLVM Upgrade Report
**Date:** 2026-03-18 22:27 UTC
**Target LLVM:**  (42a8ff877d47)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** RegionBranchOpInterface visitRegionBranchControlFlowTransfer signature changed RegionBranchPoint to RegionSuccessor
- **[llvm]** Bitfields validation changed from <= to < for FirstBit and LastBit bounds checking
- **[llvm]** BitmaskEnum trait detection changed from sizeof-based SFINAE to std::void_t

*Full analysis: see `analysis.md`*