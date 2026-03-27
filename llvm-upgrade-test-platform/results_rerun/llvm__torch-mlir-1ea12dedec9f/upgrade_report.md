# LLVM Upgrade Report
**Date:** 2026-03-26 04:20 UTC
**Target LLVM:**  (8885b5c06260)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
- **[mlir]** AArch64BuildAttrs namespace renamed to AArch64BuildAttributes
- **[mlir]** Module::TargetTriple changed from std::string to Triple type with move semantics
- **[mlir]** ModuleSummaryIndex CfiFunctionDefs/CfiFunctionDecls wrapped in CfiFunctionIndex class
- **[mlir]** IRBuilder CreateMinNum/CreateMaxNum signature changed to use FMFSource parameter
- **[mlir]** NVGPU dialect TableGen files reorganized from NVGPU.td to NVGPUOps.td and NVGPUTypes.td
- **[mlir]** AMDGPU dialect extended to support F8E4M3FN and F8E5M2 types in addition to FNUZ variants
- **[mlir]** Bufferization pass names and registration functions changed
- **[mlir]** GPU kernel outlining pass moved from function to module scope
- **[mlir]** ConvertToLLVMPattern refactored with split match and rewrite methods
- **[mlir]** RewritePattern refactored with split match and rewrite virtual methods
- **[mlir]** Affine analysis API changed to return LogicalResult for addInductionVarOrTerminalSymbol
- **[mlir]** Affine analysis getConstantBoundOnDimSize signature changed to use SmallVectorImpl<AffineMap>
- **[mlir]** Affine analysis utility functions signature expanded with dropLocalVars and dropOuterIVs parameters
- **[mlir]** TOSA dialect zero-point attributes changed from OptionalAttr<I32Attr> to FailureOr<int64_t> methods
- **[mlir]** TOSA ConvOp and MatMulOp zero-point API changed to FailureOr methods
- **[mlir]** TOSA MatMulOp zero-point API changed to FailureOr methods
- **[mlir]** TOSA FullyConnectedOp zero-point API changed to FailureOr methods
- **[mlir]** TOSA ArithmeticRightShiftOp zero-point API changed to FailureOr methods
- **[mlir]** TOSA CastOp documentation updated to include fp16 conversions
- **[mlir]** TOSA PadOp signature changed removing pad_const and input_zp attributes
- **[mlir]** TOSA ConversionUtils getConstShapeValue renamed to getConstShapeValues
- **[mlir]** TOSA QuantUtils computeMultiplierAndShift return type changed from void to bool
- **[mlir]** Vector dialect LoweringPatterns header reorganized
- **[mlir]** Mesh dialect ShardingInterface changed dims parameter from ArrayRef<int64_t> to ArrayRef<Value> with dynamic support
- **[mlir]** ROCDL dialect extended vector types to include V2F16Type and V2BF16Type
- **[mlir]** IR OpImplementation moved OpAsm type definitions to OpAsmSupport.h
- **[llvm]** STLExtras changed std::begin/std::end to adl_begin/adl_end in range-based loops
- **[llvm]** IR Analysis removed template preserve/abandon methods in favor of non-template versions

*Full analysis: see `analysis.md`*