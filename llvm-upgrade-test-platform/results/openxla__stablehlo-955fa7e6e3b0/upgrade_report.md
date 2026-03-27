# LLVM Upgrade Report
**Date:** 2026-03-22 03:52 UTC
**Target LLVM:**  (af65cb68f553)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Affine delinearize/linearize index ops lowering functions exposed
- **[mlir]** EmitC VerbatimOp format arguments now accept LValueType in addition to EmitCType
- **[llvm]** PURE_WINDOWS CMake variable removed, replaced with WIN32
- **[llvm]** RuntimeLibcalls.def entries changed from nullptr to LIBCALL_NO_NAME for unnamed libcalls
- **[llvm]** InstVisitor.h refactored debug intrinsic visitor hierarchy
- **[mlir]** Tensor createPadHighOp signature changed from SmallVector to ValueRange
- **[mlir]** SPIRV GL ops documentation updated for scalar type requirements

*Full analysis: see `analysis.md`*