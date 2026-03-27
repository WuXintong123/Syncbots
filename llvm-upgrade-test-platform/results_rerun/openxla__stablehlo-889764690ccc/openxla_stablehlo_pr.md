# Upgrade LLVM to 741fef3a4453

## Summary
This PR upgrades LLVM from commit `2d287f51eff2` to `741fef3a4453`. This upgrade includes several breaking API changes that may require updates to StableHLO code.

## Breaking Changes

### APInt API Changes
- **APInt absolute difference functions** now return by value instead of const reference
  - `const APInt abds(const APInt &A, const APInt &B)` → `APInt abds(const APInt &A, const APInt &B)`
  - Affects: `abds`, `abdu` functions

### DenseMap Enhancements
- New utility methods added: `keys()`, `values()`, `lookup_or()`, `emplace_or_assign()`
- These are additions and should not break existing code

### MapVector Updates
- New `getArrayRef() const` method added for convenient array reference access

### DebugLoc Improvements
- New `isSameSourceLocation(const DebugLoc &Other) const` method for source location comparison

### InstVisitor Changes
- **Removed methods**: `visitMemSetInlineInst()` and `visitMemCpyInlineInst()`
- Custom InstVisitor implementations will need to be updated

### IntrinsicInst Class Hierarchy Refactoring
- **Removed classes**: `AtomicMemIntrinsic`, `AtomicMemSetInst`, `AtomicMemTransferInst`, `AtomicMemCpyInst`, `AtomicMemMoveInst`, `MemSetInlineInst`, `MemCpyInlineInst`, `MemSetPatternIntrinsic`
- **Renamed**: `MemSetPatternIntrinsic` → `MemSetPatternInst`
- **New methods**: `isForceInlined()` and `isAtomic()` added to `MemIntrinsic`
- Code using the removed classes will require significant refactoring

## Files Changed
- `build_tools/llvm_version.txt`

## Action Items
- [ ] Search codebase for uses of removed/changed APIs
- [ ] Update any custom InstVisitor implementations
- [ ] Refactor code using removed IntrinsicInst subclasses
- [ ] Test compatibility with new LLVM version