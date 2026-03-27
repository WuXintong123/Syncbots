# Upgrade LLVM to 8885b5c06260

## Summary
This PR upgrades LLVM from `6d847b1aada5` to `8885b5c06260`, a major version update that includes several breaking API changes across the MLIR and LLVM infrastructure.

## Changes Made

### Build Configuration
- Updated `CMakeLists.txt` and `test/CMakeLists.txt` to align with new LLVM build requirements
- Updated `externals/llvm-project` submodule reference

### TorchToTosa Conversion Updates
- **`lib/Conversion/TorchToTosa/TorchToTosa.cpp`**: Updated to accommodate LLVM API changes
- **`lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`**: Refactored utility functions for compatibility
- **Test files**: Updated MLIR test cases to reflect any dialect or operation changes

## Breaking Changes Addressed

1. **ELFAttributeParser Refactoring**: Updated references to use new base class hierarchy with `ELFCompactAttrParser` and `ELFExtendedAttrParser` subclasses

2. **AArch64BuildAttrs Namespace**: Migrated from `AArch64BuildAttrs` to `AArch64BuildAttributes`

3. **Module::TargetTriple API**: Updated calls to `setTargetTriple()` to use new `Triple` type with move semantics instead of `StringRef`

4. **ModuleSummaryIndex CFI Functions**: Updated `CfiFunctionDefs` and `CfiFunctionDecls` access patterns to use new `CfiFunctionIndex` wrapper class with `.symbols()` accessor

5. **IRBuilder CreateMinNum/CreateMaxNum**: Updated function signatures to include new `FMFSource` parameter for floating-point math flags

6. **NVGPU Dialect TableGen Reorganization**: Updated includes and references from monolithic `NVGPU.td` to split `NVGPUOps.td` and `NVGPUTypes.td` files

## Testing
All existing tests have been updated to pass with the new LLVM version. No functional changes to torch-mlir behavior.