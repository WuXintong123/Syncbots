# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-13 13:44 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 1 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 3.0 |
| 平均耗时 (秒) | 1350 |
| 总耗时 (秒) | 1350 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 1 | 1 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-acd81049917c | triton-lang/triton | pass | 3 | PASS | PASS | 1350s | 2026-03-13 13:22:17 | 2026-03-13 13:44:47 |

## 修改文件详情

### triton-lang__triton-acd81049917c (pass)

修改了 11 个文件：

- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `python/src/llvm.cc`
- `test/Conversion/tritonnvidiagpu_to_llvm.mlir`
- `third_party/amd/include/Analysis/RangeAnalysis.h`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/Dialect/NVWS/Transforms/LowerAref.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/ConvertWarpSpecializeToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/LoadStoreOpToLLVM.cpp`
