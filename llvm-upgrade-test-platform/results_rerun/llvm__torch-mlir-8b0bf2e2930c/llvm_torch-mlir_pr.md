# Upgrade LLVM to 6c64c8a6f3f7

## Summary
This PR upgrades LLVM from `f0b3b6d15b2c` to `6c64c8a6f3f7` (minor version bump). The upgrade includes several breaking API changes in MLIR that require updates to torch-mlir's codebase.

## Key Changes

### MLIR Bufferization API Updates
- **FunctionOpInterface → func::FuncOp**: Replaced generic `FunctionOpInterface` with concrete `func::FuncOp` in bufferization analysis state and related APIs
  - Affected: `equivalentFuncArgs`, `aliasingReturnVals`, `readBbArgs`, `writtenBbArgs`, `analyzedFuncOps`, `startFunctionAnalysis`
  - Removed: `#include "mlir/Interfaces/FunctionInterfaces.h"` from `BufferizableOpInterface.h`

- **FunctionArgTypeConverterFn Callback**: Updated signature to use `func::FuncOp` instead of `FunctionOpInterface`

### Dialect Conversion Changes
- **Materialization Callbacks**: Return type changed from `std::optional<Value>` to `Value`
  - Affects: `MaterializationCallbackFn`, `TargetMaterializationCallbackFn`

### OpenACC Updates
- **Macro Rename**: `OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS` → `ACC_DATA_CONSTRUCT_STRUCTURED_OPS`
- **Pass Rename**: `LegalizeDataInRegion` → `LegalizeDataValuesInRegion`

## Modified Files
- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp`
- `projects/ltc/csrc/base_lazy_backend/CMakeLists.txt`
- `test/CMakeLists.txt`

## Testing
All existing tests should pass with these API updates. Please verify bufferization and dialect conversion functionality.