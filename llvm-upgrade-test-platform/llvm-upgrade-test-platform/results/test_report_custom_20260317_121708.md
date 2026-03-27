# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-17 12:17 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 2 |
| 失败 | 3 |
| 通过率 | 40.00% |
| 构建成功率 | 40.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 2.2 |
| 平均耗时 (秒) | 992 |
| 总耗时 (秒) | 4960 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 5 | 2 | 40.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-26a89c30329b | iree-org/iree | pass | 1 | PASS | PASS | 733s | 2026-03-17 10:54:28 | 2026-03-17 11:06:41 |
| iree-org__iree-c8ba691b4235 | iree-org/iree | fail | 3 | FAIL | N/A | 1172s | 2026-03-17 11:06:41 | 2026-03-17 11:26:13 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | pass | 1 | PASS | PASS | 918s | 2026-03-17 11:26:13 | 2026-03-17 11:41:31 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | fail | 3 | FAIL | N/A | 1129s | 2026-03-17 11:41:31 | 2026-03-17 12:00:20 |
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | FAIL | N/A | 1007s | 2026-03-17 12:00:21 | 2026-03-17 12:17:08 |

## 修改文件详情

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

## 失败详情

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
