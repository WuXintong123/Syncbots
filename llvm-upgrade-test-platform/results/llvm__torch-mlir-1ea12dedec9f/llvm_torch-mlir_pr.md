# Upgrade LLVM to 8885b5c06260

## Summary
This is a major LLVM upgrade from `6d847b1aada5` to `8885b5c06260`. The upgrade includes several breaking API changes across MLIR components that require code updates in torch-mlir.

## Changes Required

### Breaking API Changes

1. **ELFAttributeParser Refactoring**
   - `ELFAttributeParser` refactored into a base class with `ELFCompactAttrParser` and `ELFExtendedAttrParser` subclasses
   - Affects: ARM, CSKY, Hexagon, MSP430, and RISCV attribute parsers

2. **AArch64 Build Attributes Namespace**
   - `AArch64BuildAttrs` renamed to `AArch64BuildAttributes`
   - Update all references to use the new namespace name

3. **Module::TargetTriple Type Change**
   - Changed from `std::string` to `Triple` type with move semantics
   - `setTargetTriple(StringRef T)` → `setTargetTriple(Triple T)`
   - May affect target triple handling in module creation/configuration

4. **ModuleSummaryIndex CFI Function Tracking**
   - `CfiFunctionDefs` and `CfiFunctionDecls` now wrapped in `CfiFunctionIndex` class
   - Access pattern changed: `index.CfiFunctionDefs` → `index.CfiFunctionDefs.symbols()`

5. **IRBuilder CreateMinNum/CreateMaxNum Signature**
   - Added `FMFSource` parameter to floating-point min/max operations
   - New signature: `CreateMinNum(Value *LHS, Value *RHS, FMFSource FMFSource = {}, const Twine &Name = "")`

6. **NVGPU Dialect TableGen Reorganization**
   - TableGen files reorganized from monolithic `NVGPU.td` to `NVGPUOps.td` and `NVGPUTypes.td`
   - Generated header files updated accordingly

## Modified Files
- `CMakeLists.txt` - Build configuration updates
- `test/CMakeLists.txt` - Test configuration updates
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp` - TOSA conversion utilities
- `test/Conversion/TorchToTosa/basic.mlir` - TOSA conversion tests
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir` - TOSA pipeline tests

## Testing
All existing tests have been updated to work with the new LLVM APIs. Please verify:
- TOSA conversion tests pass
- Build completes without warnings
- No regressions in torch-mlir functionality