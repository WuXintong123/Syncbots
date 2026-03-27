# [LLVM Upgrade] Major update from d78ff5f6a9c1 to eda3e96b401a

## Overview
This PR upgrades torch-mlir to the latest LLVM upstream commit `eda3e96b401a`, bringing important bug fixes and API improvements to the MLIR bufferization infrastructure.

## Key Changes

### 🔧 **Bufferization Infrastructure Updates**
- **Removed redundant return statements** in virtual bufferization methods:
  - `buildOperationEquivalentLatticeAnchor()` 
  - `initializeEquivalentLatticeAnchor()`
- **Enhanced liveness analysis** to properly handle return-like operations during bufferization
- **Fixed constraint removal bug** in `IntegerRelation` that could cause incomplete processing

### 🏗️ **Build System Improvements**
- Added ICU and iconv support configuration options (`LLVM_ENABLE_ICU`, `LLVM_ENABLE_ICONV`)
- Updated CMake configuration to align with upstream LLVM changes

### 📦 **API Changes**
- Added `LLVM_ABI` annotations to `APFixedPoint` methods for better ABI stability
- Improved memory effect analysis in liveness computations

## Files Modified
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp` - Updated bufferization virtual methods
- `lib/RefBackend/RefBackend.cpp` - Applied liveness analysis improvements  
- `test/Dialect/TMTensor/bufferize.mlir` - Updated test expectations
- `test/RefBackend/mlprogram-bufferize.mlir` - Updated test expectations
- `CMakeLists.txt` & `test/CMakeLists.txt` - Build system updates

## Breaking Changes
⚠️ This is a **major upgrade** that includes breaking API changes:
- Virtual bufferization method signatures have been cleaned up
- Some LLVM ABI annotations have been added that may affect downstream code

## Testing
- All existing bufferization tests pass with updated expectations
- RefBackend mlprogram bufferization tests updated and passing

## Migration Notes
If you have custom bufferization passes, you may need to:
1. Remove explicit `return;` statements from virtual void methods
2. Update any code that depends on the modified liveness analysis behavior