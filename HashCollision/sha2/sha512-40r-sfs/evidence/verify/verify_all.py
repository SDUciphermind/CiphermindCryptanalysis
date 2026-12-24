#!/usr/bin/env python3
"""Standalone evidence verification entrypoint for 40-step SHA-512 SFS and FS collisions."""
import os
import subprocess
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    target = os.path.join(root, "verify_r40_independent.py")
    if not os.path.isfile(target):
        print(f"Missing verifier script: {target}", file=sys.stderr)
        return 1
    proc = subprocess.run([sys.executable, "-I", "-B", target], cwd=root)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
