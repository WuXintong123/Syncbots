# LLVM Upgrade: 2bc22ea02edd → 0c2701fe7fa0

This PR upgrades the LLVM dependency in StableHLO from commit `2bc22ea02edd` to `0c2701fe7fa0`.

## Summary of Changes

This upgrade includes several MLIR and LLVM core improvements that may affect StableHLO's build and functionality:

### Key Changes
- **MLIR LLVM Dialect**: Added TypeID getters for pointer and struct types (`mlirLLVMPointerTypeGetTypeID`, `mlirLLVMStructTypeGetTypeID`)
- **MLIR Linalg**: New contraction dimension inference API (`mlirLinalgInferContractionDimensionsFromMaps`)
- **LLVM Core**: Enhanced APFloat and APInt with new operations and ABI annotations
- **Build System**: Improved CMake handling for alias targets and gtest dependencies
- **Code Quality**: Migration from `std::transform` to `llvm::transform` in constraint handling

### Potential Impact
⚠️ **Breaking Changes**: This upgrade contains multiple breaking changes in MLIR and LLVM APIs. While StableHLO may not directly use all affected APIs, downstream consumers should verify compatibility.

### Files Modified
- `build_tools/llvm_version.txt` - Updated LLVM commit hash

## Testing
- [ ] Verify StableHLO builds successfully with new LLVM version
- [ ] Run existing test suite to ensure no regressions
- [ ] Check that downstream projects can still integrate properly

## Notes
This is a routine LLVM upgrade to keep StableHLO current with upstream developments. The breaking changes are primarily additions of new functionality rather than modifications to existing APIs that StableHLO relies on.