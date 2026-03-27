# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 10:11 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 66 |
| 通过 | 54 |
| 失败 | 12 |
| 通过率 | 81.82% |
| 构建成功率 | 87.88% |
| 测试通过率 | 93.10% |
| 平均升级次数 | 2.0 |
| 平均耗时 (秒) | 838 |
| 总耗时 (秒) | 55309 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 10 | 6 | 60.00% |
| llvm/circt | 17 | 17 | 100.00% |
| llvm/torch-mlir | 20 | 15 | 75.00% |
| openxla/stablehlo | 10 | 9 | 90.00% |
| triton-lang/triton | 9 | 7 | 77.78% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-26a89c30329b | iree-org/iree | pass | 1 | PASS | PASS | 586s | 2026-03-18 23:15:58 | 2026-03-18 23:25:44 |
| iree-org__iree-c8ba691b4235 | iree-org/iree | fail | 3 | FAIL | N/A | 1219s | 2026-03-18 23:29:45 | 2026-03-18 23:50:04 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | pass | 2 | PASS | PASS | 695s | 2026-03-18 23:50:04 | 2026-03-19 00:01:39 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | pass | 3 | PASS | PASS | 915s | 2026-03-19 00:01:39 | 2026-03-19 00:16:54 |
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | PASS | FAIL | 1253s | 2026-03-19 00:16:54 | 2026-03-19 00:37:47 |
| iree-org__iree-b5b943a2bf99 | iree-org/iree | pass | 2 | PASS | PASS | 525s | 2026-03-19 00:41:23 | 2026-03-19 00:50:08 |
| iree-org__iree-535c063a5445 | iree-org/iree | pass | 2 | PASS | PASS | 863s | 2026-03-19 00:50:08 | 2026-03-19 01:04:31 |
| iree-org__iree-86b845bcea4f | iree-org/iree | fail | 3 | PASS | FAIL | 1648s | 2026-03-19 01:04:31 | 2026-03-19 01:31:59 |
| iree-org__iree-2733115ef07a | iree-org/iree | fail | 3 | FAIL | N/A | 1514s | 2026-03-19 01:31:59 | 2026-03-19 01:57:13 |
| iree-org__iree-32bb4783f730 | iree-org/iree | pass | 3 | PASS | PASS | 827s | 2026-03-19 01:57:13 | 2026-03-19 02:11:00 |
| llvm__circt-55a94d57d34e | llvm/circt | pass | 1 | PASS | PASS | 586s | 2026-03-19 02:11:00 | 2026-03-19 02:20:46 |
| llvm__circt-4b301e0eb4bc | llvm/circt | pass | 1 | PASS | PASS | 566s | 2026-03-19 02:20:46 | 2026-03-19 02:30:12 |
| llvm__circt-6f4b00993453 | llvm/circt | pass | 1 | PASS | PASS | 564s | 2026-03-19 02:30:12 | 2026-03-19 02:39:36 |
| llvm__circt-61accbeb4405 | llvm/circt | pass | 1 | PASS | PASS | 499s | 2026-03-19 02:39:36 | 2026-03-19 02:47:55 |
| llvm__circt-13840773fda7 | llvm/circt | pass | 2 | PASS | PASS | 815s | 2026-03-19 02:47:55 | 2026-03-19 03:01:30 |
| llvm__circt-c3b3ab7d7f16 | llvm/circt | pass | 1 | PASS | PASS | 477s | 2026-03-19 03:01:30 | 2026-03-19 03:09:27 |
| llvm__circt-d405610aa15f | llvm/circt | pass | 2 | PASS | PASS | 802s | 2026-03-19 03:09:27 | 2026-03-19 03:22:49 |
| llvm__circt-3f3b55927cb0 | llvm/circt | pass | 1 | PASS | PASS | 517s | 2026-03-19 03:22:49 | 2026-03-19 03:31:26 |
| llvm__circt-708e0183c78a | llvm/circt | pass | 1 | PASS | PASS | 524s | 2026-03-19 03:31:26 | 2026-03-19 03:40:10 |
| llvm__circt-e6db790d5c6e | llvm/circt | pass | 1 | PASS | PASS | 466s | 2026-03-19 03:40:10 | 2026-03-19 03:47:56 |
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 1 | PASS | PASS | 526s | 2026-03-19 03:47:56 | 2026-03-19 03:56:42 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 1 | PASS | PASS | 341s | 2026-03-19 03:56:42 | 2026-03-19 04:02:23 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | pass | 3 | PASS | PASS | 939s | 2026-03-19 04:02:23 | 2026-03-19 04:18:02 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 3 | FAIL | N/A | 1510s | 2026-03-19 04:18:02 | 2026-03-19 04:43:13 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 2 | PASS | PASS | 1195s | 2026-03-19 04:43:13 | 2026-03-19 05:03:08 |
| llvm__torch-mlir-867eb3904bed | llvm/torch-mlir | pass | 1 | PASS | PASS | 317s | 2026-03-19 05:03:08 | 2026-03-19 05:08:25 |
| llvm__torch-mlir-55c638e8a9b8 | llvm/torch-mlir | pass | 3 | PASS | PASS | 391s | 2026-03-19 05:08:25 | 2026-03-19 05:14:56 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | pass | 3 | PASS | PASS | 732s | 2026-03-19 05:14:56 | 2026-03-19 05:27:08 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | pass | 3 | PASS | PASS | 490s | 2026-03-19 05:27:08 | 2026-03-19 05:35:18 |
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | pass | 1 | PASS | PASS | 300s | 2026-03-19 05:35:18 | 2026-03-19 05:40:18 |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 3 | PASS | PASS | 1088s | 2026-03-19 05:40:18 | 2026-03-19 05:58:26 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 431s | 2026-03-19 05:58:26 | 2026-03-19 06:05:38 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 446s | 2026-03-19 06:05:38 | 2026-03-19 06:13:04 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 432s | 2026-03-19 06:13:04 | 2026-03-19 06:20:16 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 424s | 2026-03-19 06:20:16 | 2026-03-19 06:27:20 |
| openxla__stablehlo-baaf7475f892 | openxla/stablehlo | fail | 3 | FAIL | N/A | 897s | 2026-03-19 06:27:20 | 2026-03-19 06:42:17 |
| openxla__stablehlo-4227a87e42cd | openxla/stablehlo | pass | 2 | PASS | PASS | 466s | 2026-03-19 06:42:18 | 2026-03-19 06:50:04 |
| openxla__stablehlo-0a4440a5c8de | openxla/stablehlo | pass | 2 | PASS | PASS | 515s | 2026-03-19 06:50:04 | 2026-03-19 06:58:38 |
| openxla__stablehlo-be61781ab8e7 | openxla/stablehlo | pass | 1 | PASS | PASS | 436s | 2026-03-19 06:58:38 | 2026-03-19 07:05:54 |
| openxla__stablehlo-54ed073f70da | openxla/stablehlo | pass | 1 | PASS | PASS | 425s | 2026-03-19 07:05:54 | 2026-03-19 07:12:59 |
| triton-lang__triton-0e0c061c858b | triton-lang/triton | pass | 3 | PASS | PASS | 583s | 2026-03-19 08:42:04 | 2026-03-19 08:51:47 |
| triton-lang__triton-12a0aa0803ee | triton-lang/triton | pass | 3 | PASS | PASS | 1196s | 2026-03-19 08:51:47 | 2026-03-19 09:11:43 |
| triton-lang__triton-fff5a2dd0208 | triton-lang/triton | pass | 1 | PASS | PASS | 507s | 2026-03-19 09:11:43 | 2026-03-19 09:20:10 |
| triton-lang__triton-9d5ca6fc9411 | triton-lang/triton | pass | 1 | PASS | PASS | 540s | 2026-03-19 09:20:10 | 2026-03-19 09:29:11 |
| triton-lang__triton-d8da7c998c75 | triton-lang/triton | pass | 2 | PASS | PASS | 613s | 2026-03-19 11:09:24 | 2026-03-19 11:19:37 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | pass | 2 | PASS | PASS | 762s | 2026-03-19 11:19:38 | 2026-03-19 11:32:19 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | pass | 2 | PASS | PASS | 552s | 2026-03-19 11:32:19 | 2026-03-19 11:41:31 |
| triton-lang__triton-acd81049917c | triton-lang/triton | fail | 3 | FAIL | N/A | 1405s | 2026-03-19 13:08:32 | 2026-03-19 13:31:57 |
| triton-lang__triton-3a93d6fdba95 | triton-lang/triton | fail | 3 | FAIL | N/A | 1983s | 2026-03-19 15:33:39 | 2026-03-19 16:06:43 |
| llvm__torch-mlir-9f2ba5abaa85 | llvm/torch-mlir | pass | 3 | PASS | PASS | 1250s | 2026-03-21 22:25:25 | 2026-03-21 22:46:15 |
| llvm__torch-mlir-1ea12dedec9f | llvm/torch-mlir | pass | 3 | PASS | PASS | 1392s | 2026-03-21 22:46:15 | 2026-03-21 23:09:27 |
| llvm__torch-mlir-602d068dcbf7 | llvm/torch-mlir | fail | 4 | PASS | FAIL | 1529s | 2026-03-21 23:09:27 | 2026-03-21 23:34:57 |
| llvm__torch-mlir-0bb263e99415 | llvm/torch-mlir | pass | 3 | PASS | PASS | 1563s | 2026-03-21 23:34:57 | 2026-03-22 00:01:00 |
| llvm__torch-mlir-b0b70577610e | llvm/torch-mlir | fail | 3 | FAIL | N/A | 1771s | 2026-03-22 00:01:00 | 2026-03-22 00:30:31 |
| llvm__torch-mlir-169032010793 | llvm/torch-mlir | fail | 3 | PASS | FAIL | 1419s | 2026-03-22 00:30:31 | 2026-03-22 00:54:10 |
| llvm__torch-mlir-12250739bfe8 | llvm/torch-mlir | fail | 3 | FAIL | N/A | 1531s | 2026-03-22 00:54:10 | 2026-03-22 01:19:41 |
| llvm__torch-mlir-0eba539ef759 | llvm/torch-mlir | pass | 2 | PASS | PASS | 546s | 2026-03-22 01:19:41 | 2026-03-22 01:28:48 |
| llvm__torch-mlir-8b0bf2e2930c | llvm/torch-mlir | pass | 2 | PASS | PASS | 528s | 2026-03-22 01:28:48 | 2026-03-22 01:37:36 |
| llvm__torch-mlir-f5d15ab20e02 | llvm/torch-mlir | pass | 1 | PASS | PASS | 343s | 2026-03-22 01:37:36 | 2026-03-22 01:43:19 |
| llvm__circt-2979ab2a97ec | llvm/circt | pass | 1 | PASS | PASS | 1279s | 2026-03-22 01:43:19 | 2026-03-22 02:04:38 |
| llvm__circt-1a7fc25c634c | llvm/circt | pass | 1 | PASS | PASS | 463s | 2026-03-22 02:04:38 | 2026-03-22 02:12:21 |
| llvm__circt-fce6984ba55a | llvm/circt | pass | 1 | PASS | PASS | 903s | 2026-03-22 02:12:21 | 2026-03-22 02:27:25 |
| llvm__circt-5ee54acb0538 | llvm/circt | pass | 2 | PASS | PASS | 1415s | 2026-03-22 02:27:25 | 2026-03-22 02:51:00 |
| llvm__circt-2b1b9fe24020 | llvm/circt | pass | 2 | PASS | PASS | 1045s | 2026-03-22 02:51:00 | 2026-03-22 03:08:25 |
| llvm__circt-0ab5e06471c9 | llvm/circt | pass | 3 | PASS | PASS | 1376s | 2026-03-22 03:08:25 | 2026-03-22 03:31:21 |
| llvm__circt-a7572c2a2edd | llvm/circt | pass | 1 | PASS | PASS | 651s | 2026-03-22 03:31:21 | 2026-03-22 03:42:13 |

## 修改文件详情

### iree-org__iree-26a89c30329b (pass)

修改了 2 个文件：

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `third_party/llvm-project`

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

### iree-org__iree-b5b943a2bf99 (pass)

修改了 3 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `third_party/llvm-project`

### iree-org__iree-535c063a5445 (pass)

修改了 2 个文件：

- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `third_party/llvm-project`

### iree-org__iree-86b845bcea4f (fail)

修改了 5 个文件：

- `compiler/src/iree/compiler/Codegen/Common/TransformExtensions/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/Common/TransformExtensions/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/Common/TransformExtensions/CommonExtensions.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-2733115ef07a (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-32bb4783f730 (pass)

修改了 5 个文件：

- `compiler/src/iree/compiler/Codegen/Common/test/block_dynamic_dims.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/propagate_reshapes_by_expansion.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/attention_fuse_by_expansion.mlir`
- `compiler/src/iree/compiler/GlobalOptimization/test/linalg_quantized_conv_to_conv.mlir`
- `third_party/llvm-project`

### llvm__circt-55a94d57d34e (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-4b301e0eb4bc (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `lib/Dialect/FIRRTL/Transforms/ResolvePaths.cpp`
- `llvm`

### llvm__circt-6f4b00993453 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-61accbeb4405 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-13840773fda7 (pass)

修改了 2 个文件：

- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm`

### llvm__circt-c3b3ab7d7f16 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-d405610aa15f (pass)

修改了 2 个文件：

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

### llvm__circt-3f3b55927cb0 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-708e0183c78a (pass)

修改了 2 个文件：

- `llvm`
- `tools/arcilator/arcilator.cpp`

### llvm__circt-e6db790d5c6e (pass)

修改了 1 个文件：

- `llvm`

### llvm__torch-mlir-1b221cd8cc3f (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-ac33bab4f3c1 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-77d0c3e2fc54 (pass)

修改了 8 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `lib/Dialect/TorchConversion/Transforms/CMakeLists.txt`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`
- `test/Dialect/TorchConversion/func-backend-type-conversion.mlir`

### llvm__torch-mlir-e530dcab43d5 (fail)

修改了 9 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-d7e34845a7bb (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `test/CMakeLists.txt`

### llvm__torch-mlir-867eb3904bed (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-55c638e8a9b8 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-22a68fd1f521 (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-3497c24a745f (pass)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

### llvm__torch-mlir-389541fb9ddd (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### openxla__stablehlo-127d2f238010 (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

### openxla__stablehlo-d496423cdb7f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-1ef9e390b529 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-96acdcb7724f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-baaf7475f892 (fail)

修改了 8 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/Base.td`
- `stablehlo/dialect/StablehloAttrs.td`
- `stablehlo/transforms/ChloDecompositionPatterns.td`
- `stablehlo/transforms/StablehloCompatibilityExpanderPatterns.td`
- `stablehlo/transforms/StablehloComplexMathExpanderPatterns.td`
- `stablehlo/transforms/StablehloLegalizeDeprecatedOpsPatterns.td`
- `stablehlo/transforms/optimization/StablehloAggressiveSimplificationPatterns.td`

### openxla__stablehlo-4227a87e42cd (pass)

修改了 2 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/interpret/probe.mlir`

### openxla__stablehlo-0a4440a5c8de (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/tosa/transforms/StablehloQuantLegalizeToTosaRescale.cpp`
- `stablehlo/conversions/tosa/transforms/TosaRescaleLegalizeToStablehlo.cpp`

### openxla__stablehlo-be61781ab8e7 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-54ed073f70da (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### triton-lang__triton-0e0c061c858b (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/python/triton_amd.cc`

### triton-lang__triton-12a0aa0803ee (pass)

修改了 3 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUTransforms/CanonicalizePointers.cpp`
- `third_party/amd/python/triton_amd.cc`

### triton-lang__triton-fff5a2dd0208 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-9d5ca6fc9411 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-d8da7c998c75 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-2446c2f91a87 (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp`

### triton-lang__triton-28e7587c5f67 (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `test/Conversion/warp_specialize_to_llvm.mlir`

### triton-lang__triton-acd81049917c (fail)

修改了 7 个文件：

- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `third_party/amd/include/Analysis/RangeAnalysis.h`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/Dialect/NVWS/Transforms/LowerAref.cpp`

### triton-lang__triton-3a93d6fdba95 (fail)

修改了 4 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/TritonGPUToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/Utility.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TritonGPUToLLVM.cpp`

### llvm__torch-mlir-9f2ba5abaa85 (pass)

修改了 9 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`
- `test/Dialect/Torch/invalid.mlir`

### llvm__torch-mlir-1ea12dedec9f (pass)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`

### llvm__torch-mlir-602d068dcbf7 (fail)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-0bb263e99415 (pass)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToLinalg/TensorConstructors.cpp`
- `lib/Conversion/TorchToLinalg/Utils.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-b0b70577610e (fail)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-169032010793 (fail)

修改了 10 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-12250739bfe8 (fail)

修改了 10 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToLinalg/Uncategorized.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-0eba539ef759 (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-8b0bf2e2930c (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-f5d15ab20e02 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__circt-2979ab2a97ec (pass)

修改了 8 个文件：

- `include/circt/Dialect/Arc/ArcOps.td`
- `include/circt/Dialect/Handshake/HandshakeOps.td`
- `include/circt/Dialect/Kanagawa/KanagawaOps.td`
- `include/circt/Dialect/SV/SVStatements.td`
- `include/circt/Dialect/Sim/SimOps.td`
- `include/circt/Dialect/SystemC/SystemCStatements.td`
- `llvm`
- `tools/circt-lsp-server/CMakeLists.txt`

### llvm__circt-1a7fc25c634c (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-fce6984ba55a (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-5ee54acb0538 (pass)

修改了 2 个文件：

- `include/circt/Dialect/SV/SVExpressions.td`
- `llvm`

### llvm__circt-2b1b9fe24020 (pass)

修改了 2 个文件：

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

### llvm__circt-0ab5e06471c9 (pass)

修改了 4 个文件：

- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`

### llvm__circt-a7572c2a2edd (pass)

修改了 1 个文件：

- `llvm`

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

### iree-org__iree-86b845bcea4f
```
type=lit-test                                     
           INFO         out|        320 - iree/compiler/Codegen/LLVMGPU/test/transform_dialect_bufferize.mlir.test     
                    (Failed) iree/compiler/Codegen/LLVMGPU/test test-type=lit-test                                     
           INFO         out|        503 -                                                                              
                    iree/compiler/Dialect/HAL/Transforms/test/dump_executable_benchmarks.
```

### iree-org__iree-2733115ef07a
```
ul/e2e_matmul_cpu_experimental_dt_uk_bf16_bf16_ll
                    vm-cpu_local-task_avx512bf16_matmul.vmfb from                                                      
                    e2e_matmul_cpu_experimental_dt_uk_bf16_bf16_llvm-cpu_local-task_avx512bf16_matmul.mlir             
           INFO         out| [807/989] Generating                                                                      
                    /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_ex
```

### llvm__torch-mlir-e530dcab43d5
```
stDialect.dir/TestPatterns.cpp.o                 
[04:43:03] INFO         out| [474/1273] Building CXX object                                                            
                    tools/mlir/lib/ExecutionEngine/CMakeFiles/mlir_c_runner_utils.dir/SparseTensorRuntime.cpp.o        
[04:43:05] INFO         out| [475/1273] Building CXX object                                                            
                    tools/mlir/lib/CMakeFiles/obj.MLIRRegisterAllDialects.dir/RegisterAllD
```

### openxla__stablehlo-baaf7475f892
```
                                                 
                    stablehlo/transforms/CMakeFiles/obj.StablehloPasses.dir/VhloLegalizeToStablehlo.cpp.o              
           INFO         out| [160/195] Building CXX object                                                             
                    stablehlo/transforms/CMakeFiles/obj.StablehloPasses.dir/StablehloLegalizeToVhlo.cpp.o              
[06:41:56] INFO         out| [161/195] Building CXX object stablehlo/dialect/CMakeFiles/ob
```

### triton-lang__triton-acd81049917c
```
                                   
           INFO         err|                                                                                            
           INFO         err| × Failed to build installable wheels for some pyproject.toml based projects                
           INFO         err| ╰─> triton                                                                                 
           INFO         err| make[1]: *** [Makefile:107: dev-install-triton] Error 1                 
```

### triton-lang__triton-3a93d6fdba95
```
                                   
           INFO         err|                                                                                            
           INFO         err| × Failed to build installable wheels for some pyproject.toml based projects                
           INFO         err| ╰─> triton                                                                                 
           INFO         err| make[1]: *** [Makefile:104: dev-install-triton] Error 1                 
```

### llvm__torch-mlir-602d068dcbf7
```
    out|                                                                          
           INFO         out|                                                                          
           INFO         out| Testing Time: 5.30s                                                      
           INFO         out|                                                                          
           INFO         out| Total Discovered Tests: 113                                              
     
```

### llvm__torch-mlir-b0b70577610e
```
 false>                                                                          
                    >::<anonymous>.{anonymous}::ELFDumper<llvm::object::ELFType<llvm::endianness::litt
                    le, false>                                                                        
                    >::dynamic_symbols().llvm::ArrayRef<llvm::object::Elf_Sym_Impl<llvm::object::ELFTy
                    pe<llvm::endianness::little, false> > >::operator[](0)’                           
      
```

### llvm__torch-mlir-169032010793
```
    out|                                                                          
           INFO         out|                                                                          
           INFO         out| Testing Time: 5.56s                                                      
           INFO         out|                                                                          
           INFO         out| Total Discovered Tests: 112                                              
     
```

### llvm__torch-mlir-12250739bfe8
```
 false>                                                                          
                    >::<anonymous>.{anonymous}::ELFDumper<llvm::object::ELFType<llvm::endianness::litt
                    le, false>                                                                        
                    >::dynamic_symbols().llvm::ArrayRef<llvm::object::Elf_Sym_Impl<llvm::object::ELFTy
                    pe<llvm::endianness::little, false> > >::operator[](0)’                           
      
```
