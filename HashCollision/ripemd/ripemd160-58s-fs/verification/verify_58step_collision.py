#!/usr/bin/env python3
"""Standalone verifier for the 58-step RIPEMD-160 free-start collision.

Implements the standard ISO/IEC 10118-3 RIPEMD-160 compression function
truncated to r = 58 steps (starting from step 1, 0-indexed j = 0..57) with
standard 5-word modular feed-forward, using only the Python standard library.
"""

from __future__ import annotations

import json
import pathlib
import struct
import sys

MASK32 = 0xFFFFFFFF

K_L = (0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xA953FD4E)
K_R = (0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x7A6D76E9, 0x00000000)

R_L = (
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
    7, 4, 13, 1, 10, 6, 15, 3, 12, 0, 9, 5, 2, 14, 11, 8,
    3, 10, 14, 4, 9, 15, 8, 1, 2, 7, 0, 6, 13, 11, 5, 12,
    1, 9, 11, 10, 0, 8, 12, 4, 13, 3, 7, 15, 14, 5, 6, 2,
    4, 0, 5, 9, 7, 12, 2, 10, 14, 1, 3, 8, 11, 6, 15, 13,
)

R_R = (
    5, 14, 7, 0, 9, 2, 11, 4, 13, 6, 15, 8, 1, 10, 3, 12,
    6, 11, 3, 7, 0, 13, 5, 10, 14, 15, 8, 12, 4, 9, 1, 2,
    15, 5, 1, 3, 7, 14, 6, 9, 11, 8, 12, 2, 10, 0, 4, 13,
    8, 6, 4, 1, 3, 11, 15, 0, 5, 12, 2, 13, 9, 7, 10, 14,
    12, 15, 10, 4, 1, 5, 8, 7, 6, 2, 13, 14, 0, 3, 9, 11,
)

S_L = (
    11, 14, 15, 12, 5, 8, 7, 9, 11, 13, 14, 15, 6, 7, 9, 8,
    7, 6, 8, 13, 11, 9, 7, 15, 7, 12, 15, 9, 11, 7, 13, 12,
    11, 13, 6, 7, 14, 9, 13, 15, 14, 8, 13, 6, 5, 12, 7, 5,
    11, 12, 14, 15, 14, 15, 9, 8, 9, 14, 5, 6, 8, 6, 5, 12,
    9, 15, 5, 11, 6, 8, 13, 12, 5, 12, 13, 14, 11, 8, 5, 6,
)

S_R = (
    8, 9, 9, 11, 13, 15, 15, 5, 7, 7, 8, 11, 14, 14, 12, 6,
    9, 13, 15, 7, 12, 8, 9, 11, 7, 7, 12, 7, 6, 15, 13, 11,
    9, 7, 15, 11, 8, 6, 6, 14, 12, 13, 5, 14, 13, 13, 7, 5,
    15, 5, 8, 11, 14, 14, 6, 14, 6, 9, 12, 9, 12, 5, 15, 8,
    8, 5, 12, 9, 12, 5, 14, 6, 8, 13, 6, 5, 15, 13, 11, 11,
)


def rotl32(x: int, n: int) -> int:
    x &= MASK32
    return ((x << n) | (x >> (32 - n))) & MASK32


def f_bool(rnd: int, x: int, y: int, z: int) -> int:
    if rnd == 0:
        return (x ^ y ^ z) & MASK32
    if rnd == 1:
        return ((x & y) | ((~x & MASK32) & z)) & MASK32
    if rnd == 2:
        return ((x | (~y & MASK32)) ^ z) & MASK32
    if rnd == 3:
        return ((x & z) | (y & (~z & MASK32))) & MASK32
    return (x ^ (y | (~z & MASK32))) & MASK32


def compress_ripemd160(cv: list[int], msg: list[int], steps: int = 58) -> list[int]:
    al, bl, cl, dl, el = [w & MASK32 for w in cv]
    ar, br, cr, dr, er = [w & MASK32 for w in cv]
    for j in range(steps):
        rnd = j >> 4
        tl = (rotl32(al + f_bool(rnd, bl, cl, dl) + msg[R_L[j]] + K_L[rnd], S_L[j]) + el) & MASK32
        al, el, dl, cl, bl = el, dl, rotl32(cl, 10), bl, tl

        tr = (rotl32(ar + f_bool(4 - rnd, br, cr, dr) + msg[R_R[j]] + K_R[rnd], S_R[j]) + er) & MASK32
        ar, er, dr, cr, br = er, dr, rotl32(cr, 10), br, tr

    return [
        (cv[1] + cl + dr) & MASK32,
        (cv[2] + dl + er) & MASK32,
        (cv[3] + el + ar) & MASK32,
        (cv[4] + al + br) & MASK32,
        (cv[0] + bl + cr) & MASK32,
    ]


def words_to_le_hex(words: list[int]) -> str:
    return b"".join(struct.pack("<I", w & MASK32) for w in words).hex()


def main() -> int:
    wit_path = pathlib.Path(__file__).resolve().parent / "witness_58step_fs.json"
    if len(sys.argv) > 1:
        wit_path = pathlib.Path(sys.argv[1])

    data = json.loads(wit_path.read_text(encoding="utf-8"))
    steps = int(data["steps"])
    cv1 = [int(x, 16) for x in data["cv1"]]
    cv2 = [int(x, 16) for x in data["cv2"]]
    m1 = [int(x, 16) for x in data["M1"]]
    m2 = [int(x, 16) for x in data["M2"]]

    assert steps == 58, f"Expected 58 steps, got {steps}"
    assert cv1 != cv2, "Expected distinct chaining values (CV1 != CV2)"
    assert m1 != m2, "Expected distinct message blocks (M1 != M2)"

    h1 = compress_ripemd160(cv1, m1, steps)
    h2 = compress_ripemd160(cv2, m2, steps)
    assert h1 == h2, f"Output mismatch: {h1} != {h2}"

    le_hex = words_to_le_hex(h1)
    if "output_le_digest_hex" in data:
        assert le_hex == data["output_le_digest_hex"].lower(), "LE digest mismatch"

    dcv = [(b - a) & MASK32 for a, b in zip(cv1, cv2)]
    dm = [(b - a) & MASK32 for a, b in zip(m1, m2)]
    active_m = [i for i, v in enumerate(dm) if v != 0]

    print(f"PASS: Verified {steps}-step RIPEMD-160 free-start collision ({wit_path.name})")
    print(f"  dCV (mod 2^32) : {' '.join(f'{x:08x}' for x in dcv)}")
    print(f"  Active dM words: {active_m} (dm[13] = +0x{dm[13]:08x})")
    print(f"  H (uint32)     : {' '.join(f'{x:08x}' for x in h1)}")
    print(f"  H (LE 20 bytes): {le_hex}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
