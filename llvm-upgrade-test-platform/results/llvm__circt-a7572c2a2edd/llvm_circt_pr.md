# Upgrade LLVM to 4425b513f3f6

## Summary
This is a major LLVM upgrade from `c6c2e21028ca` to `4425b513f3f6` that introduces several breaking API changes, primarily focused on adding `LLVM_ABI` annotations to public methods for better ABI stability and adding new utility methods to container classes.

## Breaking Changes

### 1. APFloat and APInt ABI Annotations
Public methods in `APFloat`, `APInt`, `APFixedPoint`, and `APSInt` now require `LLVM_ABI` annotations. This includes:
- Print methods
- Constructors and conversion methods
- Arithmetic operations (udiv, sdiv, urem, srem)

**Migration:** Add `LLVM_ABI` annotations to any custom implementations or overrides of these methods.

### 2. IEEEFloat and DoubleAPFloat ABI Annotations
Constructors and conversion methods in `IEEEFloat` and `DoubleAPFloat` now require `LLVM_ABI` annotations, including `convertToDouble()` and `convertToFloat()`.

**Migration:** Update any code that directly uses these constructors or conversion methods.

### 3. ADT Container Classes ABI Annotations
Container classes including `FoldingSetBase`, `SmallPtrSetImplBase`, and `StringMapImpl` now require `LLVM_ABI` annotations on public methods.

**Migration:** Review any custom container implementations or specializations.

### 4. DenseMap New Utility Methods
`DenseMap` now provides new convenience methods:
- `keys()` - iterate over keys
- `values()` - iterate over values
- `lookup_or()` - lookup with default value
- `emplace_or_assign()` - insert or update in one operation

**Migration:** No changes required; these are additive improvements that can be adopted incrementally.

### 5. SmallVector DenseMapInfo Specialization
`SmallVector` now has a `DenseMapInfo` specialization, allowing `SmallVector` to be used as a key in `DenseMap`.

**Migration:** No changes required; this enables new use cases.

### 6. PatternMatch const-qualification
Pattern matching methods in `PatternMatch.h` are now `const`-qualified.

**Migration:** Update any custom pattern matchers to add `const` qualification to `match()` methods.

## Files Modified
- `llvm` (submodule)

## Testing
Please verify that:
- All existing pattern matching code compiles with const-qualified match methods
- Container operations work correctly with new DenseMap utility methods
- ABI annotations don't affect functionality in your use cases