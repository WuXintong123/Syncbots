#!/bin/bash
# Run custom tool on all 5 repos, 10 instances each
set -e

LLM_CONFIG=/home/wuxintong/SyncBots/llm_config.yaml
PICK=20

for repo in "llvm/torch-mlir" "llvm/circt" "openxla/stablehlo" "iree-org/iree" "triton-lang/triton"; do
    echo ""
    echo "========================================"
    echo "  Running: $repo (pick $PICK)"
    echo "========================================"
    python scripts/run_batch.py --tool custom --repo-filter "$repo" --pick "$PICK" \
        --llm-config "$LLM_CONFIG"
done

echo ""
echo "All repos done!"
