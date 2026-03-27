# Upgrade LLVM to f0b3b6d15b2c

## Overview
This is a **major LLVM upgrade** from `c13f806f17ac` to `f0b3b6d15b2c` that includes several breaking changes across MLIR dialects.

## Breaking Changes

### Linalg Dialect
- **Padding API Rename**: `LinalgPaddingOptions::setPackPaddings()` → `LinalgPaddingOptions::setNofoldFlags()`
  - Update all references to `packPaddings` parameter to use `nofoldFlags`
  
- **Vector Transfer Hoisting**: `hoistRedundantVectorTransfers()` signature updated
  - Old: `hoistRedundantVectorTransfers(Operation *root)`
  - New: `hoistRedundantVectorTransfers(Operation *root, bool verifyNonZeroTrip = false)`
  
- **Pack Operation**: Transform pack operation parameter renamed
  - `packPaddings` → `nofoldFlags`

### OpenMP Dialect
- **Region Argument Accessors**: Return type changed from `Value` to `BlockArgument`
  - Affected methods: `getAllocMoldArg()`, `getCopyMoldArg()`, `getDeallocMoldArg()`, `getInitializerMoldArg()`, `getReductionLhsArg()`, `getAtomicReductionLhsArg()`, `getCleanupAllocArg()`

### LLVM Dialect
- **Intrinsic Operations**: Now require `op_bundle_tags` and `op_bundle_sizes` attributes
  - Add `OptionalAttr<ArrayAttr>:$op_bundle_tags` to intrinsic op definitions
  
- **Store Operation**: Added support for debug expressions
  - New optional attribute: `dbg_exprs` of type `DIGlobalVariableExpressionArrayAttr`

## Files Modified
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule upgrade
- `test/CMakeLists.txt` - Test configuration updates

## Migration Required
All code using the affected APIs must be updated to use the new signatures and attribute names. See grep patterns in changelog for locations requiring updates.