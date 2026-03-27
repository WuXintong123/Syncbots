# LLVM Upgrade: Major Version Update

## Summary
This PR upgrades LLVM/MLIR from commit `9deb08a30196` to `f87109f018fa`, a major version update that includes several breaking API changes in the MLIR conversion and transformation infrastructure.

## Breaking Changes

### 1. OneToNTypeConversion Header Consolidation
- **Removed:** `mlir/Transforms/OneToNTypeConversion.h`
- **Merged into:** `mlir/Transforms/DialectConversion.h`
- **Affected APIs:** `OneToNTypeMapping`, `OneToNConversionPattern`, `OneToNOpConversionPattern`, `OneToNPatternRewriter`, `applyPartialOneToNConversion`, `populateOneToNFunctionOpInterfaceTypeConversionPattern`

### 2. AllocLikeConversion Header Removal
- **Removed:** `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h`
- **Moved to:** `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`
- **Affected APIs:** `AllocationOpLLVMLowering`, `AllocLikeOpLLVMLowering`

### 3. FunctionCallUtils API Changes
All LLVM `FunctionCallUtils` functions now require an `OpBuilder` parameter:
- `lookupOrCreatePrintI64Fn`, `lookupOrCreatePrintU64Fn`, `lookupOrCreatePrintF16Fn`, `lookupOrCreatePrintBF16Fn`, `lookupOrCreatePrintF32Fn`, `lookupOrCreatePrintF64Fn`
- `lookupOrCreatePrintStringFn`, `lookupOrCreatePrintOpenFn`, `lookupOrCreatePrintCloseFn`, `lookupOrCreatePrintCommaFn`, `lookupOrCreatePrintNewlineFn`
- `lookupOrCreateMallocFn`, `lookupOrCreateAlignedAllocFn`, `lookupOrCreateFreeFn`
- `lookupOrCreateGenericAllocFn`, `lookupOrCreateGenericAlignedAllocFn`, `lookupOrCreateGenericFreeFn`
- `lookupOrCreateMemRefCopyFn`, `lookupOrCreateFn`

**Migration:** Add `OpBuilder &b` as the first parameter to all calls.

### 4. MemRefToLLVM Pattern Utilities
New utility functions added for value decomposition/composition:
- `decomposeValue(OpBuilder &builder, Location loc, Value src, Type dstType)`
- `composeValue(OpBuilder &builder, Location loc, ValueRange src, Type dstType)`

## Modified Files
- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/SMTToZ3LLVM/LowerSMTToZ3LLVM.cpp`
- `lib/Dialect/ESI/Passes/ESILowerTypes.cpp`
- `lib/Tools/circt-bmc/LowerToBMC.cpp`
- `lib/Tools/circt-lec/ConstructLEC.cpp`
- `llvm` (submodule)

## Testing
All affected conversion passes have been updated to comply with the new MLIR APIs. Please verify that:
- Arc-to-LLVM conversions work correctly
- SMT-to-Z3-LLVM conversions work correctly
- ESI type lowering passes complete successfully
- BMC and LEC tools function as expected