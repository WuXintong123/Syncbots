# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 07:29 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 11 |
| 通过 | 0 |
| 失败 | 11 |
| 通过率 | 0.00% |
| 构建成功率 | 0.00% |
| 测试通过率 | 0.00% |
| 平均升级次数 | 3.0 |
| 平均耗时 (秒) | 317 |
| 总耗时 (秒) | 3491 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 11 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-054b9dfcba5b | triton-lang/triton | fail | 3 | FAIL | N/A | 297s | 2026-03-22 06:30:52 | 2026-03-22 06:35:49 |
| triton-lang__triton-dfc2b77fcf92 | triton-lang/triton | fail | 3 | FAIL | N/A | 324s | 2026-03-22 06:35:50 | 2026-03-22 06:41:14 |
| triton-lang__triton-6ca2dda9bdd3 | triton-lang/triton | fail | 3 | FAIL | N/A | 338s | 2026-03-22 06:41:14 | 2026-03-22 06:46:51 |
| triton-lang__triton-91822318570f | triton-lang/triton | fail | 3 | FAIL | N/A | 322s | 2026-03-22 06:46:52 | 2026-03-22 06:52:13 |
| triton-lang__triton-418c1271a63f | triton-lang/triton | fail | 3 | FAIL | N/A | 313s | 2026-03-22 06:52:13 | 2026-03-22 06:57:26 |
| triton-lang__triton-75fe1135f4cb | triton-lang/triton | fail | 3 | FAIL | N/A | 323s | 2026-03-22 06:57:26 | 2026-03-22 07:02:49 |
| triton-lang__triton-f3076b136c62 | triton-lang/triton | fail | 3 | FAIL | N/A | 309s | 2026-03-22 07:02:49 | 2026-03-22 07:07:58 |
| triton-lang__triton-db1147b1d06d | triton-lang/triton | fail | 3 | FAIL | N/A | 314s | 2026-03-22 07:07:59 | 2026-03-22 07:13:12 |
| triton-lang__triton-539a6b1da4b7 | triton-lang/triton | fail | 3 | FAIL | N/A | 314s | 2026-03-22 07:13:12 | 2026-03-22 07:18:26 |
| triton-lang__triton-dad5367cc2ee | triton-lang/triton | fail | 3 | FAIL | N/A | 312s | 2026-03-22 07:18:26 | 2026-03-22 07:23:38 |
| triton-lang__triton-e350beb2a599 | triton-lang/triton | fail | 3 | FAIL | N/A | 327s | 2026-03-22 07:23:38 | 2026-03-22 07:29:05 |

## 修改文件详情

### triton-lang__triton-054b9dfcba5b (fail)

无文件修改

### triton-lang__triton-dfc2b77fcf92 (fail)

无文件修改

### triton-lang__triton-6ca2dda9bdd3 (fail)

无文件修改

### triton-lang__triton-91822318570f (fail)

无文件修改

### triton-lang__triton-418c1271a63f (fail)

无文件修改

### triton-lang__triton-75fe1135f4cb (fail)

无文件修改

### triton-lang__triton-f3076b136c62 (fail)

无文件修改

### triton-lang__triton-db1147b1d06d (fail)

无文件修改

### triton-lang__triton-539a6b1da4b7 (fail)

无文件修改

### triton-lang__triton-dad5367cc2ee (fail)

无文件修改

### triton-lang__triton-e350beb2a599 (fail)

无文件修改

## 失败详情

### triton-lang__triton-054b9dfcba5b
```
add_mlir_library)                                                                
           INFO         err|                                                                          
                    examples/plugins/DialectPlugins/DialectPlugin/lib/DialectPlugin/CMakeLists.txt:5  
                    (add_mlir_dialect_library)                                                        
           INFO         err|                                                                          
      
```

### triton-lang__triton-dfc2b77fcf92
```
   out|    33 | void populateGpuToROCDLConversionPatterns(const LLVMTypeConverter
                    &converter,                                                                       
           INFO         out|       |      ^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~                        
           INFO         out| At global scope:                                                         
           INFO         out| cc1plus: note: unrecognized command-line option                          
      
```

### triton-lang__triton-6ca2dda9bdd3
```
   out|       |               ^~~~~                                              
           INFO         out|                                                                          
                    /home/wuxintong/SyncBots/triton/llvm-project/install/include/mlir/Dialect/LLVMIR/L
                    LVMOps.h.inc:11058:15: note:   candidate expects 6 arguments, 11 provided         
           INFO         out| cc1plus: note: unrecognized command-line option                          
      
```

### triton-lang__triton-91822318570f
```
   out|       |               ^~~~~                                              
           INFO         out|                                                                          
                    /home/wuxintong/SyncBots/triton/llvm-project/install/include/mlir/Dialect/LLVMIR/L
                    LVMOps.h.inc:11058:15: note:   candidate expects 6 arguments, 11 provided         
           INFO         out| cc1plus: note: unrecognized command-line option                          
      
```

### triton-lang__triton-418c1271a63f
```
M.cpp:298:34: error: ‘mlir::LLVM::GEPNoWrapFlags’ has not been declared          
           INFO         out|   298 |                            LLVM::GEPNoWrapFlags::inbounds);      
           INFO         out|       |                                  ^~~~~~~~~~~~~~                  
           INFO         out| At global scope:                                                         
           INFO         out| cc1plus: note: unrecognized command-line option                          
      
```

### triton-lang__triton-75fe1135f4cb
```
rror: ‘mlir::LLVM::GEPNoWrapFlags’ has not been declared                         
           INFO         out|   409 |                        LLVM::GEPNoWrapFlags::inbounds);          
           INFO         out|       |                              ^~~~~~~~~~~~~~                      
           INFO         out| At global scope:                                                         
           INFO         out| cc1plus: note: unrecognized command-line option                          
      
```

### triton-lang__triton-f3076b136c62
```
   out|                                                                          
                    /home/wuxintong/SyncBots/triton/third_party/amd/include/Dialect/TritonAMDGPU/IR/Di
                    alect.h:37:10: fatal error: amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc: No 
                    such file or directory                                                            
           INFO         out|    37 | #include "amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc"     
      
```

### triton-lang__triton-db1147b1d06d
```
   out|                                                                          
                    /home/wuxintong/SyncBots/triton/third_party/amd/include/Dialect/TritonAMDGPU/IR/Di
                    alect.h:37:10: fatal error: amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc: No 
                    such file or directory                                                            
           INFO         out|    37 | #include "amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc"     
      
```

### triton-lang__triton-539a6b1da4b7
```
   out|                                                                          
                    /home/wuxintong/SyncBots/triton/third_party/amd/include/Dialect/TritonAMDGPU/IR/Di
                    alect.h:37:10: fatal error: amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc: No 
                    such file or directory                                                            
           INFO         out|    37 | #include "amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc"     
      
```

### triton-lang__triton-dad5367cc2ee
```
   out|                                                                          
                    /home/wuxintong/SyncBots/triton/third_party/amd/include/Dialect/TritonAMDGPU/IR/Di
                    alect.h:37:10: fatal error: amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc: No 
                    such file or directory                                                            
           INFO         out|    37 | #include "amd/include/Dialect/TritonAMDGPU/IR/Dialect.h.inc"     
      
```

### triton-lang__triton-e350beb2a599
```
lir::RewritePattern::matchAndRewrite(mlir::Operation*, mlir::PatternRewriter&)   
                    const’                                                                            
           INFO         out|   287 |   virtual LogicalResult matchAndRewrite(Operation *op,           
           INFO         out|       |                         ^~~~~~~~~~~~~~~                          
           INFO         out| cc1plus: note: unrecognized command-line option                          
      
```
