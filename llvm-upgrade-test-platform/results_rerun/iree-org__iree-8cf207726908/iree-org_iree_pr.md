# Upgrade LLVM to 3833fdcdb01b

## Summary
This PR upgrades LLVM from commit 04082f21dde6 to 3833fdcdb01b (minor version bump). This upgrade includes several breaking changes to MLIR vector type constraints and bufferization APIs that require updates across the codebase.

## Breaking Changes

### Vector Type Constraints Refactoring
LLVM has renamed vector type constraint classes to better reflect their rank requirements:

- `AnyVector` → `AnyVectorOfNonZeroRank`
- `VectorOf<>` → `VectorOfNonZeroRankOf<>`
- `FixedVectorOf<>` → `FixedVectorOfAnyRank<>`
- `ScalableVectorOf<>` → `ScalableVectorOfAnyRank<>`
- `IsFixedVectorTypePred` → `IsFixedVectorOfAnyRankTypePred`

These changes clarify whether constraints allow vectors of any rank or require non-zero rank.

### AffineMap API Changes
- `concatAffineMaps(ArrayRef<AffineMap> maps)` now requires an explicit `MLIRContext *context` parameter

### Bufferization Header Reorganization
- `BufferizeTypeConverter` and related utilities have been moved from public API headers to internal implementation
- Affected headers: `mlir/Dialect/Bufferization/Transforms/Bufferize.h` and `mlir/Dialect/Func/Transforms/Passes.h`

## Changes Made
Updated all affected files to use the new API names and signatures:
- Updated `.td` dialect definition files with new vector type constraints
- Updated test files to reflect API changes
- Updated implementation files to pass required context parameters

## Files Modified
- Codegen test files (bufferize, fold, tile operations)
- Dialect definition files (GPU, Flow, HAL, Stream, Input)
- Bufferization implementation files
- LLVM and pybind11 submodules