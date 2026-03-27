# LLVM Changelog Analysis
**From:** 8041c1154801
**To:** e700f157026b

## Breaking Changes

- **[mlir]** Add visitBlockTransfer hook to dense dataflow analyses for customizing block-to-block lattice propagation
  - Old: `join(after, *getLatticeFor(point, getProgramPointAfter(predecessor->getTerminator())))`
  - New: `visitBlockTransfer(block, point, predecessor, before, after)`
  - Grep patterns: visitBlockTransfer, AbstractDenseForwardDataFlowAnalysis, AbstractDenseBackwardDataFlowAnalysis
- **[llvm]** Deprecate APInt constructor taking raw array pointer in favor of ArrayRef-based constructors
  - Old: `APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])`
  - New: `APInt(unsigned numBits, ArrayRef<uint64_t> bigVal)`
  - Grep patterns: APInt.*numWords.*bigVal, APInt.*unsigned.*unsigned.*uint64_t
- **[mlir]** Fix APInt construction in MLIR parser to use ArrayRef instead of raw pointer
  - Old: `APInt(typeSizeInBits, intValue.getNumWords(), intValue.getRawData())`
  - New: `APInt(typeSizeInBits, ArrayRef(intValue.getRawData(), intValue.getNumWords()))`
  - Grep patterns: APInt.*getNumWords.*getRawData, parseFloatFromIntegerLiteral
- **[llvm]** Replace typedef with using declarations in APFloat and APInt classes
  - Old: `typedef int32_t ExponentType`
  - New: `using ExponentType = int32_t`
  - Grep patterns: typedef.*ExponentType, typedef.*WordType, typedef.*IEEEFloat

## Other Changes

- **[llvm]** Add PYTHON_EXECUTABLE to cross-compilation CMake configuration

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add visitBlockTransfer hook to dense dataflow analyses for customizing block-to-block lattice propagation
OLD_API: join(after, *getLatticeFor(point, getProgramPointAfter(predecessor->getTerminator())))
NEW_API: visitBlockTransfer(block, point, predecessor, before, after)
GREP_PATTERNS: visitBlockTransfer, AbstractDenseForwardDataFlowAnalysis, AbstractDenseBackwardDataFlowAnalysis
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Deprecate APInt constructor taking raw array pointer in favor of ArrayRef-based constructors
OLD_API: APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])
NEW_API: APInt(unsigned numBits, ArrayRef<uint64_t> bigVal)
GREP_PATTERNS: APInt.*numWords.*bigVal, APInt.*unsigned.*unsigned.*uint64_t
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Fix APInt construction in MLIR parser to use ArrayRef instead of raw pointer
OLD_API: APInt(typeSizeInBits, intValue.getNumWords(), intValue.getRawData())
NEW_API: APInt(typeSizeInBits, ArrayRef(intValue.getRawData(), intValue.getNumWords()))
GREP_PATTERNS: APInt.*getNumWords.*getRawData, parseFloatFromIntegerLiteral
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Replace typedef with using declarations in APFloat and APInt classes
OLD_API: typedef int32_t ExponentType
NEW_API: using ExponentType = int32_t
GREP_PATTERNS: typedef.*ExponentType, typedef.*WordType, typedef.*IEEEFloat
---

---
CATEGORY: enhancement
COMPONENT: llvm
SUMMARY: Add PYTHON_EXECUTABLE to cross-compilation CMake configuration
OLD_API: N/A
NEW_API: -DPYTHON_EXECUTABLE="${PYTHON_EXECUTABLE}"
GREP_PATTERNS: PYTHON_EXECUTABLE, CrossCompile.cmake
---