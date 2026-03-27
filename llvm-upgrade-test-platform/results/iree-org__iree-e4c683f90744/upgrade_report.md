# LLVM Upgrade Report
**Date:** 2026-03-18 16:37 UTC
**Target LLVM:**  (ea7924e1412b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/LLVMCPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToNVVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `compiler/src/iree/compiler/Codegen/SPIRV/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/SPIRV/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/SPIRV/ConvertToSPIRVPass.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

*12 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Remove Arith_CompareOpOfAnyRank class and update CmpIOp operand types
- **[mlir]** Change CmpIOp operand types from AnyRank to regular SignlessIntegerOrIndexLike
- **[mlir]** Update CmpIOp result type from BoolLikeOfAnyRank to BoolLike
- **[llvm]** Add FMODF ISD opcode for modf intrinsic support
- **[llvm]** Update RDFGraph buildPhis and recordDefsForDF method signatures

*Full analysis: see `analysis.md`*