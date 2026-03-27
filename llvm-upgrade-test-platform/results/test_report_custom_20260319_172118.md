# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 17:21 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 0 |
| 失败 | 1 |
| 通过率 | 0.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 0.00% |
| 平均升级次数 | 4.0 |
| 平均耗时 (秒) | 1362 |
| 总耗时 (秒) | 1362 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 1 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | fail | 4 | PASS | FAIL | 1362s | 2026-03-19 16:58:36 | 2026-03-19 17:21:18 |

## 修改文件详情

### triton-lang__triton-054b9dfcba5b (fail)

修改了 10 个文件：

- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`
- `python/src/llvm.cc`
- `test/lib/Instrumentation/GPUHello.cpp`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.h`

## 失败详情

### triton-lang__triton-054b9dfcba5b
```
*********************************** 
           INFO         err|                                                                                            
           INFO         err|   !!                                                                                       
           INFO         err|     with strategy, WheelFile(wheel_path, "w") as wheel_obj:                                
           INFO     BuilderAgent: build OK for triton-lang/triton                                   
```
