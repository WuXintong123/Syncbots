# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 19:02 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 11 |
| 通过 | 2 |
| 失败 | 9 |
| 通过率 | 18.18% |
| 构建成功率 | 18.18% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 3.2 |
| 平均耗时 (秒) | 878 |
| 总耗时 (秒) | 9663 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 11 | 2 | 18.18% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | fail | 3 | FAIL | N/A | 999s | 2026-03-22 16:21:39 | 2026-03-22 16:38:18 |
| triton-lang__triton-dfc2b77fcf92 | triton-lang/triton | fail | 3 | FAIL | N/A | 753s | 2026-03-22 16:38:18 | 2026-03-22 16:50:51 |
| triton-lang__triton-6ca2dda9bdd3 | triton-lang/triton | fail | 3 | FAIL | N/A | 798s | 2026-03-22 16:50:51 | 2026-03-22 17:04:09 |
| triton-lang__triton-91822318570f | triton-lang/triton | fail | 3 | FAIL | N/A | 738s | 2026-03-22 17:04:10 | 2026-03-22 17:16:28 |
| triton-lang__triton-418c1271a63f | triton-lang/triton | fail | 3 | FAIL | N/A | 944s | 2026-03-22 17:16:28 | 2026-03-22 17:32:12 |
| triton-lang__triton-75fe1135f4cb | triton-lang/triton | fail | 3 | FAIL | N/A | 675s | 2026-03-22 17:32:12 | 2026-03-22 17:43:27 |
| triton-lang__triton-f3076b136c62 | triton-lang/triton | fail | 3 | FAIL | N/A | 788s | 2026-03-22 17:43:27 | 2026-03-22 17:56:35 |
| triton-lang__triton-db1147b1d06d | triton-lang/triton | pass | 4 | PASS | PASS | 1518s | 2026-03-22 17:56:35 | 2026-03-22 18:21:54 |
| triton-lang__triton-539a6b1da4b7 | triton-lang/triton | fail | 3 | FAIL | N/A | 843s | 2026-03-22 18:21:54 | 2026-03-22 18:35:57 |
| triton-lang__triton-dad5367cc2ee | triton-lang/triton | pass | 4 | PASS | PASS | 914s | 2026-03-22 18:35:57 | 2026-03-22 18:51:11 |
| triton-lang__triton-e350beb2a599 | triton-lang/triton | fail | 3 | FAIL | N/A | 692s | 2026-03-22 18:51:11 | 2026-03-22 19:02:43 |

## 修改文件详情

### triton-lang__triton-054b9dfcba5b (fail)

修改了 6 个文件：

- `cmake/llvm-hash.txt`
- `examples/plugins/DialectPlugins/DialectPlugin/lib/DialectPlugin/CMakeLists.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`

### triton-lang__triton-dfc2b77fcf92 (fail)

修改了 3 个文件：

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonGPUToLLVM/ControlFlowOpToLLVM.cpp`

### triton-lang__triton-6ca2dda9bdd3 (fail)

修改了 9 个文件：

- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/Transforms/PartitionBuilder.h`
- `include/triton/Dialect/TritonGPU/Transforms/Schedule.h`
- `lib/Conversion/TritonInstrumentToLLVM/InstrumentationToLLVM.cpp`
- `lib/Dialect/TritonGPU/Transforms/FuseNestedLoops.cpp`
- `lib/Dialect/TritonGPU/Transforms/OptimizeThreadLocality.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/PipeliningUtility.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `lib/Dialect/TritonInstrument/Transforms/ConcurrencySanitizer.cpp`

### triton-lang__triton-91822318570f (fail)

修改了 4 个文件：

- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/IR/Ops.cpp`
- `lib/Dialect/Triton/Transforms/LoopAwareCSE.cpp`
- `lib/Tools/GenericSwizzling.cpp`

### triton-lang__triton-418c1271a63f (fail)

修改了 12 个文件：

- `cmake/llvm-hash.txt`
- `lib/Analysis/Utility.cpp`
- `lib/Dialect/Triton/Transforms/LoopAwareCSE.cpp`
- `lib/Dialect/TritonGPU/Transforms/AccelerateMatmul.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/ScheduleLoops.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/WGMMAPipeline.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/Utility.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/BlockPingpong.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/ReorderInstructions.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSCodePartition.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSDataPartition.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSTaskPartition.cpp`

### triton-lang__triton-75fe1135f4cb (fail)

修改了 6 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonGPUToLLVM/ConvertLayoutOpToLLVM.cpp`
- `lib/Conversion/TritonGPUToLLVM/Utility.cpp`
- `lib/Dialect/Triton/Transforms/LoopAwareCSE.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TargetInfo.cpp`

### triton-lang__triton-f3076b136c62 (fail)

修改了 4 个文件：

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TargetInfo.cpp`

### triton-lang__triton-db1147b1d06d (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/LoadStoreOpToLLVM.cpp`

### triton-lang__triton-539a6b1da4b7 (fail)

修改了 5 个文件：

- `CMakeLists.txt`
- `cmake/FindLLVM.cmake`
- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/Transforms/Utility.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/CanonicalizePointers.cpp`

### triton-lang__triton-dad5367cc2ee (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/ElementwiseOpToLLVM.cpp`

### triton-lang__triton-e350beb2a599 (fail)

修改了 3 个文件：

- `bin/triton-llvm-opt.cpp`
- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/Transforms/ReorderBroadcast.cpp`

## 失败详情

### triton-lang__triton-054b9dfcba5b
```
                                                                
           INFO         out| cc1plus: note: unrecognized command-line option ‘-Wno-covered-switch-default’ may
                    have been intended to silence earlier diagnostics                                         
[16:38:16] INFO         out| [260/280] Building CXX object                                                    
                    unittest/Dialect/TritonGPU/CMakeFiles/LinearLayoutConversions.dir/LinearLayoutConv
```

### triton-lang__triton-dfc2b77fcf92
```
     ^~~~~                                                      
           INFO         out|                                                                                  
                    /home/wuxintong/SyncBots/triton/llvm-project/install/include/mlir/Dialect/LLVMIR/LLVMOps.h
                    .inc:11058:15: note:   candidate expects 6 arguments, 11 provided                         
           INFO         out| cc1plus: note: unrecognized command-line option ‘-Wno-covered-switch-defa
```

### triton-lang__triton-6ca2dda9bdd3
```
lateGpuToROCDLConversionPatterns(const LLVMTypeConverter        
                    &converter,                                                                               
           INFO         out|       |      ^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~                                
           INFO         out| At global scope:                                                                 
           INFO         out| cc1plus: note: unrecognized command-line option ‘-Wno-covered-switch-defa
```

### triton-lang__triton-91822318570f
```
     ^~~~~                                                      
           INFO         out|                                                                                  
                    /home/wuxintong/SyncBots/triton/llvm-project/install/include/mlir/Dialect/LLVMIR/LLVMOps.h
                    .inc:11058:15: note:   candidate expects 6 arguments, 11 provided                         
           INFO         out| cc1plus: note: unrecognized command-line option ‘-Wno-covered-switch-defa
```

### triton-lang__triton-418c1271a63f
```
:GEPNoWrapFlags’ has not been declared                          
           INFO         out|   298 |                            LLVM::GEPNoWrapFlags::inbounds);              
           INFO         out|       |                                  ^~~~~~~~~~~~~~                          
           INFO         out| At global scope:                                                                 
           INFO         out| cc1plus: note: unrecognized command-line option ‘-Wno-covered-switch-defa
```

### triton-lang__triton-75fe1135f4cb
```
^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~             
           INFO         out| compilation terminated.                                                          
[17:43:26] INFO         out| [5/11] Building CXX object                                                       
                    lib/Conversion/TritonGPUToLLVM/CMakeFiles/TritonGPUToLLVM.dir/ConvertLayoutOpToLLVM.cpp.o 
           INFO         out| [6/11] Building CXX object                                               
```

### triton-lang__triton-f3076b136c62
```
                                                                
           INFO         out| cc1plus: note: unrecognized command-line option ‘-Wno-covered-switch-default’ may
                    have been intended to silence earlier diagnostics                                         
[17:56:34] INFO         out| [5/17] Building CXX object                                                       
                    third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/CMakeFiles/TritonNVIDIAGPUToLLVM.dir/
```

### triton-lang__triton-539a6b1da4b7
```
g CXX object bin/CMakeFiles/triton-opt.dir/triton-opt.cpp.o     
           INFO         out| [108/122] Building CXX object                                                    
                    bin/CMakeFiles/triton-reduce.dir/triton-reduce.cpp.o                                      
[18:35:56] INFO         out| [109/122] Building CXX object                                                    
                    bin/CMakeFiles/triton-tensor-layout.dir/triton-tensor-layout.cpp.o                
```

### triton-lang__triton-e350beb2a599
```
                                                                
           INFO         out|    37 | #include "amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc"             
           INFO         out|       |          ^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~             
           INFO         out| compilation terminated.                                                          
[19:02:42] INFO         out| [5/15] Building CXX object                                               
```
