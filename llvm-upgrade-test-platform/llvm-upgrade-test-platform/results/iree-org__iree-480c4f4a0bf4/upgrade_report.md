# LLVM Upgrade Report
**Date:** 2026-03-22 08:21 UTC
**Target LLVM:**  (b851fe938f68)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/vector_reduction_to_gpu.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_split_reduction_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `third_party/llvm-project`
- `third_party/pybind11/`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** AffineIfOp now requires IntegerSetAttr condition argument
- **[mlir]** OpenMP dialect members_index attribute type changed
- **[mlir]** TensorOp decomposeOperation now returns FailureOr<SmallVector<Value>>
- **[mlir]** Block::isReachable now takes SmallPtrSet parameter
- **[mlir]** DialectConversion adds replaceOpWithMultiple method
- **[llvm]** APFloat API renamed hasNanOrInf to semanticsHasNaN and semanticsHasInf
- **[llvm]** DepthFirstIterator iterator_category now uses type_traits
- **[llvm]** PostOrderIterator iterator_category now uses type_traits
- **[llvm]** DIBuilder createClassType now takes NumExtraInhabitants parameter
- **[llvm]** InstVisitor adds visitMemSetPatternInst method
- **[llvm]** ICmpInst isCommutative now static method taking Predicate
- **[llvm]** FCmpInst isCommutative now static method taking Predicate
- **[llvm]** ICmpInst adds compare method for KnownBits
- **[llvm]** AMDGPURawBufferLoad intrinsic template parameter removed
- **[llvm]** Mangler hash suffix pattern changed from $$h to @$$h
- **[llvm]** ModuleSummaryIndex adds ContextTotalSize struct
- **[llvm]** YAMLTraits adds array support with SequenceTraits
- **[mlir]** LLVM dialect adds disjoint flag interface
- **[mlir]** LLVM integer arithmetic ops now support disjoint flag
- **[mlir]** Linalg adds populateGeneralizePatterns function
- **[cmake]** macOS module linker flags changed from suppress to dynamic_lookup

*Full analysis: see `analysis.md`*