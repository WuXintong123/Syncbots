# LLVM Changelog Analysis
**From:** d78ff5f6a9c1
**To:** eda3e96b401a

## Breaking Changes

- **[mlir]** Remove redundant return statements in virtual functions
  - Old: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }`
  - New: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}`
  - Grep patterns: buildOperationEquivalentLatticeAnchor, return;
- **[mlir]** Remove redundant return statements in virtual functions
  - Old: `virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }`
  - New: `virtual void initializeEquivalentLatticeAnchor(Operation *top) {}`
  - Grep patterns: initializeEquivalentLatticeAnchor, return;
- **[llvm]** Add LLVM_ABI annotations to APFixedPoint methods
  - Old: `FixedPointSemantics getCommonSemantics`
  - New: `LLVM_ABI FixedPointSemantics getCommonSemantics`
  - Grep patterns: getCommonSemantics, FixedPointSemantics, LLVM_ABI

## Other Changes

- **[mlir]** Expand liveness analysis to mark return-like ops as live
- **[mlir]** Fix incomplete else block in IntegerRelation constraint removal
- **[llvm]** Add ICU and iconv support configuration options

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Remove redundant return statements in virtual functions
OLD_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }
NEW_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}
GREP_PATTERNS: buildOperationEquivalentLatticeAnchor, return;
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Remove redundant return statements in virtual functions
OLD_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }
NEW_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) {}
GREP_PATTERNS: initializeEquivalentLatticeAnchor, return;
---

---
CATEGORY: enhancement
COMPONENT: mlir
SUMMARY: Expand liveness analysis to mark return-like ops as live
OLD_API: if (!isMemoryEffectFree(op))
NEW_API: if (!isMemoryEffectFree(op) || op->hasTrait<OpTrait::ReturnLike>())
GREP_PATTERNS: isMemoryEffectFree, visitOperation, LivenessAnalysis
---

---
CATEGORY: bugfix
COMPONENT: mlir
SUMMARY: Fix incomplete else block in IntegerRelation constraint removal
OLD_API: } else *thi
NEW_API: } else { *thi
GREP_PATTERNS: removeDuplicateConstraints, IntegerRelation
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Add LLVM_ABI annotations to APFixedPoint methods
OLD_API: FixedPointSemantics getCommonSemantics
NEW_API: LLVM_ABI FixedPointSemantics getCommonSemantics
GREP_PATTERNS: getCommonSemantics, FixedPointSemantics, LLVM_ABI
---

---
CATEGORY: enhancement
COMPONENT: llvm
SUMMARY: Add ICU and iconv support configuration options
OLD_API: No ICU/iconv configuration
NEW_API: LLVM_ENABLE_ICU and LLVM_ENABLE_ICONV cmake options
GREP_PATTERNS: LLVM_ENABLE_ICU, LLVM_ENABLE_ICONV, find_package(ICU)
---