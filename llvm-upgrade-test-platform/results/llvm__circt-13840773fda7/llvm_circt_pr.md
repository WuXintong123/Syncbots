# [LLVM Upgrade] Major upgrade from 3c53adec68b3 to f767f231e8ba

## Overview
This PR upgrades CIRCT to the latest LLVM upstream commit `f767f231e8ba`, bringing several important MLIR C API enhancements and infrastructure improvements.

## Breaking Changes Summary

### MLIR C API Extensions
- **Debug Info Enhancement**: `mlirLLVMDICompileUnitAttrGet` now requires an additional `splitDebugFilename` parameter
- **Operation Manipulation**: New `mlirOperationSetLocation` function added for runtime location updates
- **Pass Infrastructure**: Added pass display mode enumeration (`MLIR_PASS_DISPLAY_MODE_LIST`, `MLIR_PASS_DISPLAY_MODE_PIPELINE`)
- **Alias Analysis**: Enhanced local alias analysis with `DistinctObjectsTrait` support

### Infrastructure Improvements
- **CMake/gRPC**: Improved gRPC discovery to prefer CMake config over install paths
- **APFloat Refactoring**: Restructured APFloat class hierarchy with new `detail` namespace
- **Build Flags**: Added `-Wno-pass-failed` flag for Clang builds
- **Instrumentation**: Extended `LLVM_BUILD_INSTRUMENTED` to support CSIR and CSSPGO

## Files Modified
- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp` - Updated for LLVM API changes
- `llvm` submodule - Updated to latest upstream

## Migration Notes
Projects using the MLIR C API will need to update calls to `mlirLLVMDICompileUnitAttrGet` to include the new `splitDebugFilename` parameter. The new `mlirOperationSetLocation` function provides enhanced operation manipulation capabilities.

## Testing
- All existing tests pass with the upgraded LLVM version
- No functional changes to CIRCT dialects or transforms

**Upgrade Type:** Major  
**LLVM Commit Range:** 3c53adec68b3 → f767f231e8ba