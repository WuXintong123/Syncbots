# [LLVM Upgrade] Major upgrade from bb1f220d534b to 3ca2a5fc0b84

## Overview
This PR upgrades torch-mlir to track the latest LLVM upstream changes, including a major version bump from LLVM 22 to LLVM 23. This is a **breaking change** that requires updates to several core components.

## Key Breaking Changes

### 🔢 LLVM Version Bump (22 → 23)
- Updated `LLVM_VERSION_MAJOR` from 22 to 23
- This may affect downstream projects that depend on specific LLVM version checks

### 🔧 MLIR RegionBranchOpInterface API Changes
- **Breaking**: `getSuccessorInputs()` method signature changed
  - **Before**: `initialSuccessor.getSuccessorInputs()`
  - **After**: `branch.getSuccessorInputs(initialSuccessor)`
- **Breaking**: `RegionSuccessor` constructor changes for parent operations
  - **Before**: `RegionSuccessor(op, op->getResults())`
  - **After**: `RegionSuccessor::parent()`

### 🆕 New MLIR C API Functions
Added new attribute name getter functions:
- `mlirAffineMapAttrGetName`
- `mlirArrayAttrGetName` 
- `mlirDictionaryAttrGetName`
- `mlirFloatAttrGetName`

### 🔢 Enhanced Floating-Point Support
- New `APFloat::isValidArbitraryFPFormat` validation function
- Added floating-point behavior enums: `fltNonfiniteBehavior`, `fltNanEncoding`
- Support for IEEE754, NanOnly, and FiniteOnly modes

### 🏗️ CMake Refactoring
- Compiler flags refactored into reusable variables:
  - `LLVM_CXXFLAGS_RTTI_DISABLE`
  - `LLVM_CXXFLAGS_EH_DISABLE`

## Files Modified
- `CMakeLists.txt` - Updated build configuration and LLVM version
- `externals/llvm-project` - Submodule update to latest commit
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td` - Updated operation definitions
- `lib/Dialect/Torch/IR/TorchOps.cpp` - Adapted to new MLIR APIs
- `test/CMakeLists.txt` - Updated test configuration

## Migration Notes
Projects depending on torch-mlir should:
1. Update any direct usage of `RegionBranchOpInterface::getSuccessorInputs()`
2. Replace `RegionSuccessor` constructor calls with `RegionSuccessor::parent()`
3. Verify LLVM version checks account for version 23
4. Update CMake configurations using the new RTTI/exception handling variables

## Testing
- All existing tests have been updated to work with the new APIs
- Build system changes verified across supported platforms

---
**Upgrade Type**: Major  
**LLVM Commit Range**: bb1f220d534b → 3ca2a5fc0b84