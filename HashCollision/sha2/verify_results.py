#!/usr/bin/env python3
"""
Verification entrypoint for all archived SHA-2 results.
Python 3.8+, standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run_package(subdir: str, abstract_name: str) -> bool:
    pkg_dir = HERE / subdir
    print(f"--- {subdir} ---")
    proc = subprocess.run(
        [
            sys.executable,
            "-B",
            "verification/verify_collisions.py",
            "--markdown",
            abstract_name,
        ],
        cwd=pkg_dir,
    )
    return proc.returncode == 0


def run_standalone(subdir: str) -> bool:
    print(f"--- {subdir} ---", flush=True)
    proc = subprocess.run(
        [sys.executable, "-B", "verification/verify_collisions.py"],
        cwd=HERE / subdir,
    )
    return proc.returncode == 0


def main() -> int:
    checks = [
        run_package("sha256-43r-sfs", "abstract_43r_sha256_sfs_practical_collision.md"),
        run_package("sha512-40r-sfs", "abstract_40r_sha512_sfs_practical_collision.md"),
        run_standalone("sha512-44r-sfs"),
        run_standalone("sha512-45r-sfs"),
    ]
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
