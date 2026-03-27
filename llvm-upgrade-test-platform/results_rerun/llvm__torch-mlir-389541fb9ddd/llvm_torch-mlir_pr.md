# Upgrade LLVM to d78ff5f6a9c1

## Summary

This is a **major LLVM upgrade** from commit 8404b29b4151 to d78ff5f6a9c1. The upgrade includes several breaking API changes that require updates to torch-mlir code.

## Breaking Changes

### 1. PatternMatch API - `match()` methods now const-qualified
- **Impact**: All `PatternMatch::match()` method implementations must be marked `const`
- **Migration**: Add `const` qualifier to match method signatures

### 2. APInt Return Types - `abds()`/`abdu()` no longer return const
- **Impact**: Return type changed from `const APInt` to `APInt`
- **Migration**: Update any code relying on const return semantics

### 3. DenseMap New Methods
- **Impact**: New utility methods added: `keys()`, `values()`, `lookup_or()`, `emplace_or_assign()`
- **Migration**: Optional - enables cleaner code patterns going forward

### 4. IntrinsicInst Class Hierarchy Refactored
- **Impact**: `AtomicMemIntrinsic` and related classes removed
  - `AtomicMemSetInst`
  - `AtomicMemTransferInst`
  - `AtomicMemCpyInst`
  - `AtomicMemMoveInst`
  - `MemSetPatternIntrinsic`
- **Migration**: Use refactored `MemIntrinsic` and `MemSetPatternInst` with `isAtomic()` method

### 5. InlineAsm New Accessors
- **Impact**: Public accessors added for inline assembly details
- **New API**: `StringRef getAsmString() const`, `StringRef getConstraintString() const`
- **Migration**: Update any custom inline assembly handling code

### 6. DebugLoc New Method
- **Impact**: New `isSameSourceLocation()` method for debug location comparison
- **New API**: `bool isSameSourceLocation(const DebugLoc &Other) const`

## Files Modified
- `CMakeLists.txt` - LLVM version constraints
- `externals/llvm-project` - LLVM submodule update
- `test/CMakeLists.txt` - Test configuration updates

## Testing
All existing tests should be re-validated against the new LLVM APIs, particularly those involving:
- Pattern matching operations
- Integer arithmetic operations
- Memory intrinsics
- Inline assembly handling
- Debug information