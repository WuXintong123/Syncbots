# LLVM Upgrade Report
**Date:** 2026-03-26 05:05 UTC
**Target LLVM:**  (6c64c8a6f3f7)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp`
- `projects/ltc/csrc/base_lazy_backend/CMakeLists.txt`
- `test/CMakeLists.txt`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** FunctionOpInterface replaced with func::FuncOp in bufferization analysis state
- **[mlir]** FunctionArgTypeConverterFn callback signature changed to use func::FuncOp
- **[mlir]** Removed FunctionInterfaces.h include from BufferizableOpInterface.h
- **[mlir]** OpenACC macro renamed from OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS to ACC_DATA_CONSTRUCT_STRUCTURED_OPS
- **[mlir]** OpenACC pass renamed from LegalizeDataInRegion to LegalizeDataValuesInRegion
- **[mlir]** Dialect conversion materialization callbacks now return Value instead of std::optional<Value>
- **[llvm]** ArrayRef constructor changed from const reference to value parameter for initializer_list
- **[llvm]** ArrayRef::slice(N) replaced with drop_front(N)
- **[llvm]** Registry template instantiation macro changed to use LLVM_ABI_EXPORT
- **[cmake]** CMake export file linker flag format changed for MSVC
- **[cmake]** CMake LINK_FLAGS property changed to LINK_OPTIONS with APPEND instead of APPEND_STRING
- **[cmake]** Compiler-RT library not found message changed from STATUS to WARNING

*Full analysis: see `analysis.md`*