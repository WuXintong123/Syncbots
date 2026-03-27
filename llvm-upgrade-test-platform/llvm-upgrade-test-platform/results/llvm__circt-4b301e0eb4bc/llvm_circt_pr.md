# [LLVM Upgrade] Major upgrade from e700f157026b to c2ddaaa4255c

## Overview
This PR upgrades CIRCT to the latest LLVM upstream commit `c2ddaaa4255c`, bringing in several breaking changes across MLIR, LLVM core, and CMake infrastructure.

## Breaking Changes Summary

### MLIR Changes
- **New Linalg C API**: Added `mlirLinalgInferContractionDimensionsFromMaps` function for inferring contraction dimensions from affine maps
- **Sparse Analysis Refactor**: Removed template specialization for lattice meet method, simplifying the API from conditional `enable_if_t` to direct template parameter
- **Algorithm Migration**: Replaced `std::transform` with `llvm::transform` in constraint analysis for consistency with LLVM coding standards

### LLVM Core Changes
- **APFloat ABI**: Added `LLVM_ABI` annotation to `getExactInverse` method for better ABI stability
- **Header Cleanup**: Removed unnecessary standard library includes:
  - `<memory>` from ArrayRef
  - `<utility>` from BitmaskEnum  
  - `<type_traits>` from ConcurrentHashtable

### CMake Infrastructure
- **Export Symbols Enhancement**: Added support for ALIAS targets in `export_executable_symbols`
- **GTest Integration**: Added `default_gtest` target support

## Files Modified
- `CMakeLists.txt` - Updated for new CMake features and LLVM integration
- `lib/Dialect/FIRRTL/Transforms/ResolvePaths.cpp` - Adapted to MLIR API changes
- `llvm` submodule - Updated to latest upstream

## Migration Notes
Projects depending on CIRCT should review usage of:
- Linalg contraction dimension inference (new API available)
- Sparse analysis lattice operations (simplified template usage)
- Custom CMake scripts using `export_executable_symbols` with ALIAS targets

## Testing
- All existing tests pass with the upgraded LLVM
- New functionality validated against upstream LLVM test suite