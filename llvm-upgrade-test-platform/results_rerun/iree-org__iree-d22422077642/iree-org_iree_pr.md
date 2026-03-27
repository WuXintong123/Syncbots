# Upgrade LLVM to 6a722c20b272

## Summary
This PR upgrades LLVM from `6e64ba12086d` to `6a722c20b272`, a minor version update that includes several breaking changes to MLIR's analysis and dominance infrastructure.

## Changes
- Updated `third_party/llvm-project` to latest commit
- Updated `third_party/pybind11/` dependency
- Adapted test files to API changes in MLIR DataFlow analysis and DominanceInfo

## Breaking Changes

### DataFlow Analysis Framework
The DataFlow analysis state storage has been refactored from a flat `DenseMap<std::pair<LatticeAnchor, TypeID>, ...>` to a nested structure `DenseMap<LatticeAnchor, DenseMap<TypeID, ...>>`. The `DenseMapInfo` specialization for `LatticeAnchor` has been removed in favor of using `DenseMapInfo<LatticeAnchor::ParentTy>` directly.

**Impact:** Code using `analysisStates`, `LatticeAnchor`, or `AnalysisState` may require updates.

### DominanceInfo API Refactoring
The dominance query methods have been refactored to use `Block::iterator` for fine-grained operation-level dominance queries:

- `properlyDominatesImpl()` now takes `Block::iterator` parameters instead of raw `Operation*`
- `properlyDominates()` and `dominates()` now support iterator-based queries for more precise control flow analysis
- `properlyPostDominates()` and related post-dominance methods updated similarly

**Impact:** Code calling dominance query methods with `Operation*` or `Block*` parameters may need to be updated to use iterator-based variants.

## Files Modified
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/nvvm_extract_address_computation.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/pipeline_matvec.mlir`

## Testing
Existing tests have been updated to work with the new APIs. Please verify dominance-related analyses and dataflow passes function correctly.