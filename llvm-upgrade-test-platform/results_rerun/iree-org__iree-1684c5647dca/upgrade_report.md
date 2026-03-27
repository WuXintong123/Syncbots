# LLVM Upgrade Report
**Date:** 2026-03-26 08:22 UTC
**Target LLVM:**  (be81df25178f)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_vector_distribution.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/Conversion/MeshToFlow/test/channel_creation.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Vector dialect disables scalable vector support in from_elements operation
- **[mlir]** Vector dialect disables scalable vector support in expandload operation
- **[llvm]** BitmaskEnum adds bitwise shift operators to detail namespace
- **[llvm]** Error class ErrorAsOutParameter constructor signature change
- **[mlir]** CommonTypeConstraints adds FixedVectorOfNonZeroRankOf constraint
- **[cmake]** GetHostTriple.cmake expands Windows detection for Clang compiler

*Full analysis: see `analysis.md`*