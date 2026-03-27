# [LLVM Upgrade] Major upgrade from c2ddaaa4255c to b32e067e9700

## Overview
This PR upgrades CIRCT to the latest LLVM upstream commit `b32e067e9700`, bringing several new MLIR C API functions, LLVM core improvements, and important bug fixes.

## Key Changes

### 🆕 New MLIR C API Functions
- **`mlirBlockArgumentSetLocation`** - Enables setting locations on block arguments
- **`mlirLLVMPointerTypeGetTypeID`** - Provides type ID access for LLVM pointer types
- **`mlirLLVMStructTypeGetTypeID`** - Provides type ID access for LLVM struct types

### 🔧 LLVM Core Enhancements
- **Carry-less multiply operations** added to APInt (`clmul`, `clmulr`, `clmulh`)
- **Bounds-checked access** via new `DenseMap::at()` method
- **CMake cross-compilation fix** for `LLVM_TABLEGEN_FLAGS` handling

### 🐛 Bug Fixes
- **IntegerRelation** gains `removeConstraint()` method for better constraint management
- **Barvinok solver** diagonal element handling logic corrected

## Impact Assessment
This is a **major upgrade** that introduces new API surface area and fixes critical bugs. The changes are primarily additive, but downstream code using the affected components should be reviewed for compatibility.

## Testing
- [ ] All CIRCT tests pass with new LLVM version
- [ ] Integration tests verify new C API functions work correctly
- [ ] Cross-compilation builds tested with CMake fixes

## Files Modified
- `llvm` (submodule update)

---
**Upgrade Type:** Major  
**LLVM Commit Range:** c2ddaaa4255c → b32e067e9700