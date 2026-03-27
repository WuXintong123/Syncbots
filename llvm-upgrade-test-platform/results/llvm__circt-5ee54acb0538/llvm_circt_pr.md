# LLVM Upgrade: ace1c838ca91 → d9190f814166

## Summary
Minor upgrade to LLVM/MLIR with several breaking API changes affecting header organization, utility classes, and instruction navigation.

## Breaking Changes

### MLIR Changes
- **ImplicitLocOpBuilder relocation**: The `ImplicitLocOpBuilder` class has been moved from its standalone header (`mlir/IR/ImplicitLocOpBuilder.h`) into `mlir/IR/Builders.h`. Update all includes accordingly.
  
- **MemRefAccess API updates**: 
  - Constructor parameter renamed from `opInst` to `memOp`
  - Default constructor added: `MemRefAccess() = default`
  - New explicit `operator bool()` for validity checking instead of implicit conversion

- **New conversion pass**: `ComplexToROCDLLibraryCalls` pass added to MLIR conversion infrastructure

### LLVM Changes
- **SmallVector**: `memcpy` calls now explicitly use `std::memcpy` namespace qualification
- **StringTable API**: 
  - New `getCString(Offset O)` method added
  - `operator[]` now delegates to `getCString`
- **Instruction navigation**: `getNextNonDebugInstruction()` and `getPrevNonDebugInstruction()` method signatures have changed

## Files Modified
- `include/circt/Dialect/SV/SVExpressions.td`
- `llvm` (submodule)

## Migration Notes
Review usages of:
- `ImplicitLocOpBuilder` includes
- `MemRefAccess` constructor calls and validity checks
- `SmallVector` memory operations
- `StringTable` element access patterns
- Instruction navigation method calls