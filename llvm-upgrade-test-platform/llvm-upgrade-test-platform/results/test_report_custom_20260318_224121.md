# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-18 22:41 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 15 |
| 通过 | 9 |
| 失败 | 6 |
| 通过率 | 60.00% |
| 构建成功率 | 73.33% |
| 测试通过率 | 81.82% |
| 平均升级次数 | 2.0 |
| 平均耗时 (秒) | 821 |
| 总耗时 (秒) | 12313 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 5 | 2 | 40.00% |
| llvm/torch-mlir | 5 | 3 | 60.00% |
| openxla/stablehlo | 5 | 4 | 80.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 1 | PASS | PASS | 544s | 2026-03-16 22:41:07 | 2026-03-16 22:50:11 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 1 | PASS | PASS | 445s | 2026-03-16 22:52:11 | 2026-03-16 22:59:35 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | fail | 4 | PASS | FAIL | 1170s | 2026-03-16 22:59:35 | 2026-03-16 23:19:05 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 4 | FAIL | N/A | 1205s | 2026-03-16 23:19:05 | 2026-03-16 23:39:11 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 2 | PASS | PASS | 716s | 2026-03-16 23:39:11 | 2026-03-16 23:51:07 |
| iree-org__iree-26a89c30329b | iree-org/iree | pass | 1 | PASS | PASS | 733s | 2026-03-17 10:54:28 | 2026-03-17 11:06:41 |
| iree-org__iree-c8ba691b4235 | iree-org/iree | fail | 3 | FAIL | N/A | 1172s | 2026-03-17 11:06:41 | 2026-03-17 11:26:13 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | pass | 1 | PASS | PASS | 918s | 2026-03-17 11:26:13 | 2026-03-17 11:41:31 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | fail | 3 | FAIL | N/A | 1129s | 2026-03-17 11:41:31 | 2026-03-17 12:00:20 |
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | FAIL | N/A | 1007s | 2026-03-17 12:00:21 | 2026-03-17 12:17:08 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 493s | 2026-03-17 13:27:03 | 2026-03-17 13:35:16 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 503s | 2026-03-17 13:35:16 | 2026-03-17 13:43:39 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 490s | 2026-03-17 13:43:39 | 2026-03-17 13:51:49 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 508s | 2026-03-17 13:51:50 | 2026-03-17 14:00:18 |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | fail | 3 | PASS | FAIL | 1279s | 2026-03-18 22:17:48 | 2026-03-18 22:39:07 |

## 修改文件详情

### llvm__torch-mlir-1b221cd8cc3f (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-ac33bab4f3c1 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-77d0c3e2fc54 (fail)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`
- `test/Dialect/TorchConversion/func-backend-type-conversion.mlir`

### llvm__torch-mlir-e530dcab43d5 (fail)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-d7e34845a7bb (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `test/CMakeLists.txt`

### iree-org__iree-26a89c30329b (pass)

修改了 2 个文件：

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `third_party/llvm-project`

### iree-org__iree-c8ba691b4235 (fail)

修改了 34 个文件：

- `compiler/src/iree/compiler/Codegen/Common/CPU/CPULowerToUKernels.cpp`
- `compiler/src/iree/compiler/Codegen/Common/CPU/CPUPrepareUkernels.cpp`
- `compiler/src/iree/compiler/Codegen/Common/ConvertToDestinationPassingStylePass.cpp`
- `compiler/src/iree/compiler/Codegen/Common/DecomposePackUnPackOps.cpp`
- `compiler/src/iree/compiler/Codegen/Common/EncodingUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Common/GenericVectorization.cpp`
- `compiler/src/iree/compiler/Codegen/Common/MaterializeEncoding.cpp`
- `compiler/src/iree/compiler/Codegen/Common/MaterializeEncodingPatterns.cpp`
- `compiler/src/iree/compiler/Codegen/Common/TileInferenceUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Interfaces/BufferizationInterfaces.cpp`
- `compiler/src/iree/compiler/Codegen/Interfaces/PartitionableLoopsInterface.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/KernelDispatch.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/LLVMCPUPeel.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/KernelConfig.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/LLVMGPUTensorPad.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/CPUUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.h`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/AnnotateDispatches.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/InitializeEmptyTensors.cpp`
- `compiler/src/iree/compiler/Dialect/HAL/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/Dialect/Stream/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FormDispatchRegions.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FormScalarDispatches.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FusionPreprocessing.cpp`
- `compiler/src/iree/compiler/DispatchCreation/SinkReshapes.cpp`
- `compiler/src/iree/compiler/ExternalInterfaces/UtilExternalModels.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/DataLayoutPropagation.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/GlobalLoopInvariantCodeMotion.cpp`
- `compiler/src/iree/compiler/Preprocessing/Common/ConvertConvToChannelsLast.cpp`
- `third_party/llvm-project`

### iree-org__iree-b3ef1d5708da (pass)

修改了 6 个文件：

- `tests/e2e/regression/BUILD.bazel`
- `tests/e2e/regression/CMakeLists.txt`
- `tests/e2e/tosa_ops/BUILD.bazel`
- `tests/e2e/tosa_ops/CMakeLists.txt`
- `tests/e2e/tosa_ops/fully_connected.mlir`
- `third_party/llvm-project`

### iree-org__iree-ecfe2b07ed10 (fail)

修改了 4 个文件：

- `tests/e2e/regression/dynamic_tosa_clamp.mlir`
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `tests/e2e/tosa_ops/clamp.mlir`
- `third_party/llvm-project`

### iree-org__iree-e4c683f90744 (fail)

修改了 2 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `third_party/llvm-project`

### openxla__stablehlo-d496423cdb7f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-1ef9e390b529 (pass)

修改了 2 个文件：

- `WORKSPACE.bazel`
- `build_tools/llvm_version.txt`

### openxla__stablehlo-96acdcb7724f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-127d2f238010 (fail)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

## 失败详情

### llvm__torch-mlir-77d0c3e2fc54
```
       out|   TORCH_MLIR ::                                               
                    Dialect/TorchConversion/func-backend-type-conversion.mlir              
           INFO         out|                                                               
           INFO         out|                                                               
           INFO         out| Testing Time: 5.96s                                           
           INFO         out|                             
```

### llvm__torch-mlir-e530dcab43d5
```
      out| [463/1144] Building CXX object                                
                    tools/mlir/lib/ExecutionEngine/CMakeFiles/mlir_c_runner_utils.dir/Spars
                    eTensorRuntime.cpp.o                                                   
[23:39:00] INFO         out| [464/1144] Building CXX object                                
                    tools/mlir/lib/CMakeFiles/obj.MLIRRegisterAllDialects.dir/RegisterAllDi
                    alects.cpp.o                          
```

### iree-org__iree-c8ba691b4235
```
  ablehloPasses.dir/VhloLegalizeToStablehlo.cpp.o                        
           INFO         out| [468/1205] Building CXX object                                
                    llvm-project/tools/mlir/lib/Dialect/EmitC/IR/CMakeFiles/obj.MLIREmitCDi
                    alect.dir/EmitC.cpp.o                                                  
[11:26:12] INFO         out| [469/1205] Building CXX object                                
                    compiler/plugins/input/Torch/torch-mli
```

### iree-org__iree-ecfe2b07ed10
```
      out| [20/24] Generating                                            
                    check_vulkan-spirv_vulkan_f16_dot_f16.mlir_module.vmfb from            
                    dot_f16.mlir                                                           
           INFO         out| [21/24] Generating                                            
                    check_vulkan-spirv_vulkan_conv_conv.mlir_module.vmfb from conv.mlir    
           INFO         out| [22/24] Generating           
```

### iree-org__iree-e4c683f90744
```
  (/home/wuxintong/SyncBots/iree/compiler/src/iree/compiler/Codegen/LLVMC
                    PU/ConvertToLLVM.cpp:1052)                                             
           INFO         out| >>>                                                           
                    ../compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeFiles/iree_compiler_
                    Codegen_LLVMCPU_LLVMCPU.objects.dir/ConvertToLLVM.cpp.o:(mlir::iree_com
                    piler::(anonymous namespace)::ConvertT
```

### openxla__stablehlo-127d2f238010
```
                                                  
           INFO         out|                                                                                           
           INFO         out| Testing Time: 1.19s                                                                       
           INFO         out|                                                                                           
           INFO         out| Total Discovered Tests: 250                                 
```
