# LLVM Upgrade Report
**Date:** 2026-03-21 15:09 UTC
**Target LLVM:**  (8885b5c06260)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
- **[mlir]** AArch64BuildAttrs namespace renamed to AArch64BuildAttributes
- **[mlir]** Module::TargetTriple changed from std::string to Triple type with move semantics
- **[mlir]** ModuleSummaryIndex CfiFunctionDefs/CfiFunctionDecls wrapped in CfiFunctionIndex class
- **[mlir]** IRBuilder CreateMinNum/CreateMaxNum signature changed to use FMFSource parameter
- **[mlir]** NVGPU dialect TableGen files reorganized from NVGPU.td to NVGPUOps.td and NVGPUTypes.td
- **[mlir]** ConversionPattern refactored with SplitMatchAndRewrite support in DialectConversion
- **[mlir]** RewritePattern refactored with SplitMatchAndRewrite support
- **[mlir]** Affine dialect analysis API changed for addInductionVarOrTerminalSymbol return type
- **[mlir]** Affine analysis utility function signatures changed for bounds computation
- **[mlir]** Affine analysis utility function signature changed for lower bounds
- **[mlir]** Affine analysis utility function signature extended with dropLocalVars and dropOuterIVs parameters
- **[mlir]** Bufferization pass creation functions removed from public API
- **[mlir]** GPU kernel outlining pass signature changed
- **[mlir]** LLVMIR call operation extended with arg_attrs and res_attrs optional attributes
- **[mlir]** AMDGPU dialect extended to support F8E4M3FN and F8E5M2 types in packed fp8 operations
- **[mlir]** Mesh dialect ShardingInterface changed dims parameter from single Value to ArrayRef<Value>
- **[mlir]** TOSA dialect zero-point attributes changed from optional to required with getter methods
- **[mlir]** TOSA PadOp signature changed removing pad_const and input_zp attributes
- **[mlir]** TOSA utility function renamed from getConstShapeValue to getConstShapeValues
- **[mlir]** TOSA quantization utility computeMultiplierAndShift return type changed to bool
- **[mlir]** Vector dialect transpose lowering patterns API changed
- **[mlir]** Vector dialect lowering patterns header reorganized
- **[mlir]** IR OpDefinition EmptyProperties now has equality operators
- **[mlir]** IR OpImplementation refactored to use OpAsmSupport header
- **[mlir]** IR BuiltinAttributes IntegerSet now has ValueType typedef and getAlias method
- **[llvm]** STLExtras changed to use adl_begin/adl_end instead of std::begin/std::end
- **[llvm]** IR Analysis removed preserve/abandon template methods
- **[llvm]** Support ELFAttributeParser refactored to pure virtual base class

*Full analysis: see `analysis.md`*