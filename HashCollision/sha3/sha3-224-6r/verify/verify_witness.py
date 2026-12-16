#!/usr/bin/env python3
"""
Standalone Zero-Dependency Verifier for the Representative 143-Byte Single-Block
Zero-IV 6-Round FIPS-202 SHA3-224 Internal-Differential Witness.

Dependencies: Python 3.8+ standard library only (`argparse`, `hashlib`, `json`, `pathlib`, `re`).
Verifies:
  1. Standard 24-round Keccak-f[1600] implementation matches Python `hashlib.sha3_224`.
  2. Representative 143-byte message uses standard FIPS 202 padding (`0x86` at byte 143)
     and standard all-zero capacity IV (`0^448` across lanes 18..24).
  3. Exact 6-round 224-bit SHA3-224 digest matches the displayed hexadecimal digest.
  4. Exact Period-32 internal differences Delta_32(A_r) = A_{r,lo} ^ A_{r,hi} match
     alpha_0, alpha_1, alpha_2, alpha_3, and alpha_4 across rounds 0..4.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import List, Sequence, Tuple

MASK64 = (1 << 64) - 1

RC24 = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)

RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)

PI = tuple(y + 5 * ((2 * x + 3 * y) % 5) for y in range(5) for x in range(5))


def rotl64(val: int, shift: int) -> int:
    s = shift & 63
    return ((val << s) | (val >> (64 - s))) & MASK64 if s else (val & MASK64)


def keccak_f1600_trace(state: Sequence[int], rounds: int) -> List[List[int]]:
    st = [x & MASK64 for x in state]
    trace = [list(st)]
    for r in range(rounds):
        c = [st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20] for x in range(5)]
        d = [c[(x - 1) % 5] ^ rotl64(c[(x + 1) % 5], 1) for x in range(5)]
        b = [0] * 25
        for idx in range(25):
            b[PI[idx]] = rotl64(st[idx] ^ d[idx % 5], RHO[idx])
        nxt = [0] * 25
        for y in range(5):
            row = 5 * y
            for x in range(5):
                nxt[row + x] = b[row + x] ^ ((~b[row + (x + 1) % 5] & MASK64) & b[row + (x + 2) % 5])
        nxt[0] ^= RC24[r]
        st = nxt
        trace.append(list(st))
    return trace


def sha3_224_single_block(msg: bytes, rounds: int = 6) -> Tuple[bytes, List[List[int]]]:
    if len(msg) > 143:
        raise ValueError(f"Single-block SHA3-224 requires len(msg) <= 143, got {len(msg)}")
    buf = bytearray(msg)
    buf.append(0x06)
    while len(buf) < 144:
        buf.append(0x00)
    buf[143] ^= 0x80
    raw = bytes(buf) + b"\x00" * 56
    st0 = [int.from_bytes(raw[8 * i : 8 * i + 8], "little") for i in range(25)]
    trace = keccak_f1600_trace(st0, rounds=rounds)
    fin = trace[-1]
    digest = (
        fin[0].to_bytes(8, "little")
        + fin[1].to_bytes(8, "little")
        + fin[2].to_bytes(8, "little")
        + (fin[3] & 0xFFFFFFFF).to_bytes(4, "little")
    )
    return digest, trace


def extract_from_markdown(md_path: Path) -> Tuple[str, str]:
    text = md_path.read_text(encoding="utf-8")
    blocks = re.findall(r"```text\s*(.*?)\s*```", text, flags=re.DOTALL)
    if len(blocks) < 2:
        raise ValueError(f"Expected at least 2 ```text``` blocks in {md_path}, found {len(blocks)}")
    msg_hex = re.sub(r"\s+", "", blocks[0])
    dig_hex = re.sub(r"\s+", "", blocks[1])
    return msg_hex.lower(), dig_hex.lower()


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Verify representative 6-round SHA3-224 witness.")
    parser.add_argument(
        "--json",
        type=Path,
        default=here.parent / "data" / "representative_witness.json",
        help="Path to machine-readable witness JSON.",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=here.parent / "abstract_sha3_224_6r_full_collision.md",
        help="Path to main Markdown abstract document.",
    )
    args = parser.parse_args()

    # 1. Self-test 24-round implementation against Python stdlib hashlib.sha3_224
    for test_len in (0, 3, 56, 143):
        sample = bytes((i * 37 + 11) & 0xFF for i in range(test_len))
        d24, _ = sha3_224_single_block(sample, rounds=24)
        assert d24 == hashlib.sha3_224(sample).digest(), f"24-round FIPS 202 KAT failed at length {test_len}"

    data = json.loads(args.json.read_text(encoding="utf-8"))
    msg_hex = data["msg_143B_hex"].lower()
    exp_dig_hex = data["digest_6r_hex"].lower()

    if args.markdown.exists():
        md_msg_hex, md_dig_hex = extract_from_markdown(args.markdown)
        assert md_msg_hex == msg_hex, "Markdown message block differs from representative_witness.json"
        assert md_dig_hex == exp_dig_hex, "Markdown digest block differs from representative_witness.json"

    msg_bytes = bytes.fromhex(msg_hex)
    assert len(msg_bytes) == 143, f"Expected 143-byte single-block message, got {len(msg_bytes)} bytes"

    dig6, trace = sha3_224_single_block(msg_bytes, rounds=6)
    assert all(trace[0][c] == 0 for c in range(18, 25)), "Capacity lanes 18..24 must be zero (IV = 0^448)"
    assert ((trace[0][17] >> 56) & 0xFF) == 0x86, "Byte 143 after FIPS 202 padding must equal 0x86"
    assert dig6.hex() == exp_dig_hex, f"6-round digest mismatch: got {dig6.hex()}, expected {exp_dig_hex}"

    # Verify Period-32 internal differences across rounds 0..4
    for r in range(5):
        got_a = [f"{((x & 0xFFFFFFFF) ^ ((x >> 32) & 0xFFFFFFFF)):08x}" for x in trace[r]]
        exp_a = [s.lower() for s in data["characteristic_alphas_32_hex"][f"a{r}"]]
        assert got_a == exp_a, f"Period-32 internal difference mismatch at round {r}"

    print("OK: 24-round FIPS-202 KATs passed (4/4).")
    print("OK: 143-byte single-block message verified (IV = 0^448, padding byte 143 = 0x86).")
    print(f"OK: 6-round SHA3-224 224-bit digest verified: {dig6.hex()}")
    print("OK: Exact Period-32 internal differences verified across rounds 0..4 (a0 -> a1 -> a2 -> a3 -> a4).")


if __name__ == "__main__":
    main()
