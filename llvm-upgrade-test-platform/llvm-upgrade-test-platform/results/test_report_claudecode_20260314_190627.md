# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-14 19:06 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 5 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.6 |
| 平均耗时 (秒) | 1096 |
| 总耗时 (秒) | 5479 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/circt | 5 | 5 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__circt-c3b3ab7d7f16 | llvm/circt | pass | 1 | PASS | PASS | 694s | 2026-03-14 17:35:07 | 2026-03-14 17:46:41 |
| llvm__circt-d405610aa15f | llvm/circt | pass | 3 | PASS | PASS | 1775s | 2026-03-14 17:46:41 | 2026-03-14 18:16:17 |
| llvm__circt-3f3b55927cb0 | llvm/circt | pass | 1 | PASS | PASS | 1104s | 2026-03-14 18:16:17 | 2026-03-14 18:34:41 |
| llvm__circt-708e0183c78a | llvm/circt | pass | 2 | PASS | PASS | 1430s | 2026-03-14 18:34:41 | 2026-03-14 18:58:31 |
| llvm__circt-e6db790d5c6e | llvm/circt | pass | 1 | PASS | PASS | 476s | 2026-03-14 18:58:31 | 2026-03-14 19:06:27 |

## 修改文件详情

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
