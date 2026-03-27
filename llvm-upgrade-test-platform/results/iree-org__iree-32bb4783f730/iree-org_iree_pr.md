# LLVM Upgrade: 95d993a83886 → aa34a6ab2990

This PR upgrades LLVM from commit `95d993a83886` to `aa34a6ab2990`, bringing several enhancements and breaking changes to MLIR dialects.

## Key Changes

### 🔧 MLIR Dialect Updates

**ROCDL Dialect - New SMFMAC Operations**
- Added support for 2:4 sparsity operations targeting GFX940
- New operations: `ROCDL_smfmac_f32_16x16x32_f16`, `ROCDL_smfmac_f32_32x32x16_f16`, etc.
- Enables sparse matrix multiplication acceleration on AMD hardware

**Arith Dialect Improvements**
- Enhanced folding for i1 comparisons with constants (direct folding of `arith.cmpi ne, %val, %zero : i1` → `%val`)
- ⚠️ **Breaking**: Division operations changed from unsigned (`DivUIOp`) to signed (`DivSIOp`)

**LLVM Core Enhancements**
- Loop access analysis now includes memory access bounds calculation utilities
- New `getStartAndEndForAccess` function for pointer bounds analysis

## Test Updates

Updated test files to align with LLVM changes:
- `block_dynamic_dims.mlir`
- `propagate_reshapes_by_expansion.mlir` 
- `attention_fuse_by_expansion.mlir`
- `linalg_quantized_conv_to_conv.mlir`

## Dependencies

- Updated `third_party/llvm-project` submodule
- Updated `third_party/pybind11/` submodule

## Migration Notes

If you're using arithmetic division operations, verify that the change from unsigned to signed division doesn't affect your code's semantics. Search for `DivUIOp` and `createOrFold<arith::DivUIOp>` patterns in your codebase.