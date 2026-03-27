# LLVM Upgrade Report
**Date:** 2026-03-22 05:27 UTC
**Target LLVM:**  (0bdbc1cb2d2b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/LLVMCPU/VectorContractCustomKernels.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/TypeConverter.cpp`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOpFolders.cpp`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOps.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`
- `third_party/pybind11/`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** FloatType builder API removed; use concrete type classes instead
- **[mlir]** FloatType class removed; use isa<Float32Type> or TypeSwitch for type dispatch
- **[mlir]** Builder API for low-precision float types removed from Builders.h
- **[mlir]** GPU common pass API extended with typeCheckKernelArgs parameter
- **[mlir]** NVVM ops extended with float-to-integer conversion intrinsic support
- **[mlir]** NVVM CvtFloatToTF32Op intrinsic ID method signature changed
- **[mlir]** OpenMP dialect extended with host-evaluated clause support
- **[mlir]** OpenMP dialect includes OMPDeviceConstants header
- **[mlir]** OpenMP ops extended with kernel execution flags and in_reduction support
- **[mlir]** SPIRV base type predicates extended
- **[mlir]** SPIRV GL ops documentation updated with type constraints
- **[mlir]** SPIRV matrix ops extended with MatrixTimesVector
- **[mlir]** IRDL region documentation uses named regions instead of numbered
- **[mlir]** ViewLikeInterface parameter renamed from scalables to scalableFlags
- **[mlir]** InliningUtils interface extended with allowSingleBlockOptimization
- **[mlir]** Diagnostics handler call stack limit can be configured
- **[llvm]** PointerUnion template methods now require explicit template parameter
- **[llvm]** DIBuilder createObjectPointerType signature changed
- **[llvm]** IRBuilder masked expand/compress load/store signatures changed
- **[llvm]** Instructions comparison predicate implication methods refactored
- **[llvm]** IntrinsicInst methods made const
- **[llvm]** FileSystem header no longer includes sys/stat.h
- **[llvm]** MathExtras constant e precision corrected
- **[llvm]** Path functions annotated with LLVM_LIFETIME_BOUND
- **[cmake]** LLVM CMake config-ix.cmake refactored for platform-specific header detection
- **[cmake]** MLIR Python bindings nanobind configuration extended

*Full analysis: see `analysis.md`*