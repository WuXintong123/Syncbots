# LLVM Upgrade: bc773632355b → 064f02dac0c8

This PR upgrades the LLVM dependency in Triton to incorporate recent upstream changes and improvements.

## 🔄 LLVM Hash Update
- **From:** `bc773632355b`
- **To:** `064f02dac0c8`

## ⚠️ Breaking Changes

This upgrade includes several breaking changes that may require code updates:

### MLIR Changes
- **ExecutionEngine API**: Initialization has been split from constructor into explicit method call
  - Old: `mlirExecutionEngineCreate` (auto-initialized)
  - New: `mlirExecutionEngineCreate` + `mlirExecutionEngineInitialize`
  
- **IntegerRelation API**: `addLocalFloorDiv` now returns column position
  - Old: `void addLocalFloorDiv(...)`
  - New: `unsigned addLocalFloorDiv(...)`

### LLVM Core Changes
- **SmallPtrSet**: Internal field renamed from `NumNonEmpty` to `NumEntries`
- **SetVector**: Operations modernized to use range-based for loops
- **CMake**: Removed `CXX_COMPILER_SUPPORTS_STDLIB_CHRONO` and `LLVM_ENABLE_LIBCXX` configuration options

## 🔍 Impact Assessment
These changes primarily affect:
- Code using MLIR ExecutionEngine directly
- Code accessing SmallPtrSet internals
- Build configurations relying on removed CMake variables
- Custom SetVector iteration patterns

## 🧪 Testing
- [ ] Verify compilation with new LLVM version
- [ ] Run existing test suite
- [ ] Check for any runtime regressions

## 📋 Migration Guide
If you encounter build issues after this upgrade, search for the following patterns in your code:
- `mlirExecutionEngineCreate`
- `addLocalFloorDiv`
- `NumNonEmpty`
- `CXX_COMPILER_SUPPORTS_STDLIB_CHRONO`
- `LLVM_ENABLE_LIBCXX`

---
*This is an automated LLVM upgrade. Please review carefully and test thoroughly before merging.*