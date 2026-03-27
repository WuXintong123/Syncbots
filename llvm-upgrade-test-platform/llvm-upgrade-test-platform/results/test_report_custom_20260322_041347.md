# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 04:13 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 8 |
| 失败 | 2 |
| 通过率 | 80.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.8 |
| 平均耗时 (秒) | 903 |
| 总耗时 (秒) | 9028 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/circt | 10 | 8 | 80.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__circt-2979ab2a97ec | llvm/circt | pass | 1 | PASS | PASS | 1279s | 2026-03-22 01:43:19 | 2026-03-22 02:04:38 |
| llvm__circt-1a7fc25c634c | llvm/circt | pass | 1 | PASS | PASS | 463s | 2026-03-22 02:04:38 | 2026-03-22 02:12:21 |
| llvm__circt-fce6984ba55a | llvm/circt | pass | 1 | PASS | PASS | 903s | 2026-03-22 02:12:21 | 2026-03-22 02:27:25 |
| llvm__circt-5ee54acb0538 | llvm/circt | pass | 2 | PASS | PASS | 1415s | 2026-03-22 02:27:25 | 2026-03-22 02:51:00 |
| llvm__circt-2b1b9fe24020 | llvm/circt | pass | 2 | PASS | PASS | 1045s | 2026-03-22 02:51:00 | 2026-03-22 03:08:25 |
| llvm__circt-0ab5e06471c9 | llvm/circt | pass | 3 | PASS | PASS | 1376s | 2026-03-22 03:08:25 | 2026-03-22 03:31:21 |
| llvm__circt-a7572c2a2edd | llvm/circt | pass | 1 | PASS | PASS | 651s | 2026-03-22 03:31:21 | 2026-03-22 03:42:13 |
| llvm__circt-6e3cbf1a159a | llvm/circt | fail | 3 | FAIL | N/A | 908s | 2026-03-22 03:42:13 | 2026-03-22 03:57:21 |
| llvm__circt-06c3902a6542 | llvm/circt | fail | 3 | FAIL | N/A | 594s | 2026-03-22 03:57:21 | 2026-03-22 04:07:15 |
| llvm__circt-d07c799f6022 | llvm/circt | pass | 1 | PASS | PASS | 392s | 2026-03-22 04:07:15 | 2026-03-22 04:13:47 |

## 修改文件详情

### llvm__circt-2979ab2a97ec (pass)

修改了 8 个文件：

- `include/circt/Dialect/Arc/ArcOps.td`
- `include/circt/Dialect/Handshake/HandshakeOps.td`
- `include/circt/Dialect/Kanagawa/KanagawaOps.td`
- `include/circt/Dialect/SV/SVStatements.td`
- `include/circt/Dialect/Sim/SimOps.td`
- `include/circt/Dialect/SystemC/SystemCStatements.td`
- `llvm`
- `tools/circt-lsp-server/CMakeLists.txt`

### llvm__circt-1a7fc25c634c (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-fce6984ba55a (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-5ee54acb0538 (pass)

修改了 2 个文件：

- `include/circt/Dialect/SV/SVExpressions.td`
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

### llvm__circt-6e3cbf1a159a (fail)

修改了 1 个文件：

- `llvm`

### llvm__circt-06c3902a6542 (fail)

修改了 1 个文件：

- `llvm`

### llvm__circt-d07c799f6022 (pass)

修改了 1 个文件：

- `llvm`

## 失败详情

### llvm__circt-6e3cbf1a159a
```
arning: suggest parentheses around ‘&&’ within ‘||’ [-Wparentheses]              
           INFO         out|   210 |            substitutions.empty() &&                              
           INFO         out|       |            ~~~~~~~~~~~~~~~~~~~~~~^~                              
           INFO         out|   211 |                "substitutions must be empty when output file name
                    is empty");                                                                       
      
```

### llvm__circt-06c3902a6542
```
   out| [291/1543] Building CXX object                                           
                    tools/circt/lib/Dialect/Moore/CMakeFiles/obj.CIRCTMoore.dir/MooreOps.cpp.o        
[04:07:04] INFO         out| [292/1543] Building CXX object                                           
                    tools/mlir/test/lib/Dialect/Test/CMakeFiles/MLIRTestDialect.dir/TestPatterns.cpp.o
[04:07:14] INFO         out| [293/1543] Building CXX object                                           
      
```
