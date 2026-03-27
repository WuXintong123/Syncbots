# Upgrade LLVM to 113f01aa82d0

## Summary
This PR upgrades LLVM from `cb2f0d0a5f14` to `113f01aa82d0`, incorporating several breaking API changes in LLVM core components.

## Changes
- Updated `llvm_version.txt` to reflect new LLVM commit
- Updated CMakeLists.txt files across multiple components to be compatible with new LLVM APIs

## Breaking API Changes Addressed

### APFloat API Refactoring
- Removed `convertFromSignExtendedInteger` and `convertFromZeroExtendedInteger`
- Migrated to new `convertFromUnsignedParts` API

### APFloat Parameter Rename
- Updated `getExactInverse()` parameter from `inv` to `Inv`

### BitVector API
- `find_prev_unset()` is now const-qualified

### DenseMap Iterator Refactoring
- Simplified `makeIterator()` and `makeConstIterator()` signatures
- Updated `end()` implementation to use new iterator factory method
- Removed `RetreatPastEmptyBuckets` logic

### DenseMapInfo Consolidation
- Integer type specializations consolidated into unified template
- Now uses `std::numeric_limits<T>::max()` for empty/tombstone keys

### DenseMap Constructor Parameter Rename
- Renamed `InitialReserve` parameter to `NumElementsToReserve`

## Testing
All modified components have been updated to work with the new LLVM APIs. Please verify that all tests pass with this upgrade.