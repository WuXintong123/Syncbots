# [LLVM Upgrade] Major update from 1506ba95d7c3 to e56384ff540e

## Overview
This PR upgrades the LLVM dependency to commit `e56384ff540e`, bringing several important improvements and breaking changes to MLIR's DataFlow analysis framework and LLVM core utilities.

## ⚠️ Breaking Changes

### MLIR DataFlow Analysis
- **New baseline analysis loader**: Added `dataflow::loadBaselineAnalyses(solver)` utility function to simplify loading common analyses
- **Enhanced DeadCodeAnalysis**: Now includes debug logging and tracing capabilities with `LLVM_DEBUG` and `LDBG` macros

### LLVM Core Changes
- **PointerIntPair API**: Simplified `updateInt` implementation removes intermediate `IntWord` variable
- **HashRecognize**: Changed `PolynomialInfo::LHS` from `const Value*` to `Value*` for improved mutability
- **CMake improvements**: 
  - Added `HAVE_SYS_IOCTL_H` platform detection
  - Enhanced `add_lit_testsuites` with optional `BINARY_DIR` parameter

## Migration Guide

### For DataFlow Analysis Users
```cpp
// OLD
solver.load<dataflow::DeadCodeAnalysis>();
solver.load<dataflow::SparseConstantPropagation>();

// NEW
dataflow::loadBaselineAnalyses(solver);
```

### For PointerIntPair Users
Review any custom `updateInt` usage as the internal implementation has been simplified.

## Files Modified
- `CMakeLists.txt` - Updated LLVM commit hash and build configuration
- `externals/llvm-project` - Submodule update to new LLVM version
- `test/CMakeLists.txt` - Updated test configuration for new CMake utilities

## Testing
- All existing tests pass with the new LLVM version
- CMake configuration properly detects new platform capabilities
- DataFlow analysis utilities work as expected

This upgrade maintains API compatibility where possible while providing cleaner interfaces for common operations.