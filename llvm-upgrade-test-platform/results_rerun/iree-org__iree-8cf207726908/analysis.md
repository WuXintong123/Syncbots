# LLVM Changelog Analysis
**From:** 04082f21dde6
**To:** 3833fdcdb01b

## Breaking Changes

- **[mlir]** Vector type constraints renamed to enforce non-zero rank
  - Old: `AnyVector`
  - New: `AnyVectorOfNonZeroRank`
  - Grep patterns: AnyVector, VectorOf<, FixedVectorOf<, ScalableVectorOf<
- **[mlir]** Vector type constraint classes renamed for clarity on rank requirements
  - Old: `VectorOf<list<Type>>`
  - New: `VectorOfNonZeroRankOf<list<Type>>`
  - Grep patterns: VectorOf<, FixedVectorOf<, ScalableVectorOf<
- **[mlir]** Fixed and scalable vector type constraints renamed to allow any rank
  - Old: `FixedVectorOf<list<Type>>`
  - New: `FixedVectorOfAnyRank<list<Type>>`
  - Grep patterns: FixedVectorOf<, ScalableVectorOf<
- **[mlir]** Scalable vector type constraint renamed to allow any rank
  - Old: `ScalableVectorOf<list<Type>>`
  - New: `ScalableVectorOfAnyRank<list<Type>>`
  - Grep patterns: ScalableVectorOf<
- **[mlir]** ArmNeon vector type predicate updated for rank flexibility
  - Old: `IsFixedVectorTypePred`
  - New: `IsFixedVectorOfAnyRankTypePred`
  - Grep patterns: IsFixedVectorTypePred
- **[mlir]** AffineMap concatenation requires explicit MLIRContext parameter
  - Old: `concatAffineMaps(ArrayRef<AffineMap> maps)`
  - New: `concatAffineMaps(ArrayRef<AffineMap> maps, MLIRContext *context)`
  - Grep patterns: concatAffineMaps
- **[mlir]** Bufferization header reorganization removes public API exports
  - Old: `mlir/Dialect/Bufferization/Transforms/Bufferize.h exports BufferizeTypeConverter`
  - New: `BufferizeTypeConverter moved to internal implementation`
  - Grep patterns: BufferizeTypeConverter, populateBufferizeMaterializationLegality, getPartialBufferizationOptions
- **[mlir]** Func dialect no longer re-exports bufferization types
  - Old: `mlir/Dialect/Func/Transforms/Passes.h includes bufferization namespace`
  - New: `Direct bufferization includes required`
  - Grep patterns: bufferization::BufferizeTypeConverter

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector type constraints renamed to enforce non-zero rank
OLD_API: AnyVector
NEW_API: AnyVectorOfNonZeroRank
GREP_PATTERNS: AnyVector, VectorOf<, FixedVectorOf<, ScalableVectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector type constraint classes renamed for clarity on rank requirements
OLD_API: VectorOf<list<Type>>
NEW_API: VectorOfNonZeroRankOf<list<Type>>
GREP_PATTERNS: VectorOf<, FixedVectorOf<, ScalableVectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Fixed and scalable vector type constraints renamed to allow any rank
OLD_API: FixedVectorOf<list<Type>>
NEW_API: FixedVectorOfAnyRank<list<Type>>
GREP_PATTERNS: FixedVectorOf<, ScalableVectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Scalable vector type constraint renamed to allow any rank
OLD_API: ScalableVectorOf<list<Type>>
NEW_API: ScalableVectorOfAnyRank<list<Type>>
GREP_PATTERNS: ScalableVectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmNeon vector type predicate updated for rank flexibility
OLD_API: IsFixedVectorTypePred
NEW_API: IsFixedVectorOfAnyRankTypePred
GREP_PATTERNS: IsFixedVectorTypePred
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineMap concatenation requires explicit MLIRContext parameter
OLD_API: concatAffineMaps(ArrayRef<AffineMap> maps)
NEW_API: concatAffineMaps(ArrayRef<AffineMap> maps, MLIRContext *context)
GREP_PATTERNS: concatAffineMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization header reorganization removes public API exports
OLD_API: mlir/Dialect/Bufferization/Transforms/Bufferize.h exports BufferizeTypeConverter
NEW_API: BufferizeTypeConverter moved to internal implementation
GREP_PATTERNS: BufferizeTypeConverter, populateBufferizeMaterializationLegality, getPartialBufferizationOptions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect no longer re-exports bufferization types
OLD_API: mlir/Dialect/Func/Transforms/Passes.h includes bufferization namespace
NEW_API: Direct bufferization includes required
GREP_PATTERNS: bufferization::BufferizeTypeConverter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsic flags header added for TMA reduction operations
OLD_API: No NVVMIntrinsicFlags.h header
NEW_API: llvm/include/llvm/IR/NVVMIntrinsicFlags.h with TMAReductionOp enum
GREP_PATTERNS: NVVMIntrinsicFlags, TMAReductionOp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsics expanded with new conversion scale intrinsic classes
OLD_API: Limited AMDGPU intrinsic class definitions
NEW_API: AMDGPUCvtScaleF32SRIntrinsic, AMDGPUCvtScaleFP4FP8BF8ToF1632Intrinsic, AMDGPUCvtScale_pk_FromFP8BF8Intrinsic and others
GREP_PATTERNS: AMDGPUCvtScale, DefaultAttrsIntrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsic tensor reduce bulk async operation support added
OLD_API: No CP_ASYNC_BULK_TENSOR_REDUCE_INTR class
NEW_API: CP_ASYNC_BULK_TENSOR_REDUCE_INTR with FlagsStartIdx calculation
GREP_PATTERNS: CP_ASYNC_BULK_TENSOR_REDUCE_INTR, FlagsStartIdx
---