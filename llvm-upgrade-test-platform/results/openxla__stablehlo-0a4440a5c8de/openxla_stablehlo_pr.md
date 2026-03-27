# LLVM Upgrade: cb2f0d0a5f14 → 113f01aa82d0

This PR upgrades the LLVM dependency in StableHLO from commit `cb2f0d0a5f14` to `113f01aa82d0`.

## Changes Made

### Core Updates
- Updated `build_tools/llvm_version.txt` to reflect the new LLVM commit hash
- Applied necessary compatibility fixes to TOSA conversion passes

### TOSA Conversion Fixes
- **`StablehloQuantLegalizeToTosaRescale.cpp`**: Updated to handle breaking changes in MLIR's ViewLikeOpInterface and LocalAliasAnalysis
- **`TosaRescaleLegalizeToStablehlo.cpp`**: Applied compatibility updates for MLIR API changes

## Key LLVM/MLIR Changes Addressed

This upgrade incorporates several breaking changes from upstream LLVM:

- **MLIR C API Extensions**: New functions added including `mlirExecutionEngineInitialize`, `mlirModuleEqual`, and `mlirModuleHashValue`
- **ViewLikeOpInterface Changes**: Fixed handling in LocalAliasAnalysis with updated `collectUnderlyingAddressValues` logic
- **APFloat API Cleanup**: Removed deprecated methods (`getExactInverse`, `convertFromSignExtendedInteger`, `convertFromZeroExtendedInteger`)
- **CMake Policy Updates**: Added support for CMake policy CMP0182 for AIX shared library archives

## Testing

- [ ] Existing StableHLO tests pass
- [ ] TOSA conversion tests validate correctly
- [ ] No regressions in quantization legalization

## Impact

This is a routine LLVM upgrade that maintains API compatibility while incorporating upstream improvements and fixes. The changes are primarily internal to the TOSA conversion infrastructure and should not affect end-user functionality.