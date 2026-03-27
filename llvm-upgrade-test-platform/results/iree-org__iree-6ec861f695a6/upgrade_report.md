# LLVM Upgrade Report
**Date:** 2026-03-22 05:09 UTC
**Target LLVM:**  (95d993a83886)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Common/FlattenMemRefSubspanPass.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/VMVX/VMVXLowerLinalgMicrokernels.cpp`
- `compiler/src/iree/compiler/Dialect/Util/Conversion/MemRefToUtil/Patterns.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`
- `third_party/pybind11/`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** GPU to LLVM conversion pattern signature changed
- **[mlir]** GPU to Vulkan conversion pass header removed
- **[mlir]** MemRefType stride/offset methods moved from utility functions to member functions
- **[mlir]** XeGPU memref stride/offset accessor changed
- **[mlir]** NVVM CpAsyncOp intrinsic generation refactored
- **[mlir]** Math dialect expand floor pattern function removed
- **[mlir]** TOSA PadOp padding attribute changed to shape type
- **[mlir]** OperationState append method now inline
- **[mlir]** Type float methods removed from Type class
- **[llvm]** PointerType::get signature changed for opaque pointers
- **[llvm]** BasicBlock::isEHPad() uses getFirstNonPHIIt() instead of getFirstNonPHI()
- **[llvm]** PassManagerInternal Checker template uses std::remove_cv_t
- **[llvm]** Support/Threading.h removes ciso646 include
- **[llvm]** YAMLTraits error methods now virtual with override
- **[cmake]** HAVE_DLFCN_H CMake variable removed
- **[cmake]** MLIR Python extension build uses PRE_BUILD removal
- **[arith]** Arith integer operations now support index type

*Full analysis: see `analysis.md`*