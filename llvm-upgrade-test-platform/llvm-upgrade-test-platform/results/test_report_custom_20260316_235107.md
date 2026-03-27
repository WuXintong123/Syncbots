# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-16 23:51 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 4 |
| 通过 | 2 |
| 失败 | 2 |
| 通过率 | 50.00% |
| 构建成功率 | 75.00% |
| 测试通过率 | 66.67% |
| 平均升级次数 | 2.8 |
| 平均耗时 (秒) | 884 |
| 总耗时 (秒) | 3536 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 4 | 2 | 50.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 1 | PASS | PASS | 445s | 2026-03-16 22:52:11 | 2026-03-16 22:59:35 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | fail | 4 | PASS | FAIL | 1170s | 2026-03-16 22:59:35 | 2026-03-16 23:19:05 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 4 | FAIL | N/A | 1205s | 2026-03-16 23:19:05 | 2026-03-16 23:39:11 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 2 | PASS | PASS | 716s | 2026-03-16 23:39:11 | 2026-03-16 23:51:07 |

## 修改文件详情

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
