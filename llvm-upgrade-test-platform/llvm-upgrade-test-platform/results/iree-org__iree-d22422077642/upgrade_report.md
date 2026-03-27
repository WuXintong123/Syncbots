# LLVM Upgrade Report
**Date:** 2026-03-22 06:00 UTC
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
- **[mlir]** DominanceInfo::properlyDominatesImpl refactored to use Block::iterator
- **[mlir]** DominanceInfo::properlyDominates overloaded with Block::iterator variants
- **[mlir]** DominanceInfo::dominates overloaded with Block::iterator variants
- **[mlir]** DominanceInfo::properlyPostDominates overloaded with Block::iterator variants
- **[mlir]** DominanceInfo::postDominates overloaded with Block::iterator variants
- **[mlir]** RegisteredOperationName::parseAssembly declaration removed
- **[mlir]** Dialect::registerDialect friend declaration removed
- **[llvm]** IRBuilder::CreateFNegFMF signature changed
- **[llvm]** IRBuilder::CreateFCmpFMF signature changed to use FMFSource
- **[llvm]** IRBuilder intrinsic creation methods updated to use FMFSource

*Full analysis: see `analysis.md`*