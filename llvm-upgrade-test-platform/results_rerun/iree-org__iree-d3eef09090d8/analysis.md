# LLVM Changelog Analysis
**From:** 3833fdcdb01b
**To:** dfbfc0594887

## Breaking Changes

- **[mlir]** LLVMStructType::isOpaque() now const-qualified
  - Old: `bool isOpaque();`
  - New: `bool isOpaque() const;`
  - Grep patterns: isOpaque
- **[cmake]** CMake cache variables for host tools now set with FORCE flag
  - Old: `set(${exe_var_name} "${exe_name}" CACHE STRING "")`
  - New: `set(${exe_var_name} "${exe_name}" CACHE STRING "" FORCE)`
  - Grep patterns: get_host_tool_path, setup_host_tool, CACHE STRING FORCE
- **[cmake]** CMake host tool target name handling changed for LLVM_USE_HOST_TOOLS
  - Old: `set(target_name ${exe_name}) when LLVM_USE_HOST_TOOLS`
  - New: `set(target_name host_${tool_name}) when LLVM_USE_HOST_TOOLS`
  - Grep patterns: get_host_tool_path, LLVM_USE_HOST_TOOLS
- **[cmake]** CMake linalg ODS YAML generation dependencies refactored
  - Old: `add_custom_target depends on MLIR_LINALG_ODS_YAML_GEN_EXE and MLIR_LINALG_ODS_YAML_GEN_TARGET`
  - New: `add_custom_target depends only on generated files, not explicit exe/target variables`
  - Grep patterns: MLIR_LINALG_ODS_YAML_GEN, add_linalg_ods_yaml_gen
- **[cmake]** MLIR Python dev package configuration now gated by MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
  - Old: `mlir_configure_python_dev_packages always executes`
  - New: `mlir_configure_python_dev_packages checks NOT MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES`
  - Grep patterns: mlir_configure_python_dev_packages, MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMStructType::isOpaque() now const-qualified
OLD_API: bool isOpaque();
NEW_API: bool isOpaque() const;
GREP_PATTERNS: isOpaque
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New LLVM dialect attribute accessor for range attributes
OLD_API: (no getRangeAttrName method)
NEW_API: static StringRef getRangeAttrName() { return "llvm.range"; }
GREP_PATTERNS: getRangeAttrName, llvm.range
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MeshToMPI conversion pass added to conversion infrastructure
OLD_API: (no ConvertMeshToMPIPass)
NEW_API: ConvertMeshToMPIPass in mlir/Conversion/MeshToMPI/MeshToMPI.h
GREP_PATTERNS: ConvertMeshToMPI, MeshToMPI.h, convert-mesh-to-mpi
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect now supports private_maps attribute and getMappedValueForPrivateVar method
OLD_API: (no private_maps or getMappedValueForPrivateVar)
NEW_API: OptionalAttr<DenseI64ArrayAttr>:$private_maps, mlir::Value getMappedValueForPrivateVar(unsigned privVarIdx)
GREP_PATTERNS: private_maps, getMappedValueForPrivateVar
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New NaN float matcher added to IR matchers
OLD_API: (no m_NaNFloat matcher)
NEW_API: inline detail::constant_float_predicate_matcher m_NaNFloat()
GREP_PATTERNS: m_NaNFloat
---

CATEGORY: breaking
COMPONENT: mlir-opt
SUMMARY: MlirOptMain now supports VerbosityLevel enum and diagnostic control flags
OLD_API: (no VerbosityLevel enum or disableDiagnosticNotesFlag)
NEW_API: enum class VerbosityLevel, getDiagnosticVerbosityLevel(), shouldShowNotes(), disableDiagnosticNotesFlag
GREP_PATTERNS: VerbosityLevel, getDiagnosticVerbosityLevel, disableDiagnosticNotesFlag, shouldShowNotes
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake cache variables for host tools now set with FORCE flag
OLD_API: set(${exe_var_name} "${exe_name}" CACHE STRING "")
NEW_API: set(${exe_var_name} "${exe_name}" CACHE STRING "" FORCE)
GREP_PATTERNS: get_host_tool_path, setup_host_tool, CACHE STRING FORCE
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake host tool target name handling changed for LLVM_USE_HOST_TOOLS
OLD_API: set(target_name ${exe_name}) when LLVM_USE_HOST_TOOLS
NEW_API: set(target_name host_${tool_name}) when LLVM_USE_HOST_TOOLS
GREP_PATTERNS: get_host_tool_path, LLVM_USE_HOST_TOOLS, host_
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake linalg ODS YAML generation dependencies refactored
OLD_API: add_custom_target depends on MLIR_LINALG_ODS_YAML_GEN_EXE and MLIR_LINALG_ODS_YAML_GEN_TARGET
NEW_API: add_custom_target depends only on generated files, not explicit exe/target variables
GREP_PATTERNS: MLIR_LINALG_ODS_YAML_GEN, add_linalg_ods_yaml_gen
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIR Python dev package configuration now gated by MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
OLD_API: mlir_configure_python_dev_packages always executes
NEW_API: mlir_configure_python_dev_packages checks NOT MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
GREP_PATTERNS: mlir_configure_python_dev_packages, MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect documentation updated for AllGatherOp destination initialization
OLD_API: (no explicit documentation on destination initialization)
NEW_API: Destination is supposed to be initialized with the local data (not halos)
GREP_PATTERNS: AllGatherOp, Destination, halos
---