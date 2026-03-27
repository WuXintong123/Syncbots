# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 14:02 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 0 |
| 失败 | 1 |
| 通过率 | 0.00% |
| 构建成功率 | 0.00% |
| 测试通过率 | 0.00% |
| 平均升级次数 | 3.0 |
| 平均耗时 (秒) | 2139 |
| 总耗时 (秒) | 2139 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 1 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-e350beb2a599 | triton-lang/triton | fail | 3 | FAIL | FAIL | 2139s | 2026-03-20 13:26:51 | 2026-03-20 14:02:30 |

## 修改文件详情

### triton-lang__triton-e350beb2a599 (fail)

修改了 5 个文件：

- `bin/triton-llvm-opt.cpp`
- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/Transforms/ReorderBroadcast.cpp`
- `python/src/llvm.cc`
- `third_party/amd/python/triton_amd.cc`

## 失败详情

### triton-lang__triton-e350beb2a599
```
/usr/bin/ccache /usr/bin/c++ -DGTEST_HAS_RTTI=0 -I/home/wuxintong/SyncBots/triton/build/third_party/amd/lib/TritonAMDGPUToLLVM -I/home/wuxintong/SyncBots/triton/third_party/amd/lib/TritonAMDGPUToLLVM -I/home/wuxintong/SyncBots/triton/include -I/home/wuxintong/SyncBots/triton/. -I/home/wuxintong/SyncBots/triton/llvm-project/install/include -I/home/wuxintong/SyncBots/triton/build/include -I/home/wuxintong/SyncBots/triton/third_party -I/home/wuxintong/SyncBots/triton/build/third_party -I/home/wuxin
```
