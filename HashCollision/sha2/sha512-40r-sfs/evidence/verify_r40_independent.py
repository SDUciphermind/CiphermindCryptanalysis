#!/usr/bin/env python3
"""
Standalone Zero-Import Independent Verifier for 40-Round SHA-512 SFS and FS Collisions.
Derives IV_0 and K[0..79] directly from integer square and cube roots of the first 80 primes
(NIST FIPS 180-4), cross-checks 80-round SHA-512 against hashlib.sha512, and verifies both
raw 40-round collision witnesses in this directory.

Python 3.8+, standard library only. Zero external dependencies or file writes.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import struct
import sys

MASK64 = (1 << 64) - 1


def first_n_primes(n: int) -> list[int]:
    primes: list[int] = []
    cand = 2
    while len(primes) < n:
        if all(cand % p != 0 for p in primes if p * p <= cand):
            primes.append(cand)
        cand += 1 if cand == 2 else 2
    return primes


def icbrt(n: int) -> int:
    lo = 1 << ((n.bit_length() - 1) // 3)
    hi = lo << 1
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid * mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


PRIMES_80 = first_n_primes(80)
IV0 = tuple(math.isqrt(p << 128) & MASK64 for p in PRIMES_80[:8])
K = tuple(icbrt(p << 192) & MASK64 for p in PRIMES_80)


def rotr(x: int, r: int) -> int:
    return ((x >> r) | ((x << (64 - r)) & MASK64)) & MASK64


def cf_r(cv: tuple[int, ...], block128: bytes, rounds: int):
    w = list(struct.unpack(">16Q", block128))
    for t in range(16, rounds):
        s0 = rotr(w[t - 15], 1) ^ rotr(w[t - 15], 8) ^ (w[t - 15] >> 7)
        s1 = rotr(w[t - 2], 19) ^ rotr(w[t - 2], 61) ^ (w[t - 2] >> 6)
        w.append((s1 + w[t - 7] + s0 + w[t - 16]) & MASK64)
    a, b, c, d, e, f, g, h = cv
    states = [(a, b, c, d, e, f, g, h)]
    for t in range(rounds):
        S1 = rotr(e, 14) ^ rotr(e, 18) ^ rotr(e, 41)
        ch = (e & f) ^ ((~e & MASK64) & g)
        t1 = (h + S1 + ch + K[t] + w[t]) & MASK64
        S0 = rotr(a, 28) ^ rotr(a, 34) ^ rotr(a, 39)
        maj = (a & b) ^ (a & c) ^ (b & c)
        t2 = (S0 + maj) & MASK64
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK64, a, b, c, (d + t1) & MASK64, e, f, g
        states.append((a, b, c, d, e, f, g, h))
    pre = (a, b, c, d, e, f, g, h)
    post = tuple((cv[i] + pre[i]) & MASK64 for i in range(8))
    return post, pre, states, w


def sha512_r_padded(msg: bytes, rounds: int = 80, iv: tuple[int, ...] = IV0) -> str:
    padded = bytearray(msg) + b"\x80"
    while len(padded) % 128 != 112:
        padded.append(0)
    padded.extend((len(msg) * 8).to_bytes(16, "big"))
    cv = iv
    for off in range(0, len(padded), 128):
        cv, _, _, _ = cf_r(cv, bytes(padded[off : off + 128]), rounds)
    return struct.pack(">8Q", *cv).hex()


def self_test() -> None:
    vectors = [
        b"",
        b"abc",
        b"abcdefghbcdefghicdefghijdefghijkefghijklfghijklmghijklmnhijklmno"
        b"ijklmnopjklmnopqklmnopqrlmnopqrsmnopqrstnopqrstu",
        b"A" * 128,
    ]
    for v in vectors:
        got = sha512_r_padded(v, rounds=80, iv=IV0)
        exp = hashlib.sha512(v).hexdigest()
        assert got == exp, f"FIPS 180-4 self-test mismatch on len={len(v)}"


def check_witness(path: Path, expect_model: str) -> None:
    obj = json.loads(path.read_text(encoding="utf-8"))
    assert obj["model"] == expect_model and obj["steps"] == 40
    iv1 = struct.unpack(">8Q", bytes.fromhex(obj["iv1_hex"]))
    iv2 = struct.unpack(">8Q", bytes.fromhex(obj["iv2_hex"]))
    m1 = bytes.fromhex(obj["msg1_blocks_hex"][0])
    m2 = bytes.fromhex(obj["msg2_blocks_hex"][0])
    assert len(m1) == 128 and len(m2) == 128 and m1 != m2
    if expect_model == "SFS-COLL":
        assert iv1 == iv2
    else:
        assert iv1 != iv2

    out1, pre1, st1, w1 = cf_r(iv1, m1, 40)
    out2, pre2, st2, w2 = cf_r(iv2, m2, 40)
    assert out1 == out2, f"40-round CF mismatch on {path.name}"
    out_hex = struct.pack(">8Q", *out1).hex()
    assert out_hex == obj["common_unpadded_cv_hex"]

    out41_1, _, _, w41_1 = cf_r(iv1, m1, 41)
    out41_2, _, _, w41_2 = cf_r(iv2, m2, 41)
    assert out41_1 != out41_2, f"Expected 41-round separation on {path.name}"

    if expect_model == "SFS-COLL":
        assert pre1 == pre2
        assert all(st1[t] == st2[t] for t in range(26, 41))
        pad1 = sha512_r_padded(m1, rounds=40, iv=iv1)
        pad2 = sha512_r_padded(m2, rounds=40, iv=iv2)
        assert pad1 == pad2 == obj["common_padded_digest_hex"]
    else:
        assert pre1 != pre2, "FS-COLL must close via genuine Davies-Meyer feed-forward"
        out39_1, _, _, _ = cf_r(iv1, m1, 39)
        out39_2, _, _, _ = cf_r(iv2, m2, 39)
        assert out39_1 != out39_2

    tampered = bytearray(m2)
    tampered[0] ^= 1
    out_t, _, _, _ = cf_r(iv2, bytes(tampered), 40)
    assert out_t != out1, "1-bit tamper check failed"

    print(f"PASS  {expect_model:8s} 40-round SHA-512 ({path.name}) | CF_40={out_hex}")


def main() -> int:
    here = Path(__file__).resolve().parent
    self_test()
    print("PASS  Prime-root derived IV_0 and K[0..79] match hashlib.sha512 (4 vectors)")
    check_witness(here / "sfs_coll_40_practical.json", "SFS-COLL")
    check_witness(here / "fs_coll_40_practical.json", "FS-COLL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
