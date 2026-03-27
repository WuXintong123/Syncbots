# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-15 01:44 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 4 |
| 通过 | 3 |
| 失败 | 1 |
| 通过率 | 75.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 75.00% |
| 平均升级次数 | 1.8 |
| 平均耗时 (秒) | 998 |
| 总耗时 (秒) | 3991 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 4 | 3 | 75.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-0e0c061c858b | triton-lang/triton | pass | 2 | PASS | PASS | 782s | 2026-03-15 00:38:22 | 2026-03-15 00:51:25 |
| triton-lang__triton-12a0aa0803ee | triton-lang/triton | fail | 3 | PASS | FAIL | 1556s | 2026-03-15 00:51:25 | 2026-03-15 01:17:21 |
| triton-lang__triton-fff5a2dd0208 | triton-lang/triton | pass | 1 | PASS | PASS | 771s | 2026-03-15 01:17:22 | 2026-03-15 01:30:13 |
| triton-lang__triton-9d5ca6fc9411 | triton-lang/triton | pass | 1 | PASS | PASS | 880s | 2026-03-15 01:30:13 | 2026-03-15 01:44:54 |

## 修改文件详情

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

## 失败详情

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
