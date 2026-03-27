# LLVM Upgrade Report
**Date:** 2026-03-18 16:50 UTC
**Target LLVM:**  (a1984ec5eab0)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ComplexStructBuilder undef method renamed to poison
- **[mlir]** AMDGPU LDS barrier lowering uses SWaitcntOp instead of WaitcntOp

*Full analysis: see `analysis.md`*