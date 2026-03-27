# LLVM Changelog Analysis
**From:** 6d4a0935c850
**To:** fc44a4fcd3c5

## Breaking Changes

- **[mlir]** DataFlowSolver::eraseState method moved outside class definition
  - Old: `DataFlowSolver::eraseState (inline method)`
  - New: `DataFlowSolver::eraseState (template method defined after AnalysisState)`
  - Grep patterns: DataFlowSolver::eraseState, eraseState
- **[mlir]** GPU to SPIRV conversion now checks targets attribute for TargetEnvAttr
  - Old: `moduleOp->getAttrOfType<spirv::TargetEnvAttr>(spirv::getTargetEnvAttrName())`
  - New: `lookupTargetEnvInTargets(moduleOp) or check ArrayAttr targets = moduleOp.getTargetsAttr()`
  - Grep patterns: getTargetEnvAttrName, GPUToSPIRV, TargetEnvAttr
- **[llvm]** Bitset class made StorageType protected and Bits private
  - Old: `Bitset::Bits (public member)`
  - New: `Bitset::StorageType (protected typedef), Bits (private)`
  - Grep patterns: Bitset::Bits, std::array<BitWord
- **[llvm]** DenseMap clear method uses range-based for loop instead of pointer iteration
  - Old: `for (BucketT *P = getBuckets(), *E = getBucketsEnd(); P != E; ++P)`
  - New: `for (BucketT &B : buckets())`
  - Grep patterns: getBuckets, getBucketsEnd, BucketT *P
- **[cmake]** LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS compile definition removed
  - Old: `LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS`
  - New: `(removed)`
  - Grep patterns: LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS, EXPERIMENTAL_KEY_INSTRUCTIONS
- **[cmake]** __SHORT_FILE__ compile definition generation removed from LLVMProcessSources
  - Old: `__SHORT_FILE__ automatic definition`
  - New: `(removed)`
  - Grep patterns: __SHORT_FILE__, COMPILE_DEFINITIONS
- **[cmake]** LibcCommonUtils adds thread mode definition when threads disabled
  - Old: `(no thread mode definition)`
  - New: `LIBC_THREAD_MODE=LIBC_THREAD_MODE_SINGLE when LIBCXX_ENABLE_THREADS is false`
  - Grep patterns: LIBCXX_ENABLE_THREADS, LIBC_THREAD_MODE

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowSolver::eraseState method moved outside class definition
OLD_API: DataFlowSolver::eraseState (inline method)
NEW_API: DataFlowSolver::eraseState (template method defined after AnalysisState)
GREP_PATTERNS: DataFlowSolver::eraseState, eraseState
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU to SPIRV conversion now checks targets attribute for TargetEnvAttr
OLD_API: moduleOp->getAttrOfType<spirv::TargetEnvAttr>(spirv::getTargetEnvAttrName())
NEW_API: lookupTargetEnvInTargets(moduleOp) or check ArrayAttr targets = moduleOp.getTargetsAttr()
GREP_PATTERNS: getTargetEnvAttrName, GPUToSPIRV, TargetEnvAttr
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Bitset class made StorageType protected and Bits private
OLD_API: Bitset::Bits (public member)
NEW_API: Bitset::StorageType (protected typedef), Bits (private)
GREP_PATTERNS: Bitset::Bits, std::array<BitWord
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap clear method uses range-based for loop instead of pointer iteration
OLD_API: for (BucketT *P = getBuckets(), *E = getBucketsEnd(); P != E; ++P)
NEW_API: for (BucketT &B : buckets())
GREP_PATTERNS: getBuckets, getBucketsEnd, BucketT *P
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS compile definition removed
OLD_API: LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS
NEW_API: (removed)
GREP_PATTERNS: LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS, EXPERIMENTAL_KEY_INSTRUCTIONS
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: __SHORT_FILE__ compile definition generation removed from LLVMProcessSources
OLD_API: __SHORT_FILE__ automatic definition
NEW_API: (removed)
GREP_PATTERNS: __SHORT_FILE__, COMPILE_DEFINITIONS
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: LibcCommonUtils adds thread mode definition when threads disabled
OLD_API: (no thread mode definition)
NEW_API: LIBC_THREAD_MODE=LIBC_THREAD_MODE_SINGLE when LIBCXX_ENABLE_THREADS is false
GREP_PATTERNS: LIBCXX_ENABLE_THREADS, LIBC_THREAD_MODE
---