# Upgrade LLVM to af65cb68f553

## Summary
This PR upgrades LLVM from commit `2c440232e261` to `af65cb68f553`. This upgrade includes several breaking changes across MLIR and LLVM components that may require updates to StableHLO code.

## Breaking Changes

### MLIR Changes
- **Affine Index Operations**: New lowering functions `lowerAffineDelinearizeIndexOp` and `lowerAffineLinearizeIndexOp` are now exposed as public APIs. Code using `AffineDelinearizeIndexOp` or `AffineLinearizeIndexOp` may need to be updated to use these new functions.
- **EmitC VerbatimOp**: The `fmtArgs` field now accepts `EmitC_LValueType` in addition to `EmitCType`. Any code constructing or matching `VerbatimOp` operations may need adjustment.

### LLVM Changes
- **CMake Configuration**: 
  - `PURE_WINDOWS` variable has been removed and replaced with the standard `WIN32` variable. Update any CMake conditionals accordingly.
  - New `HAVE_SYS_IOCTL_H` configuration variable added for platform detection of `sys/ioctl.h`.

- **Runtime Libcalls**:
  - `RuntimeLibcalls.def` entries changed from `nullptr` to `LIBCALL_NO_NAME` for unnamed libcalls (e.g., `SDIVREM_I8`, `SINCOS`, `BZERO`).
  - `RuntimeLibcalls.h` refactored with new APIs:
    - `darwinHasSinCos` replaced with `darwinHasSinCosStret` and `hasSinCos`
    - New predicates: `getSoftFloatCmpLibcallPredicate`, `setSoftFloatCmpLibcallPredicate`, and `initSoftFloatCmpLibcallPredicates`

- **Module API**: New `Module::getWinX64EHUnwindV2Mode()` method added for Windows x64 exception handling.

## Files Changed
- `build_tools/llvm_version.txt`

## Action Items
Review the breaking changes above and update StableHLO code as needed, particularly:
- Any custom lowering passes for affine operations
- EmitC dialect usage
- CMake build configuration
- Runtime libcall handling