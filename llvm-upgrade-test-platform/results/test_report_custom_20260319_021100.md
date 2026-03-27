# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 02:11 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 3 |
| 失败 | 2 |
| 通过率 | 60.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 75.00% |
| 平均升级次数 | 2.6 |
| 平均耗时 (秒) | 1075 |
| 总耗时 (秒) | 5377 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 5 | 3 | 60.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-b5b943a2bf99 | iree-org/iree | pass | 2 | PASS | PASS | 525s | 2026-03-19 00:41:23 | 2026-03-19 00:50:08 |
| iree-org__iree-535c063a5445 | iree-org/iree | pass | 2 | PASS | PASS | 863s | 2026-03-19 00:50:08 | 2026-03-19 01:04:31 |
| iree-org__iree-86b845bcea4f | iree-org/iree | fail | 3 | PASS | FAIL | 1648s | 2026-03-19 01:04:31 | 2026-03-19 01:31:59 |
| iree-org__iree-2733115ef07a | iree-org/iree | fail | 3 | FAIL | N/A | 1514s | 2026-03-19 01:31:59 | 2026-03-19 01:57:13 |
| iree-org__iree-32bb4783f730 | iree-org/iree | pass | 3 | PASS | PASS | 827s | 2026-03-19 01:57:13 | 2026-03-19 02:11:00 |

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

## 失败详情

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
