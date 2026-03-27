# [LLVM] Upgrade LLVM from 064f02dac0c8 to 0a83e96f6616

This PR upgrades the LLVM dependency in Triton to incorporate recent upstream changes and improvements.

## Changes Made

### Core Updates
- **LLVM Hash**: Updated `cmake/llvm-hash.txt` to point to commit `0a83e96f6616`
- **AMD Backend**: Updated AMD-specific components to maintain compatibility with the new LLVM version

### Key LLVM Changes Incorporated

#### MLIR C API Enhancements
- **New hash and equality functions**: Added `mlirModuleEqual`, `mlirModuleHashValue`, and `mlirOperationHashValue` to the MLIR C API
- **Enhanced rewrite interface**: Added `mlirApplyPatternsAndFoldGreedilyWithOp` function for more granular pattern application

#### MLIR Core Improvements
- **LocalAliasAnalysis fix**: Improved ViewLikeOpInterface handling to properly check result equality before collecting underlying address values
- **DeadCodeAnalysis**: Added missing `OperationSupport.h` include for better compilation reliability

#### LLVM Core Changes
- **APFloat API cleanup**: Removed deprecated conversion methods (`convertFromSignExtendedInteger`, `convertFromZeroExtendedInteger`, `getExactInverse`)

#### Build System Improvements
- **CMake updates**: Added support for CMake policy CMP0182 for AIX shared library archives
- **String comparison fixes**: Improved CMake string comparison syntax for system name checks

## Files Modified
- `cmake/llvm-hash.txt` - Updated LLVM commit hash
- `third_party/amd/lib/TritonAMDGPUTransforms/CanonicalizePointers.cpp` - AMD backend compatibility updates
- `third_party/amd/python/triton_amd.cc` - AMD Python bindings updates

## Testing
- [ ] Verify compilation on supported platforms
- [ ] Run existing test suites to ensure no regressions
- [ ] Test AMD GPU functionality specifically

## Breaking Changes
This upgrade includes several breaking changes in the MLIR C API and LLVM core components. While these shouldn't directly impact most Triton users, downstream projects using these APIs may need updates.