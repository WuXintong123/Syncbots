# LLVM Upgrade: 41f65666f637 → 7bfdaa51f155

## Summary
Major LLVM upgrade with multiple breaking API changes across core data structures and utilities.

## Changes Required

This upgrade includes several breaking changes to LLVM APIs that required updates to torch-mlir:

### Key API Migrations

1. **Typedef to Using Aliases** - ADT headers converted from `typedef` to `using` declarations
   - Example: `typedef int32_t ExponentType` → `using ExponentType = int32_t`

2. **DenseMap Refactoring** - New initialization and swap patterns
   - `DenseMap::init()` and `DenseMap::grow()` replaced with constructor taking `ExactBucketCount`
   - `DenseMap::swap()` refactored to `DenseMap::swapImpl()` and `DenseMap::moveFrom()`

3. **StringSet Implementation** - Changed underlying value type
   - `StringMap<std::nullopt_t>` → `StringMap<EmptyStringSetTag>`

4. **DebugCounter API** - Shifted from ID-based to pointer-based approach
   - `registerCounter(StringRef, StringRef)` → `registerCounter(CounterInfo*)`
   - `shouldExecute(unsigned)` → `shouldExecute(CounterInfo&)`

5. **LEB128 Encoding** - Simplified conditional logic for better readability

6. **APFloat::getExactInverse** - Added LLVM_ABI annotation for ABI stability

7. **DIBasicType** - Refactored with new DataSizeInBits parameter

## Modified Files

- `CMakeLists.txt` - Build configuration updates
- `lib/Conversion/Utils/Utils.cpp` - Utility function updates
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp` - Backend conversion pass updates
- `test/CMakeLists.txt` - Test configuration updates
- `test/Conversion/TorchToLinalg/spectral.mlir` - Test case updates

## Testing

All existing tests have been updated to work with the new LLVM APIs. Please verify that all test suites pass before merging.