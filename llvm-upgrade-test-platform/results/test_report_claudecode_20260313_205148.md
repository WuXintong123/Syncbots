# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-13 20:51 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 2 |
| 失败 | 3 |
| 通过率 | 40.00% |
| 构建成功率 | 40.00% |
| 测试通过率 | 40.00% |
| 平均升级次数 | 2.2 |
| 平均耗时 (秒) | 1043 |
| 总耗时 (秒) | 5214 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 5 | 2 | 40.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-26a89c30329b | iree-org/iree | pass | 1 | PASS | PASS | 639s | 2026-03-13 19:24:53 | 2026-03-13 19:35:32 |
| iree-org__iree-c8ba691b4235 | iree-org/iree | fail | 3 | FAIL | FAIL | 1745s | 2026-03-13 19:35:33 | 2026-03-13 20:04:37 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | fail | 3 | FAIL | FAIL | 896s | 2026-03-13 20:04:38 | 2026-03-13 20:19:33 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | pass | 1 | PASS | PASS | 935s | 2026-03-13 20:19:33 | 2026-03-13 20:35:08 |
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | FAIL | FAIL | 1000s | 2026-03-13 20:35:08 | 2026-03-13 20:51:48 |

## 修改文件详情

### iree-org__iree-26a89c30329b (pass)

修改了 2 个文件：

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `third_party/llvm-project`

### iree-org__iree-c8ba691b4235 (fail)

修改了 77 个文件：

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `compiler/plugins/input/TOSA/PluginRegistration.cpp`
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
- `compiler/src/iree/compiler/Codegen/LLVMCPU/Passes.cpp`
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
- `compiler/src/iree/compiler/Codegen/SPIRV/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/CPUUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.h`
- `compiler/src/iree/compiler/Codegen/VMVX/test/select_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/AnnotateDispatches.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/InitializeEmptyTensors.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/test/annotate_dispatches.mlir`
- `compiler/src/iree/compiler/Dialect/HAL/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/Dialect/Stream/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Transforms/Passes.cpp`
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
- `compiler/src/iree/compiler/Tools/init_mlir_passes.h`
- `tests/e2e/regression/pack_pad_transpose_1x9_into_2x4x8x4_issue_12546.mlir`
- `tests/e2e/tensor_ops/pack.mlir`
- `tests/e2e/tensor_ops/pack_dynamic_inner_tiles.mlir`
- `tests/e2e/tensor_ops/pack_i8.mlir`
- `tests/e2e/tensor_ops/unpack.mlir`
- `third_party/llvm-project`

### iree-org__iree-b3ef1d5708da (fail)

修改了 1 个文件：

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

修改了 8 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToNVVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `third_party/llvm-project`

## 失败详情

### iree-org__iree-c8ba691b4235
```
[356/504] Building CXX object samples/emitc_modules/CMakeFiles/iree_samples_emitc_modules_import_module_test.dir/import_module_test.cc.o
[357/504] Building CXX object runtime/src/iree/vm/bytecode/CMakeFiles/iree_vm_bytecode_module_test.dir/dispatch_async_test.cc.o
[358/504] Building CXX object samples/emitc_modules/CMakeFiles/iree_samples_emitc_modules_add_module_test.dir/add_module_test.cc.o
[359/504] Building CXX object runtime/src/iree/vm/bytecode/CMakeFiles/iree_vm_bytecode_module_test.dir/m
```

### iree-org__iree-b3ef1d5708da
```
[190/554] Generating check_llvm-cpu-host_local-task_dot_general.mlir_module.vmfb from dot_general.mlir
[191/554] Generating check_llvm-cpu-host_local-task_dot.mlir_module.vmfb from dot.mlir
[192/554] Generating check_llvm-cpu_local-task_dot.mlir_module.vmfb from dot.mlir
[193/554] Generating check_llvm-cpu-host_local-task_reduce.mlir_module.vmfb from reduce.mlir
[194/554] Generating check_llvm-cpu_local-task_reduce.mlir_module.vmfb from reduce.mlir
ninja: build stopped: subcommand failed.


...

```

### iree-org__iree-e4c683f90744
```
[205/619] Generating check_llvm-cpu-host_local-task_reduce.mlir_module.vmfb from reduce.mlir
[206/619] Generating check_llvm-cpu-host_local-task_dot_general.mlir_module.vmfb from dot_general.mlir
[207/619] Generating check_llvm-cpu_local-task_dot.mlir_module.vmfb from dot.mlir
[208/619] Generating check_llvm-cpu_local-task_dot_general.mlir_module.vmfb from dot_general.mlir
[209/619] Generating check_llvm-cpu-host_local-task_dot.mlir_module.vmfb from dot.mlir
ninja: build stopped: subcommand fail
```
