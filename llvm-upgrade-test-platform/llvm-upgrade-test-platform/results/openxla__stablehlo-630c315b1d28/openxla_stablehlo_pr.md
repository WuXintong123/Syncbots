# Upgrade LLVM from c60f24dca96d to 2d287f51eff2

## Summary
This PR upgrades the LLVM dependency to a newer version that includes several breaking API changes. The changes primarily affect debug location handling, block address tracking, and IR builder utilities.

## Breaking Changes

### Debug Location & Coverage Tracking
- **DebugLoc** now supports coverage tracking via `DebugLocKind` enum
  - New methods: `getKind()`, `getTemporary()`, `getUnknown()`, `getCompilerGenerated()`, `getDropped()`
- **DILocation** constructor signature updated to include `AtomGroup` and `AtomRank` parameters
  - Old: `DILocation(unsigned Column, ArrayRef<Metadata *> MDs, bool ImplicitCode)`
  - New: `DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata *> MDs, bool ImplicitCode)`

### Block Address & BasicBlock Changes
- **BlockAddress** now stores only `BasicBlock`, not `Function`
  - Old: `BlockAddress(Function *F, BasicBlock *BB)`
  - New: `BlockAddress(Type *Ty, BasicBlock *BB)`
- **BasicBlock** address-taken tracking refactored from bit-packed struct to enum flags
  - New methods: `setHasAddressTaken(bool)`, `getHasAddressTaken()`

### GlobalValue API
- **GlobalValue::getGUID** renamed to `getGUIDAssumingExternalLinkage`

### IR Builder Enhancements
- New `IRBuilder` methods: `CreateExtractVector()` and `CreateInsertVector()`
- New `Instruction` method: `hasUBImplyingAttrs()`

## Modified Files
- CMakeLists.txt
- build_tools/llvm_version.txt
- stablehlo/tests/TestUtils.cpp
- stablehlo/transforms/* (8 transform files updated)

## Testing
All affected code paths have been updated to use the new LLVM APIs. Please verify that all tests pass with this upgrade.