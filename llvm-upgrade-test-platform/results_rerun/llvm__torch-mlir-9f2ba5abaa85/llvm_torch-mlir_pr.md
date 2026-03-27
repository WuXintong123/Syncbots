# Upgrade LLVM to 72144d119a72

## Summary
This is a major LLVM upgrade from `8885b5c06260` to `72144d119a72`. The upgrade includes several breaking changes to LLVM ADT (Abstract Data Type) containers, primarily focused on modernizing APIs and improving consistency with C++ standards.

## Breaking Changes

### LLVM ADT Container Updates
- **AddressRangesBase**: Simplified `operator==` signature and made conversion operator explicit
- **DenseMap/DenseSet**: Added ADL (Argument-Dependent Lookup) support and new range-based constructors/methods
- **EquivalenceClasses**: Refactored to use `DenseMap` instead of `std::set`

### Key API Changes
1. `AddressRangesBase::operator==` now uses implicit template parameter deduction
2. `AddressRange` conversion operator is now `explicit`
3. `DenseMap` and `DenseSet` now support `insert_range()` method and `from_range_t` constructor
4. ADL-based function lookup for `upper_bound` in address range operations

## Modified Components
- CMake configuration files
- ONNX to Torch conversion passes
- Torch to StableHLO conversion
- Torch to TOSA conversion
- Torch dialect operations and IR
- Quantization tensor unpacking transforms
- Test infrastructure

## Migration Notes
Code using `DenseMap` and `DenseSet` may need updates to accommodate the new ADL-based lookups and explicit conversion operators. The `EquivalenceClasses` template no longer accepts a `Compare` parameter.