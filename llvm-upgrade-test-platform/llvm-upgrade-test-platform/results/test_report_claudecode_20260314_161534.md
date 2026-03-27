# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-14 16:15 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 2 |
| 失败 | 3 |
| 通过率 | 40.00% |
| 构建成功率 | 60.00% |
| 测试通过率 | 40.00% |
| 平均升级次数 | 2.6 |
| 平均耗时 (秒) | 1820 |
| 总耗时 (秒) | 9098 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 5 | 2 | 40.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-b5b943a2bf99 | iree-org/iree | pass | 2 | PASS | PASS | 1866s | 2026-03-14 13:43:55 | 2026-03-14 14:15:01 |
| iree-org__iree-535c063a5445 | iree-org/iree | pass | 2 | PASS | PASS | 1277s | 2026-03-14 14:15:01 | 2026-03-14 14:36:18 |
| iree-org__iree-86b845bcea4f | iree-org/iree | fail | 3 | FAIL | FAIL | 1852s | 2026-03-14 14:36:19 | 2026-03-14 15:07:10 |
| iree-org__iree-2733115ef07a | iree-org/iree | fail | 3 | FAIL | FAIL | 1900s | 2026-03-14 15:07:11 | 2026-03-14 15:38:51 |
| iree-org__iree-32bb4783f730 | iree-org/iree | fail | 3 | PASS | FAIL | 2203s | 2026-03-14 15:38:51 | 2026-03-14 16:15:34 |

## 修改文件详情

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

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-2733115ef07a (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-32bb4783f730 (fail)

修改了 4 个文件：

- `compiler/src/iree/compiler/Codegen/Common/test/block_dynamic_dims.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/propagate_reshapes_by_expansion.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/attention_fuse_by_expansion.mlir`
- `third_party/llvm-project`

## 失败详情

### iree-org__iree-86b845bcea4f
```
      |                       ^
/home/wuxintong/SyncBots/iree/third_party/torch-mlir/lib/Conversion/TorchToTosa/TorchToTosa.cpp:7705:23: error: use of undeclared identifier 'op'
 7705 |             rewriter, op, rightSizeSlice,
      |                       ^
4 errors generated.
ninja: build stopped: subcommand failed.


...
[114/420] Linking CXX static library lib/libiree_compiler_API_Internal_IREEMLIRLSPServerToolEntryPoint.a
[115/420] Linking CXX executable llvm-project/bin/lld
[116/420] Buil
```

### iree-org__iree-2733115ef07a
```
[805/989] Generating /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_dt_uk_i8_i32_llvm-cpu_local-task_avx512vnni_matmul.vmfb from e2e_matmul_cpu_dt_uk_i8_i32_llvm-cpu_local-task_avx512vnni_matmul.mlir
[806/989] Generating /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_experimental_dt_uk_bf16_f32_llvm-cpu_local-task_avx512bf16_matmul.vmfb from e2e_matmul_cpu_experimental_dt_uk_bf16_f32_llvm-cpu_local-task_avx512bf16_matmul.mlir
[807/989] Generating /home/w
```

### iree-org__iree-32bb4783f730
```
Total Test time (real) =   6.07 sec

The following tests FAILED:
	795 - iree/compiler/GlobalOptimization/test/linalg_quantized_conv_to_conv.mlir.test (Failed) iree/compiler/GlobalOptimization/test test-type=lit-test

+ ctest --test-dir build --timeout 900 --output-on-failure --no-tests=error --label-exclude '(^nodocker$|^driver=vulkan$|^driver=metal$|^driver=cuda$|^driver=hip$|^vulkan_uses_vk_khr_shader_float16_int8$|^requires-gpu|^requires-gpu-sm80$|^requires-gpu-rdna3$|^requires-multiple-devic
```
