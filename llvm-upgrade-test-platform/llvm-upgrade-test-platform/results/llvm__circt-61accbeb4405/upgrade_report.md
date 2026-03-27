# LLVM Upgrade Report
**Date:** 2026-03-18 18:47 UTC
**Target LLVM:**  (8041c1154801)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** RegionBranchOpInterface visitRegionBranchControlFlowTransfer parameter type changed from RegionBranchPoint to RegionSuccessor
- **[llvm]** ArrayRef constructor from std::nullopt_t deprecated in favor of empty initialization
- **[llvm]** DGNode copy constructor and assignment operators removed from DirectedGraph

*Full analysis: see `analysis.md`*