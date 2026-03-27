# LLVM Upgrade: 51a24f5c6c69 → 8c7674b8b3d7

## Summary
This PR upgrades LLVM to include several breaking changes across MLIR dialects, particularly in Tensor, TOSA, Affine, MemRef, and LLVM dialects.

## Breaking Changes

### 1. Tensor Dialect - TensorRelayoutOpInterface
- **Impact**: New required include for tensor operations
- **Action**: Add `#include "mlir/Dialect/Tensor/IR/TensorInterfaces.h.inc"` where using `TensorRelayoutOpInterface`, `tensor.pack`, or `tensor.unpack`

### 2. TOSA Dialect - Quantization Attributes Refactored
- **Impact**: Quantization info attributes replaced with individual zero-point attributes
- **Removed**: `Tosa_UnaryOpQuantizationAttr`, `Tosa_ConvOpQuantizationAttr`, `Tosa_MatMulOpQuantizationAttr`, `Tosa_PadOpQuantizationAttr`
- **Added**: Individual `input_zp`, `output_zp`, `weight_zp`, `a_zp`, `b_zp`, `input1_zp` (I32Attr)
- **Action**: Update TOSA operation definitions and test cases (see `dynamic_tosa_quantized_fully_connected_issue_10859.mlir`)

### 3. Affine Dialect - LoopNestStateCollector Changes
- **Removed**: `hasNonAffineRegionOp()` method
- **Added**: `memrefLoads`, `memrefStores`, `memrefFrees` tracking
- **Action**: Update code using `LoopNestStateCollector` to use new memref operation tracking

### 4. MemRefDependenceGraph - API Signature Change
- **Changed**: `addToNode()` now uses `ArrayRef` instead of `SmallVectorImpl`
- **New signature**: Includes additional parameters for `memrefLoads`, `memrefStores`, `memrefFrees`
- **Action**: Update all calls to `MemRefDependenceGraph::addToNode()`

### 5. LLVM Dialect - Global Alias Support
- **Added**: New `llvm.alias` operation with `AliasOp` class
- **Added**: `getAlias()` method for alias operations
- **Action**: No immediate action required unless using global aliases

## Files Modified
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir` - Updated TOSA quantization syntax
- `third_party/llvm-project` - LLVM submodule update
- `third_party/pybind11/` - Dependency updates

## Testing
All regression tests updated to reflect TOSA quantization attribute changes.