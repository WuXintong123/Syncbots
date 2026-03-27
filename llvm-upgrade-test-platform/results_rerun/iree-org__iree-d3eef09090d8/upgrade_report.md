# LLVM Upgrade Report
**Date:** 2026-03-26 08:34 UTC
**Target LLVM:**  (dfbfc0594887)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Dialect/HAL/IR/HALTypes.h`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamTypes.h`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputDialect.h`
- `third_party/llvm-project`
- `third_party/pybind11/`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** LLVMStructType::isOpaque() now const-qualified
- **[cmake]** CMake cache variables for host tools now set with FORCE flag
- **[cmake]** CMake host tool target name handling changed for LLVM_USE_HOST_TOOLS
- **[cmake]** CMake linalg ODS YAML generation dependencies refactored
- **[cmake]** MLIR Python dev package configuration now gated by MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES

*Full analysis: see `analysis.md`*