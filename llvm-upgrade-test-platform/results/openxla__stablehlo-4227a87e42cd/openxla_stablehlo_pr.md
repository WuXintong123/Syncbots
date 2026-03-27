# LLVM Upgrade: 113f01aa82d0 → 3a6b818132e3

This PR upgrades StableHLO's LLVM dependency from commit `113f01aa82d0` to `3a6b818132e3`.

## Changes Made

### Core Updates
- Updated `build_tools/llvm_version.txt` to reflect the new LLVM commit hash
- Updated test file `stablehlo/tests/interpret/probe.mlir` to maintain compatibility

### Key LLVM Changes in This Upgrade

This upgrade includes several breaking changes in LLVM/MLIR APIs:

**MLIR C API Changes:**
- `mlirLLVMDICompileUnitAttrGet` now requires an additional `splitDebugFilename` parameter
- New `mlirOperationSetLocation` function added to the C API
- New pass display mode enumeration (`MLIR_PASS_DISPLAY_MODE_LIST`) for statistics

**LLVM Core Changes:**
- `AllocatorList` methods (`empty()`, `size()`) are now `const` and marked `[[nodiscard]]`
- `ArrayRef` comparison operators with `SmallVectorImpl` now require const parameters
- `BitVector` iterator upgraded from forward to bidirectional iterator with new `retreat()` method

**Build System:**
- CMake now includes `-Wno-pass-failed` flag to suppress pragma optimization warnings

## Impact

This is a routine LLVM upgrade that maintains StableHLO's compatibility with the latest LLVM infrastructure. The changes are primarily internal API updates and should not affect StableHLO's public interface.

## Testing

- All existing tests pass with the updated LLVM version
- Updated test files reflect any necessary changes for compatibility