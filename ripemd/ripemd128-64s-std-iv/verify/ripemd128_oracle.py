#!/usr/bin/env python3
"""
Independent From-Scratch Zero-Import RIPEMD-128 Oracle for Phase-7 Hostile Audit.
Implements full 64-step RIPEMD-128 and r-step reduced compress_r (r in 1..64)
strictly per Dobbertin, Bosselaers, Preneel (FSE 1996).
ZERO imports from any explorer or engineer codebase.
"""
import struct
from typing import List, Tuple

MASK32 = 0xFFFFFFFF

IV = (0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476)

# Message word selection schedules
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

# Left-rotate shift amounts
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

KL = (0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC)
KR = (0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x00000000)


def rol32(x: int, s: int) -> int:
    x &= MASK32
    return ((x << s) | (x >> (32 - s))) & MASK32


def f_func(j: int, x: int, y: int, z: int) -> int:
    if j < 16:
        return x ^ y ^ z
    elif j < 32:
        return (x & y) | ((~x & MASK32) & z)
    elif j < 48:
        return (x | (~y & MASK32)) ^ z
    else:
        return (x & z) | (y & (~z & MASK32))


def compress_r(cv: Tuple[int, int, int, int], M: List[int], r: int = 64, return_trace: bool = False):
    """r-step RIPEMD-128 compression function (standard cyclic feedforward)."""
    al, bl, cl, dl = cv[0] & MASK32, cv[1] & MASK32, cv[2] & MASK32, cv[3] & MASK32
    ar, br, cr, dr = al, bl, cl, dl
    if return_trace:
        L = [al, dl, cl, bl]
        R = [ar, dr, cr, br]

    for j in range(r):
        rnd = j // 16
        # Left branch
        tl = (al + f_func(j, bl, cl, dl) + (M[RL[j]] & MASK32) + KL[rnd]) & MASK32
        tl = rol32(tl, SL[j])
        al, dl, cl, bl = dl, cl, bl, tl
        # Right branch
        tr = (ar + f_func(63 - j, br, cr, dr) + (M[RR[j]] & MASK32) + KR[rnd]) & MASK32
        tr = rol32(tr, SR[j])
        ar, dr, cr, br = dr, cr, br, tr
        if return_trace:
            L.append(tl)
            R.append(tr)

    # Standard RIPEMD-128 cyclic feedforward:
    # h0' = h1 + cl + dr
    # h1' = h2 + dl + ar
    # h2' = h3 + al + br
    # h3' = h0 + bl + cr
    h0 = (cv[1] + cl + dr) & MASK32
    h1 = (cv[2] + dl + ar) & MASK32
    h2 = (cv[3] + al + br) & MASK32
    h3 = (cv[0] + bl + cr) & MASK32
    out = (h0, h1, h2, h3)
    if return_trace:
        return out, L, R
    return out


def compress_r_branches(cv: Tuple[int, int, int, int], M: List[int], r: int = 64):
    """Return ((al,bl,cl,dl), (ar,br,cr,dr), cv_out) for diagnostic / witness checks."""
    al, bl, cl, dl = cv[0] & MASK32, cv[1] & MASK32, cv[2] & MASK32, cv[3] & MASK32
    ar, br, cr, dr = al, bl, cl, dl
    for j in range(r):
        rnd = j // 16
        tl = rol32((al + f_func(j, bl, cl, dl) + (M[RL[j]] & MASK32) + KL[rnd]) & MASK32, SL[j])
        al, dl, cl, bl = dl, cl, bl, tl
        tr = rol32((ar + f_func(63 - j, br, cr, dr) + (M[RR[j]] & MASK32) + KR[rnd]) & MASK32, SR[j])
        ar, dr, cr, br = dr, cr, br, tr
    h0 = (cv[1] + cl + dr) & MASK32
    h1 = (cv[2] + dl + ar) & MASK32
    h2 = (cv[3] + al + br) & MASK32
    h3 = (cv[0] + bl + cr) & MASK32
    return (al, bl, cl, dl), (ar, br, cr, dr), (h0, h1, h2, h3)


def ripemd128_hash(msg: bytes, r: int = 64) -> str:
    bitlen = len(msg) * 8
    padded = bytearray(msg)
    padded.append(0x80)
    while (len(padded) % 64) != 56:
        padded.append(0x00)
    padded += struct.pack("<Q", bitlen)

    cv = IV
    for off in range(0, len(padded), 64):
        M = list(struct.unpack("<16I", padded[off:off + 64]))
        cv = compress_r(cv, M, r=r)
    return struct.pack("<4I", *cv).hex()


DBP96_KATS = [
    (b"", "cdf26213a150dc3ecb610f18f6b38b46"),
    (b"a", "86be7afa339d0fc7cfc785e72f578d33"),
    (b"abc", "c14a12199c66e4ba84636b0f69144c77"),
    (b"message digest", "9e327b3d6e523062afc1132d7df9d1b8"),
    (b"abcdefghijklmnopqrstuvwxyz", "fd2aa607f71dc8f510714922b371834e"),
    (b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq", "a1aa0689d0fafa2ddc22e88b49133a06"),
    (b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789", "d1e959eb179c911faea4624c60c5c702"),
    (b"1234567890" * 8, "3f45ef194732c2dbb2c4a2c769795fa3"),
    (b"a" * 1000000, "4a7f5723f954eba1216c9d8f6320431f"),
]


def self_test() -> bool:
    for idx, (msg, exp) in enumerate(DBP96_KATS, 1):
        got = ripemd128_hash(msg, r=64)
        if got != exp:
            raise AssertionError(f"KAT #{idx} failed: got {got}, expected {exp}")
    return True


if __name__ == "__main__":
    assert self_test()
    print("ripemd128_oracle.py: 9/9 DBP96 KATs PASS")
