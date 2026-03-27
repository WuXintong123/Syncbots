# LLVM Changelog Analysis
**From:** 3833fdcdb01b
**To:** dfbfc0594887

## Breaking Changes

- **[mlir]** LLVMStructType::isOpaque() now const-qualified
  - Old: `bool isOpaque();`
  - New: `bool isOpaque() const;`
  - Grep patterns: isOpaque
- **[cmake]** CMake cache variables for host tools now use FORCE flag
  - Old: `set(${exe_var_name} "${exe_name}" CACHE STRING "")`
  - New: `set(${exe_var_name} "${exe_name}" CACHE STRING "" FORCE)`
  - Grep patterns: get_host_tool_path, CACHE STRING FORCE
- **[cmake]** CMake host tool target name handling with LLVM_USE_HOST_TOOLS
  - Old: `set(target_name ${exe_name}) when LLVM_USE_HOST_TOOLS`
  - New: `set(target_name host_${tool_name}) when LLVM_USE_HOST_TOOLS`
  - Grep patterns: get_host_tool_path, host_${tool_name}
- **[cmake]** CMake setup_host_tool uses dereferenced target variable
  - Old: `add_custom_target(${target_var_name} DEPENDS ${exe_name})`
  - New: `add_custom_target(${${target_var_name}} DEPENDS ${exe_name})`
  - Grep patterns: setup_host_tool, add_custom_target
- **[cmake]** MLIR Python dev package configuration can be disabled
  - Old: `mlir_configure_python_dev_packages() always runs`
  - New: `mlir_configure_python_dev_packages() checks MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES`
  - Grep patterns: mlir_configure_python_dev_packages, MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
- **[cmake]** Linalg ODS YAML gen CMake dependencies simplified
  - Old: `add_custom_target depends on ${MLIR_LINALG_ODS_YAML_GEN_EXE} and ${MLIR_LINALG_ODS_YAML_GEN_TARGET}`
  - New: `add_custom_target depends only on generated files`
  - Grep patterns: MLIR_LINALG_ODS_YAML_GEN_EXE, MLIR_LINALG_ODS_YAML_GEN_TARGET, add_linalg_ods_yaml_gen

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
OLD_API: (no prior method)
NEW_API: static StringRef getRangeAttrName() { return "llvm.range"; }
GREP_PATTERNS: getRangeAttrName, llvm.range
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MeshToMPI conversion pass and header
OLD_API: (no prior conversion)
NEW_API: mlir/Conversion/MeshToMPI/MeshToMPI.h with ConvertMeshToMPIPass
GREP_PATTERNS: ConvertMeshToMPIPass, MeshToMPI.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect private variable mapping support
OLD_API: (no prior private_maps attribute)
NEW_API: OptionalAttr<DenseI64ArrayAttr>:$private_maps and getMappedValueForPrivateVar()
GREP_PATTERNS: private_maps, getMappedValueForPrivateVar
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New NaN float matcher in IR Matchers
OLD_API: (no prior m_NaNFloat)
NEW_API: inline detail::constant_float_predicate_matcher m_NaNFloat()
GREP_PATTERNS: m_NaNFloat
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: mlir-opt diagnostic verbosity level control
OLD_API: (no prior VerbosityLevel enum)
NEW_API: enum class VerbosityLevel with getDiagnosticVerbosityLevel() and disableDiagnosticNotesFlag
GREP_PATTERNS: VerbosityLevel, getDiagnosticVerbosityLevel, disableDiagnosticNotesFlag
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake cache variables for host tools now use FORCE flag
OLD_API: set(${exe_var_name} "${exe_name}" CACHE STRING "")
NEW_API: set(${exe_var_name} "${exe_name}" CACHE STRING "" FORCE)
GREP_PATTERNS: get_host_tool_path, CACHE STRING FORCE
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake host tool target name handling with LLVM_USE_HOST_TOOLS
OLD_API: set(target_name ${exe_name}) when LLVM_USE_HOST_TOOLS
NEW_API: set(target_name host_${tool_name}) when LLVM_USE_HOST_TOOLS
GREP_PATTERNS: get_host_tool_path, host_${tool_name}
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake setup_host_tool uses dereferenced target variable
OLD_API: add_custom_target(${target_var_name} DEPENDS ${exe_name})
NEW_API: add_custom_target(${${target_var_name}} DEPENDS ${exe_name})
GREP_PATTERNS: setup_host_tool, add_custom_target
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIR Python dev package configuration can be disabled
OLD_API: mlir_configure_python_dev_packages() always runs
NEW_API: mlir_configure_python_dev_packages() checks MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
GREP_PATTERNS: mlir_configure_python_dev_packages, MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Linalg ODS YAML gen CMake dependencies simplified
OLD_API: add_custom_target depends on ${MLIR_LINALG_ODS_YAML_GEN_EXE} and ${MLIR_LINALG_ODS_YAML_GEN_TARGET}
NEW_API: add_custom_target depends only on generated files
GREP_PATTERNS: MLIR_LINALG_ODS_YAML_GEN_EXE, MLIR_LINALG_ODS_YAML_GEN_TARGET, add_linalg_ods_yaml_gen
---