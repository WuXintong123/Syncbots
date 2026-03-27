# Upgrade LLVM to 8f264586d752

This PR upgrades the LLVM dependency from commit `0c2701fe7fa0` to `8f264586d752`.

## Summary of Changes

This upgrade includes several breaking changes and enhancements across MLIR and LLVM core components:

### Breaking Changes
- **MLIR IRDL C API**: Added new functions `mlirIRDLVariadicityAttrGet` and `mlirIRDLVariadicityArrayAttrGet` for variadic attribute handling
- **MLIR ExecutionEngine C API**: Modified `mlirExecutionEngineCreate` to include a new `enablePIC` parameter for position independent code generation
- **MLIR IntegerRangeAnalysis**: Changed loop bound handling from `std::optional<OpFoldResult>` to direct `OpFoldResult` parameters
- **LLVM CMake**: Updated `LLVM_TABLEGEN_FLAGS` handling in CrossCompile with proper semicolon escaping

### Enhancements
- **LLVM BitVector**: Added `subsetOf()` method and improved `test()` method documentation
- **LLVM MapVector**: Added `keys()` and `values()` range accessors for easier iteration

## Files Modified
- `build_tools/llvm_version.txt`

## Impact Assessment
This upgrade contains breaking API changes that may require updates to downstream code using:
- MLIR ExecutionEngine C API
- MLIR IntegerRangeAnalysis APIs
- LLVM CMake configurations with TableGen flags

The new functionality in BitVector and MapVector provides additional utility methods that can be adopted incrementally.