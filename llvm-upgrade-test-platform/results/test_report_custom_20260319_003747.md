# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 00:37 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 4 |
| 通过 | 2 |
| 失败 | 2 |
| 通过率 | 50.00% |
| 构建成功率 | 75.00% |
| 测试通过率 | 66.67% |
| 平均升级次数 | 2.8 |
| 平均耗时 (秒) | 1020 |
| 总耗时 (秒) | 4082 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 4 | 2 | 50.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-c8ba691b4235 | iree-org/iree | fail | 3 | FAIL | N/A | 1219s | 2026-03-18 23:29:45 | 2026-03-18 23:50:04 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | pass | 2 | PASS | PASS | 695s | 2026-03-18 23:50:04 | 2026-03-19 00:01:39 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | pass | 3 | PASS | PASS | 915s | 2026-03-19 00:01:39 | 2026-03-19 00:16:54 |
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | PASS | FAIL | 1253s | 2026-03-19 00:16:54 | 2026-03-19 00:37:47 |

## 修改文件详情

### iree-org__iree-c8ba691b4235 (fail)

修改了 70 个文件：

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

### iree-org__iree-b3ef1d5708da (pass)

修改了 7 个文件：

- `tests/e2e/regression/BUILD.bazel`
- `tests/e2e/regression/CMakeLists.txt`
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `tests/e2e/tosa_ops/BUILD.bazel`
- `tests/e2e/tosa_ops/CMakeLists.txt`
- `tests/e2e/tosa_ops/fully_connected.mlir`
- `third_party/llvm-project`

### iree-org__iree-ecfe2b07ed10 (pass)

修改了 9 个文件：

- `compiler/plugins/input/TOSA/InputConversion/test/apply_pdl_patterns_tosa.mlir`
- `compiler/plugins/input/TOSA/InputConversion/test/tosa.pdl.mlir`
- `samples/custom_dispatch/cpu/mlp_plugin/mlp_tosa.mlir`
- `samples/custom_dispatch/cpu/mlp_plugin/mlp_tosa_spec.pdl.mlir`
- `tests/e2e/regression/dynamic_tosa_clamp.mlir`
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `tests/e2e/tosa_ops/clamp.mlir`
- `tests/e2e/tosa_ops/reshape.mlir`
- `third_party/llvm-project`

### iree-org__iree-e4c683f90744 (fail)

修改了 11 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToNVVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `compiler/src/iree/compiler/Codegen/SPIRV/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/SPIRV/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/SPIRV/ConvertToSPIRVPass.cpp`
- `third_party/llvm-project`

## 失败详情

### iree-org__iree-c8ba691b4235
```
                                                 
                    llvm-external-projects/stablehlo/stablehlo/transforms/CMakeFiles/obj.StablehloPasses.dir/StablehloL
                    egalizeToVhlo.cpp.o                                                                                
[23:50:03] INFO         out| [345/1248] Building CXX object                                                            
                    compiler/plugins/input/Torch/torch-mlir/CMakeFiles/iree_compiler_plugi
```

### iree-org__iree-e4c683f90744
```
PU/test/convert_to_rocdl.mlir.test (Failed)       
                    iree/compiler/Codegen/LLVMGPU/test test-type=lit-test                                              
           INFO         out|        332 - iree/compiler/Codegen/LLVMGPU/test/vector_lowering.mlir.test (Failed)        
                    iree/compiler/Codegen/LLVMGPU/test test-type=lit-test                                              
           INFO         out|        402 - iree/compiler/Codegen/SPIRV/test/vectorize_elem
```
