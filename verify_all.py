#!/usr/bin/env python3
"""
Unified verification entrypoint for CiphermindCryptanalysis.

Runs the archived collision verifiers and checks local repository
paths referenced in docs/results-data.js.
Python 3.8+, standard library only.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run_step(label: str, cmd: list[str]) -> bool:
    print(f"\n==> {label}")
    proc = subprocess.run(cmd, cwd=ROOT)
    ok = proc.returncode == 0
    print(f"    [{'PASS' if ok else 'FAIL'}] {label}")
    return ok


def check_website_paths() -> bool:
    print("\n==> Checking local paths in docs/results-data.js")
    data_file = ROOT / "docs" / "results-data.js"
    if not data_file.is_file():
        print("    [FAIL] docs/results-data.js not found")
        return False

    text = data_file.read_text(encoding="utf-8")
    pattern = re.compile(
        r'\b(?:dir|reportPath|routePath|verifyPath|path)\s*:\s*"([^"]+)"'
    )
    paths = pattern.findall(text)
    # Download links are relative to the GitHub Pages root.
    paths.extend("docs/" + path for path in re.findall(r'\b(?:pdfPath|downloadPath)\s*:\s*"([^"]+)"', text))
    missing = [rel for rel in paths if not rel.startswith(("http://", "https://")) and not (ROOT / rel).exists()]

    if missing:
        for item in missing:
            print(f"    [MISSING] {item}")
        print("    [FAIL] Some paths referenced in docs/results-data.js do not exist")
        return False

    print(f"    Checked {len(paths)} local repository path(s): all exist.")
    print("    [PASS] Website path consistency check")
    return True


def verify_package(directory: str) -> bool:
    root = ROOT / directory
    abstracts = list(root.glob("abstract_*.md"))
    if len(abstracts) != 1:
        print(f"    [FAIL] Expected one abstract in {directory}")
        return False
    return run_step(directory, [
        sys.executable, "-B", str(root / "verification" / "verify_collisions.py"),
        "--markdown", str(abstracts[0]),
    ])


def main() -> int:
    checks = [
        verify_package("HashCollision/aes-192-dm"),
        run_step("SHA-2 collision verifiers", [sys.executable, "-B", "HashCollision/sha2/verify_results.py"]),
        run_step("SHA-3 collision verifier", [sys.executable, "-B", "HashCollision/sha3/verify_results.py"]),
        run_step("ASCON collision verifiers", [sys.executable, "-B", "HashCollision/ascon/verify_results.py"]),
        run_step("RIPEMD collision verifier", [sys.executable, "-B", "HashCollision/ripemd/verify_results.py"]),
        verify_package("HashCollision/monolith/monolith64-3r-comp"),
        verify_package("HashCollision/monolith/monolith64-3r-sponge-sfs"),
        verify_package("HashCollision/tip4/tip4-3r-official-modes"),
        check_website_paths(),
    ]

    print("\n" + "=" * 54)
    if all(checks):
        print("ALL CHECKS PASSED")
        return 0
    print("SOME CHECKS FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
