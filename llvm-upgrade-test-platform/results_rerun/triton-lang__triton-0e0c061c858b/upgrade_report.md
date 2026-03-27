# LLVM Upgrade Report
**Date:** 2026-03-26 09:58 UTC
**Target LLVM:**  (064f02dac0c8)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonInstrumentToLLVM/CMakeLists.txt`
- `lib/Dialect/TritonGPU/Transforms/CMakeLists.txt`
- `lib/Dialect/TritonNvidiaGPU/Transforms/CMakeLists.txt`
- `third_party/nvidia/CMakeLists.txt`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-adt]** APFloat::handleOverflow removed
- **[llvm-adt]** BitVector::find_prev_unset signature changed from const to non-const
- **[llvm-adt]** DenseMapInfo specializations for integer types refactored
- **[llvm-adt]** DenseSet iterator classes renamed from DenseSetIterator<bool> to Iterator/ConstIterator
- **[llvm-adt]** StringSet::contains implementation changed
- **[llvm-adt]** Twine class refactored with inline method implementations
- **[llvm-support]** ReverseIteration::shouldReverseIterate changed from constexpr to runtime function
- **[llvm-support]** FileSystem::lockFile signature simplified
- **[llvm-support]** Debug API LLVM_ABI annotations removed
- **[llvm-support]** raw_ldbg_ostream field renamed from ShouldPrefixNextString to HasPendingNewline
- **[llvm-ir]** Attributes::addAttributes removed from public API
- **[llvm-ir]** DataLayout::getTypeAllocSize changed from declaration to inline implementation
- **[llvm-ir]** FixedMetadataKinds removed MD_nofree
- **[llvm-ir]** GlobalVariable::addAttributes removed
- **[llvm-ir]** IntrinsicInst methods removed
- **[llvm-ir]** Type::isTokenLikeTy removed
- **[llvm-ir]** ProfDataUtils API renamed
- **[llvm-ir]** RuntimeLibcalls function signature reformatted
- **[llvm-support]** AMDHSAKernelDescriptor macro formatting changed
- **[llvm-support]** AMDHSAKernelDescriptor RESERVED fields consolidated
- **[llvm-support]** AMDHSAKernelDescriptor USER_SGPR_COUNT and DYNAMIC_VGPR fields changed
- **[llvm-support]** AMDHSAKernelDescriptor COMPUTE_PGM_RSRC3 fields consolidated
- **[llvm-support]** AMDHSAKernelDescriptor KERNEL_CODE_PROPERTY RESERVED0 and USES_CU_STORES changed
- **[llvm-support]** Compiler.h LLVM_MOVABLE_POLYMORPHIC_TYPE macro removed
- **[llvm-support]** TypeSize error reporting refactored
- **[llvm-support]** VirtualOutputBackend and related classes removed from public headers
- **[llvm-support]** VirtualOutputConfig removed from public headers
- **[llvm-support]** VirtualOutputError removed from public headers
- **[llvm-support]** VirtualOutputFile removed from public headers
- **[llvm-support]** HashingOutputBackend removed from public headers
- **[llvm-support]** YAMLTraits template specializations refactored
- **[llvm-support]** YAMLTraits trait detection refactored from is_detected to SFINAE
- **[llvm-support]** YAMLTraits signature names changed from SignatureXxx to Signature_xxx
- **[mlir-adt]** Hashing.h get_hashable_data function signature changed
- **[mlir-adt]** MapVector member order and try_emplace_impl refactored
- **[mlir-adt]** PointerSumType NumTagBits calculation refactored
- **[mlir-adt]** PointerUnion CastInfo refactored
- **[mlir-adt]** STLExtras TypesAreDistinct and fwd_or_bidi_tag refactored
- **[mlir-adt]** SetVector contains method [[nodiscard]] attribute removed
- **[mlir-adt]** SmallSet pointer type formatting changed
- **[mlir-ir]** Builders GraphType method removed
- **[mlir-ir]** CommonTypeConstraints GraphType removed
- **[mlir-ir]** MLIRContext remark engine methods removed
- **[mlir-ir]** OpBase AllTypeIDsMatch constraint removed
- **[mlir-ir]** Operation operator<< signature changed
- **[mlir-ir]** PatternMatch replaceAllUsesWith changed from virtual to non-virtual
- **[mlir-ir]** Remarks.h header completely removed
- **[mlir-analysis]** Presburger Matrix LLL method signature changed
- **[mlir-analysis]** Presburger IntegerRelation operator<< removed
- **[mlir-cmake]** CMake tablegen target macros refactored
- **[mlir-cmake]** CMake add_mlir_interface macro refactored
- **[mlir-conversion]** ConvertToLLVM CMakeLists refactored
- **[mlir-conversion]** GPUToROCDL pass header refactored
- **[mlir-conversion]** Conversion Passes.h XeGPUToXeVM include removed
- **[mlir-conversion]** Conversion Passes.td XeGPUToXeVM pass removed
- **[mlir-conversion]** PtrToLLVM header removed
- **[mlir-conversion]** XeGPUToXeVM header removed
- **[mlir-conversion]** XeVMToLLVM populateXeVMToLLVMConversionPatterns signature changed
- **[mlir-dialect-amdgpu]** AMDGPU permlane_swap operation removed
- **[mlir-dialect-amdgpu]** AMDGPU IR CMakeLists refactored
- **[mlir-dialect-amdgpu]** AMDGPU Transforms CMakeLists refactored
- **[mlir-dialect-amx]** AMX dialect documentation changed
- **[mlir-dialect-affine]** Affine Analysis Utils init method signature changed
- **[mlir-dialect-affine]** Affine CMakeLists refactored
- **[mlir-dialect-affine]** Affine TransformOps CMakeLists refactored
- **[mlir-dialect-arith]** Arith Transforms CMakeLists refactored
- **[mlir-dialect-armneon]** ArmNeon CMakeLists refactored

*Full analysis: see `analysis.md`*