# Upgrade LLVM to a1984ec5eab0

## Summary
This PR upgrades LLVM from `8c7674b8b3d7` to `a1984ec5eab0` (minor version bump). The upgrade includes several breaking API changes in MLIR and LLVM that require updates to IREE's codebase.

## Changes Required

### MLIR API Updates
- **StructBuilder API**: Renamed `undef()` → `poison()` across multiple builder classes:
  - `ComplexStructBuilder::undef` → `ComplexStructBuilder::poison`
  - `MemRefDescriptor::undef` → `MemRefDescriptor::poison`
  - `UnrankedMemRefDescriptor::undef` → `UnrankedMemRefDescriptor::poison`
  - `StructBuilder::undef` → `StructBuilder::poison`

- **MDBuilder API**: Renamed `createFunctionSectionPrefix()` → `createGlobalObjectSectionPrefix()`

- **ROCDL Intrinsics**: New `ROCDL_ConcreteNonMemIntrOp` class added for non-memory intrinsics

### LLVM API Updates
- **GlobalObject API**: Moved `setSectionPrefix()` and `getSectionPrefix()` from `Function` to `GlobalObject` base class

### Vector Operations
- Updated vector sink patterns API (details pending full changelog)

## Files Modified
- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

## Testing
- [ ] Verify LLVMCPU and LLVMGPU codegen tests pass
- [ ] Check for any remaining `undef()` → `poison()` migration issues
- [ ] Validate section prefix API usage in dispatch ABI code