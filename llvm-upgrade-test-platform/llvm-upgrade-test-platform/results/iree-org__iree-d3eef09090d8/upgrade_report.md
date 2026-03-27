# LLVM Upgrade Report
**Date:** 2026-03-22 06:26 UTC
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
- **[cmake]** CMake cache variables for host tools now use FORCE flag
- **[cmake]** CMake host tool target name handling with LLVM_USE_HOST_TOOLS
- **[cmake]** CMake setup_host_tool uses dereferenced target variable
- **[cmake]** MLIR Python dev package configuration can be disabled
- **[cmake]** Linalg ODS YAML gen CMake dependencies simplified

*Full analysis: see `analysis.md`*