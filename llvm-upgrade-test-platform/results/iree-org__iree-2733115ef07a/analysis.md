# LLVM Changelog Analysis
**From:** aa34a6ab2990
**To:** 8cb4b3e21e03

## Breaking Changes

- **[mlir]** DataFlowSolver propagateIfChanged now requires solver to be running
  - Old: `solver.propagateIfChanged(state, changed)`
  - New: `solver.propagateIfChanged(state, changed) // only during initializeAndRun`
  - Grep patterns: propagateIfChanged, DataFlowSolver
- **[mlir]** createPrintStrCall now returns LogicalResult instead of void
  - Old: `void createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, const LLVMTypeConverter &typeConverter, bool addNewline, std::optional<StringRef> runtimeFunctionName)`
  - New: `LogicalResult createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, const LLVMTypeConverter &typeConverter, bool addNewline, std::optional<StringRef> runtimeFunctionName)`
  - Grep patterns: createPrintStrCall, PrintCallHelper
- **[llvm]** StringTable validation relaxed to only require null termination at end
  - Old: `assert(Table.data()[Table.size() - 2] == '\0')`
  - New: `// assertion removed, only last byte must be null`
  - Grep patterns: StringTable, Table.data(), size() - 2
- **[llvm]** CMake linker flags updated to exclude Emscripten from -Wl,-z,defs
  - Old: `CMAKE_SYSTEM_NAME MATCHES "Darwin|FreeBSD|OpenBSD|DragonFly|AIX|OS390"`
  - New: `CMAKE_SYSTEM_NAME MATCHES "Darwin|FreeBSD|OpenBSD|DragonFly|AIX|OS390|Emscripten"`
  - Grep patterns: CMAKE_SYSTEM_NAME, Emscripten, -z, defs
- **[llvm]** LLVM_ENABLE_FATLTO now supported on Fuchsia in addition to Unix
  - Old: `if(LLVM_ENABLE_FATLTO AND UNIX AND NOT APPLE)`
  - New: `if(LLVM_ENABLE_FATLTO AND ((UNIX AND NOT APPLE) OR FUCHSIA))`
  - Grep patterns: LLVM_ENABLE_FATLTO, FUCHSIA, ffat-lto-objects
- **[llvm]** CMake linker wrapper flag used for clang compiler-rt libpath
  - Old: `prepend("/libpath:\"${clang_runtime_dir}\""`
  - New: `prepend("${CMAKE_CXX_LINKER_WRAPPER_FLAG}/libpath:\"${clang_runtime_dir}\""`
  - Grep patterns: CMAKE_CXX_LINKER_WRAPPER_FLAG, libpath, clang_runtime_dir

## Other Changes

- **[llvm]** Added RuntimeMultiExitUnrolling option to UnrollingPreferences

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowSolver propagateIfChanged now requires solver to be running
OLD_API: solver.propagateIfChanged(state, changed)
NEW_API: solver.propagateIfChanged(state, changed) // only during initializeAndRun
GREP_PATTERNS: propagateIfChanged, DataFlowSolver
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: createPrintStrCall now returns LogicalResult instead of void
OLD_API: void createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, const LLVMTypeConverter &typeConverter, bool addNewline, std::optional<StringRef> runtimeFunctionName)
NEW_API: LogicalResult createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, const LLVMTypeConverter &typeConverter, bool addNewline, std::optional<StringRef> runtimeFunctionName)
GREP_PATTERNS: createPrintStrCall, PrintCallHelper
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringTable validation relaxed to only require null termination at end
OLD_API: assert(Table.data()[Table.size() - 2] == '\0')
NEW_API: // assertion removed, only last byte must be null
GREP_PATTERNS: StringTable, Table.data(), size() - 2
---

---
CATEGORY: feature
COMPONENT: llvm
SUMMARY: Added RuntimeMultiExitUnrolling option to UnrollingPreferences
OLD_API: // no RuntimeMultiExitUnrolling option
NEW_API: bool RuntimeMultiExitUnrolling
GREP_PATTERNS: RuntimeMultiExitUnrolling, UnrollingPreferences
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake linker flags updated to exclude Emscripten from -Wl,-z,defs
OLD_API: CMAKE_SYSTEM_NAME MATCHES "Darwin|FreeBSD|OpenBSD|DragonFly|AIX|OS390"
NEW_API: CMAKE_SYSTEM_NAME MATCHES "Darwin|FreeBSD|OpenBSD|DragonFly|AIX|OS390|Emscripten"
GREP_PATTERNS: CMAKE_SYSTEM_NAME, Emscripten, -z,defs
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ENABLE_FATLTO now supported on Fuchsia in addition to Unix
OLD_API: if(LLVM_ENABLE_FATLTO AND UNIX AND NOT APPLE)
NEW_API: if(LLVM_ENABLE_FATLTO AND ((UNIX AND NOT APPLE) OR FUCHSIA))
GREP_PATTERNS: LLVM_ENABLE_FATLTO, FUCHSIA, ffat-lto-objects
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake linker wrapper flag used for clang compiler-rt libpath
OLD_API: prepend("/libpath:\"${clang_runtime_dir}\""
NEW_API: prepend("${CMAKE_CXX_LINKER_WRAPPER_FLAG}/libpath:\"${clang_runtime_dir}\""
GREP_PATTERNS: CMAKE_CXX_LINKER_WRAPPER_FLAG, libpath, clang_runtime_dir
---