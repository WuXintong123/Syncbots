# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 22:31 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 102 |
| 通过 | 69 |
| 失败 | 33 |
| 通过率 | 67.65% |
| 构建成功率 | 80.39% |
| 测试通过率 | 67.65% |
| 平均升级次数 | 2.1 |
| 平均耗时 (秒) | 1181 |
| 总耗时 (秒) | 120481 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 20 | 8 | 40.00% |
| llvm/circt | 20 | 19 | 95.00% |
| llvm/torch-mlir | 22 | 13 | 59.09% |
| openxla/stablehlo | 20 | 18 | 90.00% |
| triton-lang/triton | 20 | 11 | 55.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 1 | PASS | PASS | 884s | 2026-03-12 15:11:27 | 2026-03-12 15:26:11 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | pass | 2 | PASS | PASS | 1170s | 2026-03-12 15:26:11 | 2026-03-12 15:45:41 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | pass | 2 | PASS | PASS | 1412s | 2026-03-12 15:45:41 | 2026-03-12 16:09:13 |
| llvm__torch-mlir-e530dcab43d5 | llvm/torch-mlir | fail | 3 | FAIL | FAIL | 2139s | 2026-03-12 16:09:13 | 2026-03-12 16:44:52 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | pass | 1 | PASS | PASS | 573s | 2026-03-12 16:44:52 | 2026-03-12 16:54:25 |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 3 | PASS | PASS | 1976s | 2026-03-12 17:34:06 | 2026-03-12 18:07:03 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 955s | 2026-03-12 18:07:03 | 2026-03-12 18:22:58 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 969s | 2026-03-12 18:22:58 | 2026-03-12 18:39:08 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 556s | 2026-03-12 18:39:08 | 2026-03-12 18:48:24 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 843s | 2026-03-12 18:48:24 | 2026-03-12 19:02:27 |
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | pass | 2 | PASS | PASS | 1267s | 2026-03-13 00:20:25 | 2026-03-13 00:41:32 |
| triton-lang__triton-acd81049917c | triton-lang/triton | pass | 3 | PASS | PASS | 1350s | 2026-03-13 13:22:17 | 2026-03-13 13:44:47 |
| triton-lang__triton-d8da7c998c75 | triton-lang/triton | pass | 1 | PASS | PASS | 902s | 2026-03-13 13:48:49 | 2026-03-13 14:03:50 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | pass | 2 | PASS | PASS | 1100s | 2026-03-13 14:03:50 | 2026-03-13 14:22:10 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | pass | 2 | PASS | PASS | 978s | 2026-03-13 14:22:10 | 2026-03-13 14:38:28 |
| iree-org__iree-26a89c30329b | iree-org/iree | pass | 1 | PASS | PASS | 639s | 2026-03-13 19:24:53 | 2026-03-13 19:35:32 |
| iree-org__iree-c8ba691b4235 | iree-org/iree | fail | 3 | FAIL | FAIL | 1745s | 2026-03-13 19:35:33 | 2026-03-13 20:04:37 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | fail | 3 | FAIL | FAIL | 896s | 2026-03-13 20:04:38 | 2026-03-13 20:19:33 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | pass | 1 | PASS | PASS | 935s | 2026-03-13 20:19:33 | 2026-03-13 20:35:08 |
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | FAIL | FAIL | 1000s | 2026-03-13 20:35:08 | 2026-03-13 20:51:48 |
| llvm__circt-55a94d57d34e | llvm/circt | fail | 3 | FAIL | FAIL | 2208s | 2026-03-13 20:52:41 | 2026-03-13 21:29:29 |
| llvm__circt-4b301e0eb4bc | llvm/circt | pass | 1 | PASS | PASS | 975s | 2026-03-13 21:29:29 | 2026-03-13 21:45:44 |
| llvm__circt-6f4b00993453 | llvm/circt | pass | 2 | PASS | PASS | 1635s | 2026-03-13 21:45:44 | 2026-03-13 22:12:59 |
| llvm__circt-61accbeb4405 | llvm/circt | pass | 1 | PASS | PASS | 805s | 2026-03-13 22:12:59 | 2026-03-13 22:26:24 |
| llvm__circt-13840773fda7 | llvm/circt | pass | 3 | PASS | PASS | 1758s | 2026-03-13 22:26:24 | 2026-03-13 22:55:42 |
| iree-org__iree-b5b943a2bf99 | iree-org/iree | pass | 2 | PASS | PASS | 1866s | 2026-03-14 13:43:55 | 2026-03-14 14:15:01 |
| iree-org__iree-535c063a5445 | iree-org/iree | pass | 2 | PASS | PASS | 1277s | 2026-03-14 14:15:01 | 2026-03-14 14:36:18 |
| iree-org__iree-86b845bcea4f | iree-org/iree | fail | 3 | FAIL | FAIL | 1852s | 2026-03-14 14:36:19 | 2026-03-14 15:07:10 |
| iree-org__iree-2733115ef07a | iree-org/iree | fail | 3 | FAIL | FAIL | 1900s | 2026-03-14 15:07:11 | 2026-03-14 15:38:51 |
| iree-org__iree-32bb4783f730 | iree-org/iree | fail | 3 | PASS | FAIL | 2203s | 2026-03-14 15:38:51 | 2026-03-14 16:15:34 |
| llvm__torch-mlir-867eb3904bed | llvm/torch-mlir | pass | 1 | PASS | PASS | 641s | 2026-03-14 16:17:22 | 2026-03-14 16:28:04 |
| llvm__torch-mlir-55c638e8a9b8 | llvm/torch-mlir | pass | 2 | PASS | PASS | 684s | 2026-03-14 16:28:04 | 2026-03-14 16:39:28 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | pass | 3 | PASS | PASS | 1580s | 2026-03-14 16:39:28 | 2026-03-14 17:05:48 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | pass | 2 | PASS | PASS | 1197s | 2026-03-14 17:05:48 | 2026-03-14 17:25:45 |
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | pass | 1 | PASS | PASS | 500s | 2026-03-14 17:25:45 | 2026-03-14 17:34:05 |
| llvm__circt-c3b3ab7d7f16 | llvm/circt | pass | 1 | PASS | PASS | 694s | 2026-03-14 17:35:07 | 2026-03-14 17:46:41 |
| llvm__circt-d405610aa15f | llvm/circt | pass | 3 | PASS | PASS | 1775s | 2026-03-14 17:46:41 | 2026-03-14 18:16:17 |
| llvm__circt-3f3b55927cb0 | llvm/circt | pass | 1 | PASS | PASS | 1104s | 2026-03-14 18:16:17 | 2026-03-14 18:34:41 |
| llvm__circt-708e0183c78a | llvm/circt | pass | 2 | PASS | PASS | 1430s | 2026-03-14 18:34:41 | 2026-03-14 18:58:31 |
| llvm__circt-e6db790d5c6e | llvm/circt | pass | 1 | PASS | PASS | 476s | 2026-03-14 18:58:31 | 2026-03-14 19:06:27 |
| openxla__stablehlo-baaf7475f892 | openxla/stablehlo | fail | 3 | FAIL | FAIL | 2347s | 2026-03-14 21:12:53 | 2026-03-14 21:52:00 |
| openxla__stablehlo-4227a87e42cd | openxla/stablehlo | pass | 2 | PASS | PASS | 658s | 2026-03-14 21:53:00 | 2026-03-14 22:03:57 |
| openxla__stablehlo-0a4440a5c8de | openxla/stablehlo | pass | 3 | PASS | PASS | 1586s | 2026-03-14 22:03:57 | 2026-03-14 22:30:23 |
| openxla__stablehlo-be61781ab8e7 | openxla/stablehlo | pass | 1 | PASS | PASS | 574s | 2026-03-14 22:30:24 | 2026-03-14 22:39:57 |
| openxla__stablehlo-54ed073f70da | openxla/stablehlo | pass | 1 | PASS | PASS | 530s | 2026-03-14 22:39:58 | 2026-03-14 22:48:47 |
| triton-lang__triton-3a93d6fdba95 | triton-lang/triton | fail | 3 | FAIL | FAIL | 2143s | 2026-03-14 22:50:01 | 2026-03-14 23:25:44 |
| triton-lang__triton-0e0c061c858b | triton-lang/triton | pass | 2 | PASS | PASS | 782s | 2026-03-15 00:38:22 | 2026-03-15 00:51:25 |
| triton-lang__triton-12a0aa0803ee | triton-lang/triton | fail | 3 | PASS | FAIL | 1556s | 2026-03-15 00:51:25 | 2026-03-15 01:17:21 |
| triton-lang__triton-fff5a2dd0208 | triton-lang/triton | pass | 1 | PASS | PASS | 771s | 2026-03-15 01:17:22 | 2026-03-15 01:30:13 |
| triton-lang__triton-9d5ca6fc9411 | triton-lang/triton | pass | 1 | PASS | PASS | 880s | 2026-03-15 01:30:13 | 2026-03-15 01:44:54 |
| llvm__circt-2979ab2a97ec | llvm/circt | pass | 1 | PASS | PASS | 889s | 2026-03-19 22:01:25 | 2026-03-19 22:16:14 |
| llvm__circt-1a7fc25c634c | llvm/circt | pass | 1 | PASS | PASS | 536s | 2026-03-19 22:16:14 | 2026-03-19 22:25:10 |
| llvm__circt-fce6984ba55a | llvm/circt | pass | 1 | PASS | PASS | 771s | 2026-03-19 22:25:10 | 2026-03-19 22:38:01 |
| llvm__circt-5ee54acb0538 | llvm/circt | pass | 2 | PASS | PASS | 1031s | 2026-03-19 22:38:01 | 2026-03-19 22:55:12 |
| llvm__circt-2b1b9fe24020 | llvm/circt | pass | 1 | PASS | PASS | 1024s | 2026-03-19 22:55:13 | 2026-03-19 23:12:17 |
| llvm__circt-0ab5e06471c9 | llvm/circt | pass | 2 | PASS | PASS | 1242s | 2026-03-19 23:12:17 | 2026-03-19 23:32:59 |
| llvm__circt-a7572c2a2edd | llvm/circt | pass | 1 | PASS | PASS | 912s | 2026-03-19 23:32:59 | 2026-03-19 23:48:11 |
| llvm__circt-6e3cbf1a159a | llvm/circt | pass | 1 | PASS | PASS | 996s | 2026-03-19 23:48:11 | 2026-03-20 00:04:47 |
| llvm__circt-06c3902a6542 | llvm/circt | pass | 1 | PASS | PASS | 710s | 2026-03-20 00:04:47 | 2026-03-20 00:16:37 |
| llvm__circt-d07c799f6022 | llvm/circt | pass | 3 | PASS | PASS | 1726s | 2026-03-20 00:16:37 | 2026-03-20 00:45:24 |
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
| openxla__stablehlo-9018c682b99e | openxla/stablehlo | fail | 3 | PASS | FAIL | 1635s | 2026-03-20 04:55:34 | 2026-03-20 05:22:49 |
| openxla__stablehlo-69d6dae46e1c | openxla/stablehlo | pass | 3 | PASS | PASS | 669s | 2026-03-20 05:22:49 | 2026-03-20 05:33:57 |
| openxla__stablehlo-9df3b5564c21 | openxla/stablehlo | pass | 1 | PASS | PASS | 785s | 2026-03-20 05:33:57 | 2026-03-20 05:47:02 |
| openxla__stablehlo-955fa7e6e3b0 | openxla/stablehlo | pass | 1 | PASS | PASS | 384s | 2026-03-20 05:47:02 | 2026-03-20 05:53:27 |
| openxla__stablehlo-8c4c3d6961f1 | openxla/stablehlo | pass | 1 | PASS | PASS | 566s | 2026-03-20 05:53:27 | 2026-03-20 06:02:54 |
| openxla__stablehlo-20a9bc1604ec | openxla/stablehlo | pass | 1 | PASS | PASS | 751s | 2026-03-20 06:02:54 | 2026-03-20 06:15:25 |
| openxla__stablehlo-ba4ab03e44cb | openxla/stablehlo | pass | 1 | PASS | PASS | 543s | 2026-03-20 06:15:25 | 2026-03-20 06:24:27 |
| openxla__stablehlo-889764690ccc | openxla/stablehlo | pass | 1 | PASS | PASS | 567s | 2026-03-20 06:24:28 | 2026-03-20 06:33:54 |
| openxla__stablehlo-630c315b1d28 | openxla/stablehlo | pass | 1 | PASS | PASS | 646s | 2026-03-20 06:33:54 | 2026-03-20 06:44:40 |
| iree-org__iree-6ec861f695a6 | iree-org/iree | fail | 3 | FAIL | FAIL | 1375s | 2026-03-20 06:44:40 | 2026-03-20 07:07:36 |
| iree-org__iree-4a7af8728126 | iree-org/iree | fail | 3 | PASS | FAIL | 1548s | 2026-03-20 07:07:36 | 2026-03-20 07:33:24 |
| iree-org__iree-6052a1d14ca2 | iree-org/iree | fail | 3 | FAIL | FAIL | 1315s | 2026-03-20 07:33:24 | 2026-03-20 07:55:19 |
| iree-org__iree-d22422077642 | iree-org/iree | fail | 3 | PASS | FAIL | 2055s | 2026-03-20 07:55:19 | 2026-03-20 08:29:35 |
| iree-org__iree-1684c5647dca | iree-org/iree | fail | 3 | FAIL | FAIL | 1491s | 2026-03-20 08:29:35 | 2026-03-20 08:54:26 |
| iree-org__iree-d3eef09090d8 | iree-org/iree | pass | 2 | PASS | PASS | 885s | 2026-03-20 08:54:26 | 2026-03-20 09:09:11 |
| iree-org__iree-8cf207726908 | iree-org/iree | pass | 1 | PASS | PASS | 739s | 2026-03-20 09:09:12 | 2026-03-20 09:21:30 |
| iree-org__iree-53e960146727 | iree-org/iree | pass | 1 | PASS | PASS | 970s | 2026-03-20 09:21:30 | 2026-03-20 09:37:40 |
| iree-org__iree-41dcee93c715 | iree-org/iree | fail | 3 | PASS | FAIL | 1507s | 2026-03-20 09:37:41 | 2026-03-20 10:02:47 |
| triton-lang__triton-dfc2b77fcf92 | triton-lang/triton | pass | 1 | PASS | PASS | 658s | 2026-03-20 10:02:47 | 2026-03-20 10:13:45 |
| triton-lang__triton-6ca2dda9bdd3 | triton-lang/triton | fail | 3 | FAIL | FAIL | 1793s | 2026-03-20 10:13:45 | 2026-03-20 10:43:39 |
| triton-lang__triton-91822318570f | triton-lang/triton | pass | 2 | PASS | PASS | 798s | 2026-03-20 10:43:39 | 2026-03-20 10:56:57 |
| triton-lang__triton-418c1271a63f | triton-lang/triton | fail | 3 | FAIL | FAIL | 1514s | 2026-03-20 10:56:57 | 2026-03-20 11:22:12 |
| triton-lang__triton-75fe1135f4cb | triton-lang/triton | fail | 3 | FAIL | FAIL | 1081s | 2026-03-20 11:22:12 | 2026-03-20 11:40:13 |
| triton-lang__triton-f3076b136c62 | triton-lang/triton | fail | 4 | PASS | FAIL | 1223s | 2026-03-20 11:40:13 | 2026-03-20 12:00:36 |
| triton-lang__triton-db1147b1d06d | triton-lang/triton | pass | 3 | PASS | PASS | 1201s | 2026-03-20 12:00:36 | 2026-03-20 12:20:37 |
| triton-lang__triton-539a6b1da4b7 | triton-lang/triton | fail | 3 | FAIL | FAIL | 918s | 2026-03-20 12:20:37 | 2026-03-20 12:35:55 |
| triton-lang__triton-dad5367cc2ee | triton-lang/triton | fail | 3 | FAIL | FAIL | 1082s | 2026-03-20 12:35:55 | 2026-03-20 12:53:57 |
| triton-lang__triton-e350beb2a599 | triton-lang/triton | fail | 3 | FAIL | FAIL | 2139s | 2026-03-20 13:26:51 | 2026-03-20 14:02:30 |
| llvm__torch-mlir-8b0bf2e2930c | llvm/torch-mlir | pass | 2 | PASS | PASS | 509s | 2026-03-20 14:10:07 | 2026-03-20 14:18:35 |
| llvm__torch-mlir-f5d15ab20e02 | llvm/torch-mlir | pass | 1 | PASS | PASS | 520s | 2026-03-20 14:18:36 | 2026-03-20 14:27:16 |
| openxla__stablehlo-63246aea4a03 | openxla/stablehlo | pass | 2 | PASS | PASS | 487s | 2026-03-20 15:05:57 | 2026-03-20 15:14:04 |
| iree-org__iree-480c4f4a0bf4 | iree-org/iree | pass | 3 | PASS | PASS | 2610s | 2026-03-20 21:48:14 | 2026-03-20 22:31:43 |

## 修改文件详情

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

### openxla__stablehlo-127d2f238010 (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

### openxla__stablehlo-d496423cdb7f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-1ef9e390b529 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-96acdcb7724f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 4 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/tests/miscellaneous.mlir`
- `stablehlo/conversions/linalg/tests/pointwise.mlir`
- `stablehlo/conversions/linalg/transforms/StablehloLegalizeToLinalg.cpp`

### triton-lang__triton-054b9dfcba5b (pass)

修改了 11 个文件：

- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`
- `python/src/llvm.cc`
- `test/TritonGPU/amd/amd-range-analysis.mlir`
- `test/lib/Instrumentation/GPUHello.cpp`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.h`

### triton-lang__triton-acd81049917c (pass)

修改了 11 个文件：

- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `python/src/llvm.cc`
- `test/Conversion/tritonnvidiagpu_to_llvm.mlir`
- `third_party/amd/include/Analysis/RangeAnalysis.h`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/Dialect/NVWS/Transforms/LowerAref.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/ConvertWarpSpecializeToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/LoadStoreOpToLLVM.cpp`

### triton-lang__triton-d8da7c998c75 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-2446c2f91a87 (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp`

### triton-lang__triton-28e7587c5f67 (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `test/Conversion/warp_specialize_to_llvm.mlir`

### iree-org__iree-26a89c30329b (pass)

修改了 2 个文件：

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `third_party/llvm-project`

### iree-org__iree-c8ba691b4235 (fail)

修改了 77 个文件：

- `compiler/plugins/input/TOSA/InputConversion/Passes.cpp`
- `compiler/plugins/input/TOSA/PluginRegistration.cpp`
- `compiler/plugins/target/LLVMCPU/test/materialize_homogeneous_encodings.mlir`
- `compiler/src/iree/compiler/Codegen/Common/CPU/CPULowerToUKernels.cpp`
- `compiler/src/iree/compiler/Codegen/Common/CPU/CPUPrepareUkernels.cpp`
- `compiler/src/iree/compiler/Codegen/Common/CPU/test/lower_to_ukernel_ops.mlir`
- `compiler/src/iree/compiler/Codegen/Common/CPU/test/prepare_ukernels.mlir`
- `compiler/src/iree/compiler/Codegen/Common/ConvertToDestinationPassingStylePass.cpp`
- `compiler/src/iree/compiler/Codegen/Common/DecomposePackUnPackOps.cpp`
- `compiler/src/iree/compiler/Codegen/Common/EncodingUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_fuse_and_hoist_forall.mlir`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/gpu_pack_to_instrinsics.mlir`
- `compiler/src/iree/compiler/Codegen/Common/GenericVectorization.cpp`
- `compiler/src/iree/compiler/Codegen/Common/MaterializeEncoding.cpp`
- `compiler/src/iree/compiler/Codegen/Common/MaterializeEncodingPatterns.cpp`
- `compiler/src/iree/compiler/Codegen/Common/TileInferenceUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Common/test/convert_to_destination_passing_style.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_boundary_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/generic_vectorization.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/gpu_materialize_encoding_gfx942.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/iree_comprehensive_bufferize.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/llvmcpu_materialize_encoding.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/tile_and_distribute_to_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/vmvx_materialize_encoding.mlir`
- `compiler/src/iree/compiler/Codegen/Interfaces/BufferizationInterfaces.cpp`
- `compiler/src/iree/compiler/Codegen/Interfaces/PartitionableLoopsInterface.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/KernelDispatch.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/LLVMCPUPeel.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/peel.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_pack_unpack_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_aarch64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_x86_64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/tile-root-fuse-consumer-producer.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/KernelConfig.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/LLVMGPUTensorPad.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/ROCDL/config_tile_and_fuse.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/gpu_set_num_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/pack_pipeline_test.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/tensor_pad.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/Passes.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/CPUUtils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.cpp`
- `compiler/src/iree/compiler/Codegen/Utils/Utils.h`
- `compiler/src/iree/compiler/Codegen/VMVX/test/select_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/AnnotateDispatches.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/InitializeEmptyTensors.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/Transforms/test/annotate_dispatches.mlir`
- `compiler/src/iree/compiler/Dialect/HAL/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/Dialect/Stream/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Transforms/Passes.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FormDispatchRegions.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FormScalarDispatches.cpp`
- `compiler/src/iree/compiler/DispatchCreation/FusionPreprocessing.cpp`
- `compiler/src/iree/compiler/DispatchCreation/SinkReshapes.cpp`
- `compiler/src/iree/compiler/DispatchCreation/test/collapse_dimensions.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/dispatch_region_formation_preprocessing.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/form_dispatch_regions.mlir`
- `compiler/src/iree/compiler/ExternalInterfaces/UtilExternalModels.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/DataLayoutPropagation.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/GlobalLoopInvariantCodeMotion.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/SimplifyPackUnpack.cpp`
- `compiler/src/iree/compiler/GlobalOptimization/test/data_layout_propagation.mlir`
- `compiler/src/iree/compiler/GlobalOptimization/test/global_loop_invariant_code_motion.mlir`
- `compiler/src/iree/compiler/GlobalOptimization/test/hoist_into_globals.mlir`
- `compiler/src/iree/compiler/Preprocessing/Common/ConvertConvToChannelsLast.cpp`
- `compiler/src/iree/compiler/Preprocessing/Common/test/conv_to_channels_last.mlir`
- `compiler/src/iree/compiler/Tools/init_mlir_passes.h`
- `tests/e2e/regression/pack_pad_transpose_1x9_into_2x4x8x4_issue_12546.mlir`
- `tests/e2e/tensor_ops/pack.mlir`
- `tests/e2e/tensor_ops/pack_dynamic_inner_tiles.mlir`
- `tests/e2e/tensor_ops/pack_i8.mlir`
- `tests/e2e/tensor_ops/unpack.mlir`
- `third_party/llvm-project`

### iree-org__iree-b3ef1d5708da (fail)

修改了 1 个文件：

- `third_party/llvm-project`

### iree-org__iree-ecfe2b07ed10 (pass)

修改了 9 个文件：

- `compiler/plugins/input/TOSA/InputConversion/test/apply_pdl_patterns_tosa.mlir`
- `compiler/plugins/input/TOSA/InputConversion/test/tosa.pdl.mlir`
- `samples/custom_dispatch/cpu/mlp_plugin/mlp_tosa.mlir`
- `samples/custom_dispatch/cpu/mlp_plugin/mlp_tosa_spec.pdl.mlir`
- `tests/e2e/regression/dynamic_tosa_clamp.mlir`
- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `tests/e2e/tosa_ops/clamp.mlir`
- `tests/e2e/tosa_ops/reshape.mlir`
- `third_party/llvm-project`

### iree-org__iree-e4c683f90744 (fail)

修改了 8 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/BUILD.bazel`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToNVVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `third_party/llvm-project`

### llvm__circt-55a94d57d34e (fail)

修改了 4 个文件：

- `include/circt/Dialect/Calyx/Calyx.td`
- `include/circt/Dialect/SSP/SSPOps.td`
- `lib/Dialect/Calyx/Export/CalyxEmitter.cpp`
- `llvm`

### llvm__circt-4b301e0eb4bc (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-6f4b00993453 (pass)

修改了 5 个文件：

- `lib/Conversion/MooreToCore/CMakeLists.txt`
- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Transforms/CMakeLists.txt`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`

### llvm__circt-61accbeb4405 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-13840773fda7 (pass)

修改了 4 个文件：

- `lib/Conversion/ImportVerilog/Expressions.cpp`
- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm`
- `test/Dialect/Seq/hw-memsim.mlir`

### iree-org__iree-b5b943a2bf99 (pass)

修改了 3 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `third_party/llvm-project`

### iree-org__iree-535c063a5445 (pass)

修改了 2 个文件：

- `tests/e2e/regression/dynamic_tosa_quantized_fully_connected_issue_10859.mlir`
- `third_party/llvm-project`

### iree-org__iree-86b845bcea4f (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-2733115ef07a (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-32bb4783f730 (fail)

修改了 4 个文件：

- `compiler/src/iree/compiler/Codegen/Common/test/block_dynamic_dims.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/propagate_reshapes_by_expansion.mlir`
- `compiler/src/iree/compiler/DispatchCreation/test/attention_fuse_by_expansion.mlir`
- `third_party/llvm-project`

### llvm__torch-mlir-867eb3904bed (pass)

修改了 1 个文件：

- `externals/llvm-project`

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

修改了 8 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Transforms/InlineGlobalSlots.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

### llvm__torch-mlir-389541fb9ddd (pass)

修改了 1 个文件：

- `externals/llvm-project`

### llvm__circt-c3b3ab7d7f16 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-d405610aa15f (pass)

修改了 15 个文件：

- `include/circt/Tools/circt-verilog-lsp-server/CirctVerilogLspServerMain.h`
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `lib/Dialect/Kanagawa/Transforms/KanagawaInlineSBlocksPass.cpp`
- `lib/Tools/circt-verilog-lsp-server/CMakeLists.txt`
- `lib/Tools/circt-verilog-lsp-server/CirctVerilogLspServerMain.cpp`
- `lib/Tools/circt-verilog-lsp-server/LSPServer.cpp`
- `lib/Tools/circt-verilog-lsp-server/LSPServer.h`
- `lib/Tools/circt-verilog-lsp-server/Utils/CMakeLists.txt`
- `lib/Tools/circt-verilog-lsp-server/Utils/LSPUtils.cpp`
- `lib/Tools/circt-verilog-lsp-server/VerilogServerImpl/CMakeLists.txt`
- `lib/Tools/circt-verilog-lsp-server/VerilogServerImpl/VerilogServer.cpp`
- `lib/Tools/circt-verilog-lsp-server/VerilogServerImpl/VerilogServer.h`
- `llvm`
- `tools/circt-verilog-lsp-server/CMakeLists.txt`
- `tools/circt-verilog-lsp-server/circt-verilog-lsp-server.cpp`

### llvm__circt-3f3b55927cb0 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-708e0183c78a (pass)

修改了 2 个文件：

- `llvm`
- `test/Dialect/Comb/canonicalization.mlir`

### llvm__circt-e6db790d5c6e (pass)

修改了 1 个文件：

- `llvm`

### openxla__stablehlo-baaf7475f892 (fail)

修改了 8 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/Base.td`
- `stablehlo/dialect/StablehloAttrs.td`
- `stablehlo/transforms/ChloDecompositionPatterns.td`
- `stablehlo/transforms/StablehloCompatibilityExpanderPatterns.td`
- `stablehlo/transforms/StablehloComplexMathExpanderPatterns.td`
- `stablehlo/transforms/StablehloLegalizeDeprecatedOpsPatterns.td`
- `stablehlo/transforms/optimization/StablehloAggressiveSimplificationPatterns.td`

### openxla__stablehlo-4227a87e42cd (pass)

修改了 2 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/interpret/probe.mlir`

### openxla__stablehlo-0a4440a5c8de (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/tosa/transforms/StablehloQuantLegalizeToTosaRescale.cpp`
- `stablehlo/conversions/tosa/transforms/TosaRescaleLegalizeToStablehlo.cpp`

### openxla__stablehlo-be61781ab8e7 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-54ed073f70da (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### triton-lang__triton-3a93d6fdba95 (fail)

修改了 3 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/TritonGPUToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TritonGPUToLLVM.cpp`

### triton-lang__triton-0e0c061c858b (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/python/triton_amd.cc`

### triton-lang__triton-12a0aa0803ee (fail)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/python/triton_amd.cc`

### triton-lang__triton-fff5a2dd0208 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-9d5ca6fc9411 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### llvm__circt-2979ab2a97ec (pass)

修改了 2 个文件：

- `llvm`
- `tools/circt-lsp-server/CMakeLists.txt`

### llvm__circt-1a7fc25c634c (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-fce6984ba55a (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-5ee54acb0538 (pass)

修改了 3 个文件：

- `include/circt/Dialect/SV/SVExpressions.td`
- `lib/Bindings/Python/MSFTModule.cpp`
- `llvm`

### llvm__circt-2b1b9fe24020 (pass)

修改了 2 个文件：

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

### llvm__circt-0ab5e06471c9 (pass)

修改了 4 个文件：

- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`

### llvm__circt-a7572c2a2edd (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-6e3cbf1a159a (pass)

修改了 12 个文件：

- `lib/Conversion/LoopScheduleToCalyx/LoopScheduleToCalyx.cpp`
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `lib/Dialect/AIG/Transforms/LowerWordToBits.cpp`
- `lib/Dialect/Arc/Transforms/ArcCanonicalizer.cpp`
- `lib/Dialect/Calyx/Transforms/AffinePloopUnparallelize.cpp`
- `lib/Dialect/Kanagawa/Transforms/KanagawaPassPipelines.cpp`
- `lib/Reduce/GenericReductions.cpp`
- `lib/Support/Passes.cpp`
- `lib/Transforms/MemoryBanking.cpp`
- `llvm`
- `tools/hlstool/hlstool.cpp`
- `tools/kanagawatool/kanagawatool.cpp`

### llvm__circt-06c3902a6542 (pass)

修改了 6 个文件：

- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/SMTToZ3LLVM/LowerSMTToZ3LLVM.cpp`
- `lib/Dialect/ESI/Passes/ESILowerTypes.cpp`
- `lib/Tools/circt-bmc/LowerToBMC.cpp`
- `lib/Tools/circt-lec/ConstructLEC.cpp`
- `llvm`

### llvm__circt-d07c799f6022 (pass)

修改了 12 个文件：

- `include/circt-c/Dialect/SMT.h`
- `include/circt/InitAllTranslations.h`
- `lib/Bindings/Python/CIRCTModule.cpp`
- `lib/Bindings/Python/CMakeLists.txt`
- `lib/CAPI/CMakeLists.txt`
- `lib/CAPI/Dialect/CMakeLists.txt`
- `lib/CAPI/Dialect/SMT.cpp`
- `lib/Target/CMakeLists.txt`
- `llvm`
- `test/CAPI/CMakeLists.txt`
- `test/CAPI/smtlib.c`
- `tools/circt-translate/CMakeLists.txt`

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

### openxla__stablehlo-9018c682b99e (fail)

修改了 14 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/StablehloOps.td`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.0_16_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.0_9_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_11_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_1_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_2_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_4_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_5_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_6_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_7_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_8_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_9_0.mlir`
- `stablehlo/tools/CMakeLists.txt`

### openxla__stablehlo-69d6dae46e1c (pass)

修改了 4 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgConvolution.cpp`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgDotProduct.cpp`

### openxla__stablehlo-9df3b5564c21 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-955fa7e6e3b0 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-8c4c3d6961f1 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-20a9bc1604ec (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-ba4ab03e44cb (pass)

修改了 2 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/transforms/stablehlo_convert_to_signless.mlir`

### openxla__stablehlo-889764690ccc (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-630c315b1d28 (pass)

修改了 9 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/TestUtils.cpp`
- `stablehlo/transforms/StablehloCanonicalizeDynamism.cpp`
- `stablehlo/transforms/StablehloCompatibilityExpander.cpp`
- `stablehlo/transforms/StablehloComplexMathExpander.cpp`
- `stablehlo/transforms/StablehloLegalizeQDQToQuantizedOp.cpp`
- `stablehlo/transforms/StablehloLegalizeQuantizedOpToQDQ.cpp`
- `stablehlo/transforms/StablehloRefineShapes.cpp`
- `stablehlo/transforms/StablehloWrapInComposite.cpp`

### iree-org__iree-6ec861f695a6 (fail)

修改了 10 个文件：

- `compiler/src/iree/compiler/Codegen/Common/FlattenMemRefSubspanPass.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/DispatchABI.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/VMVX/VMVXLowerLinalgMicrokernels.cpp`
- `compiler/src/iree/compiler/Dialect/Util/Conversion/MemRefToUtil/Patterns.cpp`
- `compiler/src/iree/compiler/Dialect/Util/IR/UtilOps.td`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputOps.td`
- `third_party/llvm-project`
- `third_party/stablehlo`
- `third_party/torch-mlir`

### iree-org__iree-4a7af8728126 (fail)

修改了 6 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/VectorContractCustomKernels.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/TypeConverter.cpp`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOpFolders.cpp`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOps.cpp`
- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-6052a1d14ca2 (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-d22422077642 (fail)

修改了 3 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `third_party/llvm-project`

### iree-org__iree-1684c5647dca (fail)

修改了 2 个文件：

- `third_party/llvm-project`
- `third_party/torch-mlir`

### iree-org__iree-d3eef09090d8 (pass)

修改了 4 个文件：

- `compiler/src/iree/compiler/Dialect/HAL/IR/HALTypes.h`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamTypes.h`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputDialect.h`
- `third_party/llvm-project`

### iree-org__iree-8cf207726908 (pass)

修改了 16 个文件：

- `compiler/src/iree/compiler/Codegen/Common/test/bufferize_copy_only_dispatches.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/fold_tensor_extract_op.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/iree_comprehensive_bufferize.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/tile_and_distribute_to_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/Dialect/GPU/IR/IREEGPUDialect.td`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/select_x86_64_lowering_strategy.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/gpu_set_num_workgroups.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/config_default_linalg_ext_ops.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/tile_and_promote_cooperative_matrix.mlir`
- `compiler/src/iree/compiler/Dialect/Flow/IR/FlowOps.td`
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALBase.td`
- `compiler/src/iree/compiler/Dialect/HAL/IR/HALOps.td`
- `compiler/src/iree/compiler/Dialect/LinalgExt/IR/TilingInterfaceImpl.cpp`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamOps.td`
- `llvm-external-projects/iree-dialects/include/iree-dialects/Dialect/Input/InputOps.td`
- `third_party/llvm-project`

### iree-org__iree-53e960146727 (pass)

修改了 6 个文件：

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.h`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensionsOps.td`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/transform_dialect_vector_distribution.mlir`
- `third_party/llvm-project`

### iree-org__iree-41dcee93c715 (fail)

修改了 30 个文件：

- `compiler/src/iree/compiler/Codegen/Common/DecomposePackUnPackOps.cpp`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/arithmetic_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/assignment_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_f64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/buffer_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/comparison_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/const_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/control_flow_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/conversion_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops_f32.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/global_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/list_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/list_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/shift_ops.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/shift_ops_i64.mlir`
- `compiler/src/iree/compiler/Dialect/VM/Conversion/VMToEmitC/test/type_conversion.mlir`
- `third_party/llvm-project`

### triton-lang__triton-dfc2b77fcf92 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-6ca2dda9bdd3 (fail)

修改了 9 个文件：

- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/Transforms/RewriteTensorDescriptorToPointer.cpp`
- `lib/Dialect/Triton/Transforms/RewriteTensorPointer.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/SoftwarePipeliner.cpp`
- `python/src/ir.cc`
- `python/src/llvm.cc`
- `third_party/amd/include/TritonAMDGPUToLLVM/Passes.h`
- `third_party/amd/lib/TritonAMDGPUToLLVM/AtomicRMWOpsEmitter.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/Utility.cpp`

### triton-lang__triton-91822318570f (pass)

修改了 3 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonGPUToLLVM/FuncOpToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/ScalarizePackedFOps.cpp`

### triton-lang__triton-418c1271a63f (fail)

修改了 16 个文件：

- `cmake/llvm-hash.txt`
- `lib/Analysis/Utility.cpp`
- `lib/Conversion/TritonGPUToLLVM/ElementwiseOpToLLVM.cpp`
- `lib/Dialect/TritonGPU/Transforms/AccelerateMatmul.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/ScheduleLoops.cpp`
- `lib/Dialect/TritonGPU/Transforms/Pipeliner/WGMMAPipeline.cpp`
- `test/Triton/reproducer.mlir`
- `third_party/amd/lib/TritonAMDGPUToLLVM/ElementwiseOpToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/GCNAsmFormat.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/Utility.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/BlockPingpong.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/ReorderInstructions.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSCodePartition.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSDataPartition.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/WSTaskPartition.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/PTXAsmFormat.cpp`

### triton-lang__triton-75fe1135f4cb (fail)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/LoadStoreOpToLLVM.cpp`

### triton-lang__triton-f3076b136c62 (fail)

修改了 9 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonGPUToLLVM/ConvertLayoutOpToLLVM.cpp`
- `lib/Conversion/TritonGPUToLLVM/Utility.cpp`
- `test/Conversion/cvt_to_llvm.mlir`
- `third_party/amd/lib/TritonAMDGPUToLLVM/BuiltinFuncToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/TritonGPUToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/CanonicalizePointers.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TargetInfo.cpp`

### triton-lang__triton-db1147b1d06d (pass)

修改了 6 个文件：

- `Makefile`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/LoadStoreOpToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/Utility.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/LoadStoreOpToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TargetInfo.cpp`

### triton-lang__triton-539a6b1da4b7 (fail)

修改了 2 个文件：

- `Makefile`
- `cmake/llvm-hash.txt`

### triton-lang__triton-dad5367cc2ee (fail)

修改了 3 个文件：

- `Makefile`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/ElementwiseOpToLLVM.cpp`

### triton-lang__triton-e350beb2a599 (fail)

修改了 5 个文件：

- `bin/triton-llvm-opt.cpp`
- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/Transforms/ReorderBroadcast.cpp`
- `python/src/llvm.cc`
- `third_party/amd/python/triton_amd.cc`

### llvm__torch-mlir-8b0bf2e2930c (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `externals/stablehlo`
- `lib/Dialect/TorchConversion/Transforms/BackendTypeConversion.cpp`
- `test/CMakeLists.txt`

### llvm__torch-mlir-f5d15ab20e02 (pass)

修改了 1 个文件：

- `externals/llvm-project`

### openxla__stablehlo-63246aea4a03 (pass)

修改了 5 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`

### iree-org__iree-480c4f4a0bf4 (pass)

修改了 7 个文件：

- `compiler/src/iree/compiler/Codegen/Common/GPU/VectorReductionToGPU.cpp`
- `compiler/src/iree/compiler/Codegen/Common/GPU/test/vector_reduction_to_gpu.mlir`
- `compiler/src/iree/compiler/Codegen/Common/test/decompose_pack_unpack_ops.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/test/pipeline_split_reduction_tests.mlir`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/TransformExtensions/LLVMGPUExtensions.cpp`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/pipeline_matvec.mlir`
- `third_party/llvm-project`

## 失败详情

### llvm__torch-mlir-e530dcab43d5
```
       |               ^     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
/home/wuxintong/SyncBots/torch-mlir/build/tools/mlir/include/mlir/Dialect/Tosa/IR/TosaOps.h.inc:10787:15: note: candidate function not viable: requires at most 5 arguments, but 8 were provided
 10787 |   static void build(::mlir::OpBuilder &, ::mlir::Operati
```

### iree-org__iree-c8ba691b4235
```
[356/504] Building CXX object samples/emitc_modules/CMakeFiles/iree_samples_emitc_modules_import_module_test.dir/import_module_test.cc.o
[357/504] Building CXX object runtime/src/iree/vm/bytecode/CMakeFiles/iree_vm_bytecode_module_test.dir/dispatch_async_test.cc.o
[358/504] Building CXX object samples/emitc_modules/CMakeFiles/iree_samples_emitc_modules_add_module_test.dir/add_module_test.cc.o
[359/504] Building CXX object runtime/src/iree/vm/bytecode/CMakeFiles/iree_vm_bytecode_module_test.dir/m
```

### iree-org__iree-b3ef1d5708da
```
[190/554] Generating check_llvm-cpu-host_local-task_dot_general.mlir_module.vmfb from dot_general.mlir
[191/554] Generating check_llvm-cpu-host_local-task_dot.mlir_module.vmfb from dot.mlir
[192/554] Generating check_llvm-cpu_local-task_dot.mlir_module.vmfb from dot.mlir
[193/554] Generating check_llvm-cpu-host_local-task_reduce.mlir_module.vmfb from reduce.mlir
[194/554] Generating check_llvm-cpu_local-task_reduce.mlir_module.vmfb from reduce.mlir
ninja: build stopped: subcommand failed.


...

```

### iree-org__iree-e4c683f90744
```
[205/619] Generating check_llvm-cpu-host_local-task_reduce.mlir_module.vmfb from reduce.mlir
[206/619] Generating check_llvm-cpu-host_local-task_dot_general.mlir_module.vmfb from dot_general.mlir
[207/619] Generating check_llvm-cpu_local-task_dot.mlir_module.vmfb from dot.mlir
[208/619] Generating check_llvm-cpu_local-task_dot_general.mlir_module.vmfb from dot_general.mlir
[209/619] Generating check_llvm-cpu-host_local-task_dot.mlir_module.vmfb from dot.mlir
ninja: build stopped: subcommand fail
```

### llvm__circt-55a94d57d34e
```
[510/893] Building CXX object tools/mlir/lib/CAPI/Conversion/CMakeFiles/obj.MLIRCAPIConversion.dir/Passes.cpp.o
[511/893] Building CXX object tools/llvm-jitlink/CMakeFiles/llvm-jitlink.dir/llvm-jitlink.cpp.o
[512/893] Building CXX object tools/mlir/test/lib/Dialect/Transform/CMakeFiles/MLIRTestTransformDialect.dir/TestTransformDialectExtension.cpp.o
[513/893] Building CXX object tools/mlir/lib/ExecutionEngine/CMakeFiles/mlir_c_runner_utils.dir/SparseTensorRuntime.cpp.o
[514/893] Building CXX obj
```

### iree-org__iree-86b845bcea4f
```
      |                       ^
/home/wuxintong/SyncBots/iree/third_party/torch-mlir/lib/Conversion/TorchToTosa/TorchToTosa.cpp:7705:23: error: use of undeclared identifier 'op'
 7705 |             rewriter, op, rightSizeSlice,
      |                       ^
4 errors generated.
ninja: build stopped: subcommand failed.


...
[114/420] Linking CXX static library lib/libiree_compiler_API_Internal_IREEMLIRLSPServerToolEntryPoint.a
[115/420] Linking CXX executable llvm-project/bin/lld
[116/420] Buil
```

### iree-org__iree-2733115ef07a
```
[805/989] Generating /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_dt_uk_i8_i32_llvm-cpu_local-task_avx512vnni_matmul.vmfb from e2e_matmul_cpu_dt_uk_i8_i32_llvm-cpu_local-task_avx512vnni_matmul.mlir
[806/989] Generating /home/wuxintong/SyncBots/iree/build/tests/e2e/matmul/e2e_matmul_cpu_experimental_dt_uk_bf16_f32_llvm-cpu_local-task_avx512bf16_matmul.vmfb from e2e_matmul_cpu_experimental_dt_uk_bf16_f32_llvm-cpu_local-task_avx512bf16_matmul.mlir
[807/989] Generating /home/w
```

### iree-org__iree-32bb4783f730
```
Total Test time (real) =   6.07 sec

The following tests FAILED:
	795 - iree/compiler/GlobalOptimization/test/linalg_quantized_conv_to_conv.mlir.test (Failed) iree/compiler/GlobalOptimization/test test-type=lit-test

+ ctest --test-dir build --timeout 900 --output-on-failure --no-tests=error --label-exclude '(^nodocker$|^driver=vulkan$|^driver=metal$|^driver=cuda$|^driver=hip$|^vulkan_uses_vk_khr_shader_float16_int8$|^requires-gpu|^requires-gpu-sm80$|^requires-gpu-rdna3$|^requires-multiple-devic
```

### openxla__stablehlo-baaf7475f892
```
/home/wuxintong/SyncBots/stablehlo/llvm-project/llvm/include/llvm/Support/Casting.h:547:27: note:   template argument deduction/substitution failed:
/home/wuxintong/SyncBots/stablehlo/build/stablehlo/dialect/StablehloOps.cpp.inc:529: error: template argument 1 is invalid
  529 |   if (!(((((::llvm::isa<::mlir::RankedTensorType>(type))) && ([](::mlir::Type elementType) { return (((::llvm::isa<::mlir::Float4E2M1FNType>(elementType))) || ((::llvm::isa<::mlir::Float6E2M3FNType>(elementType))) || ((:
```

### triton-lang__triton-3a93d6fdba95
```
error: failed-wheel-build-for-install

× Failed to build installable wheels for some pyproject.toml based projects
╰─> triton
make[1]: *** [Makefile:104: dev-install-triton] Error 1
make: *** [Makefile:114: dev-install-llvm] Error 2

...
      cmd_obj.run()
    File "<string>", line 418, in run
    File "<string>", line 528, in build_extension
    File "/home/wuxintong/miniconda3/envs/torch2.8/lib/python3.11/subprocess.py", line 413, in check_call
      raise CalledProcessError(retcode, cmd)
  s
```

### triton-lang__triton-12a0aa0803ee
```
#85 0x00007f4e9f17628b __libc_start_main ./csu/../csu/libc-start.c:347:5
#86 0x0000557ed047a745 _start (/home/wuxintong/SyncBots/triton/build/cmake.linux-x86_64-cpython-3.11/bin/triton-opt+0x2ddb745)
/home/wuxintong/SyncBots/triton/test/TritonGPU/amd/amd-canonicalize-pointers.mlir:752:17: error: CHECK-LABEL: expected string not found in input
// CHECK-LABEL: tt.func @forOpWithHints(
                ^
<stdin>:318:18: note: scanning from here
...
  Failed:   1 (0.50%)
FAILED: [code=1] test/CMakeFi
```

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

### openxla__stablehlo-9018c682b99e
```
-- Testing: 246 tests, 192 workers --
Testing:  0.. 10.. 20.. 30.. 40
FAIL: STABLEHLO_TESTS_SUITE :: transforms/stablehlo_refine_shapes.mlir (206 of 246)
******************** TEST 'STABLEHLO_TESTS_SUITE :: transforms/stablehlo_refine_shapes.mlir' FAILED ********************
Exit Code: 1

Command Output (stderr):
--
/home/wuxintong/SyncBots/stablehlo/build/bin/stablehlo-opt --stablehlo-refine-shapes --split-input-file --verify-diagnostics /home/wuxintong/SyncBots/stablehlo/stablehlo/tests/transfo
```
