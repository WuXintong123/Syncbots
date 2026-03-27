#!/bin/bash
# 将测试平台数据目录指向 collector 的 out，这样无需复制 *-dataset.jsonl
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DATA="${ROOT}/data"
COLLECTOR_OUT="/home/wuxintong/llvm-upgrade-collector/out"
if [ -d "$COLLECTOR_OUT" ]; then
  rm -rf "$DATA"
  ln -sf "$COLLECTOR_OUT" "$DATA"
  echo "Linked data -> $COLLECTOR_OUT"
else
  echo "Not found: $COLLECTOR_OUT (create or copy *-dataset.jsonl to $DATA)"
  exit 1
fi
