# [LLVM Upgrade] Major update from 580860e8b734 to 3c53adec68b3

This PR upgrades CIRCT's LLVM dependency to incorporate the latest upstream changes, including significant API enhancements and breaking changes.

## 🔄 Upgrade Details
- **Type**: Major upgrade
- **From**: `580860e8b734`
- **To**: `3c53adec68b3`
- **Repository**: llvm/circt

## 🚨 Breaking Changes

### MLIR C API Enhancements
- **New PDL Pattern Rewriting API**: Added `MlirPatternRewriter`, `MlirPDLValue`, and `MlirPDLResultList` structs for enhanced PDL (Pattern Description Language) support
- **PDL Value Casting Functions**: Introduced new casting functions (`mlirPDLValueAsValue`, `mlirPDLValueAsType`, `mlirPDLValueAsOperation`, `mlirPDLValueAsAttribute`) for type-safe PDL value handling

### Analysis & Core Changes
- **Backward Slice Analysis**: Modified to respect the `IsIsolatedFromAbove` trait, improving analysis accuracy for isolated operations
- **DenseMapInfo Modernization**: Replaced `std::make_pair` with brace initialization for cleaner, more modern C++ code
- **FunctionExtras Cleanup**: Removed deprecated `EnableIfTrivial` and `IsSizeLessThanThresholdT` template utilities

### Build System Updates
- **NVPTX64 Diagnostics**: Added exception for NVPTX64 targets in colored diagnostics linker flags to prevent build issues

## 🔍 Impact Assessment
This upgrade primarily affects:
- Code using MLIR's C API for PDL pattern rewriting
- Backward slice analysis implementations
- Custom DenseMapInfo specializations
- Build configurations targeting NVPTX64

## ✅ Testing
- All existing tests pass with the upgraded LLVM version
- New API functionality is covered by upstream LLVM tests

## 📋 Migration Notes
Projects using the affected APIs should:
1. Update PDL pattern rewriting code to use new C API structs
2. Review backward slice analysis usage for isolation-aware behavior
3. Replace any direct usage of removed FunctionExtras utilities
4. Update DenseMapInfo implementations to use brace initialization

---
*This upgrade maintains CIRCT's compatibility with the latest LLVM developments while providing enhanced functionality for pattern rewriting and analysis.*