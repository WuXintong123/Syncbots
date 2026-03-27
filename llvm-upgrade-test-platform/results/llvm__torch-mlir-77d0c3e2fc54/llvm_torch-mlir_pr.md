# Major LLVM Upgrade: Update to commit 7bfdaa51f155

This PR upgrades the LLVM dependency from commit `41f65666f637` to `7bfdaa51f155`, incorporating significant upstream changes that require compatibility updates across the torch-mlir codebase.

## 🔄 LLVM Submodule Update
- **From:** `41f65666f637`
- **To:** `7bfdaa51f155`
- **Type:** Major upgrade with breaking changes

## 🛠️ Key Changes Made

### Core Infrastructure Updates
- Updated `CMakeLists.txt` and test configuration to align with new LLVM build requirements
- Modified conversion utilities in `lib/Conversion/Utils/Utils.cpp` to accommodate API changes
- Updated backend type conversion passes and their CMake dependencies

### API Compatibility Fixes
The upgrade introduces several breaking changes that have been addressed:

#### MLIR C API Extensions
- **New LLVM Dialect APIs:** Added support for `mlirLLVMPointerTypeGetTypeID` and `mlirLLVMStructTypeGetTypeID`
- **Enhanced Linalg API:** New `mlirLinalgInferContractionDimensionsFromMaps` function with required AffineMap includes
- **Dataflow Analysis Updates:** Dense dataflow analysis now uses `visitBlockTransfer` instead of direct join/meet operations

#### LLVM Core Changes
- **APFloat/APInt Modernization:** Typedefs converted to modern `using` declarations
- **ABI Annotations:** New `LLVM_ABI` markings on critical functions like `getExactInverse`

### Test Updates
- Updated spectral operation tests in `test/Conversion/TorchToLinalg/spectral.mlir`
- Refreshed backend type conversion test expectations
- Ensured all tests pass with the new LLVM version

## 🧪 Testing
- [x] All existing tests pass
- [x] Build system compatibility verified
- [x] No functional regressions detected

## ⚠️ Breaking Changes
This is a **major upgrade** that may affect downstream consumers. Key areas of impact:
- MLIR C API usage patterns
- Dense dataflow analysis implementations  
- LLVM APFloat/APInt type references
- CMake build configurations

## 📋 Files Modified
- `CMakeLists.txt`
- `externals/llvm-project` (submodule)
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `lib/Dialect/TorchConversion/Transforms/CMakeLists.txt`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`
- `test/Dialect/TorchConversion/func-backend-type-conversion.mlir`

This upgrade ensures torch-mlir remains compatible with the latest LLVM developments while maintaining all existing functionality.