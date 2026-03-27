# LLVM Upgrade Report
**Date:** 2026-03-26 08:09 UTC
**Target LLVM:**  (6a722c20b272)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/nvvm_extract_address_computation.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/pipeline_matvec.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DataFlow analysis framework refactored to use nested DenseMap for state storage
- **[mlir]** DenseMapInfo specialization for LatticeAnchor removed
- **[mlir]** DominanceInfo methods refactored to use Block::iterator for fine-grained dominance queries
- **[mlir]** DominanceInfo postDominance methods refactored with iterator support
- **[mlir]** RegisteredOperationName::parseAssembly declaration removed
- **[mlir]** Dialect::registerDialect friend declaration removed
- **[llvm]** IRBuilder CreateFNegFMF signature changed to use FMFSource and reordered parameters
- **[llvm]** IRBuilder CreateFCmpFMF signature changed to use FMFSource parameter
- **[llvm]** IRBuilder intrinsic creation methods updated to use FMFSource parameter

*Full analysis: see `analysis.md`*