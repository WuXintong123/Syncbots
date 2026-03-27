# Upgrade LLVM to c60f24dca96d

## Summary
This PR upgrades LLVM from `0078cf79adc2` to `c60f24dca96d` and addresses several breaking API changes in MLIR.

## Changes

### LLVM Version
- Updated `build_tools/llvm_version.txt` to reflect new LLVM commit

### API Migrations

1. **OneToNTypeConversion Header Consolidation**
   - Removed dependency on `mlir/Transforms/OneToNTypeConversion.h`
   - Updated imports to use `mlir/Transforms/DialectConversion.h`
   - Affected patterns: `OneToNConversionPattern`, `OneToNOpConversionPattern`, `applyPartialOneToNConversion`

2. **MemRefToLLVM AllocLikeConversion Changes**
   - Removed `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h` dependency
   - Allocation helpers now accessed through `mlir/Conversion/MemRefToLLVM/MemRefToLLVM.cpp`

3. **LLVM FunctionCallUtils OpBuilder Parameter**
   - Updated all `lookupOrCreateXxxFn()` function calls to include `OpBuilder &b` parameter
   - Affected functions: `lookupOrCreatePrintI64Fn`, `lookupOrCreateMallocFn`, `lookupOrCreateMemRefCopyFn`, etc.

4. **Intrinsics getAttributes Signature**
   - Updated `llvm::Intrinsic::getAttributes()` calls to include `FunctionType *FT` parameter

### Files Modified
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`

## Testing
Please verify that all type conversions and dialect operations continue to function correctly with the updated LLVM APIs.