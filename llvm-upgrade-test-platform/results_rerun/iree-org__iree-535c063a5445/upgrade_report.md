# LLVM Upgrade Report
**Date:** 2026-03-25 15:49 UTC
**Target LLVM:**  (8c7674b8b3d7)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** TOSA dialect removes quantization attributes, replaces with individual zero-point attributes
- **[mlir]** Affine dialect LoopNestStateCollector adds memref operation tracking, removes hasNonAffineRegionOp
- **[mlir]** MemRefDependenceGraph::addToNode signature changed to use ArrayRef instead of SmallVectorImpl
- **[mlir]** CMake Python extension linking changed from CMAKE_MODULE_LINKER_FLAGS to target_link_options
- **[llvm]** DIBuilder createClassType and createForwardDecl add IsScoped and Annotations parameters
- **[llvm]** DICompositeType adds EnumKind field and removes NumExtraInhabitants parameter
- **[llvm]** Support/Error.h adds createFileError overloads with variadic format arguments
- **[llvm]** StableHashing.h refactors structured bindings to explicit StringRef assignments
- **[llvm]** GenericCycleImpl.h uses try_emplace for BlockDFSInfo insertion
- **[iree]** Update IREE to handle TOSA quantization attribute changes
- **[iree]** Update IREE to handle Affine dialect LoopNestStateCollector changes
- **[iree]** Update IREE to handle MemRefDependenceGraph::addToNode signature change
- **[iree]** Update IREE for LLVM DIBuilder API changes with IsScoped and Annotations parameters

*Full analysis: see `analysis.md`*