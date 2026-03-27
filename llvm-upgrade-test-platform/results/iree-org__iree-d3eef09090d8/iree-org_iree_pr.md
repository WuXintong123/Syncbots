# Upgrade LLVM to dfbfc0594887

## Summary
Minor LLVM upgrade from 3833fdcdb01b to dfbfc0594887. This upgrade includes several breaking changes to MLIR APIs and CMake configurations that require updates across the codebase.

## Changes Required

### MLIR API Updates
- **LLVMStructType::isOpaque()** is now const-qualified
  - Update all call sites to use the const-qualified version
  
- **LLVM Dialect Range Attributes** - New accessor method added
  - `getRangeAttrName()` static method now available for "llvm.range" attributes
  
- **OpenMP Dialect** - Enhanced private variable mapping support
  - New `private_maps` attribute (OptionalAttr<DenseI64ArrayAttr>)
  - New `getMappedValueForPrivateVar()` method
  
- **IR Matchers** - New NaN float matcher
  - `m_NaNFloat()` matcher now available for constant float predicates
  
- **mlir-opt Diagnostics** - New verbosity level control
  - New `VerbosityLevel` enum with `getDiagnosticVerbosityLevel()` and `disableDiagnosticNotesFlag()`
  
- **MeshToMPI Conversion** - New conversion pass
  - New header: `mlir/Conversion/MeshToMPI/MeshToMPI.h`
  - New pass: `ConvertMeshToMPIPass`

### CMake Configuration Updates
- Host tool cache variables now use `FORCE` flag for proper override behavior
- Host tool target naming updated when `LLVM_USE_HOST_TOOLS` is enabled
  - Target names now use `host_${tool_name}` format

## Files Modified
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALTypes.h`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamTypes.h`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputDialect.h`
- `third_party/llvm-project`
- `third_party/pybind11/`

## Testing
Please verify:
- [ ] All MLIR dialect operations compile correctly
- [ ] HAL and Stream dialect types work as expected
- [ ] CMake configuration properly handles host tools
- [ ] Existing tests pass with updated LLVM APIs