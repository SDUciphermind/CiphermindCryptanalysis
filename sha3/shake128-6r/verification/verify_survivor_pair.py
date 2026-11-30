#!/usr/bin/env python3
"""Recompute and check the displayed 6-round SHAKE128 survivor pair.

The pair is an early-abort survivor, not a full 256-bit collision. The script
recomputes both 6-round digests with a self-contained FIPS 202 implementation,
checks the padded-state difference, and optionally compares every displayed
field with the Markdown presentation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import List

MASK64 = (1 << 64) - 1
RATE_BYTES = 168
BIT_LEN = 1338


def rotl64(value: int, shift: int) -> int:
    shift &= 63
    if shift == 0:
        return value & MASK64
    return ((value << shift) | (value >> (64 - shift))) & MASK64


def rho_offsets() -> List[int]:
    offsets = [0] * 25
    x, y = 1, 0
    for t in range(24):
        offsets[x + 5 * y] = ((t + 1) * (t + 2) // 2) % 64
        x, y = y, (2 * x + 3 * y) % 5
    return offsets


def round_constants() -> List[int]:
    def rc_bit(t: int) -> int:
        if t % 255 == 0:
            return 1
        r = 0x80
        for _ in range(t % 255):
            low = r & 1
            r >>= 1
            if low:
                r ^= 0x8E
        return (r >> 7) & 1

    constants = []
    for ir in range(24):
        value = 0
        for j in range(7):
            if rc_bit(j + 7 * ir):
                value |= 1 << ((1 << j) - 1)
        constants.append(value)
    return constants


OFFSETS = rho_offsets()
RC = round_constants()


def keccak_f(state: List[int], rounds: int) -> List[int]:
    a = list(state)
    for ir in range(rounds):
        c = [a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20] for x in range(5)]
        d = [c[(x - 1) % 5] ^ rotl64(c[(x + 1) % 5], 1) for x in range(5)]
        theta = [a[x + 5 * y] ^ d[x] for y in range(5) for x in range(5)]

        b = [0] * 25
        for y in range(5):
            for x in range(5):
                idx = x + 5 * y
                b[y + 5 * ((2 * x + 3 * y) % 5)] = rotl64(theta[idx], OFFSETS[idx])

        for y in range(5):
            for x in range(5):
                a[x + 5 * y] = (
                    b[x + 5 * y]
                    ^ ((~b[(x + 1) % 5 + 5 * y] & MASK64) & b[(x + 2) % 5 + 5 * y])
                )
        a[0] ^= RC[ir]
    return a


def padded_lanes(message: bytes, bit_len: int = BIT_LEN) -> List[int]:
    if len(message) != RATE_BYTES:
        raise ValueError(f"expected a 168-byte block, got {len(message)}")
    block = bytearray(message)
    rem = bit_len % 8
    block[-1] &= (1 << rem) - 1
    block[-1] |= 0xFC
    return [int.from_bytes(block[8 * i : 8 * i + 8], "little") for i in range(21)] + [0] * 4


def digest_hex(state: List[int]) -> str:
    return b"".join(lane.to_bytes(8, "little") for lane in state[:4]).hex()


def reduce_shake128(message: bytes, rounds: int = 6) -> str:
    return digest_hex(keccak_f(padded_lanes(message), rounds))


def block_after_label(markdown: str, label: str) -> str:
    pos = markdown.index(label)
    start = markdown.index("```text", pos) + len("```text")
    end = markdown.index("```", start)
    return re.sub(r"\s+", "", markdown[start:end])


def selftest() -> None:
    assert tuple(RC[:6]) == (
        0x0000000000000001,
        0x0000000000008082,
        0x800000000000808A,
        0x8000000080008000,
        0x000000000000808B,
        0x0000000080000001,
    )
    for message in (b"", b"abc", bytes(range(64))):
        # Build a standard domain-separated block for arbitrary short messages.
        block = bytearray(168)
        block[: len(message)] = message
        block[len(message)] = 0x1F
        block[-1] |= 0x80
        lanes = [int.from_bytes(block[8 * i : 8 * i + 8], "little") for i in range(21)] + [0] * 4
        digest = b"".join(lane.to_bytes(8, "little") for lane in keccak_f(lanes, 24))[:32]
        assert digest == hashlib.shake_128(message).digest(32)
    print("FIPS 202 24-round self-test: PASS")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("survivor_pair.json"))
    parser.add_argument("--markdown", type=Path, default=None)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()

    if args.selftest:
        selftest()
        return 0

    data = json.loads(args.data.read_text(encoding="utf-8"))
    m1 = bytes.fromhex(data["message_m_hex"])
    m2 = bytes.fromhex(data["message_m2_hex"])
    x1 = padded_lanes(m1)
    x2 = padded_lanes(m2)
    alpha0 = [int(value, 16) for value in data["alpha0_lanes"]]

    assert m1 != m2, "the two messages must be distinct"
    assert all(lane == 0 for lane in x1[21:25] + x2[21:25]), "capacity must be zero"
    assert ((x1[20] >> 58) & 0x3F) == 0x3F, "incorrect SHAKE128 padding"
    assert [a ^ b for a, b in zip(x1, x2)] == alpha0, "padded-state difference mismatch"

    d1 = reduce_shake128(m1)
    d2 = reduce_shake128(m2)
    assert d1 == data["digest1_hex"], (d1, data["digest1_hex"])
    assert d2 == data["digest2_hex"], (d2, data["digest2_hex"])
    assert d1 != d2, "this witness is a survivor, not a collision"

    if args.markdown is not None:
        text = args.markdown.read_text(encoding="utf-8")
        displayed = {
            "M": block_after_label(text, "**Message M (168 bytes, 1338 bits)**"),
            "M'": block_after_label(text, "**Message M' (168 bytes, 1338 bits)**"),
            "D": block_after_label(text, "**Digest of M (256 bits)**"),
            "D'": block_after_label(text, "**Digest of M' (256 bits)**"),
        }
        assert displayed["M"] == m1.hex(), "displayed message M differs from the data file"
        assert displayed["M'"] == m2.hex(), "displayed message M' differs from the data file"
        assert displayed["D"] == d1, "displayed digest of M differs"
        assert displayed["D'"] == d2, "displayed digest of M' differs"

    print("SURVIVOR PAIR CHECK: PASS")
    print(f"  distinct messages: {m1 != m2}")
    print(f"  padded-state difference equals alpha0: True")
    print(f"  digest M  = {d1}")
    print(f"  digest M' = {d2}")
    print("  full 256-bit collision: No (expected for an early-abort survivor)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
