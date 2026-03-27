# LLVM Upgrade: 95d993a83886 → aa34a6ab2990

## Summary
Minor LLVM upgrade with several MLIR API changes and new feature additions. This upgrade includes breaking changes to BasicBlock iterator APIs and new utilities for handling mixed static/dynamic values.

## Changes Overview

### Breaking Changes
- **Location API**: Added `isStrictFileLineColLoc()` function for location type checking
- **BasicBlock Iterators**: Return type changed from `Instruction*` to `InstListType::iterator` for:
  - `getFirstNonPHIOrDbg()`
  - `getFirstNonPHIOrDbgOrLifetime()`

### New Features
- **Tensor Dialect**: Added `getMixedOutputShape()` method to `ReifyRankedShapedTypeInterface` for better shape handling
- **Utils**: New `getMixedValues()` utility function for unified static/dynamic value handling
- **ROCDL Dialect**: GFX940 SMFMAC (2:4 sparsity) instruction support:
  - Float variants: `smfmac_f32_16x16x32_f16`, `smfmac_f32_32x32x16_f16`
  - Integer variants: `smfmac_i32_16x16x64_i8`, `smfmac_i32_32x32x32_i8`
  - BF8/FP8 variants
- **AArch64 SVE**: New `AdvSIMD_FP8_1VectorArg_Long_Intrinsic` class for FP8 operations

## Modified Files
- Test files updated for MLIR changes:
  - `block_dynamic_dims.mlir`
  - `propagate_reshapes_by_expansion.mlir`
  - `attention_fuse_by_expansion.mlir`
  - `linalg_quantized_conv_to_conv.mlir`
- `third_party/llvm-project` (LLVM submodule)
- `third_party/pybind11/` (dependency updates)

## Migration Notes
Code using `getFirstNonPHIOrDbg()` and `getFirstNonPHIOrDbgOrLifetime()` may need updates to handle iterator return types instead of raw pointers.