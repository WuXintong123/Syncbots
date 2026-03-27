# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 06:30 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 0 |
| 失败 | 10 |
| 通过率 | 0.00% |
| 构建成功率 | 30.00% |
| 测试通过率 | 0.00% |
| 平均升级次数 | 3.0 |
| 平均耗时 (秒) | 462 |
| 总耗时 (秒) | 4617 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 10 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-6ec861f695a6 | iree-org/iree | fail | 3 | FAIL | N/A | 523s | 2026-03-22 05:13:54 | 2026-03-22 05:22:38 |
| iree-org__iree-4a7af8728126 | iree-org/iree | fail | 3 | FAIL | N/A | 512s | 2026-03-22 05:22:38 | 2026-03-22 05:31:09 |
| iree-org__iree-6052a1d14ca2 | iree-org/iree | fail | 3 | FAIL | N/A | 482s | 2026-03-22 05:31:09 | 2026-03-22 05:39:11 |
| iree-org__iree-d22422077642 | iree-org/iree | fail | 3 | PASS | FAIL | 530s | 2026-03-22 05:39:11 | 2026-03-22 05:48:01 |
| iree-org__iree-1684c5647dca | iree-org/iree | fail | 3 | PASS | FAIL | 521s | 2026-03-22 05:48:01 | 2026-03-22 05:56:42 |
| iree-org__iree-d3eef09090d8 | iree-org/iree | fail | 3 | FAIL | N/A | 395s | 2026-03-22 05:56:42 | 2026-03-22 06:03:17 |
| iree-org__iree-8cf207726908 | iree-org/iree | fail | 3 | FAIL | N/A | 168s | 2026-03-22 06:03:17 | 2026-03-22 06:06:05 |
| iree-org__iree-53e960146727 | iree-org/iree | fail | 3 | FAIL | N/A | 481s | 2026-03-22 06:06:05 | 2026-03-22 06:14:06 |
| iree-org__iree-41dcee93c715 | iree-org/iree | fail | 3 | FAIL | N/A | 483s | 2026-03-22 06:14:06 | 2026-03-22 06:22:09 |
| iree-org__iree-480c4f4a0bf4 | iree-org/iree | fail | 3 | PASS | FAIL | 523s | 2026-03-22 06:22:09 | 2026-03-22 06:30:52 |

## 修改文件详情

### iree-org__iree-6ec861f695a6 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-4a7af8728126 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-6052a1d14ca2 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-d22422077642 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-1684c5647dca (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-d3eef09090d8 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-8cf207726908 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-53e960146727 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-41dcee93c715 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-480c4f4a0bf4 (fail)

修改了 1 个文件：

- `third_party/llvm-project`

## 失败详情

### iree-org__iree-6ec861f695a6
```
   out| [305/1287] Building CXX object                                           
                    llvm-external-projects/stablehlo/stablehlo/transforms/CMakeFiles/obj.StablehloPass
                    es.dir/StablehloLegalizeToVhlo.cpp.o                                              
[05:22:37] INFO         out| [306/1287] Building CXX object                                           
                    compiler/plugins/input/Torch/torch-mlir/CMakeFiles/iree_compiler_plugins_input_Tor
      
```

### iree-org__iree-4a7af8728126
```
   out| [388/1377] Building CXX object                                           
                    llvm-external-projects/stablehlo/stablehlo/transforms/CMakeFiles/obj.StablehloPass
                    es.dir/StablehloLegalizeToVhlo.cpp.o                                              
[05:31:08] INFO         out| [389/1377] Building CXX object                                           
                    compiler/plugins/input/Torch/torch-mlir/CMakeFiles/iree_compiler_plugins_input_Tor
      
```

### iree-org__iree-6052a1d14ca2
```
   out| 2 errors generated.                                                      
[05:39:07] INFO         out| [317/618] Building CXX object                                            
                    compiler/src/iree/compiler/API/Internal/CMakeFiles/iree_compiler_API_Internal_IREE
                    OptToolEntryPoint.objects.dir/IREEOptToolEntryPoint.cpp.o                         
[05:39:10] INFO         out| [318/618] Building CXX object                                            
      
```

### iree-org__iree-d22422077642
```
    out| Total Test time (real) =   5.80 sec                                      
           INFO         out|                                                                          
           INFO         out| The following tests FAILED:                                              
           INFO         out|        303 -                                                             
                    iree/compiler/Codegen/LLVMGPU/test/nvvm_extract_address_computation.mlir.test     
     
```

### iree-org__iree-1684c5647dca
```
    out|                                                                          
           INFO         out| The following tests FAILED:                                              
           INFO         out|        121 -                                                             
                    iree/compiler/Codegen/Common/GPU/test/gpu_vector_distribution.mlir.test (Failed)  
                    iree/compiler/Codegen/Common/GPU/test test-type=lit-test                          
     
```

### iree-org__iree-d3eef09090d8
```
ps.cpp.o                                                                         
[06:03:12] INFO         out| [278/1688] Building CXX object                                           
                    llvm-project/tools/mlir/lib/Dialect/Linalg/TransformOps/CMakeFiles/obj.MLIRLinalgT
                    ransformOps.dir/LinalgTransformOps.cpp.o                                          
[06:03:15] INFO         out| [279/1688] Building CXX object                                           
      
```

### iree-org__iree-8cf207726908
```
   out| [235/4604] Building X86GenInstrInfo.inc...                               
           INFO         out| [236/4604] Building AArch64GenSubtargetInfo.inc...                       
[06:05:56] INFO         out| [237/4604] Building AArch64GenInstrInfo.inc...                           
[06:05:57] INFO         out| [238/4604] Building RISCVGenInstrInfo.inc...                             
[06:05:59] INFO         out| [239/4604] Building RISCVGenGlobalISel.inc...                            
[06:06
```

### iree-org__iree-53e960146727
```
ptToolEntryPoint.objects.dir/IREEOptToolEntryPoint.cpp.o                         
[06:13:57] INFO         out| [560/904] Building CXX object                                            
                    compiler/src/iree/compiler/API/Internal/CMakeFiles/iree_compiler_API_Internal_Comp
                    ilerDriver.objects.dir/CompilerDriver.cpp.o                                       
[06:14:05] INFO         out| [561/904] Building CXX object                                            
      
```

### iree-org__iree-41dcee93c715
```
ptToolEntryPoint.objects.dir/IREEOptToolEntryPoint.cpp.o                         
[06:22:05] INFO         out| [657/1009] Building CXX object                                           
                    compiler/src/iree/compiler/API/Internal/CMakeFiles/iree_compiler_API_Internal_Comp
                    ilerDriver.objects.dir/CompilerDriver.cpp.o                                       
[06:22:08] INFO         out| [658/1009] Building CXX object                                           
      
```

### iree-org__iree-480c4f4a0bf4
```
    out|        303 -                                                             
                    iree/compiler/Codegen/LLVMGPU/test/reduction_pipeline_softmax_rocm.mlir.test      
                    (Failed) iree/compiler/Codegen/LLVMGPU/test test-type=lit-test                    
           INFO         out|        365 -                                                             
                    iree/compiler/Codegen/SPIRV/test/lowering_reduction.mlir.test (Failed)            
     
```
