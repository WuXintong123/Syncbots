# Upgrade LLVM to 6c64c8a6f3f7

## Summary
This PR upgrades LLVM from `f0b3b6d15b2c` to `6c64c8a6f3f7` (minor version bump). This upgrade includes several breaking changes in MLIR's bufferization and dialect conversion APIs that require updates to torch-mlir.

## Breaking Changes

### 1. **Bufferization API: FunctionOpInterface → func::FuncOp**
- `FunctionOpInterface` has been replaced with `func::FuncOp` in bufferization analysis
- Affected APIs:
  - `equivalentFuncArgs`
  - `aliasingReturnVals`
  - `readBbArgs` / `writtenBbArgs`
  - `analyzedFuncOps`
  - `startFunctionAnalysis`
- Removed `#include "mlir/Interfaces/FunctionInterfaces.h"` from `BufferizableOpInterface.h`

### 2. **FunctionArgTypeConverterFn Callback Signature**
- Updated callback signature to use `func::FuncOp` instead of `FunctionOpInterface`:
  ```cpp
  // Old
  std::function<BaseMemRefType(TensorType, Attribute memorySpace, FunctionOpInterface, const BufferizationOptions &)>
  
  // New
  std::function<BaseMemRefType(TensorType, Attribute memorySpace, func::FuncOp, const BufferizationOptions &)>
  ```

### 3. **OpenACC API Changes**
- Macro renamed: `OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS` → `ACC_DATA_CONSTRUCT_STRUCTURED_OPS`
- Pass renamed: `LegalizeDataInRegion` → `LegalizeDataValuesInRegion`
- Pass option: `openacc-legalize-data` → `openacc-legalize-data-values`

### 4. **Dialect Conversion Materialization Callbacks**
- Return type changed from `std::optional<Value>` to `Value`
- Affects `MaterializationCallbackFn` and `TargetMaterializationCallbackFn` in `DialectConversion.h`

## Modified Files
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule bump
- `externals/stablehlo` - StableHLO submodule update
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp` - API migration
- `test/CMakeLists.txt` - Test configuration updates

## Migration Notes
All code has been updated to use the new MLIR APIs. Projects depending on torch-mlir may need similar updates if they interact with bufferization or dialect conversion APIs.