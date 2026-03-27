# Upgrade LLVM to be81df25178f

## Summary
Minor LLVM upgrade from dfbfc0594887 to be81df25178f with several breaking changes in MLIR Vector/GPU dialects and LLVM utilities.

## Changes

### MLIR Vector Dialect
- **Vector `from_elements` operation**: Now restricts result types to fixed-size vectors (disables scalable vector support)
  - Changed: `AnyVectorOfAnyRank` → `AnyFixedVectorOfAnyRank`
  
- **Vector `expandload` operation**: Mask parameter now requires fixed-size vectors
  - Changed: `VectorOfNonZeroRankOf<[I1]>` → `FixedVectorOfNonZeroRankOf<[I1]>`

### MLIR GPU Dialect
- **`gpu.func` operation**: Added `AffineScope` trait to the operation
  - New traits: `[HasParent<"GPUModuleOp">, AutomaticAllocationScope, FunctionOpInterface, IsolatedFromAbove, AffineScope]`

### LLVM Infrastructure
- **CMake `GetHostTriple.cmake`**: Enhanced Windows support for Clang compiler detection
  - Now properly handles Clang on Windows in addition to MSVC
  
- **`BitmaskEnum`**: Added bitshift operators to detail namespace
  - New operators: `operator<<`, `operator>>`, `operator<<=`, `operator>>=`
  
- **`Error.h`**: Updated `ErrorAsOutParameter` constructor signature

## Files Modified
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_vector_distribution.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/Conversion/MeshToFlow/test/channel_creation.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

## Migration Notes
⚠️ **Breaking Changes**: Code using scalable vectors with `from_elements` or `expandload` operations will need to be updated to use fixed-size vectors. GPU function operations may need adjustment if they rely on the absence of the `AffineScope` trait.