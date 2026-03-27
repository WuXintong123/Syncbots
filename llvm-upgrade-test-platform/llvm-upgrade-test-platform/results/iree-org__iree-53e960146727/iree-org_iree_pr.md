# Upgrade LLVM to 534730273092

## Summary
This PR upgrades LLVM from `58f1b107d7a3` to `534730273092` (minor version bump).

## Breaking Changes
This upgrade includes several breaking changes in MLIR that require code updates:

### 1. LLVMStructType Refactoring
- **Change**: `LLVMStructType` moved from C++ header definition to ODS (`.td`) definition
- **Impact**: API for struct type creation/manipulation may have changed
- **Affected APIs**: `getIdentified()`, `getLiteral()`, `getOpaque()`, `setBody()`, `isPacked()`, `isIdentified()`, `isOpaque()`, `isInitialized()`, `getName()`, `getBody()`

### 2. New ConvertToLLVM Interfaces
- **Change**: New interfaces added for attribute and operation conversion to LLVM
- **New APIs**: `ConvertToLLVMAttrInterface`, `ConvertToLLVMOpInterface`
- **Location**: `mlir/include/mlir/Conversion/ConvertToLLVM/ToLLVMInterface.h`

### 3. GPU Warp Distribution Relocation
- **Change**: `warp_execute_on_lane_0` operation moved from Vector dialect to GPU dialect
- **Impact**: Code using this operation must update imports and namespaces
- **Affected Files**:
  - `VectorReductionToGPU.cpp`
  - `LLVMGPUExtensions.cpp`
  - `LLVMGPUExtensionsOps.td`
  - `transform_dialect_vector_distribution.mlir` (test updates)

### 4. VectorDistribution Header Updates
- **Change**: References to `WarpExecuteOnLane0Op` now use `gpu::WarpExecuteOnLane0Op` namespace
- **Affected APIs**: `moveScalarUniformCode()`, `WarpAllocationFn`

### 5. FileLineColLoc Location Attribute Refactoring
- **Change**: Location attributes now support ranges with start/end line and column information
- **New APIs**: `getStartLine()`, `getStartColumn()`, `getEndLine()`, `getEndColumn()`
- **Replaces**: Previous `line`/`column` accessors

## Files Modified
- Codegen GPU vector reduction and transform extension implementations
- Transform dialect test cases
- LLVM project submodule
- pybind11 submodule

## Testing
All existing tests have been updated to reflect the API changes. Please verify GPU codegen and vector distribution tests pass.