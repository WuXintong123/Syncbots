# Upgrade LLVM to be81df25178f

## Summary
This PR upgrades LLVM from `dfbfc0594887` to `be81df25178f` (minor version bump). This upgrade includes several breaking changes in MLIR vector/GPU dialects and LLVM utilities that require test updates.

## Breaking Changes

### MLIR Vector Dialect
- **`from_elements` operation**: Result type constraint changed from `AnyVectorOfAnyRank` to `AnyFixedVectorOfAnyRank`, disabling scalable vector support
- **`expandload` operation**: Mask parameter constraint changed from `VectorOfNonZeroRankOf` to `FixedVectorOfNonZeroRankOf`
- **New constraint**: `FixedVectorOfNonZeroRankOf` added to `CommonTypeConstraints` for fixed-size vector validation

### MLIR GPU Dialect
- **`gpu.func` operation**: Now includes `AffineScope` trait alongside existing `IsolatedFromAbove` trait, affecting scope analysis and transformations

### LLVM Utilities
- **`BitmaskEnum`**: Bitwise shift operators (`operator<<`, `operator>>`, `operator<<=`, `operator>>=`) added to detail namespace
- **`ErrorAsOutParameter`**: Constructor signature updated with explicit initialization semantics

### CMake
- **`GetHostTriple.cmake`**: Windows detection expanded for Clang compiler compatibility

## Files Modified
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_vector_distribution.mlir` - Updated for GPU dialect changes
- `compiler/src/iree/compiler/Dialect/Flow/Conversion/MeshToFlow/test/channel_creation.mlir` - Test adjustments
- `third_party/llvm-project` - LLVM submodule update
- `third_party/pybind11/` - Dependency update

## Migration Notes
Projects using vector operations with scalable vectors or GPU functions with affine scoping may require updates to accommodate the new constraints and traits.