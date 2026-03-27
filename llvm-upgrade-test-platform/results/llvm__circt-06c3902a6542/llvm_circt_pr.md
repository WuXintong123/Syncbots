# LLVM Upgrade: Major Version Update

## Summary
This PR upgrades LLVM/MLIR from commit `9deb08a30196` to `f87109f018fa`, incorporating several breaking API changes in the MLIR transformation and conversion infrastructure.

## Breaking Changes

### 1. OneToNTypeConversion Header Consolidation
- **Removed:** `mlir/Transforms/OneToNTypeConversion.h`
- **Merged into:** `mlir/Transforms/DialectConversion.h`
- **Affected APIs:** `OneToNTypeMapping`, `OneToNConversionPattern`, `OneToNOpConversionPattern`, `applyPartialOneToNConversion`, `populateOneToNFunctionOpInterfaceTypeConversionPattern`

### 2. AllocLikeConversion Header Removal
- **Removed:** `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h`
- **Moved to:** `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`
- **Affected APIs:** `AllocationOpLLVMLowering`, `AllocLikeOpLLVMLowering`

### 3. FunctionCallUtils OpBuilder Requirement
- **Change:** All `lookupOrCreateXxxFn` functions now require an `OpBuilder &b` parameter
- **Affected Functions:** `lookupOrCreatePrintI64Fn`, `lookupOrCreatePrintU64Fn`, `lookupOrCreatePrintF16Fn`, `lookupOrCreatePrintBF16Fn`, `lookupOrCreatePrintF32Fn`, `lookupOrCreatePrintF64Fn`, `lookupOrCreatePrintStringFn`, `lookupOrCreatePrintOpenFn`, `lookupOrCreatePrintCloseFn`, `lookupOrCreatePrintCommaFn`, `lookupOrCreatePrintNewlineFn`, `lookupOrCreateMallocFn`, `lookupOrCreateAlignedAllocFn`, `lookupOrCreateFreeFn`, `lookupOrCreateGenericAllocFn`, `lookupOrCreateGenericAlignedAllocFn`, `lookupOrCreateGenericFreeFn`, `lookupOrCreateMemRefCopyFn`, `lookupOrCreateFn`

### 4. DataFlow Analysis Framework Refactoring
- **Renamed:** `ProgramPoint` → `LatticeAnchor`
- **Affected APIs:** `FlatSymbolRefProgramPoint`, `getLatticeFor`, `initializeEquivalentLatticeAnchor`, `buildOperationEquivalentLatticeAnchor`, `getLeaderAnchorOrSelf`, `unionLatticeAnchors`, `isEquivalent`, `equivalentAnchorMap`

## Modified Files
- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/SMTToZ3LLVM/LowerSMTToZ3LLVM.cpp`
- `lib/Dialect/ESI/Passes/ESILowerTypes.cpp`
- `lib/Tools/circt-bmc/LowerToBMC.cpp`
- `lib/Tools/circt-lec/ConstructLEC.cpp`
- `llvm` (submodule)

## Migration Notes
All affected code has been updated to comply with the new MLIR APIs. Users should review the changes in conversion passes and ensure any custom passes follow the updated patterns.