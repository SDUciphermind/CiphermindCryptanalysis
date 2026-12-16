#!/usr/bin/env python3
"""
Verification entrypoint for all archived RIPEMD results.
Python 3.8+, standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


CASES = [
    (
        "Full-round (64-step) RIPEMD-128 SFS practical collision, plus the 60-step pair (ripemd128-64s-sfs)",
        "ripemd128-64s-sfs",
        [
            [
                "verification/verify_collisions.py",
                "--markdown",
                "abstract_64step_ripemd128_sfs_practical_collision.md",
            ]
        ],
    ),
    (
        "Full 64-step RIPEMD-128 with the standard IV (reference vectors and reported bounds only)",
        "ripemd128-64s-std-iv",
        [["verify/verify_all.py"]],
    ),
    (
        "58-step RIPEMD-160 practical free-start collision",
        "ripemd160-58s-fs",
        [["verification/verify_58step_collision.py"]],
    ),
]


def main() -> int:
    status = 0
    for label, case, commands in CASES:
        print(f"--- {label} ---", flush=True)
        for args in commands:
            proc = subprocess.run([sys.executable, "-B", *args], cwd=HERE / case)
            if proc.returncode != 0:
                status = 1
    return status


if __name__ == "__main__":
    raise SystemExit(main())
