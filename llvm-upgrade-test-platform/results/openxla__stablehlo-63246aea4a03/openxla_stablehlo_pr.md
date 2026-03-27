# Upgrade LLVM to c60f24dca96d

## Summary
This PR upgrades LLVM from `0078cf79adc2` to `c60f24dca96d` and adapts StableHLO to breaking API changes in MLIR.

## Changes
- Updated `build_tools/llvm_version.txt` to reflect new LLVM version
- Updated type conversion code to accommodate MLIR API changes

## Breaking Changes in MLIR

This LLVM upgrade includes several breaking changes in MLIR that required code updates:

1. **OneToNTypeConversion consolidation**: The `mlir/Transforms/OneToNTypeConversion.h` header has been removed and its functionality merged into `mlir/Transforms/DialectConversion.h`. All related classes and functions (`OneToNTypeConversion`, `OneToNTypeMapping`, `OneToNConversionPattern`, etc.) have been consolidated.

2. **MemRefToLLVM refactoring**: The `mlir/Conversion/MemRefToLLVM/AllocLikeConversion.h` header has been removed. Helper classes like `AllocLikeConversion` and `AllocationOpLLVMLowering` have been moved to the implementation file.

3. **FunctionCallUtils API change**: All `lookupOrCreateXxxFn` functions in LLVM FunctionCallUtils now require an `OpBuilder` parameter as the first argument (e.g., `lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`).

4. **Func dialect cleanup**: The `mlir/Dialect/Func/Transforms/OneToNFuncConversions.h` header has been removed. Use `mlir/Transforms/DialectConversion.h` instead.

5. **SCF dialect changes**: The `populateSCFStructuralOneToNTypeConversions` function has been removed.

## Files Modified
- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`