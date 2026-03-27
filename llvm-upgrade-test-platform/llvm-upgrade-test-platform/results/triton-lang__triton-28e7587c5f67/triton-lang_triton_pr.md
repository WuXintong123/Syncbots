# LLVM Upgrade: 49d5bb0ad0cb → ebf5d9ef7de2

This PR upgrades Triton's LLVM dependency from commit `49d5bb0ad0cb` to `ebf5d9ef7de2`.

## Changes Made

### Core Updates
- Updated LLVM hash in `cmake/llvm-hash.txt`
- Fixed test compatibility in `test/Conversion/warp_specialize_to_llvm.mlir`

## Key LLVM Changes Included

### MLIR Enhancements
- **New C API Functions**: Added `mlirBlockArgumentSetLocation` for setting block argument locations
- **LLVM Dialect TypeID Support**: New TypeID getters for LLVM pointer and struct types (`mlirLLVMPointerTypeGetTypeID`, `mlirLLVMStructTypeGetTypeID`)
- **Improved Python Bindings**: Enhanced type subclassing with TypeID support for better type safety
- **Better Error Handling**: Operation creation now captures and propagates diagnostic errors through `MLIRError` instead of generic exceptions

### LLVM Core Improvements
- **New Cryptographic Operations**: Added carry-less multiply operations (`clmul`, `clmulr`, `clmulh`) to APInt
- **Enhanced Container API**: Added bounds-checked `at()` method to DenseMap
- **Platform-Specific Fixes**: Improved AIX platform support by excluding semantic interposition flags where incompatible

## Breaking Changes
⚠️ **Note**: This upgrade includes several breaking changes in MLIR's C API and Python bindings. Code using the following patterns may need updates:
- LLVM dialect type handling in Python bindings
- Operation creation error handling
- Direct usage of MLIR C API functions

## Testing
- Updated existing tests to maintain compatibility
- All modified test cases pass with the new LLVM version

This upgrade brings improved type safety, better error diagnostics, and enhanced platform compatibility to Triton's LLVM integration.