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
- **[mlir]** Fixed and scalable vector type constraints renamed to indicate any rank support
  - Old: `FixedVectorOf<list<Type>>`
  - New: `FixedVectorOfAnyRank<list<Type>>`
  - Grep patterns: FixedVectorOf<, ScalableVectorOf<
- **[mlir]** Scalable vector type constraint renamed to indicate any rank support
  - Old: `ScalableVectorOf<list<Type>>`
  - New: `ScalableVectorOfAnyRank<list<Type>>`
  - Grep patterns: ScalableVectorOf<
- **[mlir]** AffineMap concatenation function signature changed to require MLIRContext
  - Old: `AffineMap concatAffineMaps(ArrayRef<AffineMap> maps)`
  - New: `AffineMap concatAffineMaps(ArrayRef<AffineMap> maps, MLIRContext *context)`
  - Grep patterns: concatAffineMaps
- **[mlir]** BufferizationTypeConverter and related APIs removed from public headers
  - Old: `mlir::Dialect::Bufferization::Transforms::BufferizationTypeConverter`
  - New: `Use BufferizableOpInterface directly or DialectConversion infrastructure`
  - Grep patterns: BufferizationTypeConverter, populateBufferizeMaterializationLegality, getPartialBufferizationOptions
- **[mlir]** Bufferization header reorganization - Bufferize.h split into IR and Transforms
  - Old: `mlir/Dialect/Bufferization/Transforms/Bufferize.h`
  - New: `mlir/Dialect/Bufferization/IR/BufferizableOpInterface.h or mlir/Transforms/DialectConversion.h`
  - Grep patterns: Bufferize.h, BufferizationOptions
- **[mlir]** Func dialect no longer re-exports BufferizationTypeConverter
  - Old: `mlir::bufferization::BufferizeTypeConverter (via Func/Transforms/Passes.h)`
  - New: `Include directly from Bufferization dialect or use DialectConversion`
  - Grep patterns: BufferizeTypeConverter, Func/Transforms/Passes.h
- **[mlir]** ARM SME and Vector dialect mask operands now require non-zero rank vectors
  - Old: `Optional<AnyVector>:$mask, Optional<AnyVector>:$acc`
  - New: `Optional<AnyVectorOfNonZeroRank>:$mask, Optional<AnyVectorOfNonZeroRank>:$acc`
  - Grep patterns: ArmSMEOps.td, VectorOps.td, Optional<AnyVector>, Optional<VectorOf<
- **[mlir]** Vector dialect mask constraints updated to use non-zero rank type
  - Old: `Optional<VectorOf<[I1]>>:$mask`
  - New: `Optional<VectorOfNonZeroRankOf<[I1]>>:$mask`
  - Grep patterns: VectorOps.td, VectorOf<\[I1\]>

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
SUMMARY: Fixed and scalable vector type constraints renamed to indicate any rank support
OLD_API: FixedVectorOf<list<Type>>
NEW_API: FixedVectorOfAnyRank<list<Type>>
GREP_PATTERNS: FixedVectorOf<, ScalableVectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Scalable vector type constraint renamed to indicate any rank support
OLD_API: ScalableVectorOf<list<Type>>
NEW_API: ScalableVectorOfAnyRank<list<Type>>
GREP_PATTERNS: ScalableVectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineMap concatenation function signature changed to require MLIRContext
OLD_API: AffineMap concatAffineMaps(ArrayRef<AffineMap> maps)
NEW_API: AffineMap concatAffineMaps(ArrayRef<AffineMap> maps, MLIRContext *context)
GREP_PATTERNS: concatAffineMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BufferizationTypeConverter and related APIs removed from public headers
OLD_API: mlir::Dialect::Bufferization::Transforms::BufferizationTypeConverter
NEW_API: Use BufferizableOpInterface directly or DialectConversion infrastructure
GREP_PATTERNS: BufferizationTypeConverter, populateBufferizeMaterializationLegality, getPartialBufferizationOptions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization header reorganization - Bufferize.h split into IR and Transforms
OLD_API: mlir/Dialect/Bufferization/Transforms/Bufferize.h
NEW_API: mlir/Dialect/Bufferization/IR/BufferizableOpInterface.h or mlir/Transforms/DialectConversion.h
GREP_PATTERNS: Bufferize.h, BufferizationOptions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect no longer re-exports BufferizationTypeConverter
OLD_API: mlir::bufferization::BufferizeTypeConverter (via Func/Transforms/Passes.h)
NEW_API: Include directly from Bufferization dialect or use DialectConversion
GREP_PATTERNS: BufferizeTypeConverter, Func/Transforms/Passes.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New AMDGPU intrinsic classes added for FP8/BF8 conversion operations
OLD_API: N/A
NEW_API: AMDGPUCvtScaleF32SRIntrinsic, AMDGPUCvtScaleFP4FP8BF8ToF1632Intrinsic, AMDGPUCvtScale_pk_FromFP8BF8Intrinsic, AMDGPUCvtScaleF16BF16ToFP8BF8TiedInputIntrinsic, AMDGPUCvtScaleF32ToFP8BF8TiedInputIntrinsic, AMDGPUCvtScaleFP8BF8ToF16TiedInputIntrinsic, AMDGPUCvtScaleF32ToFP4Intrinsic, AMDGPUCvtScaleF16ToFP4TiedInputIntrinsic, AMDGPUCvtScaleBF16F16F32SRToFP4BF8F8TiedInputIntrinsic, AMDGPUCvtScaleSRF32ToBF16F16TiedInputIntrinsic
GREP_PATTERNS: AMDGPUCvtScale, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New NVVM intrinsic header for TMA reduction operations
OLD_API: N/A
NEW_API: llvm/include/llvm/IR/NVVMIntrinsicFlags.h with TMAReductionOp enum
GREP_PATTERNS: NVVMIntrinsicFlags.h, TMAReductionOp, CP_ASYNC_BULK_TENSOR_REDUCE_INTR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ARM SME and Vector dialect mask operands now require non-zero rank vectors
OLD_API: Optional<AnyVector>:$mask, Optional<AnyVector>:$acc
NEW_API: Optional<AnyVectorOfNonZeroRank>:$mask, Optional<AnyVectorOfNonZeroRank>:$acc
GREP_PATTERNS: ArmSMEOps.td, VectorOps.td, Optional<AnyVector>, Optional<VectorOf<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect mask constraints updated to use non-zero rank type
OLD_API: Optional<VectorOf<[I1]>>:$mask
NEW_API: Optional<VectorOfNonZeroRankOf<[I1]>>:$mask
GREP_PATTERNS: VectorOps.td, VectorOf<\[I1\]>
---