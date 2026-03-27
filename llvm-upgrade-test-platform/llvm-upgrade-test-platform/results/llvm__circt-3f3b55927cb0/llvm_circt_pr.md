# [LLVM Upgrade] Major upgrade from 681ecae9133b to 4913aee483b6

This PR upgrades LLVM to commit `4913aee483b6` from `681ecae9133b`, incorporating several breaking changes that require code adaptations.

## 🔄 Breaking Changes Summary

### MLIR Changes
- **IntegerRelation API**: `addLocalFloorDiv()` now returns the column position as `unsigned` instead of `void`
- **IntegerRelation printing**: Added stream operator support - use `os << rel` instead of `rel.print(os)`
- **ViewLikeOpInterface**: Enhanced to check if result matches view destination before collecting underlying address values
- **PredecessorState**: Print format changed from multiline to single line output

### LLVM Core Changes
- **APFloat API**: Removed `getExactInverse`, `convertFromSignExtendedInteger`, and `convertFromZeroExtendedInteger` methods from public API

### Build System Changes
- **CMake**: Added policy CMP0182 for AIX shared library archives support
- **CMake**: Fixed string comparison syntax for system names

## 🔍 Impact Assessment

This is a **major upgrade** with multiple breaking API changes. The following areas may be affected:
- Code using `IntegerRelation::addLocalFloorDiv()` - now need to handle return value
- Code printing `IntegerRelation` objects - can now use stream operators
- Code using removed `APFloat` methods - will need alternative implementations
- ViewLike operations - enhanced validation may affect existing patterns

## ✅ Verification

- [ ] All CIRCT tests pass
- [ ] No compilation errors from API changes
- [ ] Functionality preserved across the upgrade

## 📋 Files Modified
- `llvm` (submodule update)

---
**Upgrade Type:** Major  
**LLVM Commit Range:** `681ecae9133b` → `4913aee483b6`