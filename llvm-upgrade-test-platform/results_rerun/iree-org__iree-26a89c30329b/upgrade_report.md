# LLVM Upgrade Report
**Date:** 2026-03-25 14:55 UTC
**Target LLVM:**  (5e26fb169936)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir/tosa]** TOSA profile validation moved from Passes.h to separate TargetEnv and ProfileCompliance headers
- **[mlir/tosa]** TOSA enums and availability interfaces now generated via TableGen
- **[mlir/linalg]** Linalg structured ops builder signature changed to use std::nullopt and ArrayRef<NamedAttribute>
- **[mlir/emitc]** EmitC cast operation no longer requires SameOperandsAndResultShape trait
- **[mlir/tosa]** TOSA TableGen base classes refactored for profile/extension availability

*Full analysis: see `analysis.md`*