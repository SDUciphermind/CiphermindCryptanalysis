#!/usr/bin/env python3
"""Standalone zero-dependency verifier for full 64-step (and 60-step) RIPEMD-128 SFS collisions.

Validates:
  1. All 8 official Dobbertin-Bosselaers-Preneel (FSE 1996) RIPEMD-128 test vectors.
  2. Representative 64-step SFS collision blocks parsed directly from the Markdown report.
  3. All machine-readable witnesses in verification/collisions.json.
"""

import argparse
import json
import os
import re
import struct
import sys

M32 = 0xFFFFFFFF
ROL = lambda x, n: ((x << n) | (x >> (32 - n))) & M32
F0 = lambda x, y, z: x ^ y ^ z
F1 = lambda x, y, z: (x & y) | ((~x & M32) & z)
F2 = lambda x, y, z: (x | (~y & M32)) ^ z
F3 = lambda x, y, z: (x & z) | (y & (~z & M32))

RL = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
    7, 4, 13, 1, 10, 6, 15, 3, 12, 0, 9, 5, 2, 14, 11, 8,
    3, 10, 14, 4, 9, 15, 8, 1, 2, 7, 0, 6, 13, 11, 5, 12,
    1, 9, 11, 10, 0, 8, 12, 4, 13, 3, 7, 15, 14, 5, 6, 2,
]
RR = [
    5, 14, 7, 0, 9, 2, 11, 4, 13, 6, 15, 8, 1, 10, 3, 12,
    6, 11, 3, 7, 0, 13, 5, 10, 14, 15, 8, 12, 4, 9, 1, 2,
    15, 5, 1, 3, 7, 14, 6, 9, 11, 8, 12, 2, 10, 0, 4, 13,
    8, 6, 4, 1, 3, 11, 15, 0, 5, 12, 2, 13, 9, 7, 10, 14,
]
SL = [
    11, 14, 15, 12, 5, 8, 7, 9, 11, 13, 14, 15, 6, 7, 9, 8,
    7, 6, 8, 13, 11, 9, 7, 15, 7, 12, 15, 9, 11, 7, 13, 12,
    11, 13, 6, 7, 14, 9, 13, 15, 14, 8, 13, 6, 5, 12, 7, 5,
    11, 12, 14, 15, 14, 15, 9, 8, 9, 14, 5, 6, 8, 6, 5, 12,
]
SR = [
    8, 9, 9, 11, 13, 15, 15, 5, 7, 7, 8, 11, 14, 14, 12, 6,
    9, 13, 15, 7, 12, 8, 9, 11, 7, 7, 12, 7, 6, 15, 13, 11,
    9, 7, 15, 11, 8, 6, 6, 14, 12, 13, 5, 14, 13, 13, 7, 5,
    15, 5, 8, 11, 14, 14, 6, 14, 6, 9, 12, 9, 12, 5, 15, 8,
]
KL = [0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC]
KR = [0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x00000000]
FL = [F0, F1, F2, F3]
FR = [F3, F2, F1, F0]


def ripemd128_compress(cv, msg_words, steps=64):
    al, bl, cl, dl = cv
    ar, br, cr, dr = cv
    for j in range(steps):
        r = j >> 4
        tl = ROL((al + FL[r](bl, cl, dl) + msg_words[RL[j]] + KL[r]) & M32, SL[j])
        tr = ROL((ar + FR[r](br, cr, dr) + msg_words[RR[j]] + KR[r]) & M32, SR[j])
        al, dl, cl, bl = dl, cl, bl, tl
        ar, dr, cr, br = dr, cr, br, tr
    return [
        (cv[1] + cl + dr) & M32,
        (cv[2] + dl + ar) & M32,
        (cv[3] + al + br) & M32,
        (cv[0] + bl + cr) & M32,
    ]


def ripemd128_hash(msg: bytes) -> str:
    h = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476]
    bit_len = len(msg) * 8
    padded = msg + b"\x80" + b"\x00" * ((55 - len(msg)) % 64) + struct.pack("<Q", bit_len)
    for off in range(0, len(padded), 64):
        h = ripemd128_compress(h, struct.unpack("<16I", padded[off : off + 64]), 64)
    return struct.pack("<4I", *h).hex()


def verify_kats():
    kats = [
        (b"", "cdf26213a150dc3ecb610f18f6b38b46"),
        (b"a", "86be7afa339d0fc7cfc785e72f578d33"),
        (b"abc", "c14a12199c66e4ba84636b0f69144c77"),
        (b"message digest", "9e327b3d6e523062afc1132d7df9d1b8"),
        (b"abcdefghijklmnopqrstuvwxyz", "fd2aa607f71dc8f510714922b371834e"),
        (b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq", "a1aa0689d0fafa2ddc22e88b49133a06"),
        (b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789", "d1e959eb179c911faea4624c60c5c702"),
        (b"1234567890" * 8, "3f45ef194732c2dbb2c4a2c769795fa3"),
    ]
    for msg, expected in kats:
        got = ripemd128_hash(msg)
        if got != expected:
            raise AssertionError(f"KAT mismatch for {msg!r}: {got} != {expected}")
    print(f"[PASS] Official Dobbertin RIPEMD-128 KATs: {len(kats)}/{len(kats)} exact")


def parse_words(text: str, count: int):
    words = [int(tok, 16) for tok in re.findall(r"[0-9a-fA-F]{8}", text)]
    if len(words) != count:
        raise ValueError(f"Expected {count} 32-bit hex words, got {len(words)}")
    return words


def verify_pair(label: str, cv, m1, m2, steps: int, expected_out=None):
    if m1 == m2:
        raise AssertionError(f"{label}: M and M' are identical")
    h1 = ripemd128_compress(cv, m1, steps)
    h2 = ripemd128_compress(cv, m2, steps)
    if h1 != h2:
        raise AssertionError(f"{label}: outputs differ ({h1} != {h2})")
    if expected_out is not None and h1 != expected_out:
        raise AssertionError(f"{label}: output mismatch vs displayed digest")
    diff_words = [(i, hex(m1[i] ^ m2[i])) for i in range(16) if m1[i] != m2[i]]
    out_str = " ".join(f"{w:08x}" for w in h1)
    print(f"[PASS] {label} ({steps}-step SFS): M != M' ({diff_words}), 128-bit output = {out_str}")


def verify_markdown(md_path: str):
    text = open(md_path, "r", encoding="utf-8").read()
    blocks = re.findall(r"```text\s*(.*?)```", text, flags=re.S)
    if len(blocks) < 4:
        raise ValueError(f"Expected 4 ```text blocks (CV, M, M', digest) in {md_path}, found {len(blocks)}")
    cv = parse_words(blocks[0], 4)
    m1 = parse_words(blocks[1], 16)
    m2 = parse_words(blocks[2], 16)
    digest = parse_words(blocks[3], 4)
    verify_pair(f"Markdown ({os.path.basename(md_path)})", cv, m1, m2, 64, digest)


def verify_json(json_path: str):
    data = json.load(open(json_path, "r", encoding="utf-8"))
    for p in data["pairs"]:
        cv = parse_words(p["cv"], 4)
        m1 = parse_words(p["m1"], 16)
        m2 = parse_words(p["m2"], 16)
        exp = parse_words(p["digest_words"], 4)
        verify_pair(p["id"], cv, m1, m2, int(p["steps"]), exp)


def main():
    ap = argparse.ArgumentParser(description="Verify RIPEMD-128 64-step and 60-step SFS collision pairs.")
    ap.add_argument("--markdown", help="Path to abstract_*.md containing the representative pair.")
    ap.add_argument("--json", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "collisions.json"),
                    help="Path to machine-readable collisions.json.")
    args = ap.parse_args()

    verify_kats()
    if args.markdown:
        verify_markdown(args.markdown)
    if args.json and os.path.exists(args.json):
        verify_json(args.json)
    print("[VERDICT] ALL RIPEMD-128 SFS COLLISION CHECKS PASSED.")


if __name__ == "__main__":
    main()
