# LLVM Upgrade: 3e223e3a202c → a57e58dbfaae

This PR upgrades LLVM from commit `3e223e3a202c` to `a57e58dbfaae`, bringing in upstream improvements and API changes.

## Changes Made

### Test Updates
- Updated TOSA regression tests for dynamic quantized fully connected operations
- Modified TOSA ops test suite for fully connected layer compatibility
- Updated build configurations in both Bazel and CMake for affected test suites

### Third-party Dependencies
- Upgraded `third_party/llvm-project` submodule
- Updated `third_party/pybind11` submodule

## Breaking Changes

This upgrade introduces several breaking changes that may affect downstream users:

### MLIR Changes
- **Index Dialect C API**: New C API registration for Index dialect (`MLIR_DECLARE_CAPI_DIALECT_REGISTRATION(Index, index)`)
- **Complex Division**: Added new conversion utilities for complex division operations (`mlir::complex::convertDivToLLVMUsingAlgebraic`)

### LLVM Core Changes  
- **Memory Keywords**: Added `errnomem` memory location keyword (`kw_errnomem`)
- **DXContainer API**: Simplified root signature validation API:
  - `validateRootFlag` → `isValidRootFlag`
  - `validateVersion` → `isValidVersion`
- **CMake Configuration**: Replaced `HAVE_SYS_AUXV_H` check with more specific `HAVE_GETAUXVAL` symbol check

## Impact
This is a **minor upgrade** that maintains compatibility with existing IREE functionality while incorporating upstream LLVM improvements. The test updates ensure continued compatibility with TOSA operations, particularly for quantized neural network layers.

## Testing
- All existing regression tests pass
- TOSA operation tests updated and verified
- Build system changes tested on both Bazel and CMake