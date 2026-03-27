# LLVM Upgrade: ebf5d9ef7de2 → a992f29451b9

This PR upgrades LLVM from commit `ebf5d9ef7de2` to `a992f29451b9`, bringing several important improvements and breaking changes to MLIR and LLVM core components.

## 🔧 Breaking Changes

### MLIR IntegerRelation API Updates
- **Unified constraint indexing**: New `atConstraint64()` and `atConstraint()` methods replace manual indexing into inequalities and equalities
- **Simplified constraint removal**: New `removeConstraint(unsigned pos)` method consolidates `removeEquality` and `removeInequality` calls
- **SetVector template changes**: Added `const_arg_type` using `const_pointer_or_const_ref` pattern

### Migration Required
Code using the old IntegerRelation APIs will need updates:
- Replace direct inequality/equality indexing with unified constraint methods
- Update constraint removal calls to use the new consolidated API
- Review SetVector usage for const_arg_type compatibility

## ✨ Enhancements

### LLVM Core Improvements
- **MapVector convenience methods**: Added `keys()` and `values()` methods returning ranges for easier iteration
- **Cross-compilation fixes**: Improved `LLVM_TABLEGEN_FLAGS` handling with proper string replacement and semicolon escaping

### MLIR Optimizations
- **Barvinok solver**: Optimized Gaussian elimination with restructured conditional logic
- **IntegerRelation performance**: Added constraint pruning optimization that skips orthogonal constraints during bound computation

## 📁 Files Modified
- `cmake/llvm-hash.txt` - Updated LLVM commit hash
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp` - Adapted to new MLIR APIs

## 🔍 Testing
Please verify that existing Triton GPU layout conversions continue to work correctly with the updated MLIR constraint handling APIs.

---
**Impact**: Medium - Contains breaking changes that may require code updates
**Review Focus**: MLIR IntegerRelation usage and constraint handling logic