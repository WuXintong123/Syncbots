# Upgrade LLVM to 42a8ff877d47

This PR upgrades the LLVM dependency from commit `32de3b9ef9e7` to `42a8ff877d47`.

## Key Changes

### Breaking Changes
- **MLIR RegionBranchOpInterface**: The `visitRegionBranchControlFlowTransfer` method signature has changed, replacing the second `RegionBranchPoint` parameter with `RegionSuccessor`
- **LLVM Bitfields**: Validation bounds checking now uses strict inequality (`<`) instead of less-than-or-equal (`<=`) for `FirstBit` and `LastBit`
- **LLVM BitmaskEnum**: Trait detection mechanism changed from sizeof-based SFINAE to `std::void_t` for better type checking

### New Features
- **MLIR C API**: Added `mlirTranslateModuleToLLVMIRToString` function for translating MLIR modules to LLVM IR strings
- **CMake**: New `set_unittest_link_flags` function for optimizing unittest linking with LTO support

## Impact
This upgrade includes breaking changes that may affect code using MLIR's control flow analysis APIs and LLVM's bitfield utilities. The new C API function provides additional LLVM IR translation capabilities, and the CMake improvements should help with build optimization.

## Files Modified
- `build_tools/llvm_version.txt`