# Upgrade LLVM to 125948a058dc

## Summary
This PR upgrades LLVM from `8f264586d752` to `125948a058dc` to incorporate several breaking changes in the MLIR framework, particularly around control flow analysis and affine dialect passes.

## Changes Required

### 1. **RegionBranchOpInterface API Updates**
The `RegionBranchOpInterface` has been refactored to separate successor region handling from operand handling:
- `getSuccessorRegions()` signature has changed
- New methods added: `getSuccessorOperands()` and `getSuccessorOperandInputMapping()`
- `RegionBranchPoint` usage updated accordingly

**Files affected:** `stablehlo/transforms/StablehloRefineShapes.cpp`

### 2. **DataFlow Analysis Framework Changes**
The `ProgramPoint` class now tracks additional context:
- Constructor updated to initialize `block`, `point`, and `op` fields
- New accessors: `getBlock()` and `getOperation()`

### 3. **SparseAnalysis Virtual Method Addition**
New pure virtual method `visitNonControlFlowArguments()` added to `SparseAnalysis`:
```cpp
virtual void visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments) = 0
```

### 4. **LivenessAnalysis Implementation**
`LivenessAnalysis` now implements the new `visitNonControlFlowArguments()` method.

### 5. **Affine Dialect Pass Reorganization**
`FoldMemRefAliasOps` functionality moved to a separate pass with new pattern population function:
- `populateAffineFoldMemRefAliasOpPatterns(RewritePatternSet &patterns)`

### 6. **MemRef Utility Function Signature Changes**
MemRef utility functions now return `void` instead of `LogicalResult`.

## Files Modified
- `build_tools/llvm_version.txt` - Version bump
- `stablehlo/integrations/python/CMakeLists.txt` - Build configuration updates
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir` - Test updates
- `stablehlo/transforms/StablehloRefineShapes.cpp` - API migration

## Testing
All existing tests have been updated to work with the new LLVM APIs. Please verify that all StableHLO transformations and analyses continue to function correctly.