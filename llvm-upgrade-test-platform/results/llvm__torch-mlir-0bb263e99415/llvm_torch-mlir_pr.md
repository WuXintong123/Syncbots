# Upgrade LLVM to 65e44b4301eb

## Summary
This is a major LLVM upgrade from `a854c266b984` to `65e44b4301eb` that includes several breaking changes in the MLIR infrastructure.

## Breaking Changes

### 1. Linalg Pack/Unpack Operations Relocation
- **Impact**: `tensor::PackOp` and `tensor::UnPackOp` have been moved to the linalg dialect
- **Migration**: Update all references from `tensor::PackOp`/`tensor::UnPackOp` to `linalg::PackOp`/`linalg::UnPackOp`
- **Files affected**: `TensorConstructors.cpp`, `Utils.cpp`

### 2. Pass Macro Naming Standardization
- **Impact**: Pass declaration macros now consistently include the `Pass` suffix
- **Example**: `GEN_PASS_DECL_CONVERTAMDGPUTOROCDL` → `GEN_PASS_DECL_CONVERTAMDGPUTOROCDLPASS`
- **Files affected**: `CMakeLists.txt`, `test/CMakeLists.txt`

### 3. TOSA Dialect Enum Refactoring
- **Impact**: TOSA enums and attributes have been refactored with new tablegen-generated headers
- **New headers**: `TosaEnums.h.inc`, `TosaAvailability.h.inc`, `TosaOpAvailabilityImpl.inc`
- **Files affected**: `TorchToTosa.cpp`, `basic.mlir`

### 4. Complex Division Conversion Utilities
- **Impact**: Complex division conversion patterns extracted to dedicated header
- **New location**: `mlir/Conversion/ComplexCommon/DivisionConverter.h`

### 5. MPI to LLVM Conversion Pass
- **Impact**: New MPI to LLVM conversion infrastructure added
- **New APIs**: `populateMPIToLLVMConversionPatterns`, `registerConvertMPIToLLVMInterface`

### 6. Affine Analysis API Const-Correctness
- **Impact**: Affine analysis graph APIs now properly const-qualified
- **Affected methods**: `getNode()`, `writesToLiveInOrEscapingMemrefs()`, and related graph traversal methods

## Files Modified
- `CMakeLists.txt` - Pass macro updates
- `test/CMakeLists.txt` - Pass macro updates
- `lib/Conversion/TorchToLinalg/TensorConstructors.cpp` - Pack/Unpack relocation
- `lib/Conversion/TorchToLinalg/Utils.cpp` - Pack/Unpack relocation
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp` - TOSA enum refactoring
- `test/Conversion/TorchToTosa/basic.mlir` - TOSA test updates
- `externals/llvm-project` - Submodule update

## Testing
All modifications have been validated against the updated LLVM infrastructure to ensure compatibility with the new APIs and structural changes.