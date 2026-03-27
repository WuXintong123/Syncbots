# Upgrade LLVM to 5e26fb169936

## Summary
Minor LLVM upgrade from `41cece8c8639` to `5e26fb169936` with breaking changes in MLIR TOSA and Linalg components.

## Changes Required

### TOSA Profile Validation API Migration
- **Breaking Change**: TOSA profile validation has been refactored and split into separate headers
  - `mlir::tosa::ValidationOptions` → `mlir::tosa::TargetEnv` (TargetEnv.h) and `mlir::tosa::TosaProfileCompliance` (TosaProfileCompliance.h)
  - Update imports and references to `ValidationOptions`, `strictOperationSpecAlignment`, `enableStrictOperationSpecAlignment`, and `TosaProfileType`
  - See: `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`

### TOSA Enums and Availability TableGen Generation
- **Breaking Change**: TOSA enums and availability interfaces are now auto-generated via TableGen
  - Manual enum definitions replaced with generated includes: `TosaEnums.h.inc`, `TosaEnums.cpp.inc`, `TosaAvailability.h.inc`, `TosaAvailability.cpp.inc`
  - Generated from `TosaOpBase.td` instead of `TosaOps.td`
  - Update CMake targets: use `MLIRTosaEnumsIncGen` and `MLIRTosaAvailabilityIncGen`

### TOSA CMake Build System Refactoring
- **Breaking Change**: New tablegen targets for TOSA components
  - Replace old `add_public_tablegen_target` calls with new targets: `MLIRTosaEnumsIncGen`, `MLIRTosaAvailabilityIncGen`
  - Update build dependencies for `TosaOpAvailabilityImpl.inc`

### Linalg ElementwiseOp Extended API
- **Breaking Change**: ElementwiseOp now supports unary/binary/ternary operations
  - New methods: `getArityGroup()`, `hasDynamicIndexingMaps()`, `regionBuilder()`, `getDefaultIndexingMaps()`, `getDpsInitsMutable()`, `getLibraryCallName()`
  - Update any code using binary-only assumptions

### Linalg Structured Ops Builder Signature
- **Breaking Change**: Builder signature updated to use `std::nullopt` and `ArrayRef<NamedAttribute>`
  - Update `buildStructuredOp()` calls to use new parameter types

## Files Modified
- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

## Testing
- Verify TOSA input conversion passes compile and function correctly
- Test TOSA profile validation with new API
- Validate Linalg elementwise and structured ops behavior