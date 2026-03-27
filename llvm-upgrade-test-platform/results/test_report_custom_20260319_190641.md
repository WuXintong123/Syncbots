# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 19:06 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 1 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 4.0 |
| 平均耗时 (秒) | 1767 |
| 总耗时 (秒) | 1767 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 1 | 1 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | pass | 4 | PASS | PASS | 1767s | 2026-03-19 18:37:15 | 2026-03-19 19:06:41 |

## 修改文件详情

### triton-lang__triton-054b9dfcba5b (pass)

修改了 11 个文件：

- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`
- `python/src/llvm.cc`
- `test/TritonGPU/amd/amd-range-analysis.mlir`
- `test/lib/Instrumentation/GPUHello.cpp`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.h`
