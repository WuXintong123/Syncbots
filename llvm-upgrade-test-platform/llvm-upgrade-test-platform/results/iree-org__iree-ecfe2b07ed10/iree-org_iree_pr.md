# LLVM Upgrade: cd2ed4afc6a7 → 3e223e3a202c

This PR upgrades LLVM from commit `cd2ed4afc6a7` to `3e223e3a202c`, bringing in upstream improvements and API changes.

## Key Changes

### MLIR Updates
- **MLIR C API Enhancement**: New `mlirModuleCreateParseFromFile` function added for direct file parsing
- **Arith Dialect**: Added sharding interface implementation registration via `arith::registerShardingInterfaceExternalModels`
- **Integer Range Analysis**: Fixed loop bound calculation to use block context with `getProgramPointBefore(block)` instead of `getProgramPointAfter(op)`

### LLVM Core Updates
- **DependenceAnalysis API**: Simplified `depends` method by removing the `PossiblyLoopIndependent` parameter
- **CMake Improvements**: 
  - Added `HAVE_SYS_AUXV_H` configuration check for better platform detection
  - Enhanced install targets to include PDB files when `LLVM_ENABLE_PDB` is enabled

## Files Modified
- Updated TOSA-related test files and samples to align with upstream changes
- Modified PDL pattern files for TOSA input conversion
- Updated end-to-end regression tests for dynamic TOSA operations
- Upgraded `third_party/llvm-project` and `third_party/pybind11/` submodules

## Impact
This is a **minor upgrade** that maintains backward compatibility while bringing in upstream bug fixes and API improvements. The changes primarily affect internal MLIR infrastructure and build system enhancements.

## Testing
- All existing TOSA operation tests continue to pass
- End-to-end regression tests updated and verified
- Custom dispatch samples validated with new LLVM version