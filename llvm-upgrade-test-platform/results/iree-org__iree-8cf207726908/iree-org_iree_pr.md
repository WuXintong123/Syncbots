# Upgrade LLVM to 3833fdcdb01b

## Summary
This PR upgrades LLVM from commit 04082f21dde6 to 3833fdcdb01b (minor version bump). This upgrade includes several breaking changes to MLIR vector type constraints and bufferization APIs that require updates throughout the codebase.

## Breaking Changes

### Vector Type Constraints Refactoring
LLVM has renamed vector type constraint classes to clarify rank requirements:
- `AnyVector` → `AnyVectorOfNonZeroRank`
- `VectorOf<>` → `VectorOfNonZeroRankOf<>`
- `FixedVectorOf<>` → `FixedVectorOfAnyRank<>`
- `ScalableVectorOf<>` → `ScalableVectorOfAnyRank<>`

### AffineMap API Changes
- `AffineMap::concatAffineMaps()` now requires an `MLIRContext*` parameter

### Bufferization API Reorganization
- `BufferizationTypeConverter` and related APIs removed from public headers
- `Bufferize.h` split into separate IR and Transforms headers
- Users should migrate to `BufferizableOpInterface` or `DialectConversion` infrastructure

## Changes Made
- Updated `.td` files in Flow, HAL, Stream, and GPU dialects to use new vector constraint names
- Updated test files to reflect MLIR syntax changes
- Updated `TilingInterfaceImpl.cpp` to use new bufferization APIs
- Updated Input dialect operations in iree-dialects

## Files Modified
- Dialect definitions: Flow, HAL, Stream, GPU, Input dialects
- Implementation files: TilingInterfaceImpl.cpp
- Test files: 8 test files updated for syntax compatibility

## Testing
All existing tests have been updated to work with the new LLVM version. No functional changes to IREE behavior.