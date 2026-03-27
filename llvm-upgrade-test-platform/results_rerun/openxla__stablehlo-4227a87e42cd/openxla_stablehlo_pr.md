# Upgrade LLVM to 3a6b818132e3

## Summary
This PR upgrades LLVM from commit `113f01aa82d0` to `3a6b818132e3`. This upgrade includes several breaking changes to LLVM's ADT (Abstract Data Types) library that affect container and iterator APIs.

## Breaking Changes
The LLVM upgrade introduces the following breaking changes that required code updates:

### Container Query Methods
- Added `[[nodiscard]]` attribute to `empty()` methods across container types (DenseMap, SmallPtrSet, etc.)
- Added `[[nodiscard]]` attribute to `find()`, `contains()`, and `lookup()` methods

### BitVector Changes
- Iterator category changed from `std::forward_iterator_tag` to `std::bidirectional_iterator_tag`
- Reference type changed from `int&` to `unsigned`

### DenseMap Changes
- `allocateBuckets()` return type changed from `LargeRep` to `void`

### SmallPtrSet Changes
- `SmallPtrSetIteratorImpl` now inherits from `DebugEpochBase::HandleBase`
- Added template parameter for `PtrType`

### PackedVector Changes
- Removed base class inheritance from `PackedVectorBase`

## Files Modified
- `build_tools/llvm_version.txt` - Updated LLVM version reference
- `stablehlo/tests/interpret/probe.mlir` - Updated test file to comply with new APIs

## Migration Notes
Projects using StableHLO should review their code for:
- Unused return values from `find()`, `contains()`, and `lookup()` calls (now flagged by compiler)
- Any code relying on BitVector iterator being forward-only
- Direct usage of `allocateBuckets()` return values
- SmallPtrSet iterator implementations