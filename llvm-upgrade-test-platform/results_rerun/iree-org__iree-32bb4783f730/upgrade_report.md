# LLVM Upgrade Report
**Date:** 2026-03-25 16:06 UTC
**Target LLVM:**  (aa34a6ab2990)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/test/block_dynamic_dims.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/propagate_reshapes_by_expansion.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/attention_fuse_by_expansion.mlir`
- `compiler/src/iree/compiler/GlobalOptimization/test/linalg_quantized_conv_to_conv.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** BasicBlock API - getFirstNonPHIOrDbg return type changed from Instruction* to iterator
- **[llvm]** BasicBlock API - getFirstNonPHIOrDbgOrLifetime return type changed from Instruction* to iterator

*Full analysis: see `analysis.md`*