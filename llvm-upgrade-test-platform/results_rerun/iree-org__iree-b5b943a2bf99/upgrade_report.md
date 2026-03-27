# LLVM Upgrade Report
**Date:** 2026-03-25 15:36 UTC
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

- **[mlir]** Rename undef to poison in ComplexStructBuilder
- **[mlir]** Rename undef to poison in MemRefDescriptor
- **[mlir]** Rename undef to poison in UnrankedMemRefDescriptor
- **[mlir]** Rename undef to poison in StructBuilder
- **[mlir]** Rename createFunctionSectionPrefix to createGlobalObjectSectionPrefix in MDBuilder
- **[llvm]** Move setSectionPrefix and getSectionPrefix from Function to GlobalObject
- **[mlir]** Add ROCDL_ConcreteNonMemIntrOp class for non-memory intrinsics
- **[mlir]** Add vector store atomic RMW disable option
- **[mlir]** Update Linalg interface documentation for indexing maps

*Full analysis: see `analysis.md`*