# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 09:29 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 4 |
| 失败 | 6 |
| 通过率 | 40.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 50.00% |
| 平均升级次数 | 2.6 |
| 平均耗时 (秒) | 817 |
| 总耗时 (秒) | 8171 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 10 | 4 | 40.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | fail | 3 | PASS | FAIL | 1205s | 2026-03-19 07:12:59 | 2026-03-19 07:33:05 |
| triton-lang__triton-d8da7c998c75 | triton-lang/triton | fail | 3 | PASS | FAIL | 693s | 2026-03-19 07:33:05 | 2026-03-19 07:44:38 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | fail | 3 | PASS | FAIL | 1110s | 2026-03-19 07:44:38 | 2026-03-19 08:03:08 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | fail | 3 | PASS | FAIL | 657s | 2026-03-19 08:03:08 | 2026-03-19 08:14:05 |
| triton-lang__triton-acd81049917c | triton-lang/triton | fail | 3 | FAIL | N/A | 978s | 2026-03-19 08:14:05 | 2026-03-19 08:30:23 |
| triton-lang__triton-3a93d6fdba95 | triton-lang/triton | fail | 3 | FAIL | N/A | 701s | 2026-03-19 08:30:23 | 2026-03-19 08:42:04 |
| triton-lang__triton-0e0c061c858b | triton-lang/triton | pass | 3 | PASS | PASS | 583s | 2026-03-19 08:42:04 | 2026-03-19 08:51:47 |
| triton-lang__triton-12a0aa0803ee | triton-lang/triton | pass | 3 | PASS | PASS | 1196s | 2026-03-19 08:51:47 | 2026-03-19 09:11:43 |
| triton-lang__triton-fff5a2dd0208 | triton-lang/triton | pass | 1 | PASS | PASS | 507s | 2026-03-19 09:11:43 | 2026-03-19 09:20:10 |
| triton-lang__triton-9d5ca6fc9411 | triton-lang/triton | pass | 1 | PASS | PASS | 540s | 2026-03-19 09:20:10 | 2026-03-19 09:29:11 |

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

### triton-lang__triton-d8da7c998c75 (fail)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`

### triton-lang__triton-2446c2f91a87 (fail)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp`

### triton-lang__triton-28e7587c5f67 (fail)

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

## 失败详情

### triton-lang__triton-054b9dfcba5b
```
1                                                 
           INFO         out| cd /home/wuxintong/SyncBots/triton/build/cmake.linux-x86_64-cpython-3.11/test &&          
                    /home/wuxintong/miniconda3/envs/torch2.8/bin/python                                                
                    /home/wuxintong/miniconda3/envs/torch2.8/bin/lit                                                   
                    -Dfilecheck=/home/wuxintong/SyncBots/triton/.llvm-project/build/./lib
```

### triton-lang__triton-d8da7c998c75
```
import)                                           
                    (/home/wuxintong/SyncBots/triton/python/triton/backends/__init__.py)                               
           INFO         out| =========================== short test summary info ============================          
           INFO         out| ERROR python/test/gluon/test_frontend.py                                                  
           INFO         out| !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection 
```

### triton-lang__triton-2446c2f91a87
```
 GPUTarget                                        
           INFO         out| E   ModuleNotFoundError: No module named 'triton.backends.compiler'                       
           INFO         out| =========================== short test summary info ============================          
           INFO         out| ERROR python/test/gluon/test_frontend.py                                                  
           INFO         out| !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection 
```

### triton-lang__triton-28e7587c5f67
```
import)                                           
                    (/home/wuxintong/SyncBots/triton/python/triton/backends/__init__.py)                               
           INFO         out| =========================== short test summary info ============================          
           INFO         out| ERROR python/test/gluon/test_frontend.py                                                  
           INFO         out| !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection 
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
