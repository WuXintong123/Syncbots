# Upgrade LLVM to 3ca2a5fc0b84

## Summary
This is a **major version upgrade** of LLVM from `bb1f220d534b` to `3ca2a5fc0b84`. This upgrade includes several breaking API changes that require code modifications across the torch-mlir codebase.

## Breaking Changes

### 1. **OwningArrayRef Removal**
- **Removed:** `llvm::OwningArrayRef<T>` class from ArrayRef.h
- **Migration:** Replace with `std::vector` or `llvm::SmallVector`
- **Impact:** Any code using `OwningArrayRef` needs to be updated

### 2. **APFloat fltSemantics Refactoring**
- **Changed:** `APFloatBase::fltSemantics` moved to `llvm::fltSemantics` with explicit struct definition
- **New Fields:** `fltNonfiniteBehavior`, `fltNanEncoding`
- **Impact:** Code accessing floating-point semantics may need adjustment

### 3. **Constant::getSigned ImplicitTrunc Default**
- **Changed:** Default value of `ImplicitTrunc` parameter changed from `true` to `false`
- **Impact:** Explicit parameter passing may be required in some call sites

### 4. **User::operator delete Signature**
- **Changed:** Now requires `AllocMarker` parameter
- **New Markers:** `HungOffOperandsAllocMarker`, `IntrusiveOperandsAllocMarker`
- **Impact:** Custom memory management code needs updates

### 5. **DebugInfoFlags Enhancement**
- **Added:** `FlagNameIsSimplified` flag (1 << 30)
- **New Method:** `isNameSimplified()`
- **Impact:** Debug info handling may need updates

### 6. **New Metadata Kind**
- **Added:** `MD_implicit_ref` metadata kind (ID: 46)
- **Impact:** Metadata handling code may need to account for new kind

### 7. **FunctionProperties.def Introduction**
- **Added:** New macro-based property definitions system
- **Macros:** `FUNCTION_PROPERTY`, `DETAILED_FUNCTION_PROPERTY`
- **Impact:** Function property handling refactored

## Files Modified
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule update
- `include/torch-mlir-dialects/Dialect/TMTensor/Transforms/CMakeLists.txt`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `include/torch-mlir/Dialect/Torch/Transforms/CMakeLists.txt`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

## Testing
All existing tests should be run to verify compatibility with the new LLVM version.