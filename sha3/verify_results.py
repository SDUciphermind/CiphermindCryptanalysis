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


def main() -> int:
    case_dir = HERE / "sha3-384-4r"
    print("--- 4-round SHA3-384 practical collision (sha3-384-4r) ---")
    proc = subprocess.run(
        [sys.executable, "-B", "verification/verify_collisions.py"],
        cwd=case_dir,
    )
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
