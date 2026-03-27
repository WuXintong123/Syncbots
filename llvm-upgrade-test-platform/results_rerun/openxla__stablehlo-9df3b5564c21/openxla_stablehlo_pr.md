# Upgrade LLVM to 7a3356951053

## Summary
This PR upgrades LLVM from `af65cb68f553` to `7a3356951053` and applies necessary compatibility changes to StableHLO.

## Changes
This upgrade includes several breaking API changes in MLIR that required updates across the codebase:

### Key API Updates
1. **ArrayRef/TypeRange/ValueRange default arguments**: Replaced `std::nullopt` with `{}` for default arguments in range types
2. **Affine operations**: Added optional `composeAffineMin` parameter to `makeComposedAffineApply` and related functions
3. **Affine simplification**: New helper functions added (`simplifyAffineMinOp`, `simplifyAffineMaxOp`, `simplifyAffineMinMaxOps`)
4. **AMDGPU patterns**: Pattern population functions now accept `PatternBenefit` parameter
5. **Bufferization API**: Changed return type from `BaseMemRefType` to `BufferLikeType` in `getBufferType` and related functions

## Modified Files
- `build_tools/llvm_version.txt` - Version bump
- `stablehlo/conversions/linalg/transforms/LegalizeToLinalgUtils.cpp` - Updated affine and bufferization API calls
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h` - Updated range type handling
- `stablehlo/dialect/StablehloOps.cpp` - Updated MLIR API usage

## Testing
Please verify that:
- All existing tests pass with the updated LLVM version
- Affine operation transformations work correctly with the new optional parameters
- Bufferization operations handle the new `BufferLikeType` correctly