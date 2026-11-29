#!/usr/bin/env python3
"""
Verification entrypoint for all archived ASCON results.
Python 3.8+, standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    ok_all = True

    sfs_dir = HERE / "5r-ascon-hash256-sfs"
    print("--- 5-round Ascon-Hash256 SFS practical collisions (5r-ascon-hash256-sfs) ---")
    p1 = subprocess.run(
        [
            sys.executable,
            "-B",
            "verification/verify_collisions.py",
            "--markdown",
            "abstract_5r_ascon_hash256_sfs_practical_collision.md",
            "--negative-controls",
        ],
        cwd=sfs_dir,
    )
    if p1.returncode != 0:
        ok_all = False

    fs_dir = HERE / "5r-ascon-hash256-fs"
    print("\n--- 5-round Ascon-Hash256 FS practical collisions (5r-ascon-hash256-fs) ---")
    p2 = subprocess.run(
        [sys.executable, "-B", "verification/verify_collisions.py"],
        cwd=fs_dir,
    )
    if p2.returncode != 0:
        ok_all = False

    sfs6_dir = HERE / "6r-ascon-hash256-sfs"
    print("\n--- 6-round Ascon-Hash256 SFS practical collisions (6r-ascon-hash256-sfs) ---")
    p3 = subprocess.run(
        [sys.executable, "-B", "verification/verify_collisions.py"],
        cwd=sfs6_dir,
    )
    if p3.returncode != 0:
        ok_all = False

    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
