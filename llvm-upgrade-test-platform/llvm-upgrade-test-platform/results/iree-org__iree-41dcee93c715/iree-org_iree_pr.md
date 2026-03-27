# Upgrade LLVM to 58f1b107d7a3

## Summary
This PR upgrades LLVM from `b851fe938f68` to `58f1b107d7a3` (minor version bump). The upgrade includes several breaking changes in MLIR's Affine and Linalg dialects that require updates to IREE's codebase.

## Changes Required

### MLIR Affine Dialect
- **AffineDelinearizeIndexOp**: Updated signature to support optional outer bounds via `hasOuterBound` parameter
- **delinearizeIndex builder**: Now accepts `hasOuterBound` parameter (defaults to `true`)
- **getEffectiveBasis**: Updated to work with the new optional outer bound semantics

### MLIR Linalg Dialect
- **MatmulOp builders**: Refactored to require region builder parameter via `MatmulOp::getRegionBuilder()`
- **getDefaultIndexingMaps**: Changed from instance method to static method requiring `MLIRContext*` parameter
- **Pack/Unpack patterns**: Renamed from `GeneralizeOuterUnitDims*` to `DecomposeOuterUnitDims*`
  - `GeneralizeOuterUnitDimsPackOpPattern` → `DecomposeOuterUnitDimsPackOpPattern`
  - `GeneralizeOuterUnitDimsUnPackOpPattern` → `DecomposeOuterUnitDimsUnPackOpPattern`
  - `populateGeneralizePatterns` → `populateDecomposePackUnpackPatterns`

### Files Modified
- **Codegen**: Updated `DecomposePackUnPackOps.cpp` to use new pattern names and APIs
- **VM to EmitC conversion tests**: Updated 26 test files to reflect MLIR changes
- **Dependencies**: Updated LLVM submodule and pybind11

## Testing
All VM to EmitC conversion tests have been updated to validate compatibility with the new LLVM version.