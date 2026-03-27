# LLVM Upgrade Report
**Date:** 2026-03-18 21:58 UTC
**Target LLVM:**  (125948a058dc)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** AMDGPU dialect adds new TDM type APIs to C interface
- **[mlir]** Complex dialect C API header added
- **[mlir]** Migrate from llvm::make_scope_exit to CTAD scope_exit
- **[mlir]** Remove incomplete liveness analysis code for RegionBranchOpInterface
- **[llvm]** New LLVM ABI types system introduced
- **[llvm]** Add e2k architecture support to config.guess
- **[llvm]** Refactor LLVM compile flags handling in CMake
- **[cmake]** Fix gRPC CMake package version variable conflicts

*Full analysis: see `analysis.md`*