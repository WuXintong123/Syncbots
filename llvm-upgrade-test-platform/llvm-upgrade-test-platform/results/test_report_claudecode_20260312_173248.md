# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-12 17:32 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 12 |
| 通过 | 11 |
| 失败 | 1 |
| 通过率 | 91.67% |
| 构建成功率 | 91.67% |
| 测试通过率 | 91.67% |
| 平均升级次数 | 1.6 |
| 平均耗时 (秒) | 1141 |
| 总耗时 (秒) | 13687 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 6 | 5 | 83.33% |
| openxla/stablehlo | 6 | 6 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | pass | 1 | PASS | PASS | 847s | 2026-03-11 09:41:26 | 2026-03-11 09:55:33 |
| openxla__stablehlo-9018c682b99e | openxla/stablehlo | pass | 3 | PASS | PASS | 1687s | 2026-03-11 09:55:33 | 2026-03-11 10:23:41 |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 2 | PASS | PASS | 1481s | 2026-03-11 22:23:50 | 2026-03-11 22:48:31 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 992s | 2026-03-11 22:48:31 | 2026-03-11 23:05:04 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 817s | 2026-03-11 23:05:04 | 2026-03-11 23:18:41 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 988s | 2026-03-11 23:18:41 | 2026-03-11 23:35:09 |
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 1 | PASS | PASS | 884s | 2026-03-12 15:11:27 | 2026-03-12 15:26:11 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 2 | PASS | PASS | 1170s | 2026-03-12 15:26:11 | 2026-03-12 15:45:41 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | pass | 2 | PASS | PASS | 1412s | 2026-03-12 15:45:41 | 2026-03-12 16:09:13 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 3 | FAIL | FAIL | 2139s | 2026-03-12 16:09:13 | 2026-03-12 16:44:52 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 1 | PASS | PASS | 573s | 2026-03-12 16:44:52 | 2026-03-12 16:54:25 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 697s | 2026-03-12 17:13:04 | 2026-03-12 17:24:41 |

## 修改文件详情

### llvm__torch-mlir-389541fb9ddd (pass)

无文件修改

### openxla__stablehlo-9018c682b99e (pass)

无文件修改

### openxla__stablehlo-127d2f238010 (pass)

无文件修改

### openxla__stablehlo-d496423cdb7f (pass)

无文件修改

### openxla__stablehlo-1ef9e390b529 (pass)

无文件修改

### openxla__stablehlo-96acdcb7724f (pass)

无文件修改

### llvm__torch-mlir-1b221cd8cc3f (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-ac33bab4f3c1 (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `python/TorchMLIRModule.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-77d0c3e2fc54 (pass)

修改了 7 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `lib/Dialect/TorchConversion/Transforms/CMakeLists.txt`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`

### llvm__torch-mlir-e530dcab43d5 (fail)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-d7e34845a7bb (pass)

修改了 2 个文件：

- `externals/llvm-project`
- `test/CMakeLists.txt`

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

## 失败详情

### llvm__torch-mlir-e530dcab43d5
```
       |               ^     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
/home/wuxintong/SyncBots/torch-mlir/build/tools/mlir/include/mlir/Dialect/Tosa/IR/TosaOps.h.inc:10787:15: note: candidate function not viable: requires at most 5 arguments, but 8 were provided
 10787 |   static void build(::mlir::OpBuilder &, ::mlir::Operati
```
