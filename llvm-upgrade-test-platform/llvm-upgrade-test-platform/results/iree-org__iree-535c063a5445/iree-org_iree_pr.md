# Upgrade LLVM to 8c7674b8b3d7

This PR upgrades LLVM from `51a24f5c6c69` to `8c7674b8b3d7`, incorporating several breaking changes to MLIR APIs and LLVM optimizations.

## Breaking Changes

### MLIR C API Updates
- **New file parsing function**: Added `mlirModuleCreateParseFromFile` to MLIR C API for direct file parsing, replacing manual file reading with `mlirModuleCreateParse`
- **Python bindings migration**: Updated to use nanobind filesystem support (`nanobind/stl/filesystem.h`) instead of pybind11 filesystem handling
- **Vector dialect registration**: Added `vector::registerConvertVectorToLLVMInterface` for proper VectorToLLVM dialect interface registration

### Parser API Refactoring
- **AsmParser methods**: Refactored optional parsing methods to use delegated `parser.parseOptional*` methods instead of manual token checking
- **Resource handle parsing**: Changed `parseResourceHandle` to use `std::string` instead of `StringRef` for resource names

### LLVM Core Optimizations
- **DFS traversal optimization**: Improved `GenericCycleImpl` by combining `try_emplace` with counter increment for better performance
- **Stable name extraction**: Simplified using structured bindings pattern with `StringRef S0 = Name.rsplit().second`

## Modified Files
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

## Impact
This upgrade requires updates to any code using the modified MLIR C API functions, Python filesystem bindings, and vector dialect conversion patterns. The changes improve API consistency and performance while maintaining MLIR's core functionality.