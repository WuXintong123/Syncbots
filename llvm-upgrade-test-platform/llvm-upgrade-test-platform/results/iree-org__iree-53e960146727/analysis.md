# LLVM Changelog Analysis
**From:** 58f1b107d7a3
**To:** 534730273092

## Breaking Changes

- **[mlir]** LLVMStructType moved from header to ODS definition
  - Old: `mlir/include/mlir/Dialect/LLVMIR/LLVMTypes.h (class LLVMStructType)`
  - New: `mlir/include/mlir/Dialect/LLVMIR/LLVMTypes.td (def LLVMStructType)`
  - Grep patterns: LLVMStructType, getIdentified, getLiteral, getOpaque, setBody, isPacked, isIdentified, isOpaque, isInitialized, getName, getBody
- **[mlir]** GPU warp distribution moved from Vector dialect to GPU dialect
  - Old: `mlir/include/mlir/Dialect/Vector/IR/VectorOps.td (warp_execute_on_lane_0)`
  - New: `mlir/include/mlir/Dialect/GPU/IR/GPUOps.td (warp_execute_on_lane_0)`
  - Grep patterns: warp_execute_on_lane_0, WarpExecuteOnLane0Op, isDefinedOutsideOfRegion
- **[mlir]** VectorDistribution header updated to use gpu::WarpExecuteOnLane0Op
  - Old: `mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (WarpExecuteOnLane0Op)`
  - New: `mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (gpu::WarpExecuteOnLane0Op)`
  - Grep patterns: WarpExecuteOnLane0Op, moveScalarUniformCode, WarpAllocationFn
- **[mlir]** FileLineColLoc location attribute refactored to support ranges
  - Old: `mlir/include/mlir/IR/BuiltinLocationAttributes.td (FileLineColLoc with line/column)`
  - New: `mlir/include/mlir/IR/BuiltinLocationAttributes.td (FileLineColLoc with start_line/start_column/end_line/end_column)`
  - Grep patterns: FileLineColLoc, FileLineColRange, getStartLine, getStartColumn, getEndLine, getEndColumn
- **[mlir]** pybind11 minimum version requirement increased to 2.10
  - Old: `mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.9)`
  - New: `mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.10)`
  - Grep patterns: find_package(pybind11, pybind11_VERSION
- **[llvm]** Type system extended with containsNonLocalTargetExtType checks
  - Old: `llvm/include/llvm/IR/Type.h (no containsNonLocalTargetExtType)`
  - New: `llvm/include/llvm/IR/Type.h (containsNonLocalTargetExtType methods)`
  - Grep patterns: containsNonLocalTargetExtType, SCDB_ContainsNonLocalTargetExtType, SCDB_NotContainsNonLocalTargetExtType
- **[llvm]** Instruction class extended with isFPDivRem methods
  - Old: `llvm/include/llvm/IR/Instruction.h (no isFPDivRem)`
  - New: `llvm/include/llvm/IR/Instruction.h (isFPDivRem instance and static methods)`
  - Grep patterns: isFPDivRem, Instruction
- **[llvm]** Module class now has move assignment operator
  - Old: `llvm/include/llvm/IR/Module.h (no operator=)`
  - New: `llvm/include/llvm/IR/Module.h (Module &operator=(Module &&Other))`
  - Grep patterns: operator=
- **[llvm]** AMDGPU intrinsics extended with AMDGPUMfmaScaleIntrinsic class
  - Old: `llvm/include/llvm/IR/IntrinsicsAMDGPU.td (no AMDGPUMfmaScaleIntrinsic)`
  - New: `llvm/include/llvm/IR/IntrinsicsAMDGPU.td (class AMDGPUMfmaScaleIntrinsic)`
  - Grep patterns: AMDGPUMfmaScaleIntrinsic, IntrinsicsAMDGPU
- **[mlir]** BuiltinDialectBytecode updated with FileLineColRange encoding
  - Old: `mlir/include/mlir/IR/BuiltinDialectBytecode.td (no FileLineColRange bytecode)`
  - New: `mlir/include/mlir/IR/BuiltinDialectBytecode.td (FileLineColRange bytecode definitions)`
  - Grep patterns: FileLineColRange, BuiltinDialectBytecode, SmallVector
- **[mlir]** Location.h extended with FileLineColLoc class and FileLineColRange support
  - Old: `mlir/include/mlir/IR/Location.h (no FileLineColLoc or FileLineColRange)`
  - New: `mlir/include/mlir/IR/Location.h (FileLineColLoc class, FileLineColRange base, getStartLine, getStartColumn, getEndLine, getEndColumn)`
  - Grep patterns: FileLineColLoc, FileLineColRange, getStartLine, getStartColumn, getEndLine, getEndColumn

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMStructType moved from header to ODS definition
OLD_API: mlir/include/mlir/Dialect/LLVMIR/LLVMTypes.h (class LLVMStructType)
NEW_API: mlir/include/mlir/Dialect/LLVMIR/LLVMTypes.td (def LLVMStructType)
GREP_PATTERNS: LLVMStructType, getIdentified, getLiteral, getOpaque, setBody, isPacked, isIdentified, isOpaque, isInitialized, getName, getBody
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New ConvertToLLVM interfaces added for attribute and operation conversion
OLD_API: (no prior interface)
NEW_API: mlir/include/mlir/Conversion/ConvertToLLVM/ToLLVMInterface.h, ConvertToLLVMAttrInterface, ConvertToLLVMOpInterface
GREP_PATTERNS: ConvertToLLVMAttrInterface, ConvertToLLVMOpInterface, populateOpConvertToLLVMConversionPatterns, ToLLVMInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU warp distribution moved from Vector dialect to GPU dialect
OLD_API: mlir/include/mlir/Dialect/Vector/IR/VectorOps.td (warp_execute_on_lane_0)
NEW_API: mlir/include/mlir/Dialect/GPU/IR/GPUOps.td (warp_execute_on_lane_0)
GREP_PATTERNS: warp_execute_on_lane_0, WarpExecuteOnLane0Op, isDefinedOutsideOfRegion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorDistribution header updated to use gpu::WarpExecuteOnLane0Op
OLD_API: mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (WarpExecuteOnLane0Op)
NEW_API: mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (gpu::WarpExecuteOnLane0Op)
GREP_PATTERNS: WarpExecuteOnLane0Op, moveScalarUniformCode, WarpAllocationFn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FileLineColLoc location attribute refactored to support ranges
OLD_API: mlir/include/mlir/IR/BuiltinLocationAttributes.td (FileLineColLoc with line/column)
NEW_API: mlir/include/mlir/IR/BuiltinLocationAttributes.td (FileLineColLoc with start_line/start_column/end_line/end_column)
GREP_PATTERNS: FileLineColLoc, FileLineColRange, getStartLine, getStartColumn, getEndLine, getEndColumn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New affine loop utility function numEnclosingInvariantLoops added
OLD_API: (no prior function)
NEW_API: mlir/include/mlir/Dialect/Affine/LoopUtils.h (numEnclosingInvariantLoops)
GREP_PATTERNS: numEnclosingInvariantLoops, OpOperand
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New pass createAffineExpandIndexOpsAsAffinePass added
OLD_API: mlir/include/mlir/Dialect/Affine/Passes.h (createAffineExpandIndexOpsPass only)
NEW_API: mlir/include/mlir/Dialect/Affine/Passes.h (createAffineExpandIndexOpsAsAffinePass)
GREP_PATTERNS: createAffineExpandIndexOpsAsAffinePass, AffineExpandIndexOpsAsAffine
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU conversion interface registration functions added
OLD_API: (no prior registration)
NEW_API: mlir/include/mlir/Conversion/GPUCommon/GPUToLLVM.h (registerConvertGpuToLLVMInterface), mlir/include/mlir/Conversion/GPUToNVVM/GPUToNVVM.h (registerConvertGpuToNVVMInterface)
GREP_PATTERNS: registerConvertGpuToLLVMInterface, registerConvertGpuToNVVMInterface, DialectRegistry
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToNVVMPass header added with configureGpuToNVVMTypeConverter function
OLD_API: (no prior header)
NEW_API: mlir/include/mlir/Conversion/GPUToNVVM/GPUToNVVMPass.h (configureGpuToNVVMTypeConverter)
GREP_PATTERNS: configureGpuToNVVMTypeConverter, LLVMTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: pybind11 minimum version requirement increased to 2.10
OLD_API: mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.9)
NEW_API: mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.10)
GREP_PATTERNS: find_package(pybind11, pybind11_VERSION
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake policy CMP0179 added for static library deduplication
OLD_API: cmake/Modules/CMakePolicy.cmake (CMP0156 only)
NEW_API: cmake/Modules/CMakePolicy.cmake (CMP0156 and CMP0179)
GREP_PATTERNS: CMP0179, cmake_policy, De-duplication
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New filter_to_vector template functions added to SmallVectorExtras
OLD_API: (no prior function)
NEW_API: llvm/include/llvm/ADT/SmallVectorExtras.h (filter_to_vector with optional Size parameter)
GREP_PATTERNS: filter_to_vector, SmallVectorExtras, PredicateFn
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SparseSet Deleter struct added for memory management
OLD_API: llvm/include/llvm/ADT/SparseSet.h (no Deleter)
NEW_API: llvm/include/llvm/ADT/SparseSet.h (struct Deleter with operator())
GREP_PATTERNS: SparseSet, Deleter, free
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type system extended with containsNonLocalTargetExtType checks
OLD_API: llvm/include/llvm/IR/Type.h (no containsNonLocalTargetExtType)
NEW_API: llvm/include/llvm/IR/Type.h (containsNonLocalTargetExtType methods)
GREP_PATTERNS: containsNonLocalTargetExtType, SCDB_ContainsNonLocalTargetExtType, SCDB_NotContainsNonLocalTargetExtType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction class extended with isFPDivRem methods
OLD_API: llvm/include/llvm/IR/Instruction.h (no isFPDivRem)
NEW_API: llvm/include/llvm/IR/Instruction.h (isFPDivRem instance and static methods)
GREP_PATTERNS: isFPDivRem, Instruction
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module class now has move assignment operator
OLD_API: llvm/include/llvm/IR/Module.h (no operator=)
NEW_API: llvm/include/llvm/IR/Module.h (Module &operator=(Module &&Other))
GREP_PATTERNS: Module, operator=, move
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch extended with commutable Select pattern matching
OLD_API: llvm/include/llvm/IR/PatternMatch.h (ThreeOps_match without CommutableOp2Op3)
NEW_API: llvm/include/llvm/IR/PatternMatch.h (ThreeOps_match with CommutableOp2Op3 template parameter, m_c_Select function)
GREP_PATTERNS: ThreeOps_match, m_c_Select, CommutableOp2Op3, PatternMatch
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsics extended with AMDGPUMfmaScaleIntrinsic class
OLD_API: llvm/include/llvm/IR/IntrinsicsAMDGPU.td (no AMDGPUMfmaScaleIntrinsic)
NEW_API: llvm/include/llvm/IR/IntrinsicsAMDGPU.td (class AMDGPUMfmaScaleIntrinsic)
GREP_PATTERNS: AMDGPUMfmaScaleIntrinsic, IntrinsicsAMDGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MutableType trait added to type system
OLD_API: mlir/include/mlir/IR/AttrTypeBase.td (no MutableType trait)
NEW_API: mlir/include/mlir/IR/AttrTypeBase.td (def MutableType : NativeTypeTrait)
GREP_PATTERNS: MutableType, IsMutable, NativeTypeTrait
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FileLineColRange class added to Builders header
OLD_API: mlir/include/mlir/IR/Builders.h (no FileLineColRange forward declaration)
NEW_API: mlir/include/mlir/IR/Builders.h (class FileLineColRange forward declaration)
GREP_PATTERNS: FileLineColRange, Builders
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BuiltinDialectBytecode updated with FileLineColRange encoding
OLD_API: mlir/include/mlir/IR/BuiltinDialectBytecode.td (no FileLineColRange bytecode)
NEW_API: mlir/include/mlir/IR/BuiltinDialectBytecode.td (FileLineColRange bytecode definitions)
GREP_PATTERNS: FileLineColRange, BuiltinDialectBytecode, SmallVector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Location.h extended with FileLineColLoc class and FileLineColRange support
OLD_API: mlir/include/mlir/IR/Location.h (no FileLineColLoc or FileLineColRange)
NEW_API: mlir/include/mlir/IR/Location.h (FileLineColLoc class, FileLineColRange base, getStartLine, getStartColumn, getEndLine, getEndColumn)
GREP_PATTERNS: FileLineColLoc, FileLineColRange, getStartLine, getStartColumn, getEndLine, getEndColumn, Location
---