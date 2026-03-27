# LLVM Upgrade: 49d5bb0ad0cb → ebf5d9ef7de2

## Summary
This PR upgrades LLVM to commit ebf5d9ef7de2, which includes several breaking API changes to container classes, IR functions, and intrinsic definitions.

## Changes
- Updated LLVM hash reference in `cmake/llvm-hash.txt`
- Updated warp specialization MLIR test to accommodate LLVM API changes

## Breaking Changes

### Container API Refactoring
- **DenseMap/SmallDenseMap constructors**: Refactored to use delegating constructor pattern
  - Removed: `DenseMap::init(unsigned InitNumEntries)` and `SmallDenseMap::init(unsigned InitNumEntries)`
  - Updated: Constructor calls to use new delegating pattern
  
- **DenseMap growth method**: Signature changed
  - Removed: `void grow(unsigned AtLeast)`
  - Added: `bool maybeMoveFast(DenseMap &&Other)`

### IR API Changes
- Added `LLVM_ABI` export markers to IR API functions including:
  - `isMaxSignedValue()`
  - `insertDeclareValue()`
  - `findDVRDeclareValues()`

### Intrinsic System Updates
- **New intrinsic property classes**: `IntrRead`, `IntrWrite`, `ArgProperty`, `ArgName`, `ImmArgPrinter`, `ArgInfo`
- **AArch64 intrinsics**: Template classes now accept optional `Attrs` parameter
  - `AdvSIMD_1VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>`
  - `AdvSIMD_2VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>`
  - `AdvSIMD_3VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>`
- **AMDGPU intrinsics**: `AMDGPUWaveReduce` default type parameter changed from `llvm_anyint_ty` to `llvm_any_ty`

## Testing
- Verified warp specialization MLIR tests pass with updated LLVM