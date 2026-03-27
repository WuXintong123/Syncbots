# Upgrade LLVM to 0ea4fb92648b

## Summary
This PR upgrades LLVM from commit `2619c2ed584c` to `0ea4fb92648b`, incorporating several breaking API changes across multiple LLVM components.

## Changes
- Updated LLVM submodule to latest commit
- Updated `cmake/llvm-hash.txt` with new LLVM commit hash
- Updated CMake configuration files
- Adapted AMD GPU backend code to LLVM API changes

## Breaking Changes

### STLExtras (ADL-based iteration)
- **Change:** `STLExtras.h` now uses ADL-based `begin`/`end` instead of `std::begin`/`std::end`
- **Migration:** Update any direct calls to use `adl_begin()` and `adl_end()` where applicable

### Container API Enhancements
- **Change:** `DenseSet`, `SetVector`, `SmallPtrSet`, `SmallSet`, and `StringSet` now provide `insert_range()` method
- **Migration:** Replace manual insertion loops with `insert_range(Range &&R)` for better performance

### FastMathFlags Constructor
- **Change:** `FastMathFlags` constructor and `all()` method now use `AllFlagsMask` instead of `~0U`
- **Migration:** Code using `FastMathFlags(unsigned)` or checking `all()` may need adjustment for the new mask constant

### ilist_node Sentinel Tracking
- **Change:** `isSentinel()` method now conditionally enabled with `std::enable_if_t`
- **Migration:** Ensure sentinel tracking is explicitly enabled on node types that use `isSentinel()`

### ELF Attribute Parser Refactoring
- **Change:** `ELFAttributeParser` refactored into abstract base class with `ELFCompactAttrParser` and `ELFExtendedAttrParser` subclasses
- **Migration:** `ARMAttributeParser` and `CSKYAttributeParser` now inherit from `ELFCompactAttrParser` instead of `ELFAttributeParser`

## Testing
Please verify that AMD GPU backend functionality remains intact, particularly in `ElementwiseOpToLLVM.cpp`.