# Major LLVM Upgrade: Update to bb1f220d534b

This PR upgrades torch-mlir to LLVM commit `bb1f220d534b` from `7bfdaa51f155`, bringing significant new functionality and breaking changes across MLIR dialects, build system, and core infrastructure.

## 🔄 Major Changes

### New MLIR Dialect APIs
- **AMDGPU Dialect**: Added new TDM (Tensor Data Movement) type APIs to C interface
  - `mlirAMDGPUTDMBaseTypeGet`
  - `mlirAMDGPUTDMDescriptorTypeGet` 
  - `mlirAMDGPUTDMGatherBaseTypeGet`
- **Complex Dialect**: New C API header `mlir-c/Dialect/Complex.h` with type creation functions

### Core Infrastructure Updates
- **ABI Types System**: New `llvm/ABI/Types.h` with `abi::Type` base class and `abi::TypeKind` enum
- **DataFlow Analysis**: Migrated from `llvm::make_scope_exit` to CTAD `llvm::scope_exit`
- **LivenessAnalysis**: Removed unused `argumentNotOperand` variable

### Build System Improvements
- **CMake Flags**: Refactored compile flags with separate `LLVM_COMPILE_CXXFLAGS` handling
- **gRPC Integration**: Enhanced `FindGRPC.cmake` to preserve `PACKAGE_VERSION` and avoid c-ares conflicts
- **Architecture Support**: Added e2k (Elbrus) architecture support in Config.guess

## 🚨 Breaking Changes

This is a **major upgrade** with multiple breaking changes:
- New required APIs for AMDGPU and Complex dialects
- Changed DataFlow analysis scope management patterns
- Modified CMake variable names for compile flags
- Updated gRPC package discovery behavior

## 📁 Files Modified
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule bump
- `test/CMakeLists.txt` - Test build updates

## 🔍 Migration Notes

Projects using torch-mlir should verify:
- Any direct usage of removed `make_scope_exit` patterns
- Custom CMake scripts referencing old `LLVM_COMPILE_FLAGS` variables
- Integration with AMDGPU or Complex dialect C APIs

---
**Upgrade Type:** Major  
**LLVM Commit Range:** 7bfdaa51f155 → bb1f220d534b