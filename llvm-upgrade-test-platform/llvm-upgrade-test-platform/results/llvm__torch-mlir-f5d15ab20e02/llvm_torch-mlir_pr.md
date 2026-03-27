# Upgrade LLVM to f0b3b6d15b2c

## Summary
This is a major LLVM upgrade from `c13f806f17ac` to `f0b3b6d15b2c` that includes several breaking changes to MLIR APIs, particularly in the Linalg, OpenMP, and LLVM dialects.

## Breaking Changes

### Linalg Dialect
- **Padding API Rename**: `LinalgPaddingOptions::setPackPaddings()` → `LinalgPaddingOptions::setNofoldFlags()`
  - All references to `packPaddings` parameter have been renamed to `nofoldFlags`
  - Affects both the C++ API and Linalg transform ops

- **Vector Transfer Hoisting**: `hoistRedundantVectorTransfers()` signature updated
  - Added optional `verifyNonZeroTrip` parameter (defaults to `false`)
  - Old: `hoistRedundantVectorTransfers(Operation *root)`
  - New: `hoistRedundantVectorTransfers(Operation *root, bool verifyNonZeroTrip = false)`

### OpenMP Dialect
- **Region Argument Accessors**: Return type changed from `Value` to `BlockArgument`
  - Affected methods: `getInitializerMoldArg()`, `getInitializerAllocArg()`, `getReductionLhsArg()`, `getReductionRhsArg()`, `getAtomicReductionLhsArg()`, `getAtomicReductionRhsArg()`, `getCleanupAllocArg()`, `getAllocMoldArg()`, `getCopyMoldArg()`, `getCopyPrivateArg()`, `getDeallocMoldArg()`

### LLVM Dialect
- **Operation Bundle Support**: LLVM ops now support `op_bundle_tags` and `op_bundle_sizes` attributes
  - New optional attributes for operation bundles
  
- **Debug Expressions**: `llvm.store` operation now supports `dbg_exprs` attribute
  - Type: `OptionalAttr<DIGlobalVariableExpressionArrayAttr>`

### Arith Dialect
- New `populateUnsignedWhenEquivalentPatterns()` function added

## Files Modified
- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

## Migration Required
Code using the affected APIs will need to be updated to use the new names and signatures. See grep patterns in the changelog for identifying affected code locations.