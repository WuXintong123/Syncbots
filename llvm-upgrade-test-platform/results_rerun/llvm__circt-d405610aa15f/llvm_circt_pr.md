# Upgrade LLVM to 580860e8b734

## Summary
This PR upgrades LLVM from commit 4913aee483b6 to 580860e8b734, a major version update that includes several breaking changes to LLVM ADT (Abstract Data Type) containers.

## Changes Required
This upgrade requires updates to CIRCT code to accommodate breaking API changes in LLVM's container libraries:

### LLVM ADT Breaking Changes
- **DenseMap Iterator API**: Constructor refactored to use factory methods (`makeBegin()`, `makeEnd()`, `makeIterator()`) instead of direct constructor calls
- **DenseMap::end()**: Now returns iterator with bucket range information via `iterator::makeEnd()`
- **DenseMap::find()**: Refactored to use `find_as()` internally
- **DenseMap Constructor**: Parameter renamed from `InitialReserve` to `NumElementsToReserve`
- **SmallDenseMap Constructor**: Parameter renamed from `NumInitBuckets` to `NumElementsToReserve`
- **EnumeratedArray**: Now uses `std::array<ValueType, Size>` instead of raw array `ValueType Underlying[Size]`
- **BitVector::find_prev_unset()**: Now marked as `const`

## Files Modified
- LSP server implementation files (header and implementation)
- SCF to Calyx conversion pass
- LSP utilities and server implementations
- LLVM submodule reference

## Impact
These changes ensure CIRCT remains compatible with the latest LLVM development branch and leverages improved type safety and API consistency in LLVM's container implementations.