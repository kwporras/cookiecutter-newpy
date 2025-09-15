#!/usr/bin/env python3
import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.curdir)


def run(cmd, cwd=ROOT, check=True):
    print(f"[newpy] $ {' '.join(cmd)}")
    return subprocess.run(cmd, cwd=cwd, check=check)


def have(cmd):
    return shutil.which(cmd) is not None


def create_env():
    # Prefer uv if present; fall back to stdlib venv
    if have("uv"):
        run(["uv", "venv"])
        env = os.path.join(ROOT, ".venv")
        return env, ["uv", "pip"]
    else:
        run([sys.executable, "-m", "venv", ".venv"])
        env = os.path.join(ROOT, ".venv")
        return env, [sys.executable, "-m", "pip"]


def pip_install(pip_cmd, *pkgs):
    run([*pip_cmd, "install", *pkgs])


def main():
    # 1) git init + initial commit
    if have("git"):
        run(["git", "init", "-b", "main"])
        run(["git", "add", "-A"])
        run(["git", "commit", "-m", "chore: bootstrap project (cookiecutter newpy)"])
    else:
        print("[newpy] WARNING: git not found; skipping repo init")

    # 2) env + dev deps
    env, pip_cmd = create_env()
    print(f"[newpy] Created env at: {env}")

    dev_deps = ["pre-commit", "ruff", "black", "pytest", "mypy"]
    pip_install(pip_cmd, *dev_deps)

    # 3) pre-commit install & initial run
    if have("git"):
        if pip_cmd[0] == "uv":
            run(["uv", "run", "pre-commit", "install"])
            run(["uv", "run", "pre-commit", "run", "--all-files"], check=False)
        else:
            py_exe = sys.executable
            if os.name == "nt":
                py_exe = os.path.join(env, "Scripts", "python.exe")
            else:
                py_exe = os.path.join(env, "bin", "python")
            run([py_exe, "-m", "pre_commit", "install"])
            run([py_exe, "-m", "pre_commit", "run", "--all-files"], check=False)

    print("\n[newpy] Done. Activate your env:")
    if os.name == "nt":
        print(r"  .\.venv\Scripts\activate")
    else:
        print(r"  source .venv/bin/activate")
    print("Then run tests: pytest")


if __name__ == "__main__":
    main()
