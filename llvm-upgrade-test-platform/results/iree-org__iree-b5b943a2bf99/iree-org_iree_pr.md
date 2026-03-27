# LLVM Upgrade: Minor Update (8c7674b8b3d7 → a1984ec5eab0)

This PR upgrades LLVM from commit `8c7674b8b3d7` to `a1984ec5eab0`, incorporating upstream improvements and API changes.

## 🔧 Changes Made

### Breaking Changes
- **ComplexStructBuilder API**: Updated method name from `undef()` to `poison()` to align with LLVM's terminology changes
- **AMDGPU LDS Barriers**: Migrated from `ROCDL::WaitcntOp` to `ROCDL::SWaitcntOp` for barrier lowering operations

### New Features
- **MLIR C API**: Added `mlirFuncSetResultAttr` function for setting function result attributes
- **BytecodeWriterConfig**: Added move constructor support for improved performance

## 📁 Files Modified
- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

## 🧪 Testing
- [ ] Compiler tests pass
- [ ] LLVMCPU codegen tests pass
- [ ] LLVMGPU codegen tests pass
- [ ] Integration tests pass

## 📝 Migration Notes
If you're using the affected APIs directly:
- Replace `ComplexStructBuilder::undef` calls with `ComplexStructBuilder::poison`
- Update AMDGPU barrier code to use `ROCDL::SWaitcntOp` instead of `ROCDL::WaitcntOp`

This is a **minor upgrade** with some breaking API changes that have been addressed in the codebase.