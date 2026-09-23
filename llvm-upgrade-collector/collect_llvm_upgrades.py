#!/usr/bin/env python3
"""
便捷入口：从项目根目录直接运行，等同于：
  python -m llvm_upgrade_collector.pipeline [args...]

示例：
  python collect_llvm_upgrades.py --mode local --repo-path . --output-dir ./out
"""
from llvm_upgrade_collector.pipeline import main

if __name__ == "__main__":
    main()
