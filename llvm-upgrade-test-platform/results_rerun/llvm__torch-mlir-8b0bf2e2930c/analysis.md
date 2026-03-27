# LLVM Changelog Analysis
**From:** f0b3b6d15b2c
**To:** 6c64c8a6f3f7

## Breaking Changes

- **[mlir]** FunctionOpInterface replaced with func::FuncOp in bufferization analysis state
  - Old: `FunctionOpInterface`
  - New: `func::FuncOp`
  - Grep patterns: FunctionOpInterface, equivalentFuncArgs, aliasingReturnVals, readBbArgs, writtenBbArgs, analyzedFuncOps, startFunctionAnalysis
- **[mlir]** FunctionArgTypeConverterFn callback signature changed to use func::FuncOp
  - Old: `std::function<BaseMemRefType(TensorType, Attribute memorySpace, FunctionOpInterface, const BufferizationOptions &)>`
  - New: `std::function<BaseMemRefType(TensorType, Attribute memorySpace, func::FuncOp, const BufferizationOptions &)>`
  - Grep patterns: FunctionArgTypeConverterFn, BufferizableOpInterface.h
- **[mlir]** Removed FunctionInterfaces.h include from BufferizableOpInterface.h
  - Old: `#include "mlir/Interfaces/FunctionInterfaces.h"`
  - New: `(removed)`
  - Grep patterns: FunctionInterfaces.h, BufferizableOpInterface.h
- **[mlir]** OpenACC macro renamed from OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS to ACC_DATA_CONSTRUCT_STRUCTURED_OPS
  - Old: `OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS`
  - New: `ACC_DATA_CONSTRUCT_STRUCTURED_OPS`
  - Grep patterns: OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS, ACC_DATA_CONSTRUCT_STRUCTURED_OPS
- **[mlir]** OpenACC pass renamed from LegalizeDataInRegion to LegalizeDataValuesInRegion
  - Old: `LegalizeDataInRegion`
  - New: `LegalizeDataValuesInRegion`
  - Grep patterns: LegalizeDataInRegion, LegalizeDataValuesInRegion, openacc-legalize-data
- **[mlir]** Dialect conversion materialization callbacks now return Value instead of std::optional<Value>
  - Old: `std::optional<Value> (return type)`
  - New: `Value (return type)`
  - Grep patterns: MaterializationCallbackFn, TargetMaterializationCallbackFn, DialectConversion.h
- **[llvm]** ArrayRef constructor changed from const reference to value parameter for initializer_list
  - Old: `ArrayRef(const std::initializer_list<T> &Vec)`
  - New: `ArrayRef(std::initializer_list<T> Vec)`
  - Grep patterns: ArrayRef, initializer_list
- **[llvm]** ArrayRef::slice(N) replaced with drop_front(N)
  - Old: `slice(size_t N)`
  - New: `drop_front(N)`
  - Grep patterns: ArrayRef::slice, drop_front
- **[llvm]** Registry template instantiation macro changed to use LLVM_ABI_EXPORT
  - Old: `LLVM_INSTANTIATE_REGISTRY with void Registry<T>::add_node`
  - New: `LLVM_INSTANTIATE_REGISTRY with template class LLVM_ABI_EXPORT Registry<T>`
  - Grep patterns: LLVM_INSTANTIATE_REGISTRY, Registry.h
- **[cmake]** CMake export file linker flag format changed for MSVC
  - Old: `/DEF:\"${export_file_linker_flag}\"`
  - New: `LINKER:/DEF:${export_file_linker_flag}`
  - Grep patterns: AddLLVM.cmake, export_file_linker_flag
- **[cmake]** CMake LINK_FLAGS property changed to LINK_OPTIONS with APPEND instead of APPEND_STRING
  - Old: `set_property(TARGET ... APPEND_STRING PROPERTY LINK_FLAGS ...)`
  - New: `set_property(TARGET ... APPEND PROPERTY LINK_OPTIONS ...)`
  - Grep patterns: AddLLVM.cmake, LINK_FLAGS, LINK_OPTIONS, APPEND_STRING
- **[cmake]** Compiler-RT library not found message changed from STATUS to WARNING
  - Old: `message(STATUS "Failed to find compiler-rt ...")`
  - New: `message(WARNING "Failed to find compiler-rt ...")`
  - Grep patterns: HandleCompilerRT.cmake, Failed to find compiler-rt

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionOpInterface replaced with func::FuncOp in bufferization analysis state
OLD_API: FunctionOpInterface
NEW_API: func::FuncOp
GREP_PATTERNS: FunctionOpInterface, equivalentFuncArgs, aliasingReturnVals, readBbArgs, writtenBbArgs, analyzedFuncOps, startFunctionAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionArgTypeConverterFn callback signature changed to use func::FuncOp
OLD_API: std::function<BaseMemRefType(TensorType, Attribute memorySpace, FunctionOpInterface, const BufferizationOptions &)>
NEW_API: std::function<BaseMemRefType(TensorType, Attribute memorySpace, func::FuncOp, const BufferizationOptions &)>
GREP_PATTERNS: FunctionArgTypeConverterFn, BufferizableOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed FunctionInterfaces.h include from BufferizableOpInterface.h
OLD_API: #include "mlir/Interfaces/FunctionInterfaces.h"
NEW_API: (removed)
GREP_PATTERNS: FunctionInterfaces.h, BufferizableOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC macro renamed from OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS to ACC_DATA_CONSTRUCT_STRUCTURED_OPS
OLD_API: OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS
NEW_API: ACC_DATA_CONSTRUCT_STRUCTURED_OPS
GREP_PATTERNS: OPENACC_DATA_CONSTRUCT_STRUCTURED_OPS, ACC_DATA_CONSTRUCT_STRUCTURED_OPS
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC pass renamed from LegalizeDataInRegion to LegalizeDataValuesInRegion
OLD_API: LegalizeDataInRegion
NEW_API: LegalizeDataValuesInRegion
GREP_PATTERNS: LegalizeDataInRegion, LegalizeDataValuesInRegion, openacc-legalize-data
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect conversion materialization callbacks now return Value instead of std::optional<Value>
OLD_API: std::optional<Value> (return type)
NEW_API: Value (return type)
GREP_PATTERNS: MaterializationCallbackFn, TargetMaterializationCallbackFn, DialectConversion.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef constructor changed from const reference to value parameter for initializer_list
OLD_API: ArrayRef(const std::initializer_list<T> &Vec)
NEW_API: ArrayRef(std::initializer_list<T> Vec)
GREP_PATTERNS: ArrayRef, initializer_list
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef::slice(N) replaced with drop_front(N)
OLD_API: slice(size_t N)
NEW_API: drop_front(N)
GREP_PATTERNS: ArrayRef::slice, drop_front
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Registry template instantiation macro changed to use LLVM_ABI_EXPORT
OLD_API: LLVM_INSTANTIATE_REGISTRY with void Registry<T>::add_node
NEW_API: LLVM_INSTANTIATE_REGISTRY with template class LLVM_ABI_EXPORT Registry<T>
GREP_PATTERNS: LLVM_INSTANTIATE_REGISTRY, Registry.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GCStrategy registry now uses extern template with LLVM_TEMPLATE_ABI
OLD_API: (no explicit extern template)
NEW_API: extern template class LLVM_TEMPLATE_ABI Registry<GCStrategy>
GREP_PATTERNS: GCStrategy, LLVM_TEMPLATE_ABI, GCStrategy.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassInstrumentation added extern template declarations for Any::TypeId
OLD_API: (no extern templates)
NEW_API: extern template struct LLVM_TEMPLATE_ABI Any::TypeId<const Module *>, Any::TypeId<const Function *>, Any::TypeId<const Loop *>
GREP_PATTERNS: PassInstrumentation.h, LLVM_TEMPLATE_ABI, Any::TypeId
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VirtualFileSystem added openFileForReadBinary method and IsText parameter
OLD_API: openFileForRead(const Twine &Path, bool RequiresNullTerminator = true, bool IsVolatile = false)
NEW_API: openFileForRead(const Twine &Path, bool RequiresNullTerminator = true, bool IsVolatile = false, bool IsText = true) and openFileForReadBinary(const Twine &Path)
GREP_PATTERNS: VirtualFileSystem.h, openFileForRead, openFileForReadBinary, IsText
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake export file linker flag format changed for MSVC
OLD_API: /DEF:\"${export_file_linker_flag}\"
NEW_API: LINKER:/DEF:${export_file_linker_flag}
GREP_PATTERNS: AddLLVM.cmake, export_file_linker_flag, /DEF:
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake LINK_FLAGS property changed to LINK_OPTIONS with APPEND instead of APPEND_STRING
OLD_API: set_property(TARGET ... APPEND_STRING PROPERTY LINK_FLAGS ...)
NEW_API: set_property(TARGET ... APPEND PROPERTY LINK_OPTIONS ...)
GREP_PATTERNS: AddLLVM.cmake, LINK_FLAGS, LINK_OPTIONS, APPEND_STRING
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Compiler-RT library not found message changed from STATUS to WARNING
OLD_API: message(STATUS "Failed to find compiler-rt ...")
NEW_API: message(WARNING "Failed to find compiler-rt ...")
GREP_PATTERNS: HandleCompilerRT.cmake, Failed to find compiler-rt
---