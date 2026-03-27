# LLVM Changelog Analysis
**From:** 95d993a83886
**To:** aa34a6ab2990

## Breaking Changes

- **[llvm]** BasicBlock API - getFirstNonPHIOrDbg return type changed from Instruction* to iterator
  - Old: `Instruction *getFirstNonPHIOrDbg(bool SkipPseudoOp = true)`
  - New: `InstListType::iterator getFirstNonPHIOrDbg(bool SkipPseudoOp = true)`
  - Grep patterns: getFirstNonPHIOrDbg, BasicBlock::getFirstNonPHIOrDbg
- **[llvm]** BasicBlock API - getFirstNonPHIOrDbgOrLifetime return type changed from Instruction* to iterator
  - Old: `Instruction *getFirstNonPHIOrDbgOrLifetime(bool SkipPseudoOp = true)`
  - New: `InstListType::iterator getFirstNonPHIOrDbgOrLifetime(bool SkipPseudoOp = true)`
  - Grep patterns: getFirstNonPHIOrDbgOrLifetime, BasicBlock::getFirstNonPHIOrDbgOrLifetime

## Other Changes

- **[mlir]** Tensor dialect - getMixedOutputShape method added to ReifyRankedShapedTypeInterface
- **[mlir]** Utils - getMixedValues utility function added for static/dynamic value handling
- **[mlir]** ROCDL dialect - Add GFX940 SMFMAC (2:4 sparsity) instructions
- **[mlir]** AArch64 SVE - Add AdvSIMD_FP8_1VectorArg_Long_Intrinsic class for FP8 operations
- **[llvm]** MathExtras - Mathematical constants e and ef changed to hexadecimal floating-point literals
- **[tosa]** TOSA dialect documentation - Fix comments format alignment

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Location API change - isStrictFileLineColLoc function added
OLD_API: Attribute::classof(Attribute attr)
NEW_API: bool isStrictFileLineColLoc(Location loc)
GREP_PATTERNS: isStrictFileLineColLoc, classof.*Location
---

CATEGORY: feature
COMPONENT: mlir
SUMMARY: Tensor dialect - getMixedOutputShape method added to ReifyRankedShapedTypeInterface
OLD_API: N/A
NEW_API: SmallVector<OpFoldResult> getMixedOutputShape()
GREP_PATTERNS: getMixedOutputShape, ReifyRankedShapedTypeInterface
---

CATEGORY: feature
COMPONENT: mlir
SUMMARY: Utils - getMixedValues utility function added for static/dynamic value handling
OLD_API: N/A
NEW_API: SmallVector<OpFoldResult> getMixedValues(ArrayRef<int64_t> staticValues, MLIRContext *context)
GREP_PATTERNS: getMixedValues, StaticValueUtils
---

CATEGORY: feature
COMPONENT: mlir
SUMMARY: ROCDL dialect - Add GFX940 SMFMAC (2:4 sparsity) instructions
OLD_API: N/A
NEW_API: ROCDL_smfmac_f32_16x16x32_f16, ROCDL_smfmac_f32_32x32x16_f16, ROCDL_smfmac_i32_16x16x64_i8, ROCDL_smfmac_i32_32x32x32_i8, ROCDL_smfmac_f32_*_bf8_*, ROCDL_smfmac_f32_*_fp8_*
GREP_PATTERNS: smfmac, ROCDL_smfmac, GFX940
---

CATEGORY: feature
COMPONENT: mlir
SUMMARY: AArch64 SVE - Add AdvSIMD_FP8_1VectorArg_Long_Intrinsic class for FP8 operations
OLD_API: N/A
NEW_API: class AdvSIMD_FP8_1VectorArg_Long_Intrinsic
GREP_PATTERNS: AdvSIMD_FP8_1VectorArg_Long_Intrinsic, AArch64SVEACLETypes
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock API - getFirstNonPHIOrDbg return type changed from Instruction* to iterator
OLD_API: Instruction *getFirstNonPHIOrDbg(bool SkipPseudoOp = true)
NEW_API: InstListType::iterator getFirstNonPHIOrDbg(bool SkipPseudoOp = true)
GREP_PATTERNS: getFirstNonPHIOrDbg, BasicBlock::getFirstNonPHIOrDbg
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock API - getFirstNonPHIOrDbgOrLifetime return type changed from Instruction* to iterator
OLD_API: Instruction *getFirstNonPHIOrDbgOrLifetime(bool SkipPseudoOp = true)
NEW_API: InstListType::iterator getFirstNonPHIOrDbgOrLifetime(bool SkipPseudoOp = true)
GREP_PATTERNS: getFirstNonPHIOrDbgOrLifetime, BasicBlock::getFirstNonPHIOrDbgOrLifetime
---

CATEGORY: feature
COMPONENT: llvm
SUMMARY: MathExtras - Mathematical constants e and ef changed to hexadecimal floating-point literals
OLD_API: constexpr double e = 2.7182818284590452354
NEW_API: constexpr double e = 0x1.5bf0a8b145769P+1
GREP_PATTERNS: constexpr.*double.*e.*=, constexpr.*float.*ef.*=, MathExtras
---

CATEGORY: non-breaking
COMPONENT: tosa
SUMMARY: TOSA dialect documentation - Fix comments format alignment
OLD_API: N/A
NEW_API: N/A
GREP_PATTERNS: TosaOps.td, comment.*format
---