#!/usr/bin/env python3
"""Check both full-output 44-round SHA-512 semi-free-start collision pairs.

Python 3.8+; standard library only. This file and collisions.json are standalone.
"""

from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

MASK64 = (1 << 64) - 1
K = tuple(int(x, 16) for x in """
428a2f98d728ae22 7137449123ef65cd b5c0fbcfec4d3b2f e9b5dba58189dbbc
3956c25bf348b538 59f111f1b605d019 923f82a4af194f9b ab1c5ed5da6d8118
d807aa98a3030242 12835b0145706fbe 243185be4ee4b28c 550c7dc3d5ffb4e2
72be5d74f27b896f 80deb1fe3b1696b1 9bdc06a725c71235 c19bf174cf692694
e49b69c19ef14ad2 efbe4786384f25e3 0fc19dc68b8cd5b5 240ca1cc77ac9c65
2de92c6f592b0275 4a7484aa6ea6e483 5cb0a9dcbd41fbd4 76f988da831153b5
983e5152ee66dfab a831c66d2db43210 b00327c898fb213f bf597fc7beef0ee4
c6e00bf33da88fc2 d5a79147930aa725 06ca6351e003826f 142929670a0e6e70
27b70a8546d22ffc 2e1b21385c26c926 4d2c6dfc5ac42aed 53380d139d95b3df
650a73548baf63de 766a0abb3c77b2a8 81c2c92e47edaee6 92722c851482353b
a2bfe8a14cf10364 a81a664bbc423001 c24b8b70d0f89791 c76c51a30654be30
d192e819d6ef5218 d69906245565a910 f40e35855771202a 106aa07032bbd1b8
19a4c116b8d2d0c8 1e376c085141ab53 2748774cdf8eeb99 34b0bcb5e19b48a8
391c0cb3c5c95a63 4ed8aa4ae3418acb 5b9cca4f7763e373 682e6ff3d6b2b8a3
748f82ee5defb2fc 78a5636f43172f60 84c87814a1f0ab72 8cc702081a6439ec
90befffa23631e28 a4506cebde82bde9 bef9a3f7b2c67915 c67178f2e372532b
ca273eceea26619c d186b8c721c0c207 eada7dd6cde0eb1e f57d4f7fee6ed178
06f067aa72176fba 0a637dc5a2c898a6 113f9804bef90dae 1b710b35131c471b
28db77f523047d84 32caab7b40c72493 3c9ebe0a15c9bebc 431d67c49c100d4c
4cc5d4becb3e42b6 597f299cfc657e2a 5fcb6fab3ad6faec 6c44198c4a475817
""".split())
STANDARD_IV = bytes.fromhex(
    "6a09e667f3bcc908bb67ae8584caa73b3c6ef372fe94f82ba54ff53a5f1d36f1"
    "510e527fade682d19b05688c2b3e6c1f1f83d9abfb41bd6b5be0cd19137e2179"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def rotr(value: int, bits: int) -> int:
    return ((value >> bits) | (value << (64 - bits))) & MASK64


def compress(cv: bytes, block: bytes, rounds: int) -> bytes:
    require(len(cv) == 64 and len(block) == 128, "Invalid CV or block length")
    require(1 <= rounds <= len(K), "Invalid round count")
    words = list(struct.unpack(">16Q", block))
    for i in range(16, rounds):
        x, y = words[i - 15], words[i - 2]
        s0 = rotr(x, 1) ^ rotr(x, 8) ^ (x >> 7)
        s1 = rotr(y, 19) ^ rotr(y, 61) ^ (y >> 6)
        words.append((words[i - 16] + s0 + words[i - 7] + s1) & MASK64)

    initial = struct.unpack(">8Q", cv)
    a, b, c, d, e, f, g, h = initial
    for i in range(rounds):
        big0 = rotr(a, 28) ^ rotr(a, 34) ^ rotr(a, 39)
        big1 = rotr(e, 14) ^ rotr(e, 18) ^ rotr(e, 41)
        ch = (e & f) ^ ((~e) & g)
        maj = (a & b) ^ (a & c) ^ (b & c)
        t1 = (h + big1 + ch + K[i] + words[i]) & MASK64
        t2 = (big0 + maj) & MASK64
        a, b, c, d, e, f, g, h = (
            (t1 + t2) & MASK64, a, b, c, (d + t1) & MASK64, e, f, g
        )
    return struct.pack(">8Q", *((x + y) & MASK64 for x, y in zip(initial, (a, b, c, d, e, f, g, h))))


def parse_hex(record: dict, key: str, size: int) -> bytes:
    value = bytes.fromhex(record[key])
    require(len(value) == size, f"{key} must be {size} bytes")
    return value


def main() -> None:
    abc = b"abc"
    padded = abc + b"\x80" + bytes(128 - len(abc) - 1 - 16) + (len(abc) * 8).to_bytes(16, "big")
    require(compress(STANDARD_IV, padded, 80).hex() == hashlib.sha512(abc).hexdigest(),
            "Standard 80-round SHA-512 self-test failed")
    print("PASS standard 80-round SHA-512 self-test")

    data = json.loads(Path(__file__).with_name("collisions.json").read_text(encoding="utf-8"))
    require(data["rounds"] == 44 and data["model"] == "semi-free-start", "Unexpected attack model")
    require(len(data["pairs"]) == 2, "Expected two collision pairs")
    for index, pair in enumerate(data["pairs"], start=1):
        cv = parse_hex(pair, "cv_hex", 64)
        m0 = parse_hex(pair, "m0_hex", 128)
        m1 = parse_hex(pair, "m1_hex", 128)
        claimed = parse_hex(pair, "output_hex", 64)
        require(m0 != m1, f"Pair {index}: messages are identical")
        out0, out1 = compress(cv, m0, 44), compress(cv, m1, 44)
        require(out0 == out1 == claimed, f"Pair {index}: 44-round full-output collision failed")
        print(f"PASS pair {index}: distinct messages, shared CV, matching full 512-bit 44-round output")


if __name__ == "__main__":
    main()
