# Upgrade LLVM to 534730273092

## Summary
This PR upgrades LLVM from `58f1b107d7a3` to `534730273092` (minor version bump). This upgrade includes several breaking changes in MLIR that require code updates across the codebase.

## Breaking Changes

### 1. LLVMStructType Moved to ODS Definition
- **Impact**: `LLVMStructType` has been moved from a C++ class definition in `mlir/include/mlir/Dialect/LLVMIR/LLVMTypes.h` to an ODS definition in `mlir/include/mlir/Dialect/LLVMIR/LLVMTypes.td`
- **Affected APIs**: `getIdentified()`, `getLiteral()`, `getOpaque()`, `setBody()`, `isPacked()`, `isIdentified()`, `isOpaque()`, `isInitialized()`, `getName()`, `getBody()`

### 2. New ConvertToLLVM Interfaces
- **Impact**: New interfaces added for attribute and operation conversion to LLVM
- **New APIs**: 
  - `ConvertToLLVMAttrInterface`
  - `ConvertToLLVMOpInterface`
  - `populateOpConvertToLLVMConversionPatterns()`
- **Location**: `mlir/include/mlir/Conversion/ConvertToLLVM/ToLLVMInterface.h`

### 3. GPU Warp Distribution Moved to GPU Dialect
- **Impact**: `warp_execute_on_lane_0` operation moved from Vector dialect to GPU dialect
- **Old API**: `vector::WarpExecuteOnLane0Op`
- **New API**: `gpu::WarpExecuteOnLane0Op`
- **Updated Files**: 
  - `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
  - `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
  - `compiler/src/iree/compiler/Codegen/LLVMGPU/test/transform_dialect_vector_distribution.mlir`

### 4. VectorDistribution Header Updated
- **Impact**: `VectorDistribution.h` now uses `gpu::WarpExecuteOnLane0Op` instead of the Vector dialect version
- **Affected Functions**: `moveScalarUniformCode()`

### 5. FileLineColLoc Location Attribute Refactored
- **Impact**: Location attributes now support ranges with start/end line and column information
- **Old API**: `line`, `column` attributes
- **New API**: `start_line`, `start_column`, `end_line`, `end_column` attributes
- **New Type**: `FileLineColRange`

## Files Modified
- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/transform_dialect_vector_distribution.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

## Testing
All affected code paths have been updated to use the new APIs. Existing tests should pass with these changes.