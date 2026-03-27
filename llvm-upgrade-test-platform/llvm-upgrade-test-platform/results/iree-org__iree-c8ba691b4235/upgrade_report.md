# LLVM Upgrade Report
**Date:** 2026-03-18 15:50 UTC
**Target LLVM:**  (3e61c1ab7f5d)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/plugins/target/LLVMCPU/test/materialize_homogeneous_encodings.mlir`
- `compiler/src/iree/compiler/Codegen/Common/CPU/CPULowerToUKernels.cpp`
- `compiler/src/iree/compiler/Codegen/Common/CPU/CPUPrepareUkernels.cpp`
- `compiler/src/iree/compiler/Codegen/Common/CPU/test/lower_to_ukernel_ops.mlir`
- `compiler/src/iree/compiler/Codegen/Common/CPU/test/prepare_ukernels.mlir`
- `compiler/src/iree/compiler/Codegen/Common/ConvertToDestinationPassingStylePass.cpp`
- `compiler/src/iree/compiler/Codegen/Common/DecomposePackUnPackOps.cpp`
- `compiler/src/iree/compiler/Codegen/Common/EncodingUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_fuse_and_hoist_forall.mlir`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_pack_to_instrinsics.mlir`
- `compiler/src/iree/compiler/Codegen/Common/GenericVectorization.cpp`
- `compiler/src/iree/compiler/Codegen/Common/MaterializeEncoding.cpp`
- `compiler/src/iree/compiler/Codegen/Common/MaterializeEncodingPatterns.cpp`
- `compiler/src/iree/compiler/Codegen/Common/TileInferenceUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Common/test/convert_to_destination_passing_style.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_boundary_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/generic_vectorization.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/gpu_materialize_encoding_gfx942.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/iree_comprehensive_bufferize.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/llvmcpu_materialize_encoding.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/tile_and_distribute_to_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/vmvx_materialize_encoding.mlir`
- `compiler/src/iree/compiler/Codegen/Interfaces/BufferizationInterfaces.cpp`
- `compiler/src/iree/compiler/Codegen/Interfaces/PartitionableLoopsInterface.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/KernelDispatch.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/LLVMCPUPeel.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/peel.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_pack_unpack_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_aarch64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_x86_64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/tile-root-fuse-consumer-producer.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/KernelConfig.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/LLVMGPUTensorPad.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/ROCDL/config_tile_and_fuse.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/gpu_set_num_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/pack_pipeline_test.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/tensor_pad.mlir`
- `compiler/src/iree/compiler/Codegen/Utils/CPUUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.h`
- `compiler/src/iree/compiler/Codegen/VMVX/test/select_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/AnnotateDispatches.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/InitializeEmptyTensors.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/test/annotate_dispatches.mlir`
- `compiler/src/iree/compiler/DispatchCreation/FormDispatchRegions.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FormScalarDispatches.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FusionPreprocessing.cpp`
- `compiler/src/iree/compiler/DispatchCreation/SinkReshapes.cpp`
- `compiler/src/iree/compiler/DispatchCreation/test/collapse_dimensions.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/dispatch_region_formation_preprocessing.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/form_dispatch_regions.mlir`
- `compiler/src/iree/compiler/ExternalInterfaces/UtilExternalModels.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/DataLayoutPropagation.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/GlobalLoopInvariantCodeMotion.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/SimplifyPackUnpack.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/test/data_layout_propagation.mlir`
- `compiler/src/iree/compiler/GlobalOptimization/test/global_loop_invariant_code_motion.mlir`
- `compiler/src/iree/compiler/GlobalOptimization/test/hoist_into_globals.mlir`
- `compiler/src/iree/compiler/Preprocessing/Common/ConvertConvToChannelsLast.cpp`
- `compiler/src/iree/compiler/Preprocessing/Common/test/conv_to_channels_last.mlir`
- `compiler/src/iree/compiler/Tools/init_mlir_dialects.h`
- `tests/e2e/regression/pack_pad_transpose_1x9_into_2x4x8x4_issue_12546.mlir`
- `tests/e2e/tensor_ops/pack.mlir`
- `tests/e2e/tensor_ops/pack_dynamic_inner_tiles.mlir`
- `tests/e2e/tensor_ops/pack_i8.mlir`
- `tests/e2e/tensor_ops/unpack.mlir`
- `third_party/llvm-project`
- `third_party/pybind11/`

*71 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DataFlowFramework operator<< parameters changed to const reference
- **[mlir]** LatticeAnchor operator<< parameter changed to const reference
- **[llvm]** Removed ReplaceExternalCallEdge method from CallGraph
- **[llvm]** Removed removeCallEdgeFor method from CallGraphNode
- **[llvm]** Removed removeAnyCallEdgeTo method from CallGraphNode

*Full analysis: see `analysis.md`*