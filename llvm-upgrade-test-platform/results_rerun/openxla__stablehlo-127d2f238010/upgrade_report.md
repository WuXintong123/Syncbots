# LLVM Upgrade Report
**Date:** 2026-03-25 19:28 UTC
**Target LLVM:**  (125948a058dc)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/integrations/python/CMakeLists.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** RegionBranchOpInterface API changes for successor operand handling
- **[mlir]** DataFlow analysis framework renames ProgramPoint to include block/op tracking
- **[mlir]** Affine dialect FoldMemRefAliasOps moved to separate pass
- **[mlir]** MemRef utility functions return void instead of LogicalResult
- **[mlir]** MemRef utility functions return void instead of LogicalResult
- **[mlir]** AMDGPU dialect type conversion function renamed
- **[mlir]** Conversion header reorganization for Arith and Math to APFloat
- **[mlir]** LLVM Common pattern utilities moved to Pattern.h
- **[mlir]** VectorConvertToLLVMPattern template parameter changes
- **[mlir]** Tensor dialect reassociation parameter type changed
- **[mlir]** TOSA ShapeOperator trait simplified
- **[mlir]** XeGPU utilities refactored for layout management
- **[mlir]** SPIRV type cast operations use mlir::cast instead of llvm::cast
- **[mlir]** OpImplementation printer methods have default implementations
- **[mlir]** NVVM intrinsic lowering ops refactored with base classes
- **[mlir]** NVVM intrinsics renamed from PureIntrinsic to NVVMPureIntrinsic
- **[mlir]** NVVM PTXReadSRegIntrinsicNB_r32 adds name parameter
- **[mlir]** AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
- **[mlir]** AMDGPU conversion scale intrinsics changed to PureIntrinsic
- **[llvm]** IR Constants getSigned methods add ImplicitTrunc parameter
- **[llvm]** IR Constants operator new/delete use global operators
- **[llvm]** Support Registry classes made template-aware
- **[llvm]** ADT Bitset operator< formatting change
- **[llvm]** ADT FoldingSet class moved inside namespace
- **[llvm]** ADT ScopeExit make_scope_exit deprecated in favor of constructor
- **[llvm]** ADT StringExtras removes StrInStrNoCase declaration
- **[cmake]** FindGRPC preserves PACKAGE_VERSION across gRPC find_package
- **[cmake]** AddLLVM refactored compile flags handling
- **[cmake]** AddMLIRPython nanobind stubgen path handling improved
- **[cmake]** declare_mlir_python_extension removes PYTHON_BINDINGS_LIBRARY parameter

*Full analysis: see `analysis.md`*