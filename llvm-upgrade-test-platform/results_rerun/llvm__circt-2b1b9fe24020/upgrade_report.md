# LLVM Upgrade Report
**Date:** 2026-03-26 06:07 UTC
**Target LLVM:**  (ace1c838ca91)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** LLVM_ABI_FRIEND macro removed, replaced with LLVM_ABI
- **[llvm]** ArrayRef constructors refactored with SFINAE constraints
- **[llvm]** RuntimeLibcalls refactored from .def to .td/.inc
- **[llvm]** TargetLowering libcall API refactored to use LibcallImpl
- **[llvm]** DIBuilder createMemberType signature changed
- **[llvm]** DIBuilder createStructType signature changed
- **[llvm]** DIBuilder createSubprogram signature changed
- **[llvm]** DIBuilder createMethod signature changed
- **[llvm]** DIType storage refactored to use Metadata for SizeInBits and OffsetInBits
- **[llvm]** DIBasicType constructor signature changed
- **[llvm]** DIFixedPointType constructor signature changed
- **[llvm]** DIStringType constructor signature changed
- **[llvm]** DIDerivedType constructor signature changed
- **[llvm]** DICompositeType constructor signature changed
- **[llvm]** DILabel constructor signature changed
- **[llvm]** Instruction setDebugLoc calls getCopied on DebugLoc
- **[llvm]** IRBuilder CreateOr signature changed
- **[llvm]** OptBisect shouldRunPass signature changed
- **[llvm]** OptBisect Disabled changed to constexpr
- **[llvm]** OptBisect LastBisectNum changed to mutable
- **[llvm]** ConvertUTF functions marked with LLVM_ABI
- **[llvm]** Error errorCodeToError marked with LLVM_ABI
- **[llvm]** FileSystem equivalent marked with LLVM_ABI
- **[llvm]** JSON operator== marked with LLVM_ABI
- **[llvm]** JSON Path::report marked with LLVM_ABI
- **[llvm]** KnownFPClass methods marked with LLVM_ABI
- **[llvm]** MathExtras functions made constexpr
- **[llvm]** Path iterator friends marked with LLVM_ABI
- **[llvm]** ProgramStack functions marked with LLVM_ABI
- **[llvm]** ScopedPrinter HexNumber and FlagEntry support enums
- **[llvm]** Signals header refactored with stack trace support
- **[llvm]** TextEncoding create methods marked with LLVM_ABI
- **[llvm]** Timer PrintStatisticsJSON marked with LLVM_ABI
- **[llvm]** Compiler.h LLVM_ABI macros refactored
- **[mlir]** ControlFlowToLLVM populateAssertToLLVMConversionPattern signature changed
- **[mlir]** FuncToLLVM ConvertFuncToLLVM header requires SymbolTableCollection forward declaration
- **[mlir]** LLVMCommon PrintCallHelper signature changed
- **[mlir]** MemRefToLLVM header requires SymbolTableCollection forward declaration
- **[mlir]** Conversion Passes header includes XeVMToLLVM
- **[mlir]** AMDGPU Passes AmdgpuTransferReadToLoadPass renamed to AmdgpuMaskedloadToLoadPass
- **[mlir]** Affine IR AffineOps helper functions signature changed
- **[mlir]** Affine Utils replaceAllMemRefUsesWith signature changed
- **[mlir]** Arith IR ConstantOp build methods signature changed
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
- **[mlir]** Bufferization BufferizableOpInterface FailureOr<BaseMemRefType> changed to FailureOr<BufferLikeType>
- **[mlir]** Bufferization UnstructuredControlFlow FailureOr<BaseMemRefType> changed to FailureOr<BufferLikeType>
- **[mlir]** GPU TransformOps blockDims parameter renamed to blockSizes
- **[mlir]** GPU Utils IdBuilderResult refactored with predicateOps

*Full analysis: see `analysis.md`*