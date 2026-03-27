# Upgrade LLVM to 65e44b4301eb

## Summary
This is a major LLVM upgrade that includes several breaking changes to the MLIR dialect APIs and infrastructure.

## Breaking Changes

### Dialect API Changes
- **Linalg pack/unpack ops**: Moved from `tensor::PackOp`/`tensor::UnPackOp` to `linalg::PackOp`/`linalg::UnPackOp`
- **TOSA enums and attributes**: Now generated from tablegen instead of using string-based attributes
- **Pass macro names**: Standardized with `Pass` suffix (e.g., `GEN_PASS_DECL_CONVERTAMDGPUTOROCDL` → `GEN_PASS_DECL_CONVERTAMDGPUTOROCDLPASS`)
- **PDL conversion pass**: Renamed `createPDLToPDLInterpPass` → `createConvertPDLToPDLInterpPass`

### Infrastructure Changes
- **Complex division conversion**: Extracted to separate `DivisionConverter.h` header with new API (`convertDivToLLVMUsingAlgebraic`, etc.)
- **Affine analysis graph API**: Made const-correct with overloaded `getNode()` methods
- **Linalg relayout ops**: Moved to separate `LinalgRelayoutOps.td` tablegen file

## Modified Files
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule update
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp` - Updated for TOSA enum changes
- `test/CMakeLists.txt` - Test configuration updates
- `test/Conversion/TorchToTosa/basic.mlir` - Test updates for TOSA API changes

## Migration Notes
- Update any references to `tensor::PackOp`/`tensor::UnPackOp` to use `linalg` equivalents
- Update pass macro declarations to include `Pass` suffix
- Update TOSA attribute handling to use generated enum types
- Review and update any complex division conversion code to use new `DivisionConverter.h` API