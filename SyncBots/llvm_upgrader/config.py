"""Repository configuration loader.

Supports loading from:
  1. TEST_SYSTEM_REPOS.json (llvm-upgrade-eval compatible format)
  2. Auto-discovery by scanning a directory for repos with LLVM dependencies
"""

from __future__ import annotations

import json
import logging
import os
from pathlib import Path
from typing import Optional

from .state import RepoInfo

logger = logging.getLogger(__name__)

KNOWN_LLVM_ANCHORS: list[dict] = [
    {
        "repo_name": "llvm/circt",
        "llvm_dep_type": "submodule",
        "llvm_dep_path": "llvm",
    },
    {
        "repo_name": "iree-org/iree",
        "llvm_dep_type": "submodule",
        "llvm_dep_path": "third_party/llvm-project",
    },
    {
        "repo_name": "triton-lang/triton",
        "llvm_dep_type": "hash_file",
        "llvm_dep_path": "cmake/llvm-hash.txt",
    },
    {
        "repo_name": "openxla/stablehlo",
        "llvm_dep_type": "hash_file",
        "llvm_dep_path": "build_tools/llvm_version.txt",
    },
    {
        "repo_name": "llvm/torch-mlir",
        "llvm_dep_type": "submodule",
        "llvm_dep_path": "externals/llvm-project",
    },
]

DIR_TO_REPO: dict[str, str] = {
    "circt": "llvm/circt",
    "iree": "iree-org/iree",
    "triton": "triton-lang/triton",
    "stablehlo": "openxla/stablehlo",
    "torch-mlir": "llvm/torch-mlir",
}


def load_from_json(path: str | Path) -> list[RepoInfo]:
    """Load repo configs from a TEST_SYSTEM_REPOS.json file."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(path) as f:
        data = json.load(f)

    repos_data = data.get("repos", data) if isinstance(data, dict) else data
    repos: list[RepoInfo] = []

    for entry in repos_data:
        repos.append(
            RepoInfo(
                repo_name=entry["repo_name"],
                local_path=entry["local_path"],
                llvm_dep_type=entry["llvm_dep_type"],
                llvm_dep_path=entry["llvm_dep_path"],
                base_ref=entry.get("base_ref", ""),
                base_llvm=entry.get("base_llvm", ""),
                clean_commands=entry.get("clean_commands", []),
                build_dir=entry.get("build_dir", "build"),
                build_commands=entry.get("build_commands", []),
                test_commands=entry.get("test_commands", []),
                env=entry.get("env", {}),
                timeout_build=entry.get("timeout_build", 3600),
                timeout_test=entry.get("timeout_test", 1800),
            )
        )

    logger.info(f"Loaded {len(repos)} repo configs from {path}")
    return repos


def discover_repos(repos_dir: str | Path) -> list[RepoInfo]:
    """Auto-discover repos in a directory by matching known LLVM anchors."""
    repos_dir = Path(repos_dir).resolve()
    repos: list[RepoInfo] = []

    for item in sorted(repos_dir.iterdir()):
        if not item.is_dir() or item.name.startswith("."):
            continue

        repo_name = DIR_TO_REPO.get(item.name)
        if not repo_name:
            continue

        anchor = next(
            (a for a in KNOWN_LLVM_ANCHORS if a["repo_name"] == repo_name), None
        )
        if not anchor:
            continue

        dep_path = item / anchor["llvm_dep_path"]
        if anchor["llvm_dep_type"] == "submodule":
            has_dep = (dep_path / ".git").exists() or dep_path.is_dir()
        else:
            has_dep = dep_path.is_file()

        if not has_dep:
            logger.warning(
                f"Skipping {item.name}: LLVM anchor not found at {dep_path}"
            )
            continue

        repos.append(
            RepoInfo(
                repo_name=repo_name,
                local_path=str(item),
                llvm_dep_type=anchor["llvm_dep_type"],
                llvm_dep_path=anchor["llvm_dep_path"],
                clean_commands=_default_clean_commands(repo_name),
                build_commands=_default_build_commands(repo_name, str(item)),
                test_commands=_default_test_commands(repo_name),
                env=_default_env(repo_name),
            )
        )
        logger.info(f"Discovered repo: {repo_name} at {item}")

    return repos


def load_configs(
    repos_dir: Optional[str] = None,
    config_file: Optional[str] = None,
    repo_filter: Optional[list[str]] = None,
) -> list[RepoInfo]:
    """Load configs from JSON file or auto-discover, with optional filter."""
    if config_file:
        repos = load_from_json(config_file)
    elif repos_dir:
        repos = discover_repos(repos_dir)
    else:
        raise ValueError("Either repos_dir or config_file must be provided")

    if repo_filter:
        normalized = {r.lower() for r in repo_filter}
        repos = [
            r
            for r in repos
            if r.repo_name.lower() in normalized
            or r.repo_name.split("/")[-1].lower() in normalized
        ]

    return repos


def _default_clean_commands(repo_name: str) -> list[str]:
    commands: dict[str, list[str]] = {
        "llvm/circt": ["rm -rf build"],
        "iree-org/iree": ["rm -rf build"],
        "triton-lang/triton": [
            "rm -rf build",
            "rm -rf llvm-project/build llvm-project/install",
            "rm -rf python/triton.egg-info",
        ],
        "openxla/stablehlo": [
            "rm -rf build",
            "rm -rf llvm-build",
        ],
        "llvm/torch-mlir": ["rm -rf build"],
    }
    return commands.get(repo_name, ["rm -rf build"])


def _default_build_commands(repo_name: str, repo_path: str) -> list[str]:
    commands: dict[str, list[str]] = {
        "llvm/circt": [
            "cmake -G Ninja llvm/llvm -B build "
            "-DCMAKE_BUILD_TYPE=RelWithDebInfo "
            "-DLLVM_ENABLE_ASSERTIONS=ON "
            "-DLLVM_TARGETS_TO_BUILD=host "
            "-DLLVM_ENABLE_PROJECTS=mlir "
            "-DLLVM_EXTERNAL_PROJECTS=circt "
            f"-DLLVM_EXTERNAL_CIRCT_SOURCE_DIR={repo_path} "
            "-DLLVM_ENABLE_LLD=ON",
            "ninja -C build",
        ],
        "iree-org/iree": [
            "cmake -G Ninja -B build -S . "
            "-DCMAKE_BUILD_TYPE=RelWithDebInfo "
            "-DIREE_ENABLE_ASSERTIONS=ON "
            "-DIREE_ENABLE_SPLIT_DWARF=ON "
            "-DIREE_ENABLE_THIN_ARCHIVES=ON "
            "-DCMAKE_C_COMPILER=clang "
            "-DCMAKE_CXX_COMPILER=clang++ "
            "-DIREE_ENABLE_LLD=ON",
            "cmake --build build",
            "cmake --build build --target iree-test-deps",
        ],
        "triton-lang/triton": [
            "make dev-install-llvm",
        ],
        "openxla/stablehlo": [
            'hash="$(cat ./build_tools/llvm_version.txt)" && '
            "cd llvm-project && "
            'git fetch origin "$hash" && git checkout "$hash"',
            "MLIR_ENABLE_BINDINGS_PYTHON=OFF "
            f"build_tools/build_mlir.sh {repo_path}/llvm-project/ "
            f"{repo_path}/llvm-build",
            "cmake -GNinja -B build "
            "-DLLVM_ENABLE_LLD=ON "
            "-DCMAKE_BUILD_TYPE=Release "
            "-DLLVM_ENABLE_ASSERTIONS=ON "
            "-DSTABLEHLO_ENABLE_BINDINGS_PYTHON=OFF "
            f"-DMLIR_DIR={repo_path}/llvm-build/lib/cmake/mlir",
            "cmake --build build",
        ],
        "llvm/torch-mlir": [
            "sed -i '/TorchMLIRPythonModules/d' test/CMakeLists.txt",
            "sed -i 's/set(STABLEHLO_ENABLE_BINDINGS_PYTHON ON)/set(STABLEHLO_ENABLE_BINDINGS_PYTHON OFF)/' CMakeLists.txt",
            "cmake -G Ninja -B build -S externals/llvm-project/llvm "
            "-DCMAKE_BUILD_TYPE=Release "
            "-DLLVM_ENABLE_PROJECTS=mlir "
            "-DLLVM_EXTERNAL_PROJECTS='torch-mlir' "
            "-DLLVM_EXTERNAL_TORCH_MLIR_SOURCE_DIR={repo_path} "
            "-DLLVM_ENABLE_ASSERTIONS=ON "
            "-DLLVM_TARGETS_TO_BUILD=host "
            "-DMLIR_ENABLE_BINDINGS_PYTHON=OFF "
            "-DTORCH_MLIR_ENABLE_PYTORCH_EXTENSIONS=OFF",
            "cmake --build build",
        ],
    }
    return commands.get(repo_name, [])


def _default_test_commands(repo_name: str) -> list[str]:
    commands: dict[str, list[str]] = {
        "llvm/circt": ["build/bin/llvm-lit -sv build/test"],
        "iree-org/iree": ["./build_tools/cmake/ctest_all.sh build"],
        "triton-lang/triton": [
            "make test-lit test-cpp"
        ],
        "openxla/stablehlo": [
            "{repo_path}/llvm-build/bin/llvm-lit -sv {repo_path}/build/stablehlo/tests"
        ],
        "llvm/torch-mlir": ["build/bin/llvm-lit -sv build/tools/torch-mlir/test --filter-out 'python/' "],
    }
    return commands.get(repo_name, [])


def _default_env(repo_name: str) -> dict[str, str]:
    envs: dict[str, dict[str, str]] = {
        "triton-lang/triton": {
            "TRITON_BUILD_WITH_CCACHE": "true",
            "PYTHONUNBUFFERED": "1",
        },
    }
    return envs.get(repo_name, {})
