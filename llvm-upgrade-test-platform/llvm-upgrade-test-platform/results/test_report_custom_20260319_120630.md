# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 12:06 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 6 |
| 通过 | 3 |
| 失败 | 3 |
| 通过率 | 50.00% |
| 构建成功率 | 66.67% |
| 测试通过率 | 75.00% |
| 平均升级次数 | 2.5 |
| 平均耗时 (秒) | 742 |
| 总耗时 (秒) | 4451 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 6 | 3 | 50.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | fail | 3 | PASS | FAIL | 1025s | 2026-03-19 10:52:19 | 2026-03-19 11:09:24 |
| triton-lang__triton-d8da7c998c75 | triton-lang/triton | pass | 2 | PASS | PASS | 613s | 2026-03-19 11:09:24 | 2026-03-19 11:19:37 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | pass | 2 | PASS | PASS | 762s | 2026-03-19 11:19:38 | 2026-03-19 11:32:19 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | pass | 2 | PASS | PASS | 552s | 2026-03-19 11:32:19 | 2026-03-19 11:41:31 |
| triton-lang__triton-acd81049917c | triton-lang/triton | fail | 3 | FAIL | N/A | 846s | 2026-03-19 11:41:32 | 2026-03-19 11:55:38 |
| triton-lang__triton-3a93d6fdba95 | triton-lang/triton | fail | 3 | FAIL | N/A | 653s | 2026-03-19 11:55:38 | 2026-03-19 12:06:30 |

## 修改文件详情

### triton-lang__triton-054b9dfcba5b (fail)

修改了 9 个文件：

- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`
- `python/src/llvm.cc`
- `test/lib/Instrumentation/GPUHello.cpp`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.h`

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

修改了 6 个文件：

- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `third_party/amd/include/Analysis/RangeAnalysis.h`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/Dialect/NVWS/Transforms/LowerAref.cpp`

### triton-lang__triton-3a93d6fdba95 (fail)

修改了 3 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUTransforms/Utility.cpp`
- `third_party/amd/python/triton_amd.cc`

## 失败详情

### triton-lang__triton-054b9dfcba5b
```
                                    
           INFO         out| cd /home/wuxintong/SyncBots/triton/build/cmake.linux-x86_64-cpython-3.11/test &&           
                    /home/wuxintong/miniconda3/envs/torch2.8/bin/python /home/wuxintong/miniconda3/envs/torch2.8/bin/lit
                    -Dfilecheck=/home/wuxintong/SyncBots/triton/.llvm-project/build/./lib/../bin/FileCheck -sv          
                    /home/wuxintong/SyncBots/triton/build/cmake.linux-x86_64-cpython-3.11/test      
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
