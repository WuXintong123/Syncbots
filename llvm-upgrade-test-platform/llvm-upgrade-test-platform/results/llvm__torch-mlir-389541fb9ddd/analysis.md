# LLVM Changelog Analysis
**From:** 8404b29b4151
**To:** d78ff5f6a9c1

## Breaking Changes

- **[mlir]** DataFlowSolver load method pointer access fix
  - Old: `childAnalyses.back().get()->debugName`
  - New: `childAnalyses.back()->debugName`
  - Grep patterns: childAnalyses.back().get()->debugName, .get()->debugName
- **[mlir]** TOSA zero point handling refactored with proper bitwidth calculation
  - Old: `createConstOpFromZpVal<int32_t>(op, *maybeIZp, nestedBuilder.getIntegerType(inBitwidth), nestedBuilder)`
  - New: `nestedBuilder.create<arith::ConstantOp>(loc, IntegerAttr::get(rewriter.getIntegerTy(inAttrBitwidth), *maybeIZp))`
  - Grep patterns: createConstOpFromZpVal, getIntegerType(inBitwidth)
- **[llvm]** APInt setBits function parameter validation relaxed
  - Old: `assert(loBit <= BitWidth && "loBit out of range")`
  - New: `removed assertion, condition changed to hiBit <= APINT_BITS_PER_WORD`
  - Grep patterns: setBits, loBit <= BitWidth, APINT_BITS_PER_WORD
- **[llvm]** APInt absolute difference functions return by value instead of const reference
  - Old: `inline const APInt abds(const APInt &A, const APInt &B)`
  - New: `inline APInt abds(const APInt &A, const APInt &B)`
  - Grep patterns: const APInt abds, const APInt abdu
- **[llvm]** ArrayRef copy method uses llvm::uninitialized_copy instead of std::uninitialized_copy
  - Old: `std::uninitialized_copy(begin(), end(), Buff)`
  - New: `llvm::uninitialized_copy(*this, Buff)`
  - Grep patterns: std::uninitialized_copy, llvm::uninitialized_copy

## Other Changes

- **[mlir]** Added AffineParallelizePass and RaiseMemrefToAffine passes
- **[llvm]** Added compiler flag to suppress unnecessary virtual specifier warnings

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowSolver load method pointer access fix
OLD_API: childAnalyses.back().get()->debugName
NEW_API: childAnalyses.back()->debugName
GREP_PATTERNS: childAnalyses.back().get()->debugName, .get()->debugName
---

---
CATEGORY: addition
COMPONENT: mlir
SUMMARY: Added AffineParallelizePass and RaiseMemrefToAffine passes
OLD_API: N/A
NEW_API: createAffineParallelizePass(), createRaiseMemrefToAffine()
GREP_PATTERNS: createAffineParallelizePass, createRaiseMemrefToAffine
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA zero point handling refactored with proper bitwidth calculation
OLD_API: createConstOpFromZpVal<int32_t>(op, *maybeIZp, nestedBuilder.getIntegerType(inBitwidth), nestedBuilder)
NEW_API: nestedBuilder.create<arith::ConstantOp>(loc, IntegerAttr::get(rewriter.getIntegerTy(inAttrBitwidth), *maybeIZp))
GREP_PATTERNS: createConstOpFromZpVal, getIntegerType(inBitwidth)
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt setBits function parameter validation relaxed
OLD_API: assert(loBit <= BitWidth && "loBit out of range")
NEW_API: removed assertion, condition changed to hiBit <= APINT_BITS_PER_WORD
GREP_PATTERNS: setBits, loBit <= BitWidth, APINT_BITS_PER_WORD
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt absolute difference functions return by value instead of const reference
OLD_API: inline const APInt abds(const APInt &A, const APInt &B)
NEW_API: inline APInt abds(const APInt &A, const APInt &B)
GREP_PATTERNS: const APInt abds, const APInt abdu
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef copy method uses llvm::uninitialized_copy instead of std::uninitialized_copy
OLD_API: std::uninitialized_copy(begin(), end(), Buff)
NEW_API: llvm::uninitialized_copy(*this, Buff)
GREP_PATTERNS: std::uninitialized_copy, llvm::uninitialized_copy
---

---
CATEGORY: addition
COMPONENT: llvm
SUMMARY: Added compiler flag to suppress unnecessary virtual specifier warnings
OLD_API: N/A
NEW_API: -Wno-unnecessary-virtual-specifier
GREP_PATTERNS: unnecessary-virtual-specifier, CXX_SUPPORTS_UNNECESSARY_VIRTUAL_FLAG
---