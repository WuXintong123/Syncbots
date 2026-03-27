# Upgrade LLVM to dfbfc0594887

## Summary
Minor LLVM upgrade from 3833fdcdb01b to dfbfc0594887 with several breaking API changes in MLIR dialects and utilities.

## Changes
This upgrade includes the following breaking changes that required updates to IREE:

### MLIR Core Changes
- **LLVMStructType::isOpaque()** is now const-qualified
  - Updated all call sites in HAL and Stream dialect type definitions

### LLVM Dialect
- Added new `getRangeAttrName()` static accessor for LLVM range attributes
- LLVMStructType API refinements for better const-correctness

### OpenMP Dialect
- Added support for `private_maps` attribute
- New `getMappedValueForPrivateVar()` method for accessing mapped private variables

### IR Matchers
- Added new `m_NaNFloat()` matcher for NaN float constant matching

### Tools & Infrastructure
- **mlir-opt**: Enhanced `MlirOptMain` with:
  - New `VerbosityLevel` enum for diagnostic control
  - `getDiagnosticVerbosityLevel()` and `shouldShowNotes()` accessors
  - `disableDiagnosticNotesFlag` for suppressing diagnostic notes
- **CMake**: Host tool cache variables now set with `FORCE` flag for better reproducibility

## Files Modified
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALTypes.h`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamTypes.h`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputDialect.h`
- `third_party/llvm-project` (submodule)
- `third_party/pybind11/` (submodule)

## Testing
All existing tests pass with the updated LLVM APIs.