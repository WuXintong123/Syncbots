# LLVM Upgrade: 0a83e96f6616 → 064f02dac0c8

This PR upgrades LLVM from commit `0a83e96f6616` to `064f02dac0c8` to incorporate upstream improvements and maintain compatibility with the latest LLVM changes.

## Changes Made

### Core Updates
- Updated `cmake/llvm-hash.txt` to point to the new LLVM commit
- Modified `third_party/amd/python/triton_amd.cc` to adapt to LLVM API changes

### Key LLVM Changes Addressed

**MLIR C API Breaking Changes:**
- Removed deprecated module equality and hash functions (`mlirModuleEqual`, `mlirModuleHashValue`)
- Removed operation hash function (`mlirOperationHashValue`) 
- Updated greedy pattern rewriter API from `mlirApplyPatternsAndFoldGreedilyWithOp` to `mlirApplyPatternsAndFoldGreedily`
- Simplified ViewLikeOpInterface alias analysis logic

**LLVM Core API Updates:**
- Added new APFloat conversion methods for integer types (`convertFromSignExtendedInteger`, `convertFromZeroExtendedInteger`)
- Added APFloat exact multiplicative inverse method (`getExactInverse`)
- Removed DoubleAPFloat unsigned parts conversion methods

**Build System:**
- Removed CMake policy CMP0182 for AIX shared library archives
- Fixed CMake system name string comparisons

## Impact

This is a **breaking change** that removes several MLIR C API functions without direct replacements. The upgrade maintains Triton's compatibility with the latest LLVM infrastructure while adapting to upstream API simplifications.

## Testing

- [ ] Verify compilation with new LLVM version
- [ ] Run existing test suite to ensure functionality is preserved
- [ ] Test AMD backend specifically due to changes in `triton_amd.cc`