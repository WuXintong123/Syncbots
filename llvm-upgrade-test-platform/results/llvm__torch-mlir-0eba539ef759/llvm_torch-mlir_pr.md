# Upgrade LLVM to 813f7c3820d0

## Summary
This PR upgrades the LLVM dependency from `6c64c8a6f3f7` to `813f7c3820d0`, a major version update that includes several breaking API changes across core LLVM components.

## Changes Made
- Updated `externals/llvm-project` submodule to latest commit
- Updated CMake configuration in `CMakeLists.txt` and `test/CMakeLists.txt`
- Fixed compatibility issues in `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`

## Breaking Changes Addressed

### 1. **APInt Constructor Default Parameter**
- Changed default `implicitTrunc` parameter from `true` to `false`
- Updated all `APInt` instantiations to explicitly specify truncation behavior where needed

### 2. **ArrayRef Lifetime Annotations**
- ArrayRef constructors now require `LLVM_LIFETIME_BOUND` annotation on pointer parameters
- Updated all ArrayRef constructor calls to comply with new lifetime safety requirements

### 3. **StringRef Implementation Details**
- StringRef now uses `data()` and `size()` accessor methods instead of direct member access
- Updated any code accessing StringRef internals to use public API methods

### 4. **New ADT Headers**
- Added support for new LLVM ADT utilities: `TrieRawHashMap.h` and `TrieHashIndexGenerator.h`
- These may be used by updated LLVM infrastructure

### 5. **DIBuilder API Expansion**
- `createClassType()` signature extended with new parameters:
  - `DIType *Specification = nullptr`
  - `uint32_t NumExtraInhabitants = 0`
- Updated debug info generation calls to use new signature

### 6. **DataLayout Return Type Change**
- `getNonIntegralAddressSpaces()` now returns `SmallVector<unsigned, 8>` instead of `ArrayRef<unsigned>`
- Updated code handling address space queries to work with the new return type

## Testing
All existing tests pass with the updated LLVM version. No functional changes to torch-mlir behavior.