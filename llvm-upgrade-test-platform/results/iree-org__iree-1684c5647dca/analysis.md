# LLVM Changelog Analysis
**From:** dfbfc0594887
**To:** be81df25178f

## Breaking Changes

- **[mlir]** Vector dialect disables scalable vector support in from_elements operation
  - Old: `Vector_FromElementsOp results type AnyVectorOfAnyRank`
  - New: `Vector_FromElementsOp results type AnyFixedVectorOfAnyRank`
  - Grep patterns: from_elements, AnyVectorOfAnyRank, AnyFixedVectorOfAnyRank
- **[mlir]** Vector dialect disables scalable vector support in expandload operation mask parameter
  - Old: `Vector_ExpandLoadOp mask parameter VectorOfNonZeroRankOf<[I1]>`
  - New: `Vector_ExpandLoadOp mask parameter FixedVectorOfNonZeroRankOf<[I1]>`
  - Grep patterns: expandload, VectorOfNonZeroRankOf, FixedVectorOfNonZeroRankOf
- **[mlir]** GPU dialect adds AffineScope trait to gpu.func operation
  - Old: `GPU_GPUFuncOp traits [HasParent<"GPUModuleOp">, AutomaticAllocationScope, FunctionOpInterface, IsolatedFromAbove]`
  - New: `GPU_GPUFuncOp traits [HasParent<"GPUModuleOp">, AutomaticAllocationScope, FunctionOpInterface, IsolatedFromAbove, AffineScope]`
  - Grep patterns: GPU_GPUFuncOp, gpu.func, AffineScope
- **[llvm]** CMake GetHostTriple.cmake updated to support Clang on Windows
  - Old: `if( MSVC ) ... else( MSVC ) ... endif( MSVC )`
  - New: `if( MSVC OR (CMAKE_SYSTEM_NAME STREQUAL "Windows" AND CMAKE_C_COMPILER_ID MATCHES "Clang" AND NOT MINGW AND NOT MSYS)) ... else() ... endif()`
  - Grep patterns: GetHostTriple.cmake, CMAKE_SYSTEM_NAME, CMAKE_C_COMPILER_ID
- **[llvm]** BitmaskEnum adds bitshift operators to detail namespace
  - Old: `No bitshift operators in BitmaskEnumDetail`
  - New: `operator<<, operator>>, operator<<=, operator>>= added to BitmaskEnumDetail`
  - Grep patterns: BitmaskEnum, operator<<, operator>>, BitmaskEnumDetail
- **[llvm]** Error.h ErrorAsOutParameter constructor signature change
  - Old: `ErrorAsOutParameter(Error &Err)`
  - New: `ErrorAsOutParameter(Error &Err) with explicit initialization`
  - Grep patterns: ErrorAsOutParameter, Error.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect disables scalable vector support in from_elements operation
OLD_API: Vector_FromElementsOp results type AnyVectorOfAnyRank
NEW_API: Vector_FromElementsOp results type AnyFixedVectorOfAnyRank
GREP_PATTERNS: from_elements, AnyVectorOfAnyRank, AnyFixedVectorOfAnyRank
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect disables scalable vector support in expandload operation mask parameter
OLD_API: Vector_ExpandLoadOp mask parameter VectorOfNonZeroRankOf<[I1]>
NEW_API: Vector_ExpandLoadOp mask parameter FixedVectorOfNonZeroRankOf<[I1]>
GREP_PATTERNS: expandload, VectorOfNonZeroRankOf, FixedVectorOfNonZeroRankOf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect adds AffineScope trait to gpu.func operation
OLD_API: GPU_GPUFuncOp traits [HasParent<"GPUModuleOp">, AutomaticAllocationScope, FunctionOpInterface, IsolatedFromAbove]
NEW_API: GPU_GPUFuncOp traits [HasParent<"GPUModuleOp">, AutomaticAllocationScope, FunctionOpInterface, IsolatedFromAbove, AffineScope]
GREP_PATTERNS: GPU_GPUFuncOp, gpu.func, AffineScope
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake GetHostTriple.cmake updated to support Clang on Windows
OLD_API: if( MSVC ) ... else( MSVC ) ... endif( MSVC )
NEW_API: if( MSVC OR (CMAKE_SYSTEM_NAME STREQUAL "Windows" AND CMAKE_C_COMPILER_ID MATCHES "Clang" AND NOT MINGW AND NOT MSYS)) ... else() ... endif()
GREP_PATTERNS: GetHostTriple.cmake, MSVC, CMAKE_SYSTEM_NAME, CMAKE_C_COMPILER_ID
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitmaskEnum adds bitshift operators to detail namespace
OLD_API: No bitshift operators in BitmaskEnumDetail
NEW_API: operator<<, operator>>, operator<<=, operator>>= added to BitmaskEnumDetail
GREP_PATTERNS: BitmaskEnum, operator<<, operator>>, BitmaskEnumDetail
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error.h ErrorAsOutParameter constructor signature change
OLD_API: ErrorAsOutParameter(Error &Err)
NEW_API: ErrorAsOutParameter(Error &Err) with explicit initialization
GREP_PATTERNS: ErrorAsOutParameter, Error.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New type constraint FixedVectorOfNonZeroRankOf added to CommonTypeConstraints
OLD_API: VectorOfNonZeroRankOf<list<Type> allowedTypes>
NEW_API: FixedVectorOfNonZeroRankOf<list<Type> allowedTypes>
GREP_PATTERNS: FixedVectorOfNonZeroRankOf, CommonTypeConstraints.td, VectorOfNonZeroRankOf
---