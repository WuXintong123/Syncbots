# Upgrade LLVM to 741fef3a4453

## Summary
This PR upgrades LLVM from commit `2d287f51eff2` to `741fef3a4453`, incorporating several breaking API changes in LLVM's utility classes and intrinsic instruction hierarchy.

## Changes
- Updated LLVM version reference in `build_tools/llvm_version.txt`
- Adapted `StablehloAggressiveSimplification.cpp` to accommodate LLVM API changes

## Breaking Changes in LLVM

### APInt API Changes
- `abds()` and `abdu()` functions now return by value instead of const reference

### DenseMap Enhancements
- Added new utility methods: `keys()`, `values()`, `lookup_or()`, and `emplace_or_assign()`

### MapVector Updates
- Added `getArrayRef() const` method for direct array access

### DebugLoc Improvements
- Added `isSameSourceLocation()` method for source location comparison

### InstVisitor Changes
- Removed `visitMemSetInlineInst()` and `visitMemCpyInlineInst()` visitor methods

### IntrinsicInst Class Hierarchy Refactoring
- **Removed classes:** `AtomicMemIntrinsic`, `AtomicMemSetInst`, `AtomicMemTransferInst`, `AtomicMemCpyInst`, `AtomicMemMoveInst`, `MemSetInlineInst`, `MemCpyInlineInst`, `MemSetPatternIntrinsic`
- **Renamed:** `MemSetPatternIntrinsic` → `MemSetPatternInst`
- **Added methods:** `isForceInlined()` and `isAtomic()` to `MemIntrinsic` class

## Migration Notes
Code using the removed intrinsic classes or visitor methods will need to be updated to use the new `MemIntrinsic` API with the added `isForceInlined()` and `isAtomic()` methods for conditional logic.