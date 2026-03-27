# LLVM Upgrade Report
**Date:** 2026-03-22 10:51 UTC
**Target LLVM:**  (0ea4fb92648b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/ElementwiseOpToLLVM.cpp`
- `llvm-project/`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-adt]** STLExtras.h now uses ADL begin/end instead of std::begin/end
- **[llvm-adt]** DenseSet, SetVector, SmallPtrSet, SmallSet, StringSet now have insert_range method
- **[llvm-ir]** FastMathFlags constructor and all() method use AllFlagsMask instead of ~0U
- **[llvm-ir]** ilist_node isSentinel() now conditionally enabled with std::enable_if_t
- **[llvm-support]** ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
- **[llvm-support]** ARMAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
- **[llvm-support]** CSKYAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
- **[llvm-support]** HexagonAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
- **[llvm-support]** MSP430AttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
- **[llvm-support]** RISCVAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
- **[llvm-support]** CachedFileStream destructor now defaulted instead of virtual with commit logic
- **[llvm-ir]** DiagnosticInfo remark methods now return decltype(auto) instead of StringRef
- **[mlir]** EmptyProperties now has operator== and operator!= defined
- **[mlir]** OperationSupport now has useProperties method for property management
- **[mlir-bufferization]** Bufferization Passes.h now includes BufferizableOpInterface.h
- **[mlir-amdgpu]** AMDGPU_ExtPackedFp8Op now supports vector results in addition to scalar
- **[mlir-llvmir]** LLVM dialect now has module flags support with ModFlagBehavior enum
- **[mlir-llvmir]** LLVM load/store ops now have optional dereferenceable attribute
- **[mlir-openmp]** OpenMP ops refactored to use OperandRange for variable access instead of SmallVector
- **[mlir-openmp]** OpenMP target ops now have numMapBlockArgs method instead of getNumVariableOperands
- **[mlir-openmp]** OpenMP getKernelExecFlags now static method taking Operation* parameter
- **[mlir-openmp]** BlockArgOpenMPOpInterface now has collectBlockArguments method
- **[mlir-tosa]** TOSA quantized ops now use FailureOr<int64_t> getters instead of optional attributes
- **[mlir-tosa]** TOSA profile compliance now returns LogicalResult instead of void
- **[mlir-transform]** TransformInterfaces now has getLatestMatchFailureMessage and notifyMatchFailure updates
- **[mlir-vector]** VectorTransposeLowering patterns now in separate header
- **[mlir-math]** Math populateXxxPatterns functions now take optional predicate parameter
- **[mlir-dialects]** Conversion passes now use enum values for vector contract/transpose lowering options
- **[mlir-lsp]** JSONTransport refactored with JSONTransportInput abstract base class
- **[mlir-dialects]** DialectConversion now uses SmallVector<Value, 1> replacementValues instead of single Value
- **[mlir-dialects]** DialectConversion remapInput now takes ArrayRef<Value> instead of single Value
- **[mlir-context]** MLIRContext now has disableThreadLocalStorage and enableThreadLocalStorage methods
- **[mlir-dlti]** DLTI dialect now has getDefaultMemorySpaceIdentifier method
- **[mlir-interfaces]** DataLayoutInterfaces now has getDefaultMemorySpace methods
- **[cmake]** FindPrefixFromConfig.cmake now uses REALPATH instead of PATH for get_filename_component
- **[cmake]** HandleLLVMOptions.cmake now has LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS option
- **[cmake]** HandleLLVMOptions.cmake now guards GNU LTO flag with LLVM_ENABLE_LTO check

*Full analysis: see `analysis.md`*