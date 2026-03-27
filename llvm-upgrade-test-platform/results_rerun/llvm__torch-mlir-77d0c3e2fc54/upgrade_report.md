# LLVM Upgrade Report
**Date:** 2026-03-25 18:03 UTC
**Target LLVM:**  (7bfdaa51f155)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** typedef to using alias conversion across ADT headers
- **[llvm]** StringSet changed from StringMap<std::nullopt_t> to StringMap<EmptyStringSetTag>
- **[llvm]** DebugCounter API refactored from ID-based to CounterInfo pointer-based
- **[llvm]** LEB128 encoding logic simplified
- **[llvm]** APFloat::getExactInverse marked with LLVM_ABI
- **[llvm]** DIBasicType refactored with DataSizeInBits parameter
- **[llvm]** DIExpression BoundType extended with DIDerivedType
- **[llvm]** DebugLoc refactored with DILocAndCoverageTracking and DbgLocOrigin
- **[llvm]** Constants AllocMarker changed from 4 to 5
- **[llvm]** AutoConvert functions changed from const char* to Twine parameters
- **[llvm]** RuntimeLibcallsInfo refactored as analysis pass
- **[llvm]** AArch64 intrinsic classes extended with Attrs parameter
- **[llvm]** AMDGPU WaveReduce intrinsic changed from llvm_anyint_ty to llvm_any_ty
- **[llvm]** Hexagon intrinsic classes moved from HexagonDep.td to Hexagon.td
- **[llvm]** Mangler.h removed check for @$$h in name
- **[llvm]** SourceMgr constructor and setVirtualFileSystem marked LLVM_ABI
- **[llvm]** Casting.h extended with StaticCastFunc, DynCastFunc, CastFunc, etc.
- **[llvm]** ConvertUTF.h changed from typedef enum to enum
- **[llvm]** JSON.h Array methods return type changed from typename Array::iterator to Array::iterator
- **[llvm]** Jobserver.h getInstance and resetForTesting marked LLVM_ABI_FOR_TEST
- **[llvm]** LSP Logging and Protocol functions marked LLVM_ABI_FOR_TEST
- **[llvm]** LSP Transport methods marked LLVM_ABI_FOR_TEST
- **[llvm]** GlobPattern::longest_substr marked LLVM_ABI_FOR_TEST
- **[llvm]** FormattedStream changeColor signature changed with default parameters
- **[mlir]** DenseAnalysis visitBlockTransfer signature changed
- **[mlir]** SparseAnalysis meet method refactored
- **[mlir]** ArithCommon AttrToLLVMConverter refactored with getPropAttr
- **[mlir]** GPUToNVVM convertMMAToLLVMType return type changed
- **[mlir]** LLVMCommon Pattern oneToOneRewrite signature changed
- **[mlir]** LLVMCommon VectorPattern vectorOneToOneRewrite signature changed
- **[mlir]** Conversion Passes.h includes ArithToAPFloat
- **[mlir]** Bufferization BufferizableOpInterface.td changed ArrayRef syntax
- **[mlir]** GPU dialect SparseDnTensorHandleType and SparseSpMatHandleType refactored
- **[mlir]** LLVMIR CMakeLists.txt changed NVVMOps documentation generation
- **[mlir]** MemRef MemRefOps.td changed alignment attribute syntax
- **[mlir]** OpenACC OpenACCOps.td refactored with recipe attributes and data clause handling
- **[mlir]** OpenACC RoutineOp refactored with create method and device type methods

*Full analysis: see `analysis.md`*