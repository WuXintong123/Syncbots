# LLVM Changelog Analysis
**From:** 2abf270e3e2d
**To:** ea7924e1412b

## Breaking Changes

- **[mlir]** Remove Arith_CompareOpOfAnyRank class and update CmpIOp operand types
  - Old: `Arith_CompareOpOfAnyRank<"cmpi">`
  - New: `Arith_CompareOp<"cmpi">`
  - Grep patterns: Arith_CompareOpOfAnyRank, SignlessIntegerOrIndexLikeOfAnyRank
- **[mlir]** Change CmpIOp operand types from AnyRank to regular SignlessIntegerOrIndexLike
  - Old: `SignlessIntegerOrIndexLikeOfAnyRank:$lhs, SignlessIntegerOrIndexLikeOfAnyRank:$rhs`
  - New: `SignlessIntegerOrIndexLike:$lhs, SignlessIntegerOrIndexLike:$rhs`
  - Grep patterns: SignlessIntegerOrIndexLikeOfAnyRank, BoolLikeOfAnyRank
- **[mlir]** Update CmpIOp result type from BoolLikeOfAnyRank to BoolLike
  - Old: `BoolLikeOfAnyRank:$result`
  - New: `BoolLike:$result`
  - Grep patterns: BoolLikeOfAnyRank, results = (outs BoolLikeOfAnyRank
- **[llvm]** Add FMODF ISD opcode for modf intrinsic support
  - Old: `Intrinsic::modf (no ISD mapping)`
  - New: `ISD::FMODF`
  - Grep patterns: Intrinsic::modf, ISD::FMODF, case Intrinsic::modf
- **[llvm]** Update RDFGraph buildPhis and recordDefsForDF method signatures
  - Old: `buildPhis(BlockRefsMap &PhiM, Block BA)`
  - New: `buildPhis(BlockRefsMap &PhiM, Block BA, const DefStackMap &DefM = DefStackMap())`
  - Grep patterns: buildPhis, recordDefsForDF, BlockRefsMap, PhiClobberM

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Remove Arith_CompareOpOfAnyRank class and update CmpIOp operand types
OLD_API: Arith_CompareOpOfAnyRank<"cmpi">
NEW_API: Arith_CompareOp<"cmpi">
GREP_PATTERNS: Arith_CompareOpOfAnyRank, SignlessIntegerOrIndexLikeOfAnyRank
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Change CmpIOp operand types from AnyRank to regular SignlessIntegerOrIndexLike
OLD_API: SignlessIntegerOrIndexLikeOfAnyRank:$lhs, SignlessIntegerOrIndexLikeOfAnyRank:$rhs
NEW_API: SignlessIntegerOrIndexLike:$lhs, SignlessIntegerOrIndexLike:$rhs
GREP_PATTERNS: SignlessIntegerOrIndexLikeOfAnyRank, BoolLikeOfAnyRank
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Update CmpIOp result type from BoolLikeOfAnyRank to BoolLike
OLD_API: BoolLikeOfAnyRank:$result
NEW_API: BoolLike:$result
GREP_PATTERNS: BoolLikeOfAnyRank, results = (outs BoolLikeOfAnyRank
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Add FMODF ISD opcode for modf intrinsic support
OLD_API: Intrinsic::modf (no ISD mapping)
NEW_API: ISD::FMODF
GREP_PATTERNS: Intrinsic::modf, ISD::FMODF, case Intrinsic::modf
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Update RDFGraph buildPhis and recordDefsForDF method signatures
OLD_API: buildPhis(BlockRefsMap &PhiM, Block BA)
NEW_API: buildPhis(BlockRefsMap &PhiM, Block BA, const DefStackMap &DefM = DefStackMap())
GREP_PATTERNS: buildPhis, recordDefsForDF, BlockRefsMap, PhiClobberM
---