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
  - New: `mlir/include/mlir/Dialect/GPU/IR/GPUOps.td (gpu.warp_execute_on_lane_0)`
  - Grep patterns: warp_execute_on_lane_0, WarpExecuteOnLane0Op, gpu::WarpExecuteOnLane0Op
- **[mlir]** VectorDistribution header updated to use gpu::WarpExecuteOnLane0Op
  - Old: `mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (WarpExecuteOnLane0Op)`
  - New: `mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (gpu::WarpExecuteOnLane0Op)`
  - Grep patterns: moveScalarUniformCode, WarpExecuteOnLane0Op, gpu::WarpExecuteOnLane0Op
- **[mlir]** FileLineColLoc location attribute refactored to support ranges
  - Old: `mlir/include/mlir/IR/BuiltinLocationAttributes.td (FileLineColLoc with line/column)`
  - New: `mlir/include/mlir/IR/BuiltinLocationAttributes.td (FileLineColLoc with start_line/start_column/end_line/end_column)`
  - Grep patterns: FileLineColLoc, FileLineColRange, getStartLine, getStartColumn, getEndLine, getEndColumn
- **[mlir]** pybind11 minimum version requirement increased
  - Old: `mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.9)`
  - New: `mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.10)`
  - Grep patterns: find_package(pybind11, pybind11_VERSION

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
GREP_PATTERNS: ConvertToLLVMAttrInterface, ConvertToLLVMOpInterface, populateOpConvertToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU warp distribution moved from Vector dialect to GPU dialect
OLD_API: mlir/include/mlir/Dialect/Vector/IR/VectorOps.td (warp_execute_on_lane_0)
NEW_API: mlir/include/mlir/Dialect/GPU/IR/GPUOps.td (gpu.warp_execute_on_lane_0)
GREP_PATTERNS: warp_execute_on_lane_0, WarpExecuteOnLane0Op, gpu::WarpExecuteOnLane0Op
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorDistribution header updated to use gpu::WarpExecuteOnLane0Op
OLD_API: mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (WarpExecuteOnLane0Op)
NEW_API: mlir/include/mlir/Dialect/Vector/Transforms/VectorDistribution.h (gpu::WarpExecuteOnLane0Op)
GREP_PATTERNS: moveScalarUniformCode, WarpExecuteOnLane0Op, gpu::WarpExecuteOnLane0Op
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
SUMMARY: New affine loop utility function for counting invariant loops
OLD_API: (no prior function)
NEW_API: mlir/include/mlir/Dialect/Affine/LoopUtils.h (numEnclosingInvariantLoops)
GREP_PATTERNS: numEnclosingInvariantLoops
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New affine pass for expanding index operations as affine patterns
OLD_API: mlir/include/mlir/Dialect/Affine/Passes.h (createAffineExpandIndexOpsPass)
NEW_API: mlir/include/mlir/Dialect/Affine/Passes.h (createAffineExpandIndexOpsAsAffinePass)
GREP_PATTERNS: createAffineExpandIndexOpsAsAffinePass, AffineExpandIndexOpsAsAffine, populateAffineExpandIndexOpsAsAffinePatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MutableType trait added to type system
OLD_API: (no prior trait)
NEW_API: mlir/include/mlir/IR/AttrTypeBase.td (def MutableType)
GREP_PATTERNS: MutableType, IsMutable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect interface registration function added
OLD_API: (no prior registration)
NEW_API: mlir/include/mlir/Conversion/GPUCommon/GPUToLLVM.h (registerConvertGpuToLLVMInterface)
GREP_PATTERNS: registerConvertGpuToLLVMInterface, registerConvertGpuToNVVMInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToNVVM type converter configuration function added
OLD_API: (no prior function)
NEW_API: mlir/include/mlir/Conversion/GPUToNVVM/GPUToNVVMPass.h (configureGpuToNVVMTypeConverter)
GREP_PATTERNS: configureGpuToNVVMTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: pybind11 minimum version requirement increased
OLD_API: mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.9)
NEW_API: mlir/cmake/modules/MLIRDetectPythonEnv.cmake (pybind11 2.10)
GREP_PATTERNS: find_package(pybind11, pybind11_VERSION
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake policy CMP0179 added for static library deduplication
OLD_API: cmake/Modules/CMakePolicy.cmake (CMP0156 only)
NEW_API: cmake/Modules/CMakePolicy.cmake (CMP0156 and CMP0179)
GREP_PATTERNS: CMP0179, CMP0156
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New filter_to_vector template functions added to SmallVectorExtras
OLD_API: (no prior function)
NEW_API: llvm/include/llvm/ADT/SmallVectorExtras.h (filter_to_vector)
GREP_PATTERNS: filter_to_vector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SparseSet Deleter struct added for memory management
OLD_API: llvm/include/llvm/ADT/SparseSet.h (no Deleter)
NEW_API: llvm/include/llvm/ADT/SparseSet.h (struct Deleter)
GREP_PATTERNS: SparseSet::Deleter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New containsNonLocalTargetExtType methods added to Type system
OLD_API: llvm/include/llvm/IR/Type.h (no containsNonLocalTargetExtType)
NEW_API: llvm/include/llvm/IR/Type.h (containsNonLocalTargetExtType methods)
GREP_PATTERNS: containsNonLocalTargetExtType, SCDB_ContainsNonLocalTargetExtType, SCDB_NotContainsNonLocalTargetExtType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New isFPDivRem instruction classification method
OLD_API: llvm/include/llvm/IR/Instruction.h (no isFPDivRem)
NEW_API: llvm/include/llvm/IR/Instruction.h (isFPDivRem method)
GREP_PATTERNS: isFPDivRem
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module move assignment operator added
OLD_API: llvm/include/llvm/IR/Module.h (no move assignment)
NEW_API: llvm/include/llvm/IR/Module.h (Module &operator=(Module &&Other))
GREP_PATTERNS: Module::operator=
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch Select matcher extended with commutative variant
OLD_API: llvm/include/llvm/IR/PatternMatch.h (ThreeOps_match without CommutableOp2Op3)
NEW_API: llvm/include/llvm/IR/PatternMatch.h (ThreeOps_match with CommutableOp2Op3 template parameter, m_c_Select)
GREP_PATTERNS: m_c_Select, CommutableOp2Op3, ThreeOps_match
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New AMDGPUMfmaScaleIntrinsic class added
OLD_API: llvm/include/llvm/IR/IntrinsicsAMDGPU.td (no AMDGPUMfmaScaleIntrinsic)
NEW_API: llvm/include/llvm/IR/IntrinsicsAMDGPU.td (class AMDGPUMfmaScaleIntrinsic)
GREP_PATTERNS: AMDGPUMfmaScaleIntrinsic
---