# LLVM Upgrade Report
**Date:** 2026-03-26 11:17 UTC
**Target LLVM:**  (ebf5d9ef7de2)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `test/Conversion/warp_specialize_to_llvm.mlir`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** DenseMap and SmallDenseMap constructors refactored to use delegating constructors
- **[llvm]** DenseMap grow() method signature changed
- **[llvm]** SmallDenseMap constructors refactored to use delegating constructors
- **[llvm]** AArch64 intrinsic template classes now accept optional Attrs parameter
- **[llvm]** AMDGPU intrinsic template WaveReduce changed default type parameter
- **[llvm]** NVVMIntrinsicUtils header now includes APInt and Constants
- **[llvm]** SystemZ zOS support headers reorganized
- **[mlir]** ArithCommon converter changed from getOverflowFlags to getPropAttr
- **[mlir]** LLVMCommon Pattern converter removed setNativeProperties and changed oneToOneRewrite signature
- **[mlir]** LLVMCommon VectorPattern converter changed vectorOneToOneRewrite signature
- **[mlir]** AMDGPU dialect documentation updated for ScaledExtPacked816Op
- **[mlir]** NVVM dialect documentation generation changed from -gen-dialect-doc to -gen-op-doc
- **[mlir]** Tensor ExtractSliceOp and InsertSliceOp simplified to remove offset and stride parameters
- **[mlir]** XeGPU dialect changed layout attribute type from XeGPU_LayoutAttr to DistributeLayoutAttr
- **[mlir]** PDLPatternMatch replaced OwningArrayRef with std::vector for type and value storage
- **[mlir]** Properties.td template updated to use fully qualified Attribute type
- **[cmake]** HandleLLVMOptions.cmake updated for AIX semantic interposition and ThinLTO cache

*Full analysis: see `analysis.md`*