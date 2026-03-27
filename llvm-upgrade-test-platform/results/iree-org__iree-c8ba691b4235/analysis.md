# LLVM Changelog Analysis
**From:** 778b1b9cc8ac
**To:** 3e61c1ab7f5d

## Breaking Changes

- **[mlir]** DataFlowFramework operator<< parameters changed to const reference
  - Old: `raw_ostream &operator<<(raw_ostream &os, ProgramPoint point)`
  - New: `raw_ostream &operator<<(raw_ostream &os, const ProgramPoint &point)`
  - Grep patterns: operator<<.*ProgramPoint, operator<<.*LatticeAnchor
- **[mlir]** LatticeAnchor operator<< parameter changed to const reference
  - Old: `raw_ostream &operator<<(raw_ostream &os, LatticeAnchor anchor)`
  - New: `raw_ostream &operator<<(raw_ostream &os, const LatticeAnchor &anchor)`
  - Grep patterns: operator<<.*LatticeAnchor
- **[llvm]** Removed ReplaceExternalCallEdge method from CallGraph
  - Old: `void ReplaceExternalCallEdge(CallGraphNode *Old, CallGraphNode *New)`
  - New: `N/A`
  - Grep patterns: ReplaceExternalCallEdge
- **[llvm]** Removed removeCallEdgeFor method from CallGraphNode
  - Old: `void removeCallEdgeFor(CallBase &Call)`
  - New: `N/A`
  - Grep patterns: removeCallEdgeFor
- **[llvm]** Removed removeAnyCallEdgeTo method from CallGraphNode
  - Old: `void removeAnyCallEdgeTo(CallGraphNode *Callee)`
  - New: `N/A`
  - Grep patterns: removeAnyCallEdgeTo

## Other Changes

- **[mlir]** Added dumpPretty and dumpRow methods to FlatLinearValueConstraints
- **[llvm]** Added ENABLE_FORTRAN option to llvm_ExternalProject_Add
- **[llvm]** Added z/OS specific _XOPEN_SOURCE handling for dlopen detection

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowFramework operator<< parameters changed to const reference
OLD_API: raw_ostream &operator<<(raw_ostream &os, ProgramPoint point)
NEW_API: raw_ostream &operator<<(raw_ostream &os, const ProgramPoint &point)
GREP_PATTERNS: operator<<.*ProgramPoint, operator<<.*LatticeAnchor
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LatticeAnchor operator<< parameter changed to const reference
OLD_API: raw_ostream &operator<<(raw_ostream &os, LatticeAnchor anchor)
NEW_API: raw_ostream &operator<<(raw_ostream &os, const LatticeAnchor &anchor)
GREP_PATTERNS: operator<<.*LatticeAnchor
---

---
CATEGORY: feature
COMPONENT: mlir
SUMMARY: Added dumpPretty and dumpRow methods to FlatLinearValueConstraints
OLD_API: N/A
NEW_API: void dumpPretty() const; void dumpRow(ArrayRef<int64_t> row, bool fixedColWidth = true) const
GREP_PATTERNS: dumpPretty, dumpRow
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed ReplaceExternalCallEdge method from CallGraph
OLD_API: void ReplaceExternalCallEdge(CallGraphNode *Old, CallGraphNode *New)
NEW_API: N/A
GREP_PATTERNS: ReplaceExternalCallEdge
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed removeCallEdgeFor method from CallGraphNode
OLD_API: void removeCallEdgeFor(CallBase &Call)
NEW_API: N/A
GREP_PATTERNS: removeCallEdgeFor
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed removeAnyCallEdgeTo method from CallGraphNode
OLD_API: void removeAnyCallEdgeTo(CallGraphNode *Callee)
NEW_API: N/A
GREP_PATTERNS: removeAnyCallEdgeTo
---

---
CATEGORY: feature
COMPONENT: llvm
SUMMARY: Added ENABLE_FORTRAN option to llvm_ExternalProject_Add
OLD_API: llvm_ExternalProject_Add(name source_dir USE_TOOLCHAIN ...)
NEW_API: llvm_ExternalProject_Add(name source_dir ENABLE_FORTRAN USE_TOOLCHAIN ...)
GREP_PATTERNS: ENABLE_FORTRAN, llvm_ExternalProject_Add
---

---
CATEGORY: feature
COMPONENT: llvm
SUMMARY: Added z/OS specific _XOPEN_SOURCE handling for dlopen detection
OLD_API: check_symbol_exists(dlopen dlfcn.h HAVE_DLOPEN)
NEW_API: check_symbol_exists(dlopen dlfcn.h HAVE_DLOPEN) with _XOPEN_SOURCE=600 on z/OS
GREP_PATTERNS: _XOPEN_SOURCE, dlopen, ZOS
---