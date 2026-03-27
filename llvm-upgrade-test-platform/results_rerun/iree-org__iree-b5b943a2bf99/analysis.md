# LLVM Changelog Analysis
**From:** 8c7674b8b3d7
**To:** a1984ec5eab0

## Breaking Changes

- **[mlir]** Rename undef to poison in ComplexStructBuilder
  - Old: `ComplexStructBuilder::undef`
  - New: `ComplexStructBuilder::poison`
  - Grep patterns: ComplexStructBuilder::undef, undef\(OpBuilder
- **[mlir]** Rename undef to poison in MemRefDescriptor
  - Old: `MemRefDescriptor::undef`
  - New: `MemRefDescriptor::poison`
  - Grep patterns: MemRefDescriptor::undef, MemRefDescriptor.*undef
- **[mlir]** Rename undef to poison in UnrankedMemRefDescriptor
  - Old: `UnrankedMemRefDescriptor::undef`
  - New: `UnrankedMemRefDescriptor::poison`
  - Grep patterns: UnrankedMemRefDescriptor::undef, UnrankedMemRefDescriptor.*undef
- **[mlir]** Rename undef to poison in StructBuilder
  - Old: `StructBuilder::undef`
  - New: `StructBuilder::poison`
  - Grep patterns: StructBuilder::undef, StructBuilder.*undef
- **[mlir]** Rename createFunctionSectionPrefix to createGlobalObjectSectionPrefix in MDBuilder
  - Old: `MDBuilder::createFunctionSectionPrefix`
  - New: `MDBuilder::createGlobalObjectSectionPrefix`
  - Grep patterns: createFunctionSectionPrefix, MDBuilder.*SectionPrefix
- **[llvm]** Move setSectionPrefix and getSectionPrefix from Function to GlobalObject
  - Old: `Function::setSectionPrefix, Function::getSectionPrefix`
  - New: `GlobalObject::setSectionPrefix, GlobalObject::getSectionPrefix`
  - Grep patterns: setSectionPrefix, getSectionPrefix, Function.*SectionPrefix
- **[mlir]** Add ROCDL_ConcreteNonMemIntrOp class for non-memory intrinsics
  - Old: `ROCDL_Op with manual llvmBuilder`
  - New: `ROCDL_ConcreteNonMemIntrOp`
  - Grep patterns: ROCDL_ConcreteNonMemIntrOp, ROCDL_IntrOp.*ConcreteNonMem
- **[mlir]** Add vector store atomic RMW disable option
  - Old: `populateSinkVectorBroadcastPatterns`
  - New: `populateSinkVectorOpsPatterns with disableAtomicRMW parameter`
  - Grep patterns: populateSinkVectorBroadcastPatterns, disableAtomicRMW, VectorRewritePatterns
- **[mlir]** Update Linalg interface documentation for indexing maps
  - Old: `hasUserSuppliedIndexingMaps documentation`
  - New: `Updated documentation for explicit indexing maps`
  - Grep patterns: hasUserSuppliedIndexingMaps, indexing_maps, LinalgInterfaces

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Rename undef to poison in ComplexStructBuilder
OLD_API: ComplexStructBuilder::undef
NEW_API: ComplexStructBuilder::poison
GREP_PATTERNS: ComplexStructBuilder::undef, undef\(OpBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Rename undef to poison in MemRefDescriptor
OLD_API: MemRefDescriptor::undef
NEW_API: MemRefDescriptor::poison
GREP_PATTERNS: MemRefDescriptor::undef, MemRefDescriptor.*undef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Rename undef to poison in UnrankedMemRefDescriptor
OLD_API: UnrankedMemRefDescriptor::undef
NEW_API: UnrankedMemRefDescriptor::poison
GREP_PATTERNS: UnrankedMemRefDescriptor::undef, UnrankedMemRefDescriptor.*undef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Rename undef to poison in StructBuilder
OLD_API: StructBuilder::undef
NEW_API: StructBuilder::poison
GREP_PATTERNS: StructBuilder::undef, StructBuilder.*undef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Rename createFunctionSectionPrefix to createGlobalObjectSectionPrefix in MDBuilder
OLD_API: MDBuilder::createFunctionSectionPrefix
NEW_API: MDBuilder::createGlobalObjectSectionPrefix
GREP_PATTERNS: createFunctionSectionPrefix, MDBuilder.*SectionPrefix
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Move setSectionPrefix and getSectionPrefix from Function to GlobalObject
OLD_API: Function::setSectionPrefix, Function::getSectionPrefix
NEW_API: GlobalObject::setSectionPrefix, GlobalObject::getSectionPrefix
GREP_PATTERNS: setSectionPrefix, getSectionPrefix, Function.*SectionPrefix
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add ROCDL_ConcreteNonMemIntrOp class for non-memory intrinsics
OLD_API: ROCDL_Op with manual llvmBuilder
NEW_API: ROCDL_ConcreteNonMemIntrOp
GREP_PATTERNS: ROCDL_ConcreteNonMemIntrOp, ROCDL_IntrOp.*ConcreteNonMem
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add vector store atomic RMW disable option
OLD_API: populateSinkVectorBroadcastPatterns
NEW_API: populateSinkVectorOpsPatterns with disableAtomicRMW parameter
GREP_PATTERNS: populateSinkVectorBroadcastPatterns, disableAtomicRMW, VectorRewritePatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add BatchMatmulOp with broadcast and transpose semantics
OLD_API: batch_matmul without explicit indexing_maps
NEW_API: batch_matmul with indexing_maps attribute and region builder
GREP_PATTERNS: BatchMatmulOp, batch_matmul, getRegionBuilder, getDefaultIndexingMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Update Linalg interface documentation for indexing maps
OLD_API: hasUserSuppliedIndexingMaps documentation
NEW_API: Updated documentation for explicit indexing maps
GREP_PATTERNS: hasUserSuppliedIndexingMaps, indexing_maps, LinalgInterfaces
---