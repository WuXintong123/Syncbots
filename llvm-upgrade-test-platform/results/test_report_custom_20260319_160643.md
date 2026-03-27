# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 16:06 CST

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
| 平均耗时 (秒) | 1983 |
| 总耗时 (秒) | 1983 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 1 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-3a93d6fdba95 | triton-lang/triton | fail | 3 | FAIL | N/A | 1983s | 2026-03-19 15:33:39 | 2026-03-19 16:06:43 |

## 修改文件详情

### triton-lang__triton-3a93d6fdba95 (fail)

修改了 4 个文件：

- `cmake/llvm-hash.txt`
- `third_party/amd/lib/TritonAMDGPUToLLVM/TritonGPUToLLVM.cpp`
- `third_party/amd/lib/TritonAMDGPUTransforms/Utility.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TritonGPUToLLVM.cpp`

## 失败详情

### triton-lang__triton-3a93d6fdba95
```
                                   
           INFO         err|                                                                                            
           INFO         err| × Failed to build installable wheels for some pyproject.toml based projects                
           INFO         err| ╰─> triton                                                                                 
           INFO         err| make[1]: *** [Makefile:104: dev-install-triton] Error 1                 
```
