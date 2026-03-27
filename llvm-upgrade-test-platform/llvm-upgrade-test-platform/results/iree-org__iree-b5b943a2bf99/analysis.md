# LLVM Changelog Analysis
**From:** 8c7674b8b3d7
**To:** a1984ec5eab0

## Breaking Changes

- **[mlir]** ComplexStructBuilder undef method renamed to poison
  - Old: `ComplexStructBuilder::undef`
  - New: `ComplexStructBuilder::poison`
  - Grep patterns: ComplexStructBuilder::undef, undef(OpBuilder, Location, Type)
- **[mlir]** AMDGPU LDS barrier lowering uses SWaitcntOp instead of WaitcntOp
  - Old: `ROCDL::WaitcntOp`
  - New: `ROCDL::SWaitcntOp`
  - Grep patterns: ROCDL::WaitcntOp, WaitcntOp

## Other Changes

- **[mlir]** Added mlirFuncSetResultAttr C API function
- **[mlir]** Added move constructor to BytecodeWriterConfig

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ComplexStructBuilder undef method renamed to poison
OLD_API: ComplexStructBuilder::undef
NEW_API: ComplexStructBuilder::poison
GREP_PATTERNS: ComplexStructBuilder::undef, undef(OpBuilder, Location, Type)
---

---
CATEGORY: addition
COMPONENT: mlir
SUMMARY: Added mlirFuncSetResultAttr C API function
OLD_API: N/A
NEW_API: mlirFuncSetResultAttr
GREP_PATTERNS: mlirFuncSetResultAttr
---

---
CATEGORY: addition
COMPONENT: mlir
SUMMARY: Added move constructor to BytecodeWriterConfig
OLD_API: N/A
NEW_API: BytecodeWriterConfig(BytecodeWriterConfig &&)
GREP_PATTERNS: BytecodeWriterConfig move constructor
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU LDS barrier lowering uses SWaitcntOp instead of WaitcntOp
OLD_API: ROCDL::WaitcntOp
NEW_API: ROCDL::SWaitcntOp
GREP_PATTERNS: ROCDL::WaitcntOp, WaitcntOp
---