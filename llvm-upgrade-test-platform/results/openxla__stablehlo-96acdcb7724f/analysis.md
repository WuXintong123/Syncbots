# LLVM Changelog Analysis
**From:** 42a8ff877d47
**To:** 2bc22ea02edd

## Breaking Changes

- **[mlir]** Add visitBlockTransfer hook to dense dataflow analyses for customizing block-to-block lattice propagation
  - Old: `join(after, *getLatticeFor(point, getProgramPointAfter(predecessor->getTerminator())))`
  - New: `visitBlockTransfer(block, point, predecessor, before, after)`
  - Grep patterns: getLatticeFor.*getProgramPointAfter, join.*getLatticeFor.*getProgramPointAfter
- **[mlir]** Migrate from deprecated APInt constructor to ArrayRef-based constructor
  - Old: `APInt(typeSizeInBits, intValue.getNumWords(), intValue.getRawData())`
  - New: `APInt(typeSizeInBits, ArrayRef(intValue.getRawData(), intValue.getNumWords()))`
  - Grep patterns: APInt.*getNumWords.*getRawData, APInt.*getRawData
- **[llvm]** Replace typedef with using declarations in APFloat and APInt classes
  - Old: `typedef int32_t ExponentType`
  - New: `using ExponentType = int32_t`
  - Grep patterns: typedef.*ExponentType, typedef.*WordType, typedef.*IEEEFloat, typedef.*DoubleAPFloat
- **[llvm]** Deprecate APInt constructor with raw array parameter
  - Old: `APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])`
  - New: `Use other APInt constructors or ArrayRef-based alternatives`
  - Grep patterns: APInt.*numWords.*bigVal, APInt.*uint64_t.*\[\]

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add visitBlockTransfer hook to dense dataflow analyses for customizing block-to-block lattice propagation
OLD_API: join(after, *getLatticeFor(point, getProgramPointAfter(predecessor->getTerminator())))
NEW_API: visitBlockTransfer(block, point, predecessor, before, after)
GREP_PATTERNS: getLatticeFor.*getProgramPointAfter, join.*getLatticeFor.*getProgramPointAfter
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Migrate from deprecated APInt constructor to ArrayRef-based constructor
OLD_API: APInt(typeSizeInBits, intValue.getNumWords(), intValue.getRawData())
NEW_API: APInt(typeSizeInBits, ArrayRef(intValue.getRawData(), intValue.getNumWords()))
GREP_PATTERNS: APInt.*getNumWords.*getRawData, APInt.*getRawData
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Replace typedef with using declarations in APFloat and APInt classes
OLD_API: typedef int32_t ExponentType
NEW_API: using ExponentType = int32_t
GREP_PATTERNS: typedef.*ExponentType, typedef.*WordType, typedef.*IEEEFloat, typedef.*DoubleAPFloat
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Deprecate APInt constructor with raw array parameter
OLD_API: APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])
NEW_API: Use other APInt constructors or ArrayRef-based alternatives
GREP_PATTERNS: APInt.*numWords.*bigVal, APInt.*uint64_t.*\[\]
---