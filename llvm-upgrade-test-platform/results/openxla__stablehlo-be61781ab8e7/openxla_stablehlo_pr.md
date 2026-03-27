# LLVM Upgrade: fc44a4fcd3c5 → cb2f0d0a5f14

This PR upgrades StableHLO's LLVM dependency to incorporate upstream improvements and API changes.

## Summary of Changes

- Updated `build_tools/llvm_version.txt` to point to LLVM commit `cb2f0d0a5f14`
- No StableHLO source code changes required for this upgrade

## Breaking Changes in LLVM

This upgrade includes several breaking changes from upstream LLVM that may affect downstream consumers:

### MLIR Changes
- **UnrankedMemRefDescriptor API**: The `computeSizes` function has been simplified to `computeSize` with a different signature
- **Python Bindings**: New `TracebackLoc` class added to Python globals for improved debugging

### LLVM Core Changes  
- **APFloat API**: The `getExactLog2()` method has been removed in favor of `getExactLog2Abs()` with explicit sign checking
- **CMake Configuration**: 
  - Improved stdlib detection with additional include file checks
  - New `LLVM_ENABLE_LIBCXX` configuration variable added to `LLVMConfig.cmake`

## Impact Assessment

✅ **No immediate action required** - This upgrade only updates the LLVM version reference. StableHLO's current codebase does not appear to use the affected APIs directly.

## Testing

- [ ] Verify all existing StableHLO tests pass
- [ ] Confirm downstream integrations remain functional
- [ ] Validate CMake configuration works across supported platforms

## Notes for Downstream Consumers

If you're using StableHLO as a dependency and directly interfacing with LLVM/MLIR APIs, please review the breaking changes listed above and update your code accordingly.