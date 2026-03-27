# Upgrade LLVM to 1506ba95d7c3

## Summary
This is a major LLVM upgrade that introduces significant breaking changes to the debug information format handling in LLVM IR. The upgrade removes the `IsNewDbgInfoFormat` field and related methods from `BasicBlock`, `Function`, and `Module`, replacing them with a new debug info format management approach.

## Breaking Changes

### Debug Info Format Management
- **Removed:** `IsNewDbgInfoFormat` field and `setIsNewDbgInfoFormat()`/`setNewDbgInfoFormatFlag()` methods from:
  - `BasicBlock`
  - `Function`
  - `Module`
- **Removed:** `ScopedDbgInfoFormatSetter<T>` template class
- **Impact:** Code relying on these APIs for debug info format tracking must be updated to use the new approach

### DebugLoc API Changes
- **Changed:** `Instruction::applyMergedLocation()` signature
  - Old: `applyMergedLocation(DILocation *LocA, DILocation *LocB)`
  - New: `applyMergedLocation(DebugLoc LocA, DebugLoc LocB)`
- **Added:** New utility methods on `DebugLoc`:
  - `getMergedLocation()`
  - `getMergedLocations()`
  - `orElse()`

## Files Modified
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule upgrade
- `test/CMakeLists.txt` - Test configuration updates

## Migration Guide
Projects using the removed APIs should:
1. Replace `IsNewDbgInfoFormat` checks with the new debug info format management system
2. Update `applyMergedLocation()` calls to use `DebugLoc` objects instead of `DILocation*` pointers
3. Consider using the new `DebugLoc` utility methods for location merging operations