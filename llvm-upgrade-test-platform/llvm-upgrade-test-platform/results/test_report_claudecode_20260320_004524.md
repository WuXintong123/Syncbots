# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 00:45 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 10 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.4 |
| 平均耗时 (秒) | 984 |
| 总耗时 (秒) | 9837 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/circt | 10 | 10 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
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

## 修改文件详情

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
