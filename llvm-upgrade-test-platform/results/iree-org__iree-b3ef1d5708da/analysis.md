# LLVM Changelog Analysis
**From:** 3e223e3a202c
**To:** a57e58dbfaae

## Breaking Changes

- **[mlir]** Add C API for Index dialect
  - Old: `N/A`
  - New: `MLIR_DECLARE_CAPI_DIALECT_REGISTRATION(Index, index)`
  - Grep patterns: MLIRCAPIIndex, mlir-c/Dialect/Index.h
- **[mlir]** Add ComplexCommon conversion utilities for complex division
  - Old: `N/A`
  - New: `mlir::complex::convertDivToLLVMUsingAlgebraic`
  - Grep patterns: ComplexCommon, DivisionConverter.h
- **[llvm]** Add errnomem memory location keyword
  - Old: `N/A`
  - New: `kw_errnomem`
  - Grep patterns: errnomem, kw_errnomem
- **[llvm]** Simplify DXContainer root signature validation
  - Old: `validateRootFlag, validateVersion`
  - New: `isValidRootFlag, isValidVersion`
  - Grep patterns: validateRootFlag, validateVersion, isValidRootFlag, isValidVersion
- **[llvm]** Remove HAVE_SYS_AUXV_H cmake check, add HAVE_GETAUXVAL
  - Old: `check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)`
  - New: `check_symbol_exists(getauxval sys/auxv.h HAVE_GETAUXVAL)`
  - Grep patterns: HAVE_SYS_AUXV_H, HAVE_GETAUXVAL, check_include_file.*sys/auxv.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add C API for Index dialect
OLD_API: N/A
NEW_API: MLIR_DECLARE_CAPI_DIALECT_REGISTRATION(Index, index)
GREP_PATTERNS: MLIRCAPIIndex, mlir-c/Dialect/Index.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add ComplexCommon conversion utilities for complex division
OLD_API: N/A
NEW_API: mlir::complex::convertDivToLLVMUsingAlgebraic
GREP_PATTERNS: ComplexCommon, DivisionConverter.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Add errnomem memory location keyword
OLD_API: N/A
NEW_API: kw_errnomem
GREP_PATTERNS: errnomem, kw_errnomem
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Simplify DXContainer root signature validation
OLD_API: validateRootFlag, validateVersion
NEW_API: isValidRootFlag, isValidVersion
GREP_PATTERNS: validateRootFlag, validateVersion, isValidRootFlag, isValidVersion
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Remove HAVE_SYS_AUXV_H cmake check, add HAVE_GETAUXVAL
OLD_API: check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)
NEW_API: check_symbol_exists(getauxval sys/auxv.h HAVE_GETAUXVAL)
GREP_PATTERNS: HAVE_SYS_AUXV_H, HAVE_GETAUXVAL, check_include_file.*sys/auxv.h
---