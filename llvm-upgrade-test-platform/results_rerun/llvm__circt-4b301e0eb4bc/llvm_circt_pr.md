# Upgrade LLVM to c2ddaaa4255c

## Summary
This is a **major upgrade** of LLVM from `e700f157026b` to `c2ddaaa4255c` that includes several breaking API changes across core data structures and utilities.

## Breaking Changes

### DenseMap API Refactoring
- **`moveFromOldBuckets` → `moveFrom`**: The method for moving data from old buckets has been renamed and refactored
- **`grow()` signature change**: Parameter renamed from `AtLeast` to `MinNumBuckets` for clarity
  - Update calls: `.grow(N)` remains syntactically valid but semantics may differ
- **Constructor signature change**: Direct bucket count initialization now requires `ExactBucketCount` tag
  - Old: `DenseMap(unsigned NumBuckets)`
  - New: `DenseMap(unsigned NumBuckets, typename BaseT::ExactBucketCount)`

### SmallDenseMap
- **`swap()` → `swapImpl()`**: The public swap method has been renamed to indicate it's an implementation detail

### APFloat
- **`getExactInverse()` marked with `LLVM_ABI`**: ABI visibility attribute added to this method

### BasicBlock
- **`validateInstrOrdering()` marked with `LLVM_ABI_FOR_TEST`**: Test-specific ABI attribute added

### DebugInfo API
- **`processVariable()` parameter**: Changed from `DILocalVariable*` to `const DILocalVariable*`
- **`processImportedEntity()` parameter**: Changed from `DIImportedEntity*` to `const DIImportedEntity*`

### PatternMatch
- Enhanced `m_Instruction`, `m_UnOp`, and `m_BinOp` matchers with const support

## Migration Guide
Search for the following patterns and update accordingly:
- `moveFromOldBuckets` → `moveFrom`
- `.grow(` calls (verify parameter semantics)
- `DenseMap(` constructor calls (add `ExactBucketCount` tag if needed)
- `SmallDenseMap::swap` → `SmallDenseMap::swapImpl`
- `processVariable` and `processImportedEntity` calls (ensure const-correctness)