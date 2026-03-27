# Upgrade LLVM to e76780b9da76

## Summary
Major LLVM upgrade with significant breaking changes to the MLIR Mesh/Shard dialect API.

## Breaking Changes

This upgrade includes comprehensive renaming of the MLIR Mesh dialect to the Shard dialect. All code using mesh-related APIs must be updated accordingly:

### Namespace & Core Types
- `mlir::mesh::*` → `mlir::shard::*`
- `MeshOp` → `GridOp`
- `MeshAxis` → `GridAxis`
- `MeshAxesAttr` → `GridAxesAttr`
- `MeshSharding` → `Sharding`

### Interface Methods
- `getMeshSharding()` → `getSharding()` (ShardingInterface)

### Utility Functions
- `spmdizeFullyReplicatedOperation()` → `partitionFullyReplicatedOperation()`
- `spmdizeTriviallyShardableOperation()` → `partitionTriviallyShardableOperation()`
- `spmdize()` → `partition()` (ShardingInterfaceImpl)

## Migration Guide

Search and replace the following patterns in your codebase:
- `mesh::` → `shard::`
- `MeshOp` → `GridOp`
- `MeshAxis` → `GridAxis`
- `MeshAxesAttr` → `GridAxesAttr`
- `MeshSharding` → `Sharding`
- `getMeshSharding` → `getSharding`
- `spmdize` → `partition`

## Files Modified
- `llvm` (submodule)