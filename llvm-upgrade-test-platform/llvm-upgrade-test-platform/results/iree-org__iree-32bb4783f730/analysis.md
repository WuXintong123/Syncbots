# LLVM Changelog Analysis
**From:** 95d993a83886
**To:** aa34a6ab2990

## Breaking Changes

- **[mlir]** ROCDL dialect adds new SMFMAC (2:4 sparsity) operations for GFX940
  - Old: `N/A (new operations added)`
  - New: `ROCDL_smfmac_f32_16x16x32_f16, ROCDL_smfmac_f32_32x32x16_f16, etc.`
  - Grep patterns: smfmac, ROCDL_smfmac
- **[mlir]** Arith utils changes division operation from unsigned to signed
  - Old: `arith::DivUIOp`
  - New: `arith::DivSIOp`
  - Grep patterns: DivUIOp, createOrFold<arith::DivUIOp>

## Other Changes

- **[mlir]** Arith dialect adds folding for i1 comparisons with constants
- **[llvm]** Loop access analysis adds memory access bounds calculation utilities

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds new SMFMAC (2:4 sparsity) operations for GFX940
OLD_API: N/A (new operations added)
NEW_API: ROCDL_smfmac_f32_16x16x32_f16, ROCDL_smfmac_f32_32x32x16_f16, etc.
GREP_PATTERNS: smfmac, ROCDL_smfmac
---

---
CATEGORY: enhancement
COMPONENT: mlir
SUMMARY: Arith dialect adds folding for i1 comparisons with constants
OLD_API: arith.cmpi ne, %val, %zero : i1
NEW_API: %val (direct folding)
GREP_PATTERNS: arith.cmpi, CmpIPredicate::ne, CmpIPredicate::eq
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith utils changes division operation from unsigned to signed
OLD_API: arith::DivUIOp
NEW_API: arith::DivSIOp
GREP_PATTERNS: DivUIOp, createOrFold<arith::DivUIOp>
---

---
CATEGORY: enhancement
COMPONENT: llvm
SUMMARY: Loop access analysis adds memory access bounds calculation utilities
OLD_API: N/A (new function added)
NEW_API: getStartAndEndForAccess
GREP_PATTERNS: getStartAndEndForAccess, PointerBounds
---