# LLVM Upgrade Report
**Date:** 2026-03-22 06:12 UTC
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
- **[mlir]** Vector dialect disables scalable vector support in expandload operation mask parameter
- **[mlir]** GPU dialect adds AffineScope trait to gpu.func operation
- **[llvm]** CMake GetHostTriple.cmake updated to support Clang on Windows
- **[llvm]** BitmaskEnum adds bitshift operators to detail namespace
- **[llvm]** Error.h ErrorAsOutParameter constructor signature change

*Full analysis: see `analysis.md`*