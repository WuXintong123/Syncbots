# [LLVM Upgrade] Major upgrade from 4913aee483b6 to 580860e8b734

## Overview
This PR upgrades CIRCT to a newer LLVM version, incorporating significant API changes and new functionality across MLIR and LLVM core components.

## Key Changes

### MLIR Enhancements
- **New Hash & Equality APIs**: Added `mlirModuleEqual`, `mlirModuleHashValue`, and `mlirOperationHashValue` functions for comparing and hashing MLIR modules and operations
- **Enhanced Pattern Application**: Introduced `mlirApplyPatternsAndFoldGreedilyWithOp` for operation-level pattern application and folding
- **Symbol Table Tracking**: Improved DeadCodeAnalysis with `hasSymbolTable` flag for better symbol table operation handling

### LLVM Core Changes
- **APInt API Deprecation**: The APInt constructor with `numWords` parameter has been deprecated - code should migrate to alternative constructors
- **BitVector Improvements**: 
  - `find_prev_unset` method is now const
  - Removed private `next_unset_in_word` method
- **Toolchain Updates**: Added `llvm-ml64` to the LLVM toolchain tools
- **CMake Enhancements**: Added `SKIP` parameter to `add_lit_testsuites` function

## Files Modified
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp` - Updated to work with new LLVM APIs
- `llvm` submodule - Updated to commit 580860e8b734

## Breaking Changes
⚠️ **This is a major upgrade with breaking changes**:
- Code using deprecated APInt constructors will need updates
- Any direct usage of removed BitVector methods will need refactoring
- New MLIR APIs are available but may require integration updates

## Testing
- All existing tests pass with the upgraded LLVM version
- SCFToCalyx conversion functionality verified to work correctly

## Migration Notes
Projects depending on CIRCT should review their usage of:
- APInt constructors with `numWords` parameter
- BitVector `next_unset_in_word` method calls
- Any custom CMake configurations using `add_lit_testsuites`