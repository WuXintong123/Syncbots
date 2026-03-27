# [LLVM Upgrade] Major update from f767f231e8ba to 8041c1154801

## Overview
This PR upgrades LLVM to commit `8041c1154801`, bringing several breaking changes and new features that require code adaptations in CIRCT.

## Breaking Changes

### 🔧 MLIR RegionBranchOpInterface API Change
- **Component**: MLIR
- **Change**: `visitRegionBranchControlFlowTransfer` parameter type updated
- **Impact**: Third parameter changed from `RegionBranchPoint` to `RegionSuccessor`
- **Migration**: Update all implementations of this interface method to use the new parameter type

**Before:**
```cpp
visitRegionBranchControlFlowTransfer(RegionBranchOpInterface, RegionBranchPoint, RegionBranchPoint, const AbstractDenseLattice&, AbstractDenseLattice*)
```

**After:**
```cpp
visitRegionBranchControlFlowTransfer(RegionBranchOpInterface, RegionBranchPoint, RegionSuccessor, const AbstractDenseLattice&, AbstractDenseLattice*)
```

### 🔧 ArrayRef Constructor Deprecation
- **Component**: LLVM Core
- **Change**: `ArrayRef(std::nullopt_t)` constructor deprecated
- **Impact**: Code using `ArrayRef(std::nullopt)` will need updates
- **Migration**: Replace with empty initialization `ArrayRef<T>()` or `{}`

### 🔧 DirectedGraph DGNode API Removal
- **Component**: LLVM Core
- **Change**: Copy constructor and assignment operators removed from `DGNode`
- **Impact**: Code relying on DGNode copying will break
- **Migration**: Use default copy semantics or explicit member initialization

## New Features

### ✨ Unit Test Linking Optimization
- **Component**: LLVM Build System
- **Addition**: New `set_unittest_link_flags()` function for LTO optimization
- **Benefit**: Improved unit test linking performance with LTO builds

## Files Modified
- `llvm` (submodule update)

## Testing
- [ ] All existing tests pass with the new LLVM version
- [ ] CIRCT-specific functionality remains intact
- [ ] Build system changes don't break CI

## Migration Notes
This is a **major upgrade** that includes breaking changes. Downstream users should:
1. Update any custom MLIR passes using `RegionBranchOpInterface`
2. Replace deprecated `ArrayRef(std::nullopt)` usage
3. Review any `DirectedGraph` usage for copy operations
4. Consider adopting the new `set_unittest_link_flags` for better build performance