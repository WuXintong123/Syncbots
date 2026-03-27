"""Knowledge base for the LLVM upgrade pipeline.

Provides historical upgrade patterns, API migration knowledge, and
per-repo intelligence to improve upgrade success rates.
"""

from .loader import (
    build_analyzer_context,
    build_coder_context,
    detect_categories,
    get_api_categories,
    get_category_file_scores,
    get_header_moves,
    get_hot_files,
    get_repo_patterns,
    get_upgrade_examples,
    load_llvm_api_knowledge,
    load_repo_knowledge,
    predict_affected_files,
)

__all__ = [
    "build_analyzer_context",
    "build_coder_context",
    "detect_categories",
    "get_api_categories",
    "get_category_file_scores",
    "get_header_moves",
    "get_hot_files",
    "get_repo_patterns",
    "get_upgrade_examples",
    "load_llvm_api_knowledge",
    "load_repo_knowledge",
    "predict_affected_files",
]
