# Upgrade LLVM to f767f231e8ba

## Summary
This is a major LLVM upgrade from `3c53adec68b3` to `f767f231e8ba` that includes several breaking changes in LLVM ADT (Abstract Data Type) utilities.

## Breaking Changes

### APFloatBase Semantic Accessors
- **Change:** Semantic accessors converted from functions to static const members
- **Migration:** Replace function calls like `APFloatBase::IEEEhalf()` with static members like `APFloatBase::semIEEEhalf`
- **Affected APIs:** `IEEEhalf()`, `BFloat()`, `IEEEsingle()`, `IEEEdouble()`, `IEEEquad()`, `PPCDoubleDouble()`, `Float8E5M2()`, `Float8E4M3()`, `x87DoubleExtended()`, `Bogus()`

### BitVector Iterator
- **Change:** Iterator changed from forward to bidirectional with `value_type` change
- **Migration:** Update code expecting `int` value_type to handle `unsigned`

### Bitfields Implementation
- **Change:** Simplified implementation with removal of `Compressor` template
- **Migration:** Replace `BitPatterns` and `Compressor` usage with direct bit manipulation using `LowMask`

### BitmaskEnum
- **Change:** Now uses `llvm::bit_width_constexpr` instead of custom `bitWidth()`
- **Migration:** Replace `BitmaskEnumDetail::bitWidth()` calls with `llvm::bit_width_constexpr()`

### Bitset Constructor
- **Change:** Constructor signature updated
- **Migration:** Update `Bitset` instantiation to use `std::array<uint64_t, (NumBits + 63) / 64>` instead of generic `StorageType`

### DenseMap API Changes
- **Change:** Added `shrink_and_clear()` method and `planShrinkAndClear()` function
- **Migration:** Update derived class implementations; `planShrinkAndClear()` now returns `pair<bool, unsigned>`
- **Change:** `copyFrom()` signature now accepts `DerivedT` only
- **Migration:** Update `copyFrom()` calls to pass derived type directly

## Files Modified
- `lib/Conversion/ImportVerilog/Expressions.cpp`
- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm` (submodule)

## Testing
Please verify that all affected code paths compile and function correctly with the new LLVM APIs.