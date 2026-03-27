# Major LLVM Upgrade: 03f616eb3acf → 1506ba95d7c3

This PR upgrades torch-mlir to the latest LLVM upstream commit, incorporating several breaking changes and enhancements from the LLVM/MLIR ecosystem.

## 🔄 Upgrade Details
- **From:** `03f616eb3acf`
- **To:** `1506ba95d7c3`
- **Type:** Major upgrade with breaking changes

## 🚨 Breaking Changes

### MLIR Interface-based LLVM Conversions
- **Added:** New `ConvertOpInterfaceToLLVMPattern<InterfaceType>` template class
- **Replaced:** Manual interface casting in `ConvertToLLVMPattern`
- **Impact:** Simplifies interface-based LLVM conversion patterns

### IRNumbering API Changes
- **Changed:** `attrs.insert({attr, nullptr})` → `attrs.try_emplace(attr)`
- **Changed:** Similar updates for types insertion
- **Impact:** More efficient attribute and type numbering operations

### GatherToLDSOp Bug Fix
- **Fixed:** Incorrect memref type extraction using `getSrc().getType()`
- **Now:** Correctly uses `getDst().getType()` for destination memref
- **Impact:** Fixes type extraction bug in GPU dialect operations

### Windows Build Changes
- **Removed:** `PURE_WINDOWS` macro
- **Replaced with:** Direct `WIN32` checks
- **Impact:** Simplified Windows-specific conditional compilation

## ✨ Enhancements

### Range-based Set Operations
- **Added:** `llvm::includes(Range1, Range2)` wrapper functions
- **Benefit:** More ergonomic range-based set inclusion checks
- **Replaces:** Verbose `std::includes(begin1, end1, begin2, end2)` calls

## 📁 Modified Files
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule update
- `test/CMakeLists.txt` - Test build configuration updates

## 🔍 Migration Guide
If you have downstream code that may be affected:

1. **Interface Conversions:** Update any custom LLVM conversion patterns using interfaces
2. **IRNumbering:** Replace `insert` calls with `try_emplace` for attributes/types
3. **GatherToLDSOp:** Verify any code using this operation's type extraction
4. **Windows Builds:** Replace `PURE_WINDOWS` with `WIN32` in conditional compilation
5. **Set Operations:** Consider migrating to new `llvm::includes` for cleaner code

## ✅ Testing
- All existing tests updated to work with new LLVM version
- Build system compatibility verified across platforms