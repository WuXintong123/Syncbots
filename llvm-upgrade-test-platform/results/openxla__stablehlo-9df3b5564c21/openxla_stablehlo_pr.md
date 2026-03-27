# Upgrade LLVM to 7a3356951053

## Summary
This PR upgrades LLVM from `af65cb68f553` to `7a3356951053` and adapts StableHLO to several breaking API changes in MLIR.

## Changes
- Updated `build_tools/llvm_version.txt` to reflect new LLVM version
- Updated `stablehlo/dialect/StablehloOps.cpp` and `stablehlo/dialect/TypeInference.cpp` to accommodate LLVM API changes

## Breaking Changes Addressed

### 1. **ArrayRef/TypeRange/ValueRange Default Arguments**
   - Replaced `std::nullopt` with `{}` in default arguments for `ArrayRef<T>`, `TypeRange`, `ValueRange`, `RegionRange`, and `BlockRange`

### 2. **LLVM IR Intrinsic Accessor Methods**
   - Removed unnecessary `const_cast` from intrinsic accessor methods (e.g., `getLHS()`, `getRHS()`)

### 3. **Affine Min/Max Operations**
   - Added `composeAffineMin` parameter (default: `false`) to `makeComposedAffineApply()` and related functions

### 4. **AMDGPU Pattern Population Functions**
   - Added `PatternBenefit` parameter (default: `1`) to AMDGPU pattern population functions like `populateAmdgpuResolveStridedMetadataPatterns()`

### 5. **Bufferization API**
   - Changed return type from `BaseMemRefType` to `BufferLikeType` in `getBufferType()` and related bufferization functions

## Testing
Please verify that all StableHLO dialect operations and type inference continue to function correctly with these LLVM API changes.