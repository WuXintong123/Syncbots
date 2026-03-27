# LLVM Upgrade Report
**Date:** 2026-03-22 07:42 UTC
**Target LLVM:**  (58f1b107d7a3)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/DecomposePackUnPackOps.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_f64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/control_flow_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/list_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/list_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/shift_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/shift_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/type_conversion.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*29 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** AffineDelinearizeIndexOp signature changed to support optional outer bound
- **[mlir]** Affine delinearize index builder signatures updated with hasOuterBound parameter
- **[mlir]** Linalg getDefaultIndexingMaps changed to static method requiring MLIRContext
- **[mlir]** Linalg pattern names changed from Generalize to Decompose for pack/unpack
- **[mlir]** TilingInterface method signatures updated with fully qualified MLIR type names
- **[mlir]** XeGPU prefetch operation builder signature updated
- **[llvm]** ICmpInst predicate methods moved from InstrTypes to Instructions header
- **[llvm]** ModuleSummaryIndex TypeIdMap refactored with GUID keys and TypeIdSaver
- **[llvm]** CMake _GNU_SOURCE and _FILE_OFFSET_BITS definitions moved earlier in config-ix.cmake

*Full analysis: see `analysis.md`*