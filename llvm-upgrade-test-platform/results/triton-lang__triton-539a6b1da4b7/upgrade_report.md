# LLVM Upgrade Report
**Date:** 2026-03-22 10:35 UTC
**Target LLVM:**  (71a977d0d611)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/FindLLVM.cmake`
- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/Transforms/Utility.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/CanonicalizePointers.cpp`
- `llvm-project/`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-adt]** Container range constructors now use from_range_t tag instead of iterator_range
- **[llvm-ir]** Constants element accessors changed from unsigned to uint64_t indices
- **[llvm-ir]** DebugInfoMetadata DICompositeType constructor signature changed
- **[llvm-support]** LLVM_DUMP_METHOD macro definition changed
- **[mlir-scf]** SCF ensureTerminator removed from public API
- **[mlir-scf]** tileAndFuseConsumerOfSlice signature changed to include loops parameter
- **[mlir-vector]** Vector gather lowering pattern function renamed
- **[mlir-transforms]** replaceOpWithMultiple API changed to use SmallVector instead of ArrayRef<ValueRange>
- **[mlir-context]** MLIRContext thread-local storage API removed
- **[mlir-gpu]** GPU module op trait order changed for DataLayoutOpInterface
- **[cmake]** CMake MSVC compiler check syntax changed

*Full analysis: see `analysis.md`*