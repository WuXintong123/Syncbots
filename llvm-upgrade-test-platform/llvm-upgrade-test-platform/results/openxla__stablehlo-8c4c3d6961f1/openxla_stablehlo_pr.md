# LLVM Upgrade: 842377882a3f → 2c440232e261

## Overview
This PR upgrades LLVM to commit `2c440232e261`, introducing several breaking changes to the LLVM IR and Support APIs that require updates to StableHLO's codebase.

## Breaking Changes

### Debug Location API Refactoring
- **`Instruction::applyMergedLocation`**: Changed from accepting `DILocation*` pointers to `DebugLoc` objects
- **New utility methods** added to `DebugLoc`:
  - `getMergedLocation(DebugLoc LocA, DebugLoc LocB)`
  - `getMergedLocations(ArrayRef<DebugLoc> Locs)`
  - `orElse(DebugLoc Other)`

### Debug Info Format Changes
- **Removed**: `ScopedDbgInfoFormatSetter<T>` template class from `DebugProgramInstruction.h`
- **Removed**: `IsNewDbgInfoFormat` field and `setIsNewDbgInfoFormat()` method from `BasicBlock`, `Function`, and `Module`
- **Replaced with**: `setNewDbgInfoFormatFlag(bool)` method for direct control

### VectorBuilder Removal
- **Removed**: Entire `llvm/IR/VectorBuilder.h` header and `VectorBuilder` class
- **Affected methods**: `createVectorInstruction`, `createSimpleReduction`, and related APIs
- **Action required**: Any code using `VectorBuilder` must be refactored or removed

### AutoConvert.h API Refactoring (z/OS Support)
- **Renamed functions**:
  - `disablezOSAutoConversion` → `disableAutoConversion`
  - `enablezOSAutoConversion` → `enableAutoConversion`
  - `restorezOSStdHandleAutoConversion` → `restoreStdHandleAutoConversion`
- **New functions**: `setFileTag()`, `needConversion()`

## Files Modified
- `build_tools/llvm_version.txt`

## Migration Guide
Developers should:
1. Replace `DILocation*` with `DebugLoc` in debug location handling code
2. Update any `applyMergedLocation` calls to use the new `DebugLoc` API
3. Remove usage of `ScopedDbgInfoFormatSetter` and use `setNewDbgInfoFormatFlag()` directly
4. Refactor or remove any `VectorBuilder` usage
5. Update z/OS-related function calls to use the new `AutoConvert.h` API names