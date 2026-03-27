# LLVM Upgrade: 6e64ba12086d → 6a722c20b272

## Summary
This PR upgrades LLVM/MLIR to include significant refactoring of the DataFlow analysis framework and DominanceInfo APIs. These are breaking changes that require updates to code using these components.

## Changes

### MLIR DataFlow Analysis Framework Refactoring
- **Breaking Change**: The internal state storage of the DataFlow analysis framework has been refactored from a flat `DenseMap<std::pair<LatticeAnchor, TypeID>, ...>` to a nested structure `DenseMap<LatticeAnchor, DenseMap<TypeID, ...>>` for improved organization and performance.
- **Impact**: Code directly accessing `analysisStates` or working with `LatticeAnchor` and `AnalysisState` may require updates.

### DominanceInfo API Enhancements
- **Breaking Change**: The `DominanceInfo` class has been refactored with new overloads that accept `Block::iterator` parameters, enabling more precise dominance queries at the instruction level.
  - `properlyDominatesImpl()` now uses `Block::iterator` for operation-level comparisons
  - `properlyDominates()` and `dominates()` now have iterator-based variants
- **Impact**: Existing code using these methods should continue to work, but new iterator-based APIs are available for more granular control.

### DenseMapInfo Specialization Removal
- **Breaking Change**: The explicit `DenseMapInfo<mlir::LatticeAnchor>` specialization has been removed; `DenseMapInfo<LatticeAnchor::ParentTy>` is now used directly.
- **Impact**: Code relying on the specialized DenseMapInfo may need adjustment.

## Files Modified
- Test files updated for NVVM and SPIRV pipelines
- `third_party/llvm-project` submodule upgraded
- `third_party/pybind11/` updated as dependency

## Migration Notes
- Review any code using `DominanceInfo::dominates()`, `properlyDominates()`, or `properlyDominatesImpl()` 
- Update DataFlow analysis code accessing `analysisStates` directly
- Check for any custom `DenseMapInfo` specializations for `LatticeAnchor`