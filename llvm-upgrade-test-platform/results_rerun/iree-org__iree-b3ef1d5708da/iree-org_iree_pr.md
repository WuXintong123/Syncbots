# LLVM Upgrade: 3e223e3a202c → a57e58dbfaae

## Summary
Minor LLVM upgrade with several breaking changes in MLIR components, primarily affecting loop unrolling passes, bufferization interfaces, and complex dialect conversions.

## Breaking Changes

### 1. AffineLoopUnroll Pass Refactoring
- **Changed:** `createLoopUnrollPass()` now returns `InterfacePass<FunctionOpInterface>` instead of `OperationPass<func::FuncOp>`
- **Impact:** Code using the loop unroll pass must be updated to work with the new interface-based approach
- **Files affected:** Loop unrolling pass implementations and consumers

### 2. BufferizableOpInterface Cache Addition
- **Added:** New caching mechanism for mutually exclusive region checks
  - `bool insideMutuallyExclusiveRegions(Operation *op0, Operation *op1)`
  - `DenseMap<std::pair<Operation *, Operation *>, bool> mutuallyExclusiveRegionsCache`
- **Impact:** Improves performance of bufferization analysis with region exclusivity checks

### 3. Buffer Deallocation Pass Removal
- **Removed:** `deallocateBuffers(Operation *op)` function from bufferization transforms
- **Impact:** Code relying on the buffer-deallocation pass must migrate to alternative deallocation strategies

### 4. Complex Dialect Enum Generation
- **Changed:** `ComplexRangeFlags` now uses generated enum declarations
- **Migration:** Include `"mlir/Dialect/Complex/IR/ComplexEnums.h.inc"` instead of inline definitions
- **Impact:** Cleaner separation of generated code

### 5. Complex Conversion Pattern Signatures
- **Changed:** `populateComplexToLLVMConversionPatterns()` and `populateComplexToStandardConversionPatterns()` signatures updated
- **Impact:** Call sites must be updated to match new function signatures

## Files Modified
- Build configuration: `BUILD.bazel`, `CMakeLists.txt`
- Test files: TOSA quantization and fully connected operation tests
- Third-party dependencies: `llvm-project`, `pybind11`

## Testing
Updated regression and e2e tests to validate TOSA operations and quantized fully connected layers with the new LLVM version.