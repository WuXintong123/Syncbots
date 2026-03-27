# Upgrade LLVM to 72144d119a72

## Summary
This is a major LLVM upgrade from `8885b5c06260` to `72144d119a72`. The upgrade includes several breaking changes to LLVM ADT (Abstract Data Type) containers, particularly around `AddressRange`, `DenseMap`, `DenseSet`, and `EquivalenceClasses`.

## Breaking Changes

### LLVM ADT Container Updates
- **AddressRangesBase**: Simplified `operator==` signature and made `AddressRange` conversion operator explicit
- **DenseMap**: Now includes ADL header and adds `insert_range` template method
- **DenseSet**: Enhanced with ADL/STLForwardCompat headers, adds `from_range_t` constructor and `insert_range` method
- **EquivalenceClasses**: Refactored to use `DenseMap` instead of `std::set`

## Modified Components
- CMake configuration files updated for compatibility
- TorchToTosa conversion passes updated to work with new LLVM APIs
- Torch dialect operations updated for LLVM changes
- Test files updated to reflect API changes

## Files Changed
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule upgrade
- `lib/Conversion/TorchToTosa/` - Conversion pass updates
- `lib/Dialect/Torch/IR/TorchOps.cpp` - Dialect operations updates
- `test/` - Test suite updates for new APIs

## Testing
All existing tests have been updated to work with the new LLVM APIs. Please verify that all test suites pass before merging.