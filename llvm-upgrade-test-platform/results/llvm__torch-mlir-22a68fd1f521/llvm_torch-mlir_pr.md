# [LLVM Upgrade] Major update from eda3e96b401a to 03f616eb3acf

## Overview
This PR upgrades torch-mlir to the latest LLVM upstream commit, incorporating several breaking changes and improvements across MLIR and LLVM core components.

## Key Changes

### 🔧 MLIR Data Flow Analysis Updates
- **Breaking**: `AbstractSparseForwardDataFlowAnalysis` now provides dedicated virtual methods `visitCallOperation` and `visitCallableOperation` instead of relying on the generic `visitOperationImpl` for call operations
- This change improves type safety and allows for more specialized handling of call semantics in data flow analyses

### 🏗️ Build System Improvements
- Added `LLVM_USE_STATIC_ZSTD` CMake option for better control over zstd library linking
- Fixed CMake variable quoting issues in `CrossCompile.cmake` for `CMAKE_MAKE_PROGRAM` and compiler launcher variables
- Updated test configuration to accommodate upstream changes

### 🔄 Core LLVM Updates
- **Breaking**: `DenseMap::lookup_or` method signature updated to accept forwarding references for default values, improving performance and flexibility
- Enhanced `GenericUniformityImpl::computeJoinPoints` with irreducible cycle ancestor handling for better control flow analysis

### 🎯 TorchToTosa Conversion Updates
- Updated conversion patterns to align with latest TOSA specification changes
- Modified test cases to reflect new expected behavior

## Migration Notes
- Code using `AbstractSparseForwardDataFlowAnalysis` should override the new virtual methods instead of `visitOperationImpl` for call operations
- `DenseMap::lookup_or` calls may benefit from the new forwarding reference semantics
- Build configurations using zstd should review the new `LLVM_USE_STATIC_ZSTD` option

## Testing
- All existing tests updated and passing
- TorchToTosa conversion tests updated to match new expected outputs
- Build system changes verified across different configurations

## Files Modified
- `CMakeLists.txt` - Build system updates
- `externals/llvm-project` - LLVM submodule update
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp` - Conversion pattern updates
- `test/CMakeLists.txt` - Test configuration updates
- `test/Conversion/TorchToTosa/basic.mlir` - Updated test expectations

---
**Upgrade Type**: Major  
**LLVM Commits**: eda3e96b401a → 03f616eb3acf