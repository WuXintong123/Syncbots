# LLVM Upgrade Report
**Date:** 2026-03-22 03:58 UTC
**Target LLVM:**  (2c440232e261)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** DebugLoc API changed from DILocation* to DebugLoc in applyMergedLocation
- **[llvm-ir]** ScopedDbgInfoFormatSetter template class removed from DebugProgramInstruction.h
- **[llvm-ir]** IsNewDbgInfoFormat field and setIsNewDbgInfoFormat method removed from BasicBlock, Function, Module
- **[llvm-ir]** VectorBuilder header removed from llvm/IR/VectorBuilder.h
- **[llvm-ir]** Mangler.h HybridPatchableTargetSuffix changed from string_view to constexpr array
- **[mlir-transform]** Transform dialect attributes moved to separate TransformAttrs.td and TransformAttrs.h
- **[mlir-transform]** Transform pass operation now uses DictionaryAttr for options instead of string attributes
- **[mlir-utils]** ReshapeOpsUtils.h variable name corrected in reshape logic
- **[llvm-support]** Compiler.h adds Cygwin to MVS platform check

*Full analysis: see `analysis.md`*