# LLVM Upgrade Report
**Date:** 2026-03-18 22:42 UTC
**Target LLVM:**  (32de3b9ef9e7)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/Base.td`
- `stablehlo/dialect/StablehloAttrs.td`
- `stablehlo/transforms/ChloDecompositionPatterns.td`
- `stablehlo/transforms/StablehloCompatibilityExpanderPatterns.td`
- `stablehlo/transforms/StablehloComplexMathExpanderPatterns.td`
- `stablehlo/transforms/StablehloLegalizeDeprecatedOpsPatterns.td`
- `stablehlo/transforms/optimization/StablehloAggressiveSimplificationPatterns.td`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Add C API for RewritePattern with callback-based construction
- **[mlir]** Fix parameter names in FrozenRewritePatternSet C API documentation
- **[mlir]** Add DistinctObjectsTrait support to LocalAliasAnalysis
- **[cmake]** Improve gRPC finding to support package managers like Homebrew
- **[llvm]** Refactor APFloat class hierarchy with proper encapsulation
- **[cmake]** Move -Wno-pass-failed flag handling to Clang-specific section

*Full analysis: see `analysis.md`*