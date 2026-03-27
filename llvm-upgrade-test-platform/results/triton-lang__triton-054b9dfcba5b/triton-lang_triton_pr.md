# Upgrade LLVM to 2eb709b95d8f

## Summary
This PR upgrades LLVM from `0729a74e66ae` to `2eb709b95d8f`, incorporating several breaking changes to MLIR interfaces and APIs.

## Breaking Changes

### RegionBranchOpInterface Refactoring
- **RegionSuccessor constructor**: Inputs are no longer passed directly to the constructor
  - Old: `RegionSuccessor(Region *region, Block::BlockArgListType regionInputs)`
  - New: `RegionSuccessor(Region *region)`
- **New required methods**: Implementations must now provide explicit `getSuccessorOperands()` and `getSuccessorInputOperandMapping()` methods instead of `getEntrySuccessorOperands()`

### Control Flow Verification
- Renamed `verifyTypesAlongControlFlowEdges` to `verifyRegionBranchOpInterface`

### Affine Dialect Reorganization
- Affine passes moved from `mlir/Dialect/Affine/Passes.h.inc` to `mlir/Dialect/Affine/Transforms/Passes.h.inc`

### Arithmetic Conversion Passes
- `ArithToAPFloat` pass renamed to `ArithAndMathToAPFloat`
- New `MathToAPFloat` conversion pass header added
- Updated include paths accordingly

### Linalg Improvements
- Conv decomposition patterns now work with generic `LinalgOp` interface instead of Conv2D-specific implementations

## Modified Files
- LLVM hash updated in `cmake/llvm-hash.txt`
- TritonGPU dialect and operations updated for new MLIR interfaces
- Analysis and transformation passes adapted to new APIs
- Test files and third-party AMD/NVIDIA implementations updated

## Migration Notes
Projects using RegionBranchOpInterface or the renamed passes will need to update their implementations accordingly.