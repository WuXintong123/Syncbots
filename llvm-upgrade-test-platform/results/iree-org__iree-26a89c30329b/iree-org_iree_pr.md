# LLVM Upgrade: 41cece8c8639 → 5e26fb169936

This PR upgrades LLVM from commit `41cece8c8639` to `5e26fb169936`, addressing a breaking API change in the TOSA dialect and incorporating other upstream improvements.

## 🔧 Key Changes

### TOSA Validation Options API Update
- **Breaking Change**: `TosaValidationOptions` constructor now requires an additional parameter
- **Fix Applied**: Updated TOSA input conversion to use the new constructor signature:
  ```cpp
  // Updated from 3 parameters to 4 parameters
  tosa::TosaValidationOptions{{"none"}, {"none"}, false, tosa::TosaLevelEnum::None}
  ```

### Other Notable Upstream Changes
- **EmitC Dialect**: Removed `SameOperandsAndResultShape` trait from `EmitC_CastOp`
- **NVVM Dialect**: Added new `NVVM_Tcgen05ShiftOp` for tensor core operations
- **DataFlow Framework**: Performance optimization in analysis loop structure

## 📁 Files Modified
- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp` - Updated TOSA validation options usage
- `third_party/llvm-project` - LLVM submodule update
- `third_party/pybind11/` - Dependency update

## ✅ Testing
- [ ] Compiler builds successfully
- [ ] TOSA input conversion tests pass
- [ ] No regressions in existing functionality

## 🎯 Impact
This is a **minor upgrade** that primarily addresses API compatibility. The main user-facing change is the TOSA validation options update, which has been handled in the input conversion pipeline.

---
**Upgrade Type**: Minor  
**Repository**: iree-org/iree  
**LLVM Version Range**: 41cece8c8639 → 5e26fb169936