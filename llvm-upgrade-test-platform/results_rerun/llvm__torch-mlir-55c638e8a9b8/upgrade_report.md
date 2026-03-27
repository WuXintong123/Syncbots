# LLVM Upgrade Report
**Date:** 2026-03-25 18:46 UTC
**Target LLVM:**  (1506ba95d7c3)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** Removed IsNewDbgInfoFormat field and related methods from BasicBlock
- **[llvm-ir]** Removed IsNewDbgInfoFormat field and related methods from Function
- **[llvm-ir]** Removed IsNewDbgInfoFormat field and related methods from Module
- **[llvm-ir]** Removed ScopedDbgInfoFormatSetter template class
- **[llvm-ir]** Changed applyMergedLocation signature to use DebugLoc instead of DILocation pointers
- **[llvm-ir]** Changed CreateVScale signature to take Type instead of Constant
- **[llvm-ir]** Renamed CreateElementCount and CreateTypeSize parameter from DstType to Ty
- **[llvm-ir]** Moved getAlignment from GlobalObject to GlobalVariable
- **[llvm-ir]** Changed HybridPatchableTargetSuffix from constexpr string_view to array-based definition
- **[llvm-ir]** Removed VectorBuilder header and class
- **[llvm-support]** Renamed z/OS auto-conversion functions to generic names
- **[llvm-support]** Changed AutoConvert header include from ErrorOr to Error
- **[llvm-support]** Removed kValue > 0 check from MathExtras static_assert
- **[llvm-cmake]** Removed PURE_WINDOWS CMake variable, replaced with WIN32
- **[mlir-transform]** Changed Transform pass options from string attributes to DictionaryAttr
- **[mlir-scf]** Renamed tileSize parameter to tileSizes in TileUsingInterface
- **[mlir-reshape]** Fixed variable name in ReshapeOpsUtils from srcSubShape to resultSubShape

*Full analysis: see `analysis.md`*