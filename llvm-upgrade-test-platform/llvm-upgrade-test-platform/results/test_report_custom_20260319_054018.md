# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 05:40 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 9 |
| 失败 | 1 |
| 通过率 | 90.00% |
| 构建成功率 | 90.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 2.1 |
| 平均耗时 (秒) | 674 |
| 总耗时 (秒) | 6741 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 10 | 9 | 90.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 1 | PASS | PASS | 526s | 2026-03-19 03:47:56 | 2026-03-19 03:56:42 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 1 | PASS | PASS | 341s | 2026-03-19 03:56:42 | 2026-03-19 04:02:23 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | pass | 3 | PASS | PASS | 939s | 2026-03-19 04:02:23 | 2026-03-19 04:18:02 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 3 | FAIL | N/A | 1510s | 2026-03-19 04:18:02 | 2026-03-19 04:43:13 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 2 | PASS | PASS | 1195s | 2026-03-19 04:43:13 | 2026-03-19 05:03:08 |
| llvm__torch-mlir-867eb3904bed | llvm/torch-mlir | pass | 1 | PASS | PASS | 317s | 2026-03-19 05:03:08 | 2026-03-19 05:08:25 |
| llvm__torch-mlir-55c638e8a9b8 | llvm/torch-mlir | pass | 3 | PASS | PASS | 391s | 2026-03-19 05:08:25 | 2026-03-19 05:14:56 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | pass | 3 | PASS | PASS | 732s | 2026-03-19 05:14:56 | 2026-03-19 05:27:08 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | pass | 3 | PASS | PASS | 490s | 2026-03-19 05:27:08 | 2026-03-19 05:35:18 |
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | pass | 1 | PASS | PASS | 300s | 2026-03-19 05:35:18 | 2026-03-19 05:40:18 |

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

### llvm__torch-mlir-77d0c3e2fc54 (pass)

修改了 8 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `lib/Dialect/TorchConversion/Transforms/CMakeLists.txt`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`
- `test/Dialect/TorchConversion/func-backend-type-conversion.mlir`

### llvm__torch-mlir-e530dcab43d5 (fail)

修改了 9 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-d7e34845a7bb (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `test/CMakeLists.txt`

### llvm__torch-mlir-867eb3904bed (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-55c638e8a9b8 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-22a68fd1f521 (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-3497c24a745f (pass)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

### llvm__torch-mlir-389541fb9ddd (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

## 失败详情

### llvm__torch-mlir-e530dcab43d5
```
stDialect.dir/TestPatterns.cpp.o                 
[04:43:03] INFO         out| [474/1273] Building CXX object                                                            
                    tools/mlir/lib/ExecutionEngine/CMakeFiles/mlir_c_runner_utils.dir/SparseTensorRuntime.cpp.o        
[04:43:05] INFO         out| [475/1273] Building CXX object                                                            
                    tools/mlir/lib/CMakeFiles/obj.MLIRRegisterAllDialects.dir/RegisterAllD
```
