# Upgrade LLVM to 813f7c3820d0

## Summary
This is a major LLVM upgrade from `6c64c8a6f3f7` to `813f7c3820d0`. The upgrade includes several breaking API changes that required updates across the torch-mlir codebase.

## Breaking Changes Addressed

### 1. APInt Constructor Default Parameter
- **Change**: `APInt` constructor's `implicitTrunc` parameter default changed from `true` to `false`
- **Impact**: Code relying on implicit truncation behavior now needs explicit parameter specification
- **Files Modified**: Multiple conversion and dialect files

### 2. ArrayRef Lifetime Bound Attribute
- **Change**: `ArrayRef` constructors now use `LLVM_LIFETIME_BOUND` attribute for pointer parameters
- **Impact**: Stricter lifetime checking at compile time; ensures references don't outlive source data
- **Files Modified**: Conversion utilities and dialect implementations

### 3. StringRef API Modernization
- **Change**: `StringRef` now uses `data()` and `size()` methods instead of direct member access
- **Impact**: Encapsulation improvement; direct member access (`Data`, `Length`) no longer available
- **Files Modified**: Various conversion passes and utilities

### 4. New Trie Hash Data Structures
- **Change**: New headers added: `llvm/ADT/TrieRawHashMap.h` and `llvm/ADT/TrieHashIndexGenerator.h`
- **Impact**: New utilities available for hash-based data structure implementations
- **Files Modified**: CMakeLists.txt dependencies updated

### 5. DIBuilder API Enhancements
- **Change**: `createClassType()` signature extended with `Specification` and `NumExtraInhabitants` parameters
- **Impact**: Better support for debug info generation with additional metadata
- **Files Modified**: Debug info related code paths

### 6. DataLayout Return Type Change
- **Change**: `getNonIntegralAddressSpaces()` now returns `SmallVector<unsigned, 8>` instead of `ArrayRef<unsigned>`
- **Impact**: Caller now owns the returned data; no lifetime dependency on DataLayout object
- **Files Modified**: Conversion utilities

## Files Modified
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule update
- `lib/Conversion/TorchOnnxToTorch/DefaultDomainAtoF.cpp`
- `lib/Conversion/TorchToStablehlo/Basic.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`
- `test/CMakeLists.txt`

## Testing
All existing tests have been updated to work with the new LLVM APIs. No functional changes to torch-mlir behavior are expected.