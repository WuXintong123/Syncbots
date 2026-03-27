# Upgrade LLVM to 03f616eb3acf

## Summary
This is a major LLVM upgrade from `eda3e96b401a` to `03f616eb3acf`. The primary change involves the introduction of the `LLVM_ABI` macro across multiple IR API classes for improved ABI stability.

## Changes

### LLVM Core Updates
- Updated LLVM submodule to latest commit
- Updated CMake configuration to match new LLVM build requirements

### API Updates
The LLVM IR API has been updated with `LLVM_ABI` macro annotations for ABI stability across the following components:

- **AbstractCallSite**: Constructor now marked with `LLVM_ABI`
- **Argument**: Methods like `hasNonNullAttr()`, `hasByValAttr()`, `hasSwiftSelfAttr()` now marked with `LLVM_ABI`
- **Attributes**: Factory methods like `canUseAsFnAttr()`, `canUseAsParamAttr()`, `Attribute::get()` now marked with `LLVM_ABI`
- **Constant**: Methods like `isNullValue()`, `isOneValue()`, `isAllOnesValue()` now marked with `LLVM_ABI`
- **ConstantRange**: Constructor and methods like `isFullSet()`, `isEmptySet()` now marked with `LLVM_ABI`
- **ConstantInt**: Factory methods like `getTrue()`, `getFalse()` now marked with `LLVM_ABI`
- **BasicBlock**: Constructor now marked with `LLVM_ABI`

### Files Modified
- `CMakeLists.txt` - Build configuration updates
- `test/CMakeLists.txt` - Test configuration updates
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp` - Adapter code updates
- `test/Conversion/TorchToTosa/basic.mlir` - Test case updates
- `externals/llvm-project` - Submodule update

## Breaking Changes
⚠️ This is a **breaking change** release. The `LLVM_ABI` macro additions ensure ABI stability but may require recompilation of dependent code.

## Testing
All existing tests have been updated to work with the new LLVM API. Please verify TorchToTosa conversion tests pass locally.