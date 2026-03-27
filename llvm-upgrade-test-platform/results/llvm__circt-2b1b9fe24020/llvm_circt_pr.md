# Upgrade LLVM to ace1c838ca91

## Summary
This PR upgrades LLVM from `945ce1aa3d29` to `ace1c838ca91`, a major version update that includes several breaking API changes across core LLVM utilities.

## Changes
- Updated `llvm` submodule to latest commit
- Updated `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp` to accommodate LLVM API changes

## Breaking Changes

### Macro Changes
- **LLVM_ABI_FRIEND removed**: Replaced with `LLVM_ABI` macro for ABI-safe friend declarations

### ArrayRef/MutableArrayRef Updates
- ArrayRef constructors refactored with SFINAE constraints for better type safety
- New `MutableArrayRef(std::nullopt_t)` constructor added
- New comparison operators added to ArrayRef: `operator<`, `operator>`, `operator<=`, `operator>=`

### New Utilities
- **DenseMapInfo specialization**: Added support for `std::optional<T>` in DenseMapInfo
- **DynamicAPInt**: New constructor accepting `APInt` values
- **STLExtras**: New `fill()` template function for range filling
- **STLForwardCompat**: New `type_identity` utility and `type_identity_t` alias
- **BitVector**: Implementation changes to `init_words`

## Migration Notes
Code using deprecated LLVM APIs has been updated to use the new interfaces. Projects depending on this code should review their LLVM API usage, particularly:
- Replace `LLVM_ABI_FRIEND` with `LLVM_ABI`
- Update any custom ArrayRef specializations
- Review DenseMapInfo usage with optional types