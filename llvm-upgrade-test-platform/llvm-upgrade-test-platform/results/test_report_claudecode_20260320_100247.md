# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 10:02 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 9 |
| 通过 | 3 |
| 失败 | 6 |
| 通过率 | 33.33% |
| 构建成功率 | 66.67% |
| 测试通过率 | 33.33% |
| 平均升级次数 | 2.4 |
| 平均耗时 (秒) | 1321 |
| 总耗时 (秒) | 11885 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 9 | 3 | 33.33% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-6ec861f695a6 | iree-org/iree | fail | 3 | FAIL | FAIL | 1375s | 2026-03-20 06:44:40 | 2026-03-20 07:07:36 |
| iree-org__iree-4a7af8728126 | iree-org/iree | fail | 3 | PASS | FAIL | 1548s | 2026-03-20 07:07:36 | 2026-03-20 07:33:24 |
| iree-org__iree-6052a1d14ca2 | iree-org/iree | fail | 3 | FAIL | FAIL | 1315s | 2026-03-20 07:33:24 | 2026-03-20 07:55:19 |
| iree-org__iree-d22422077642 | iree-org/iree | fail | 3 | PASS | FAIL | 2055s | 2026-03-20 07:55:19 | 2026-03-20 08:29:35 |
| iree-org__iree-1684c5647dca | iree-org/iree | fail | 3 | FAIL | FAIL | 1491s | 2026-03-20 08:29:35 | 2026-03-20 08:54:26 |
| iree-org__iree-d3eef09090d8 | iree-org/iree | pass | 2 | PASS | PASS | 885s | 2026-03-20 08:54:26 | 2026-03-20 09:09:11 |
| iree-org__iree-8cf207726908 | iree-org/iree | pass | 1 | PASS | PASS | 739s | 2026-03-20 09:09:12 | 2026-03-20 09:21:30 |
| iree-org__iree-53e960146727 | iree-org/iree | pass | 1 | PASS | PASS | 970s | 2026-03-20 09:21:30 | 2026-03-20 09:37:40 |
| iree-org__iree-41dcee93c715 | iree-org/iree | fail | 3 | PASS | FAIL | 1507s | 2026-03-20 09:37:41 | 2026-03-20 10:02:47 |

## 修改文件详情

### iree-org__iree-6ec861f695a6 (fail)

修改了 10 个文件：

- `compiler/src/iree/compiler/Codegen/Common/FlattenMemRefSubspanPass.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/VMVX/VMVXLowerLinalgMicrokernels.cpp`
- `compiler/src/iree/compiler/Dialect/Util/Conversion/MemRefToUtil/Patterns.cpp`
- `compiler/src/iree/compiler/Dialect/Util/IR/UtilOps.td`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputOps.td`
- `third_party/llvm-project`
- `third_party/stablehlo`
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

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-d22422077642 (fail)

修改了 3 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `third_party/llvm-project`

### iree-org__iree-1684c5647dca (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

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

修改了 6 个文件：

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.h`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensionsOps.td`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/transform_dialect_vector_distribution.mlir`
- `third_party/llvm-project`

### iree-org__iree-41dcee93c715 (fail)

修改了 30 个文件：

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
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops_i64.mlir`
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

## 失败详情

### iree-org__iree-6ec861f695a6
```
FAILED: [code=1] tests/e2e/tosa_ops/check_llvm-cpu_local-task_pad.mlir_module.vmfb /home/wuxintong/SyncBots/iree/build/tests/e2e/tosa_ops/check_llvm-cpu_local-task_pad.mlir_module.vmfb 
cd /home/wuxintong/SyncBots/iree/build/tests/e2e/tosa_ops && /home/wuxintong/SyncBots/iree/build/tools/iree-compile --output-format=vm-bytecode --mlir-print-op-on-diagnostic=false --iree-hal-target-backends=llvm-cpu --iree-input-type=tosa --iree-llvmcpu-target-cpu=generic /home/wuxintong/SyncBots/iree/tests/e2e/t
```

### iree-org__iree-4a7af8728126
```
+ iree-opt --split-input-file '--pass-pipeline=builtin.module(func.func(iree-codegen-decompose-softmax),cse)' /home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Codegen/Common/test/decompose_softmax.mlir
+ FileCheck /home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Codegen/Common/test/decompose_softmax.mlir
/home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Codegen/Common/test/decompose_softmax.mlir:16:11: error: CHECK: expected string not found in input
// CHECK: %[[CST:.+]] 
```

### iree-org__iree-6052a1d14ca2
```
[478/618] Generating vulkan-spirv_command_buffer_dispatch_test.bin from command_buffer_dispatch_test.mlir
FAILED: [code=134] runtime/src/iree/hal/drivers/vulkan/cts/vulkan-spirv_command_buffer_dispatch_test.bin /home/wuxintong/SyncBots/iree/build/runtime/src/iree/hal/drivers/vulkan/cts/vulkan-spirv_command_buffer_dispatch_test.bin 
cd /home/wuxintong/SyncBots/iree/build/runtime/src/iree/hal/drivers/vulkan/cts && /home/wuxintong/SyncBots/iree/build/tools/iree-compile --output-format=vm-bytecode -
```

### iree-org__iree-d22422077642
```
+ iree-opt '--pass-pipeline=builtin.module(hal.executable(hal.executable.variant(builtin.module(iree-codegen-llvmgpu-configuration-pipeline), iree-codegen-linalg-to-nvvm-pipeline)))' --iree-gpu-test-target=sm_80 -split-input-file /home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Codegen/LLVMGPU/test/nvvm_extract_address_computation.mlir -o -
+ FileCheck /home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Codegen/LLVMGPU/test/nvvm_extract_address_computation.mlir
/home/wuxintong/SyncB
```

### iree-org__iree-1684c5647dca
```
FAILED: [code=1] compiler/plugins/input/Torch/torch-mlir/CMakeFiles/iree_compiler_plugins_input_Torch_torch-mlir_TorchDialectIR.objects.dir/__/__/__/__/__/third_party/torch-mlir/lib/Dialect/Torch/IR/TorchOps.cpp.o 
/usr/bin/clang++  -I/home/wuxintong/SyncBots/iree -I/home/wuxintong/SyncBots/iree/build -I/home/wuxintong/SyncBots/iree/third_party/torch-mlir/include -I/home/wuxintong/SyncBots/iree/compiler/plugins/input/Torch -I/home/wuxintong/SyncBots/iree/build/compiler/plugins/input/Torch -I/hom
```

### iree-org__iree-41dcee93c715
```
+ iree-opt --split-input-file '--pass-pipeline=builtin.module(vm.module(iree-vm-ordinal-allocation),vm.module(iree-convert-vm-to-emitc))' /home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops.mlir
+ FileCheck /home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops.mlir
/home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops.mlir:6:12: error: CHECK: 
```
