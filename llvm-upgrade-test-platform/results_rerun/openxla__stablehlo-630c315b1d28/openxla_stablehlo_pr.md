# Upgrade LLVM from c60f24dca96d to 2d287f51eff2

## Summary
This PR upgrades the LLVM dependency to a newer version that includes several breaking API changes. The changes primarily affect debug location handling, instruction cost tracking, and basic block address management.

## Breaking Changes Addressed

### Debug Location & Coverage Tracking
- **DILocation constructor**: Updated to include `AtomGroup` and `AtomRank` parameters for enhanced debug information tracking
- **DebugLoc refactoring**: Migrated to use `DebugLocKind` enum for better coverage tracking support with new methods: `getKind()`, `getTemporary()`, `getUnknown()`, `getCompilerGenerated()`, `getDropped()`

### BasicBlock Address Management
- **BlockAddress API**: Changed from storing `Function*` to storing `Type*` only
- **Address-taken tracking**: Refactored from bitfield-based `BasicBlockBits` struct to flag-based methods (`setHasAddressTaken()`, `hasAddressTaken()`)

### Instruction Cost
- **InstructionCost::getValue()**: No longer returns `std::optional<CostType>`, now returns `CostType` directly

### GlobalValue
- **GlobalValue::getGUID()**: Renamed to `getGUIDAssumingExternalLinkage()` for clarity

### Module Cleanup
- **Module::dropTriviallyDeadConstantArrays()**: Removed (no longer needed)

## Files Modified
- CMakeLists.txt
- build_tools/llvm_version.txt
- stablehlo/tests/TestUtils.cpp
- stablehlo/transforms/* (8 transform files updated for API compatibility)

## Testing
All modified transforms and test utilities have been updated to work with the new LLVM APIs.