# Upgrade LLVM to f8cb7987c64d

## Summary
This PR upgrades LLVM from commit `7a3356951053` to `f8cb7987c64d`, incorporating several breaking API changes from the LLVM project.

## Changes
- Updated LLVM version in `build_tools/llvm_version.txt`
- Migrated from deprecated `LLVM_ABI_FRIEND` macro to `LLVM_ABI`
- Updated `ArrayRef` usage to support new `std::nullopt_t` constructors
- Adapted to RTLIB namespace refactoring (LibcallImpl enum and related APIs)
- Updated DIBuilder API calls to match new signatures with additional parameters

## Modified Files
- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgConvolution.cpp`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgDotProduct.cpp`

## Breaking Changes in LLVM
- **LLVM_ABI_FRIEND macro removed**: Replaced with `LLVM_ABI` for ABI-stable declarations
- **ArrayRef constructors refactored**: Now support `std::nullopt_t` with template-based constructors using SFINAE
- **RuntimeLibcalls.def migrated**: Moved to generated `RuntimeLibcalls.inc` via TableGen
- **RTLIB namespace refactored**: `Libcall` enum replaced with `LibcallImpl`, APIs updated accordingly
- **DIBuilder API changes**: `createMemberType` and `createStructType` signatures updated with new parameters

## Testing
Please verify that all linalg conversion passes continue to function correctly with the updated LLVM APIs.