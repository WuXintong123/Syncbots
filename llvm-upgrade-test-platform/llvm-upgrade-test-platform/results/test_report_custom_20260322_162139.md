# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 16:21 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 6 |
| 失败 | 4 |
| 通过率 | 60.00% |
| 构建成功率 | 70.00% |
| 测试通过率 | 85.71% |
| 平均升级次数 | 2.6 |
| 平均耗时 (秒) | 1300 |
| 总耗时 (秒) | 13004 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 10 | 6 | 60.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-6ec861f695a6 | iree-org/iree | fail | 3 | FAIL | N/A | 1462s | 2026-03-22 12:44:54 | 2026-03-22 13:09:16 |
| iree-org__iree-4a7af8728126 | iree-org/iree | fail | 3 | FAIL | N/A | 1118s | 2026-03-22 13:09:16 | 2026-03-22 13:27:54 |
| iree-org__iree-6052a1d14ca2 | iree-org/iree | fail | 3 | FAIL | N/A | 1080s | 2026-03-22 13:27:54 | 2026-03-22 13:45:54 |
| iree-org__iree-d22422077642 | iree-org/iree | pass | 2 | PASS | PASS | 897s | 2026-03-22 13:45:54 | 2026-03-22 14:00:51 |
| iree-org__iree-1684c5647dca | iree-org/iree | pass | 2 | PASS | PASS | 718s | 2026-03-22 14:00:52 | 2026-03-22 14:12:50 |
| iree-org__iree-d3eef09090d8 | iree-org/iree | pass | 3 | PASS | PASS | 798s | 2026-03-22 14:12:50 | 2026-03-22 14:26:08 |
| iree-org__iree-8cf207726908 | iree-org/iree | pass | 4 | PASS | PASS | 1413s | 2026-03-22 14:26:08 | 2026-03-22 14:49:41 |
| iree-org__iree-53e960146727 | iree-org/iree | pass | 1 | PASS | PASS | 1182s | 2026-03-22 14:49:41 | 2026-03-22 15:09:23 |
| iree-org__iree-41dcee93c715 | iree-org/iree | pass | 2 | PASS | PASS | 2004s | 2026-03-22 15:09:23 | 2026-03-22 15:42:47 |
| iree-org__iree-480c4f4a0bf4 | iree-org/iree | fail | 3 | PASS | FAIL | 2332s | 2026-03-22 15:42:47 | 2026-03-22 16:21:39 |

## 修改文件详情

### iree-org__iree-6ec861f695a6 (fail)

修改了 7 个文件：

- `compiler/src/iree/compiler/Codegen/Common/FlattenMemRefSubspanPass.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/VMVX/VMVXLowerLinalgMicrokernels.cpp`
- `compiler/src/iree/compiler/Dialect/Util/Conversion/MemRefToUtil/Patterns.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-4a7af8728126 (fail)

修改了 6 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/VectorContractCustomKernels.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/TypeConverter.cpp`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOpFolders.cpp`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOps.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-6052a1d14ca2 (fail)

修改了 7 个文件：

- `compiler/src/iree/compiler/Codegen/Interfaces/Interfaces.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/IR/FlowOps.td`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamOps.td`
- `compiler/src/iree/compiler/Dialect/Util/IR/UtilOps.td`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOps.td`
- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-d22422077642 (pass)

修改了 3 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/nvvm_extract_address_computation.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/pipeline_matvec.mlir`
- `third_party/llvm-project`

### iree-org__iree-1684c5647dca (pass)

修改了 3 个文件：

- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_vector_distribution.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/Conversion/MeshToFlow/test/channel_creation.mlir`
- `third_party/llvm-project`

### iree-org__iree-d3eef09090d8 (pass)

修改了 4 个文件：

- `compiler/src/iree/compiler/Dialect/HAL/IR/HALTypes.h`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamTypes.h`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputDialect.h`
- `third_party/llvm-project`

### iree-org__iree-8cf207726908 (pass)

修改了 16 个文件：

- `compiler/src/iree/compiler/Codegen/Common/test/bufferize_copy_only_dispatches.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/fold_tensor_extract_op.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/iree_comprehensive_bufferize.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/tile_and_distribute_to_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/Dialect/GPU/IR/IREEGPUDialect.td`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_x86_64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/gpu_set_num_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/config_default_linalg_ext_ops.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/tile_and_promote_cooperative_matrix.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/IR/FlowOps.td`
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALBase.td`
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALOps.td`
- `compiler/src/iree/compiler/Dialect/LinalgExt/IR/TilingInterfaceImpl.cpp`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamOps.td`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputOps.td`
- `third_party/llvm-project`

### iree-org__iree-53e960146727 (pass)

修改了 5 个文件：

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensionsOps.td`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/transform_dialect_vector_distribution.mlir`
- `third_party/llvm-project`

### iree-org__iree-41dcee93c715 (pass)

修改了 28 个文件：

- `compiler/src/iree/compiler/Codegen/Common/DecomposePackUnPackOps.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_f64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/control_flow_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/list_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/list_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/shift_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/shift_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/type_conversion.mlir`
- `third_party/llvm-project`

### iree-org__iree-480c4f4a0bf4 (fail)

修改了 6 个文件：

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/vector_reduction_to_gpu.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_split_reduction_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `third_party/llvm-project`

## 失败详情

### iree-org__iree-6ec861f695a6
```
ree/build/tests/e2e/matmul/e2e_matmul_cpu_dt_uk_f32_f32_llvm-cpu
                    _local-task_avx512_matmul.vmfb from                                                       
                    e2e_matmul_cpu_dt_uk_f32_f32_llvm-cpu_local-task_avx512_matmul.mlir                       
           INFO         out| [303/989] Generating                                                             
                    /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_dt_uk_bf16_bf1
```

### iree-org__iree-4a7af8728126
```
ch/torch-mlir/CMakeFiles/iree_compiler_plugins_input_Torch_torch
                    -mlir_TorchDialectPasses.objects.dir/__/__/__/__/__/third_party/torch-mlir/lib/Dialect/Tor
                    ch/Transforms/DecomposeComplexOps.cpp.o                                                   
[13:27:53] INFO         out| [771/1119] Building CXX object                                                   
                    compiler/plugins/input/Torch/torch-mlir/CMakeFiles/iree_compiler_plugins_input_Tor
```

### iree-org__iree-6052a1d14ca2
```
ree/build/tests/e2e/matmul/e2e_matmul_cpu_experimental_dt_uk_bf1
                    6_bf16_llvm-cpu_local-task_avx512bf16_matmul.vmfb from                                    
                    e2e_matmul_cpu_experimental_dt_uk_bf16_bf16_llvm-cpu_local-task_avx512bf16_matmul.mlir    
           INFO         out| [812/989] Generating                                                             
                    /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_experimental_d
```

### iree-org__iree-480c4f4a0bf4
```
st                                                     = 374.09  
                    sec*proc (862 tests)                                                                      
           INFO         out|                                                                                  
           INFO         out| Total Test time (real) =   6.01 sec                                              
           INFO         out|                                                                         
```
