"""Native command contract extracted from the historical harness fallback.

The former optional adapter did not export the expected functions; these were
the effective commands. Controlled API executors use the archived YAML specs.
"""

def get_build_test_commands(repo_name: str, repo_path: str):
    """Frozen native-executor build/test commands; configure overrides explicitly."""
    build_map = {
        "openxla/stablehlo": [
            f'hash="$(cat ./build_tools/llvm_version.txt)" && '
            f'cd llvm-project && git fetch origin "$hash" && git checkout "$hash"',
            f"MLIR_ENABLE_BINDINGS_PYTHON=OFF "
            f"build_tools/build_mlir.sh {repo_path}/llvm-project/ {repo_path}/llvm-build",
            f"cmake -GNinja -B build -DCMAKE_BUILD_TYPE=Release "
            f"-DLLVM_ENABLE_ASSERTIONS=ON -DSTABLEHLO_ENABLE_BINDINGS_PYTHON=OFF "
            f"-DMLIR_DIR={repo_path}/llvm-build/lib/cmake/mlir",
            "cmake --build build",
        ],
        "llvm/torch-mlir": [
            "sed -i '/TorchMLIRPythonModules/d' test/CMakeLists.txt",
            "sed -i 's/set(STABLEHLO_ENABLE_BINDINGS_PYTHON ON)/set(STABLEHLO_ENABLE_BINDINGS_PYTHON OFF)/' CMakeLists.txt",
            f"cmake -G Ninja -B build -S externals/llvm-project/llvm "
            f"-DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_PROJECTS=mlir "
            f"-DLLVM_EXTERNAL_PROJECTS='torch-mlir' "
            f"-DLLVM_EXTERNAL_TORCH_MLIR_SOURCE_DIR={repo_path} "
            f"-DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_TARGETS_TO_BUILD=host "
            f"-DMLIR_ENABLE_BINDINGS_PYTHON=OFF "
            f"-DTORCH_MLIR_ENABLE_PYTORCH_EXTENSIONS=OFF",
            "cmake --build build",
        ],
        "triton-lang/triton": [
            "make dev-install-llvm",
            "make dev-install",
        ],
        "llvm/circt": [
            f"cmake -G Ninja llvm/llvm -B build "
            f"-DCMAKE_BUILD_TYPE=RelWithDebInfo -DLLVM_ENABLE_ASSERTIONS=ON "
            f"-DLLVM_TARGETS_TO_BUILD=host -DLLVM_ENABLE_PROJECTS=mlir "
            f"-DLLVM_EXTERNAL_PROJECTS=circt "
            f"-DLLVM_EXTERNAL_CIRCT_SOURCE_DIR={repo_path} -DLLVM_ENABLE_LLD=ON",
            "ninja -C build",
        ],
        "iree-org/iree": [
            "cmake -G Ninja -B build -S . "
            "-DCMAKE_BUILD_TYPE=RelWithDebInfo -DIREE_ENABLE_ASSERTIONS=ON "
            "-DIREE_ENABLE_SPLIT_DWARF=ON -DIREE_ENABLE_THIN_ARCHIVES=ON "
            "-DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ -DIREE_ENABLE_LLD=ON",
            "cmake --build build",
            "cmake --build build --target iree-test-deps",
        ],
    }
    test_map = {
        "openxla/stablehlo": [
            "{repo_path}/llvm-build/bin/llvm-lit -sv {repo_path}/build/stablehlo/tests"
        ],
        "llvm/torch-mlir": [
            "build/bin/llvm-lit -sv build/tools/torch-mlir/test --filter-out 'python/'"
        ],
        "triton-lang/triton": ["make test-lit test-cpp"],
        "llvm/circt": ["ninja -C build check-circt"],
        "iree-org/iree": ["./build_tools/cmake/ctest_all.sh build"],
    }
    env_map = {
        "triton-lang/triton": {"TRITON_BUILD_WITH_CCACHE": "true", "PYTHONUNBUFFERED": "1"},
    }
    return (
        build_map.get(repo_name, []),
        test_map.get(repo_name, []),
        env_map.get(repo_name, {}),
    )
