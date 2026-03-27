# LLVM Upgrade Report
**Date:** 2026-03-21 17:28 UTC
**Target LLVM:**  (813f7c3820d0)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`
- `test/CMakeLists.txt`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APInt constructor default parameter changed from true to false
- **[llvm]** ArrayRef constructors now require LLVM_LIFETIME_BOUND annotation
- **[llvm]** StringRef methods now use data() and size() instead of direct member access
- **[llvm]** DIBuilder createClassType signature changed with new parameters
- **[llvm]** DataLayout getNonIntegralAddressSpaces return type changed
- **[llvm]** DIBasicType and DICompositeType signatures changed with NumExtraInhabitants
- **[llvm]** StructType setBody now returns Error instead of void
- **[llvm]** Intrinsics.td LLVMAnyPointerType changed from iPTRAny to pAny
- **[llvm]** StructuralHash return type changed from IRHash to stable_hash
- **[llvm]** Type isScalableTy signature changed
- **[llvm]** Endian.h memcpy now uses explicit void* cast
- **[llvm]** ExtensibleRTTI RTTIExtends now supports multiple parent classes
- **[llvm]** StringMapEntry tuple_size and tuple_element specializations changed
- **[llvm]** ModuleSummaryIndexYAML FunctionSummaryYaml renamed to GlobalValueSummaryYaml
- **[cmake]** HandleOutOfTreeLLVM.cmake file deleted
- **[cmake]** HandleLLVMOptions.cmake Darwin linker flag changed
- **[mlir]** AMX Transforms populateAMXLegalizeForLLVMExportPatterns signature changed
- **[mlir]** Affine permuteLoops parameter changed from MutableArrayRef to ArrayRef
- **[mlir]** Arith populateArithIntNarrowingPatterns renamed to populateIntRangeNarrowingPatterns
- **[mlir]** Bufferization AliasList template parameter removed
- **[mlir]** DLTI DataLayoutEntryInterface parameter type changed
- **[mlir]** Func DecomposeCallGraphTypes ValueDecomposer class removed
- **[mlir]** LLVMIR LLVMIntrinsicOps.td memset builders changed
- **[mlir]** Linalg GeneralizePadOpPattern constructor signature changed
- **[mlir]** Mesh MeshOps sharded_dims_sizes renamed to sharded_dims_offsets
- **[mlir]** OpenACC OpenACCOps.td firstprivateOperands parameter name fixed
- **[mlir]** SCF Utils loopUnrollByFactor return type changed
- **[mlir]** SparseTensor SparseIterationTypeConverter base class changed
- **[mlir]** IR Dominance properlyDominates and postDominates signatures changed
- **[mlir]** IR PatternMatch ForwardingListener constructor changed
- **[mlir]** Interfaces DataLayoutInterfaces DeviceIDTargetDeviceSpecPair renamed
- **[mlir]** Support IndentedOstream string slicing changed
- **[mlir]** Transforms DialectConversion materializeTargetConversion return type changed
- **[mlir]** Transforms OneToNTypeConversion class removed
- **[mlir]** Transforms Passes CSE pass macro renamed
- **[amdgpu]** AMDGPU raw_buffer_atomic_fadd now supports BF16

*Full analysis: see `analysis.md`*