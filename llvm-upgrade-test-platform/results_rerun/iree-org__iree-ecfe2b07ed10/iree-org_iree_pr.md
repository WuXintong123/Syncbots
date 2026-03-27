# Upgrade LLVM to 3e223e3a202c

## Summary
Minor LLVM upgrade with several breaking changes to MLIR dialects, particularly affecting TOSA operations and type definitions.

## Changes
- **LLVM**: cd2ed4afc6a7 → 3e223e3a202c
- **Type**: Minor upgrade

## Breaking Changes

### DLTI Dialect
- `dlti::query()` interface now accepts `ArrayRef<StringRef>` keys instead of `ArrayRef<DataLayoutEntryKey>`
- Update any code calling `query()` to use string references

### Mesh Dialect
- `getMesh()` now returns empty string instead of asserting when mesh is null
- Safer null handling for mesh operations
- `ShardingInterface` constructor syntax updated

### OpenACC Dialect
- Builders refactored to use `PointerLikeType` casting
- Update OpenACC operation builders to use new casting pattern

### TOSA Dialect (Primary Impact)
- **Type Changes**:
  - `Tosa_ZeroPointTensor` replaced with `Tosa_ScalarTensor`
  - `pad_const` parameter changed from `ScalarTensor` to `Rank0Tensor`
  
- **Parameter Changes**:
  - `shift` parameter changed from optional rank-1 tensor to required parameter
  
- **Affected Files**:
  - TOSA test files updated
  - Custom dispatch MLP plugin updated
  - E2E regression and operator tests updated

## Migration Guide
1. Update TOSA operation definitions to use `Tosa_ScalarTensor` instead of `Tosa_ZeroPointTensor`
2. Review and update `shift` parameter handling in TOSA operations
3. Update `pad_const` tensor rank expectations
4. Update any DLTI query calls to use `StringRef` keys
5. Handle potential null mesh cases gracefully

## Files Modified
- TOSA test and sample files
- LLVM project submodule
- pybind11 submodule