# Upgrade LLVM to fc44a4fcd3c5

This PR upgrades LLVM from commit `6d4a0935c850` to `fc44a4fcd3c5`.

## Changes Made
- Updated `build_tools/llvm_version.txt` to reflect the new LLVM commit hash

## Breaking Changes in LLVM

This upgrade includes several breaking changes that may affect downstream code:

### MLIR Changes
- **DataFlowSolver API**: The `eraseState` method has been moved outside the class definition and is now a template method defined after `AnalysisState`
- **GPU to SPIRV conversion**: Target environment attribute lookup now checks the `targets` attribute instead of directly using `getTargetEnvAttrName()`

### LLVM Core Changes  
- **Bitset class**: `StorageType` is now protected and `Bits` member is private
- **DenseMap**: Internal implementation now uses range-based for loops instead of pointer iteration

### CMake/Build Changes
- **Removed definitions**: 
  - `LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS` compile definition has been removed
  - `__SHORT_FILE__` automatic definition generation removed from `LLVMProcessSources`
- **LibcCommonUtils**: Now adds thread mode definition when threads are disabled

## Impact Assessment
These changes are primarily internal LLVM/MLIR API modifications. StableHLO's usage patterns should be reviewed to ensure compatibility, particularly around:
- Any direct usage of `DataFlowSolver::eraseState`
- GPU to SPIRV conversion code paths
- Custom CMake configurations that may have relied on the removed definitions

## Testing
- [ ] Verify all existing tests pass
- [ ] Check for any compilation warnings related to the API changes
- [ ] Validate GPU/SPIRV conversion functionality if applicable