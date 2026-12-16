#!/usr/bin/env python3
"""
Verification entrypoint for all archived SHA-3 results.
Python 3.8+, standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


CASES = [
    (
        "4-round SHA3-384 practical collision (sha3-384-4r)",
        "sha3-384-4r",
        [["verification/verify_collisions.py"]],
    ),
    (
        "6-round SHAKE128 theoretical collision attack: early-abort survivor pair (shake128-6r)",
        "shake128-6r",
        [
            ["verification/verify_survivor_pair.py", "--markdown", "abstract_6r_shake128_d256_collision_cost.md"],
            ["verification/verify_survivor_pair.py", "--selftest"],
        ],
    ),
    (
        "6-round SHA3-224 single-block collision attack: representative witness (sha3-224-6r)",
        "sha3-224-6r",
        [["verify/verify_witness.py"]],
    ),
]


def main() -> int:
    status = 0
    for label, case, commands in CASES:
        print(f"--- {label} ---")
        for args in commands:
            proc = subprocess.run([sys.executable, "-B", *args], cwd=HERE / case)
            if proc.returncode != 0:
                status = 1
    return status


if __name__ == "__main__":
    raise SystemExit(main())
