# Upgrade LLVM to 58f1b107d7a3

## Summary
This PR upgrades LLVM from `b851fe938f68` to `58f1b107d7a3` (minor version bump). The upgrade includes several breaking changes in MLIR APIs related to affine operations, linalg patterns, and GPU compilation interfaces.

## Changes Required

### 1. Affine Delinearize Index API Changes
- **Breaking Change**: `AffineDelinearizeIndexOp` signature updated to support optional outer bounds
- Updated `delinearizeIndex()` builder to include `hasOuterBound` parameter (defaults to `true`)
- Modified `getEffectiveBasis()` to work with N or N-1 basis elements depending on outer bound configuration

### 2. Linalg Pattern Refactoring
- **Breaking Change**: Pack/unpack operation patterns renamed from "Generalize" to "Decompose"
  - `GeneralizeOuterUnitDimsPackOpPattern` → `DecomposeOuterUnitDimsPackOpPattern`
  - `GeneralizeOuterUnitDimsUnPackOpPattern` → `DecomposeOuterUnitDimsUnPackOpPattern`
  - `populateGeneralizePatterns()` → `populateDecomposePackUnpackPatterns()`
- Updated `DecomposePackUnPackOps.cpp` to use new pattern names and APIs

### 3. Linalg Builder Updates
- **Breaking Change**: `MatmulOp` builder now requires region builder parameter via `MatmulOp::getRegionBuilder()`
- `getDefaultIndexingMaps()` changed to static method requiring `MLIRContext*` parameter

### 4. Test Updates
Updated 26 VMToEmitC test files to reflect MLIR output changes from the LLVM upgrade:
- Arithmetic, assignment, buffer, comparison, and conversion operation tests
- Control flow, global, list, and shift operation tests
- Type conversion tests

## Files Modified
- Core implementation: `DecomposePackUnPackOps.cpp`
- Test files: 26 VMToEmitC dialect conversion tests
- Dependencies: `third_party/llvm-project`, `third_party/pybind11/`

## Testing
All existing tests have been updated to match the new MLIR output format. No functional changes to IREE's behavior—this is purely an API compatibility update.