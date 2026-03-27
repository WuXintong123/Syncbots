# LLVM Upgrade Report
**Date:** 2026-03-18 17:31 UTC
**Target LLVM:**  (1cd4725bb8e4)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/TransformExtensions/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/Common/TransformExtensions/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/Common/TransformExtensions/CommonExtensions.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`
- `third_party/pybind11/`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added mlirDenseElementsAttrGetIndexValue function to C API for index type elements
- **[mlir]** Added mlirLLVMFunctionTypeGetReturnType function to LLVM dialect C API
- **[mlir]** Extended LLVM IR translation C API with type translator struct
- **[mlir]** Python bindings now handle index types in DenseIntElementsAttr
- **[mlir]** Python buffer cleanup now requires GIL acquisition and Python initialization check
- **[llvm]** StringSwitch implementation optimized with template-based case handling
- **[llvm]** Runtime library detection changed from clock_gettime to shm_open for librt
- **[llvm]** Added llvm-driver to LLVM_TOOLCHAIN_TOOLS when LLVM_TOOL_LLVM_DRIVER_BUILD enabled

*Full analysis: see `analysis.md`*