# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 04:55 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 2 |
| 失败 | 8 |
| 通过率 | 20.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 20.00% |
| 平均升级次数 | 3.0 |
| 平均耗时 (秒) | 1501 |
| 总耗时 (秒) | 15008 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 10 | 2 | 20.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-64a9be76989e | llvm/torch-mlir | fail | 3 | FAIL | FAIL | 761s | 2026-03-20 00:45:24 | 2026-03-20 00:58:05 |
| llvm__torch-mlir-f659a0b42c25 | llvm/torch-mlir | fail | 3 | FAIL | FAIL | 985s | 2026-03-20 00:58:05 | 2026-03-20 01:14:30 |
| llvm__torch-mlir-9f2ba5abaa85 | llvm/torch-mlir | pass | 2 | PASS | PASS | 1194s | 2026-03-20 01:14:30 | 2026-03-20 01:34:25 |
| llvm__torch-mlir-1ea12dedec9f | llvm/torch-mlir | fail | 3 | PASS | FAIL | 1019s | 2026-03-20 01:34:25 | 2026-03-20 01:51:23 |
| llvm__torch-mlir-602d068dcbf7 | llvm/torch-mlir | fail | 3 | PASS | FAIL | 2102s | 2026-03-20 01:51:23 | 2026-03-20 02:26:26 |
| llvm__torch-mlir-0bb263e99415 | llvm/torch-mlir | fail | 3 | PASS | FAIL | 2060s | 2026-03-20 02:26:26 | 2026-03-20 03:00:46 |
| llvm__torch-mlir-b0b70577610e | llvm/torch-mlir | fail | 4 | PASS | FAIL | 2297s | 2026-03-20 03:00:46 | 2026-03-20 03:39:03 |
| llvm__torch-mlir-169032010793 | llvm/torch-mlir | fail | 3 | PASS | FAIL | 2003s | 2026-03-20 03:39:03 | 2026-03-20 04:12:27 |
| llvm__torch-mlir-12250739bfe8 | llvm/torch-mlir | fail | 4 | PASS | FAIL | 1791s | 2026-03-20 04:12:27 | 2026-03-20 04:42:18 |
| llvm__torch-mlir-0eba539ef759 | llvm/torch-mlir | pass | 2 | PASS | PASS | 795s | 2026-03-20 04:42:18 | 2026-03-20 04:55:33 |

## 修改文件详情

### llvm__torch-mlir-64a9be76989e (fail)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/Torch/Transforms/GlobalizeObjectGraph.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-f659a0b42c25 (fail)

修改了 13 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Transforms/AdjustCallingConventions.cpp`
- `lib/Dialect/Torch/Transforms/DecomposeComplexOps.cpp`
- `lib/Dialect/Torch/Transforms/RecomposeComplexOps.cpp`
- `lib/Dialect/Torch/Transforms/RestructureNonConstantAxes.cpp`
- `lib/Dialect/Torch/Transforms/ScalarizeShapes.cpp`
- `lib/Dialect/Torch/Transforms/SimplifyDtypeCalculations.cpp`
- `lib/Dialect/Torch/Transforms/SimplifyShapeCalculations.cpp`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp`
- `test/CMakeLists.txt`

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

### llvm__torch-mlir-1ea12dedec9f (fail)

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

### llvm__torch-mlir-0bb263e99415 (fail)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-b0b70577610e (fail)

修改了 8 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`

### llvm__torch-mlir-169032010793 (fail)

修改了 9 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-12250739bfe8 (fail)

修改了 14 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToLinalg/Uncategorized.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Transforms/AdjustCallingConventions.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

### llvm__torch-mlir-0eba539ef759 (pass)

修改了 4 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`
- `test/CMakeLists.txt`

## 失败详情

### llvm__torch-mlir-64a9be76989e
```
/usr/bin/c++ -DGTEST_HAS_RTTI=0 -DTORCH_MLIR_ENABLE_REFBACKEND -DTORCH_MLIR_ENABLE_STABLEHLO -DTORCH_MLIR_ENABLE_TOSA -D_DEBUG -D_GLIBCXX_ASSERTIONS -D_GNU_SOURCE -D__STDC_CONSTANT_MACROS -D__STDC_FORMAT_MACROS -D__STDC_LIMIT_MACROS -I/home/wuxintong/SyncBots/torch-mlir/build/tools/torch-mlir/stablehlo/stablehlo/transforms -I/home/wuxintong/SyncBots/torch-mlir/externals/stablehlo/stablehlo/transforms -I/home/wuxintong/SyncBots/torch-mlir/build/include -I/home/wuxintong/SyncBots/torch-mlir/extern
```

### llvm__torch-mlir-f659a0b42c25
```
/usr/bin/c++ -DGTEST_HAS_RTTI=0 -DTORCH_MLIR_ENABLE_REFBACKEND -DTORCH_MLIR_ENABLE_STABLEHLO -DTORCH_MLIR_ENABLE_TOSA -D_DEBUG -D_GLIBCXX_ASSERTIONS -D_GNU_SOURCE -D__STDC_CONSTANT_MACROS -D__STDC_FORMAT_MACROS -D__STDC_LIMIT_MACROS -I/home/wuxintong/SyncBots/torch-mlir/build/tools/torch-mlir/stablehlo/stablehlo/conversions/linalg/transforms -I/home/wuxintong/SyncBots/torch-mlir/externals/stablehlo/stablehlo/conversions/linalg/transforms -I/home/wuxintong/SyncBots/torch-mlir/build/include -I/hom
```

### llvm__torch-mlir-1ea12dedec9f
```
+ /home/wuxintong/SyncBots/torch-mlir/build/bin/torch-mlir-opt '-pass-pipeline=builtin.module(torch-backend-to-tosa-backend-pipeline)' -split-input-file -verify-diagnostics /home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir
+ FileCheck /home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir
/home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipel
```

### llvm__torch-mlir-602d068dcbf7
```
+ /home/wuxintong/SyncBots/torch-mlir/build/bin/torch-mlir-opt -convert-torch-to-tosa -split-input-file -verify-diagnostics
+ FileCheck /home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir
/home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir:1265:11: error: CHECK: expected string not found in input
// CHECK: %[[VAL_7:.*]] = tosa.const_shape {value = dense<[4, 16, 256]> : tensor<3xindex>} : () -> !tosa.shape<3>
          ^
<stdin>:926:92: note: scanning
```

### llvm__torch-mlir-0bb263e99415
```
+ /home/wuxintong/SyncBots/torch-mlir/build/bin/torch-mlir-opt -convert-torch-to-tosa -split-input-file -verify-diagnostics
+ FileCheck /home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir
/home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir:1255:11: error: CHECK: expected string not found in input
// CHECK: %[[VAL_7:.*]] = tosa.const_shape {value = dense<[4, 16, 256]> : tensor<3xindex>} : () -> !tosa.shape<3>
          ^
<stdin>:920:92: note: scanning
```

### llvm__torch-mlir-b0b70577610e
```
Enabling Torch v2.3+ tests
-- Testing: 95 of 113 tests, 95 workers --
Testing:  0.. 10.. 20.. 30
FAIL: TORCH_MLIR :: Conversion/TorchToTosa/basic.mlir (88 of 95)
******************** TEST 'TORCH_MLIR :: Conversion/TorchToTosa/basic.mlir' FAILED ********************
Exit Code: 1

Command Output (stderr):
--
RUN: at line 1: /home/wuxintong/SyncBots/torch-mlir/build/bin/torch-mlir-opt </home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir -convert-torch-to-tosa -split-input-fil
```

### llvm__torch-mlir-169032010793
```
+ /home/wuxintong/SyncBots/torch-mlir/build/bin/torch-mlir-opt -convert-torch-to-tosa -split-input-file -verify-diagnostics
+ FileCheck /home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir
within split at <stdin>:1259 offset :14:8: error: unexpected error: 'tosa.select' op operands don't have matching ranks
  %0 = torch.aten.where.self %arg0, %arg1, %arg2 : !torch.vtensor<[1,1,5,5],i1>, !torch.vtensor<[1,12,5,5],f32>, !torch.vtensor<[],f32> -> !torch.vtensor<[1,12,5,5],f32>
```

### llvm__torch-mlir-12250739bfe8
```
+ /home/wuxintong/SyncBots/torch-mlir/build/bin/torch-mlir-opt -convert-torch-to-tosa -split-input-file -verify-diagnostics
+ FileCheck /home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir
/home/wuxintong/SyncBots/torch-mlir/test/Conversion/TorchToTosa/basic.mlir:1922:11: error: CHECK: expected string not found in input
// CHECK: %[[TILE_SHAPE_1:.*]] = tosa.const_shape [4, 5, 1] : () -> !tosa.shape<3>
          ^
<stdin>:1392:95: note: scanning from here
...
 %4 = tosa.cons
```
