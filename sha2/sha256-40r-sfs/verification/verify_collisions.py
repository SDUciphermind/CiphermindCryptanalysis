#!/usr/bin/env python3
"""Verify the published AIMind pair and the four hex fields in the Markdown.
Python 3.8 or later. No external dependencies, file writes or network access.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
WITNESS = ROOT / "evidence" / "R40_FUSE27_COLLISION_WITNESS.json"
PAPER = ROOT / "abstract_40r_sha256_sfs_practical_collision.md"
WITNESS_SHA256 = "767e1826401704f3de656931609b4315a7c516c62b87d9d86f6590a5a5346b94"
OUTPUT = "ab0642087d3a2118c46b84219c859b05e0b0cfa6730fb7c080fa95edf975931b"
MASK = 0xffffffff

# FIPS 180-4, sections 4.2.2 and 5.3.3. The standard IV is for the self-test.
K = tuple(int(x, 16) for x in """
428a2f98 71374491 b5c0fbcf e9b5dba5 3956c25b 59f111f1 923f82a4 ab1c5ed5
d807aa98 12835b01 243185be 550c7dc3 72be5d74 80deb1fe 9bdc06a7 c19bf174
e49b69c1 efbe4786 0fc19dc6 240ca1cc 2de92c6f 4a7484aa 5cb0a9dc 76f988da
983e5152 a831c66d b00327c8 bf597fc7 c6e00bf3 d5a79147 06ca6351 14292967
27b70a85 2e1b2138 4d2c6dfc 53380d13 650a7354 766a0abb 81c2c92e 92722c85
a2bfe8a1 a81a664b c24b8b70 c76c51a3 d192e819 d6990624 f40e3585 106aa070
19a4c116 1e376c08 2748774c 34b0bcb5 391c0cb3 4ed8aa4a 5b9cca4f 682e6ff3
748f82ee 78a5636f 84c87814 8cc70208 90befffa a4506ceb bef9a3f7 c67178f2
""".split())
STANDARD = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
            0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rotate(x, n):
    return (x >> n) | ((x << (32 - n)) & MASK)


def trace(cv, block, rounds):
    """Yield the schedule word and all eight working words after each round."""
    words = list(block)
    state = tuple(cv)
    for i in range(rounds):
        if i >= 16:
            x, y = words[i-15], words[i-2]
            s0 = rotate(x, 7) ^ rotate(x, 18) ^ (x >> 3)
            s1 = rotate(y, 17) ^ rotate(y, 19) ^ (y >> 10)
            words.append((words[i-16] + s0 + words[i-7] + s1) & MASK)
        a, b, c, d, e, f, g, h = state
        ch = g ^ (e & (f ^ g))
        maj = (a & b) | (c & (a | b))
        big1 = rotate(e, 6) ^ rotate(e, 11) ^ rotate(e, 25)
        big0 = rotate(a, 2) ^ rotate(a, 13) ^ rotate(a, 22)
        t1 = h + big1 + ch + K[i] + words[i]
        t2 = big0 + maj
        state = ((t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g)
        yield words[i], state


def feed(cv, state):
    return "".join(f"{(x + y) & MASK:08x}" for x, y in zip(cv, state))


def self_test():
    for data in (b"", b"abc", bytes(range(55))):
        padded = data + b"\x80" + bytes(55 - len(data)) + struct.pack(">Q", 8*len(data))
        block = struct.unpack(">16I", padded)
        last = list(trace(STANDARD, block, 64))[-1][1]
        require(feed(STANDARD, last) == hashlib.sha256(data).hexdigest(),
                "Standard SHA-256 self-test failed")


def read_pair():
    raw = WITNESS.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == WITNESS_SHA256, "Witness file changed")
    obj = json.loads(raw)
    require(type(obj["rounds"]) is int and obj["rounds"] == 40, "Expected 40 rounds")
    arrays = []
    for name, length in (("cv_hex", 8), ("m1_hex", 16), ("m2_hex", 16)):
        words = obj[name]
        require(isinstance(words, list) and len(words) == length and
                all(re.fullmatch(r"[0-9a-fA-F]{8}", x) for x in words), "Invalid " + name)
        arrays.append(tuple(int(x, 16) for x in words))
    require(arrays[1] != arrays[2], "Messages must differ")
    return arrays


def verify(paper):
    self_test()
    cv, m1, m2 = read_pair()
    blocks = re.findall(r"^```text[ \t]*\n(.*?)^```[ \t]*$",
                        paper.read_text(encoding="utf-8-sig"), re.M | re.S)
    require(len(blocks) == 4, "Expected four text blocks in the Markdown")
    expected = ["".join(f"{x:08x}" for x in words) for words in (cv, m1, m2)] + [OUTPUT]
    for key, data, value in zip(("CV", "M1", "M2", "output"), blocks, expected):
        require("".join(data.split()).lower() == value, "Markdown mismatch in " + key)

    # Evaluate the given raw blocks directly. Index 40 is a separate boundary check.
    one, two = [list(trace(cv, m, 41)) for m in (m1, m2)]
    out1, out2 = [feed(cv, t[39][1]) for t in (one, two)]
    require(one[39][1] == two[39][1] and out1 == out2 == OUTPUT, "40-round mismatch")
    require(all(one[i][1] == two[i][1] for i in [0, 1, 2, 3] + list(range(25, 40)))
            and all(one[i][1] != two[i][1] for i in range(4, 25)), "Unexpected state history")
    require((one[40][0] ^ two[40][0]) == 0x3d5cd3ee and
            feed(cv, one[40][1]) != feed(cv, two[40][1]), "41-round boundary mismatch")
    print("PASS  Standard SHA-256 self-tests (3 vectors)")
    print("PASS  Witness SHA-256 and Markdown fields (CV, M1, M2, output)")
    print("PASS  Distinct blocks, shared CV, 40 rounds including feed-forward")
    print("      " + out1)
    print("PASS  States rejoin after round 25 and separate again at round 40 (41 rounds)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--markdown", type=Path, default=PAPER, help="Main Markdown file")
    args = parser.parse_args()
    try:
        verify(args.markdown)
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print(f"FAIL  {exc}", file=sys.stderr)
        sys.exit(1)
