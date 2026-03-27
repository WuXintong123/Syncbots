# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-13 15:05 CST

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
| 平均耗时 (秒) | 1485 |
| 总耗时 (秒) | 1485 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| iree-org/iree | 1 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| iree-org__iree-e4c683f90744 | iree-org/iree | fail | 3 | FAIL | FAIL | 1485s | 2026-03-13 14:41:11 | 2026-03-13 15:05:56 |

## 修改文件详情

### iree-org__iree-e4c683f90744 (fail)

修改了 13 个文件：

- `compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMCPU/ConvertToLLVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToNVVM.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/ConvertToROCDL.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/LLVMGPUVectorLowering.cpp`
- `compiler/src/iree/compiler/Codegen/LLVMGPU/test/vector_lowering.mlir`
- `compiler/src/iree/compiler/Codegen/SPIRV/CMakeLists.txt`
- `compiler/src/iree/compiler/Codegen/SPIRV/ConvertToSPIRVPass.cpp`
- `compiler/src/iree/compiler/Codegen/SPIRV/SPIRVFinalVectorLowering.cpp`
- `compiler/src/iree/compiler/Codegen/SPIRV/SPIRVInitialVectorLowering.cpp`
- `compiler/src/iree/compiler/Codegen/SPIRV/test/vectorize_elementwise_ops.mlir`
- `third_party/llvm-project`

## 失败详情

### iree-org__iree-e4c683f90744
```
      |      ^
1 error generated.
[199/500] Building CXX object compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeFiles/iree_compiler_Codegen_LLVMGPU_LLVMGPU.objects.dir/ConvertToROCDL.cpp.o
[200/500] Building CXX object compiler/src/iree/compiler/Codegen/LLVMGPU/CMakeFiles/iree_compiler_Codegen_LLVMGPU_LLVMGPU.objects.dir/ConvertToNVVM.cpp.o
[201/500] Building CXX object compiler/src/iree/compiler/Codegen/LLVMCPU/CMakeFiles/iree_compiler_Codegen_LLVMCPU_LLVMCPU.objects.dir/ConvertToLLVM.cpp.o
nin
```
