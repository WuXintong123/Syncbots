# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 01:43 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 6 |
| 失败 | 4 |
| 通过率 | 60.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 75.00% |
| 平均升级次数 | 2.7 |
| 平均耗时 (秒) | 1187 |
| 总耗时 (秒) | 11873 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 10 | 6 | 60.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-9f2ba5abaa85 | llvm/torch-mlir | pass | 3 | PASS | PASS | 1250s | 2026-03-21 22:25:25 | 2026-03-21 22:46:15 |
| llvm__torch-mlir-1ea12dedec9f | llvm/torch-mlir | pass | 3 | PASS | PASS | 1392s | 2026-03-21 22:46:15 | 2026-03-21 23:09:27 |
| llvm__torch-mlir-602d068dcbf7 | llvm/torch-mlir | fail | 4 | PASS | FAIL | 1529s | 2026-03-21 23:09:27 | 2026-03-21 23:34:57 |
| llvm__torch-mlir-0bb263e99415 | llvm/torch-mlir | pass | 3 | PASS | PASS | 1563s | 2026-03-21 23:34:57 | 2026-03-22 00:01:00 |
| llvm__torch-mlir-b0b70577610e | llvm/torch-mlir | fail | 3 | FAIL | N/A | 1771s | 2026-03-22 00:01:00 | 2026-03-22 00:30:31 |
| llvm__torch-mlir-169032010793 | llvm/torch-mlir | fail | 3 | PASS | FAIL | 1419s | 2026-03-22 00:30:31 | 2026-03-22 00:54:10 |
| llvm__torch-mlir-12250739bfe8 | llvm/torch-mlir | fail | 3 | FAIL | N/A | 1531s | 2026-03-22 00:54:10 | 2026-03-22 01:19:41 |
| llvm__torch-mlir-0eba539ef759 | llvm/torch-mlir | pass | 2 | PASS | PASS | 546s | 2026-03-22 01:19:41 | 2026-03-22 01:28:48 |
| llvm__torch-mlir-8b0bf2e2930c | llvm/torch-mlir | pass | 2 | PASS | PASS | 528s | 2026-03-22 01:28:48 | 2026-03-22 01:37:36 |
| llvm__torch-mlir-f5d15ab20e02 | llvm/torch-mlir | pass | 1 | PASS | PASS | 343s | 2026-03-22 01:37:36 | 2026-03-22 01:43:19 |

## 修改文件详情

### llvm__torch-mlir-9f2ba5abaa85 (pass)

修改了 9 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`
- `test/Dialect/Torch/invalid.mlir`

### llvm__torch-mlir-1ea12dedec9f (pass)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`

### llvm__torch-mlir-602d068dcbf7 (fail)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-0bb263e99415 (pass)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToLinalg/TensorConstructors.cpp`
- `lib/Conversion/TorchToLinalg/Utils.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-b0b70577610e (fail)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-169032010793 (fail)

修改了 10 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-12250739bfe8 (fail)

修改了 10 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToLinalg/Uncategorized.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-0eba539ef759 (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-8b0bf2e2930c (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-f5d15ab20e02 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

## 失败详情

### llvm__torch-mlir-602d068dcbf7
```
    out|                                                                          
           INFO         out|                                                                          
           INFO         out| Testing Time: 5.30s                                                      
           INFO         out|                                                                          
           INFO         out| Total Discovered Tests: 113                                              
     
```

### llvm__torch-mlir-b0b70577610e
```
 false>                                                                          
                    >::<anonymous>.{anonymous}::ELFDumper<llvm::object::ELFType<llvm::endianness::litt
                    le, false>                                                                        
                    >::dynamic_symbols().llvm::ArrayRef<llvm::object::Elf_Sym_Impl<llvm::object::ELFTy
                    pe<llvm::endianness::little, false> > >::operator[](0)’                           
      
```

### llvm__torch-mlir-169032010793
```
    out|                                                                          
           INFO         out|                                                                          
           INFO         out| Testing Time: 5.56s                                                      
           INFO         out|                                                                          
           INFO         out| Total Discovered Tests: 112                                              
     
```

### llvm__torch-mlir-12250739bfe8
```
 false>                                                                          
                    >::<anonymous>.{anonymous}::ELFDumper<llvm::object::ELFType<llvm::endianness::litt
                    le, false>                                                                        
                    >::dynamic_symbols().llvm::ArrayRef<llvm::object::Elf_Sym_Impl<llvm::object::ELFTy
                    pe<llvm::endianness::little, false> > >::operator[](0)’                           
      
```
