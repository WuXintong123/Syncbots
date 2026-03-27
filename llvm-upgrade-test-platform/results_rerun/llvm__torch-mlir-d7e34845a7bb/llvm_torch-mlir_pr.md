# PR Description: LLVM Upgrade

## Summary
Upgrade LLVM dependency in torch-mlir to a newer version. This PR updates the LLVM submodule and related build configurations to maintain compatibility with the latest LLVM changes.

## Changes
- **LLVM Submodule Update**: Updated `externals/llvm-project` to the latest commit
- **StableHLO Submodule Update**: Updated `externals/stablehlo` to maintain compatibility
- **Build Configuration**: Updated `CMakeLists.txt` and `test/CMakeLists.txt` to reflect LLVM API changes and new requirements

## Files Modified
- `CMakeLists.txt` - Main build configuration
- `test/CMakeLists.txt` - Test build configuration  
- `externals/llvm-project` - LLVM submodule reference
- `externals/stablehlo` - StableHLO submodule reference

## Testing
- [ ] Verify all existing tests pass with the new LLVM version
- [ ] Check for any deprecated API usage that needs updating
- [ ] Validate build on supported platforms (Linux, macOS, Windows)
- [ ] Run integration tests with downstream projects

## Notes
⚠️ **Unable to generate detailed changelog** - The provided commit hashes appear to be incomplete or malformed. For a more detailed analysis of LLVM changes, please provide:
- Full 40-character commit hashes, or
- Valid branch/tag names (e.g., `llvm-project-16.0.0..llvm-project-17.0.0`)

This will enable detailed documentation of breaking changes, deprecated APIs, and migration guidance.