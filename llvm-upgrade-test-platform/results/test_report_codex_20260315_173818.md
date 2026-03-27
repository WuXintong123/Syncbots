# LLVM 升级测试报告

**升级工具:** Codex
**生成时间:** 2026-03-15 17:38 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 9 |
| 失败 | 1 |
| 通过率 | 90.00% |
| 构建成功率 | 90.00% |
| 测试通过率 | 90.00% |
| 平均升级次数 | 1.8 |
| 平均耗时 (秒) | 674 |
| 总耗时 (秒) | 6745 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 10 | 9 | 90.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 3 | PASS | PASS | 893s | 2026-03-15 15:45:51 | 2026-03-15 16:00:44 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 1 | PASS | PASS | 423s | 2026-03-15 16:00:44 | 2026-03-15 16:07:47 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | pass | 1 | PASS | PASS | 466s | 2026-03-15 16:07:48 | 2026-03-15 16:15:34 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 3 | FAIL | FAIL | 1060s | 2026-03-15 16:15:34 | 2026-03-15 16:33:14 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 2 | PASS | PASS | 878s | 2026-03-15 16:33:15 | 2026-03-15 16:47:53 |
| llvm__torch-mlir-867eb3904bed | llvm/torch-mlir | pass | 2 | PASS | PASS | 996s | 2026-03-15 16:47:53 | 2026-03-15 17:04:28 |
| llvm__torch-mlir-55c638e8a9b8 | llvm/torch-mlir | pass | 1 | PASS | PASS | 432s | 2026-03-15 17:04:29 | 2026-03-15 17:11:40 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | pass | 1 | PASS | PASS | 390s | 2026-03-15 17:11:40 | 2026-03-15 17:18:11 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | pass | 3 | PASS | PASS | 702s | 2026-03-15 17:18:11 | 2026-03-15 17:29:52 |
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | pass | 1 | PASS | PASS | 505s | 2026-03-15 17:29:53 | 2026-03-15 17:38:17 |

## 修改文件详情

### llvm__torch-mlir-1b221cd8cc3f (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-ac33bab4f3c1 (pass)

修改了 6 个文件：

- `externals/llvm-project`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `projects/pt1/python/torch_mlir/csrc/jit_ir_importer/CMakeLists.txt`
- `projects/pt1/python/torch_mlir/csrc/reference_lazy_backend/CMakeLists.txt`
- `python/CMakeLists.txt`
- `python/TorchMLIRModule.cpp`

### llvm__torch-mlir-77d0c3e2fc54 (pass)

修改了 5 个文件：

- `externals/llvm-project`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversionPasses.cpp`
- `lib/Dialect/TorchConversion/Transforms/CMakeLists.txt`
- `test/Conversion/TorchToLinalg/spectral.mlir`

### llvm__torch-mlir-e530dcab43d5 (fail)

修改了 10 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-d7e34845a7bb (pass)

修改了 6 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `include/torch-mlir/Conversion/TorchOnnxToTorch/Utils.h`
- `lib/Dialect/Torch/Transforms/ScalarizeShapes.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-867eb3904bed (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `test/CMakeLists.txt`

### llvm__torch-mlir-55c638e8a9b8 (pass)

修改了 2 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`

### llvm__torch-mlir-22a68fd1f521 (pass)

修改了 3 个文件：

- `externals/llvm-project`
- `projects/pt1/e2e_testing/xfail_sets.py`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-3497c24a745f (pass)

修改了 9 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Transforms/InlineGlobalSlots.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

### llvm__torch-mlir-389541fb9ddd (pass)

修改了 1 个文件：

- `externals/llvm-project`

## 失败详情

### llvm__torch-mlir-e530dcab43d5
```
In file included from /home/wuxintong/SyncBots/torch-mlir/externals/stablehlo/stablehlo/dialect/StablehloOps.cpp:3034:
/home/wuxintong/SyncBots/torch-mlir/build/tools/torch-mlir/stablehlo/stablehlo/dialect/StablehloOps.cpp.inc: In lambda function:
/home/wuxintong/SyncBots/torch-mlir/build/tools/torch-mlir/stablehlo/stablehlo/dialect/StablehloOps.cpp.inc:910:63: error: ‘class mlir::Attribute’ has no member named ‘cast’
  910 |                                       .isIndex()))) && ((attr.cast<::m
```
