# Upgrade LLVM to ace1c838ca91

## Summary
Major LLVM upgrade from `945ce1aa3d29` to `ace1c838ca91` with several breaking API changes across core LLVM utilities.

## Changes

### Breaking API Changes
- **LLVM_ABI_FRIEND macro removed**: Replace all uses of `LLVM_ABI_FRIEND` with `LLVM_ABI`
- **ArrayRef constructors refactored**: Constructor taking `SmallVectorTemplateCommon<U *, DummyT>` now uses SFINAE constraints with `decltype`
- **MutableArrayRef nullopt support**: New `MutableArrayRef(std::nullopt_t)` constructor added for null initialization
- **ArrayRef comparison operators**: New comparison operators (`operator<`, `operator>`, `operator<=`, `operator>=`) added for `ArrayRef<T>`
- **DenseMapInfo for std::optional**: New specialization `DenseMapInfo<std::optional<T>>` added
- **DynamicAPInt APInt constructor**: New explicit constructor `DynamicAPInt(const APInt &Val)` added
- **STLExtras fill function**: New template function `fill(R &&Range, T &&Value)` added
- **type_identity utility**: New `type_identity` struct added to STLForwardCompat
- **RuntimeLibcalls refactored**: Migration from `.def` macro-based format to `.td`/`.inc` format

## Files Modified
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm` (submodule)

## Migration Notes
Review the modified files for any usage of deprecated APIs listed above. Particular attention should be paid to:
- Any custom `LLVM_ABI_FRIEND` usage
- Direct instantiation of `ArrayRef` or `MutableArrayRef` with pointer vectors
- Code relying on the absence of `ArrayRef` comparison operators