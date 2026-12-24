#!/usr/bin/env python3
"""Verify the published 40-round SHA-512 SFS and strict 512-bit FS collision pairs
and all nine hexadecimal fields displayed in the main Markdown report.
Python 3.8 or later. No external dependencies, file writes, or network access.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
SFS_WITNESS = ROOT / "evidence" / "sfs_coll_40_practical.json"
FS_WITNESS = ROOT / "evidence" / "fs_coll_40_practical.json"
COLLISIONS_JSON = ROOT / "verification" / "collisions.json"
PAPER = ROOT / "abstract_40r_sha512_sfs_practical_collision.md"

SFS_WITNESS_SHA256 = "11cbc66fcff7cbb2febba231c9f147cc2afedcb9d73402fb38da44692ab00cc1"
FS_WITNESS_SHA256 = "f5fbd3a45d89393f5417e8bccb0171a508c62bbfd5030bb8eebf818040255b49"
SFS_OUTPUT = "aa17f8f06f96e8ddfaebe1ee5935c0860411e7c5f08e2f4dc76f9ee028596070f2b207295a8477654cb02056cc913924d76061636da7be969df19fb17100bf75"
SFS_PADDED = "903e9436bc2abe8d6c93192bf36d8993c612ceb2f5accc5d1e4ac798538089e0bfcfa7c7f89223763f623682a906dfee1115b3b3d1e9f9695333e959746f3536"
FS_OUTPUT = "1b01d368c5fcf357a214ebbe0001030ee18249d118675f8c273e04293d3440ed03cd349904094348b961490abc299b752103516bcd74957b751b98a17ad20f1a"
MASK64 = 0xFFFFFFFFFFFFFFFF

# NIST FIPS 180-4 §§4.2.3 and 5.3.5. Standard IV_0 is used for the 80-round self-test.
K = tuple(
    int(x, 16)
    for x in """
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
""".split()
)
STANDARD_IV = (
    0x6A09E667F3BCC908,
    0xBB67AE8584CAA73B,
    0x3C6EF372FE94F82B,
    0xA54FF53A5F1D36F1,
    0x510E527FADE682D1,
    0x9B05688C2B3E6C1F,
    0x1F83D9ABFB41BD6B,
    0x5BE0CD19137E2179,
)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def rotr(x: int, n: int) -> int:
    return ((x >> n) | ((x << (64 - n)) & MASK64)) & MASK64


def trace(cv: tuple[int, ...], block_words: tuple[int, ...], rounds: int):
    """Yield (W_i, post-round 8-word state) for i = 0 .. rounds-1."""
    words = list(block_words)
    state = tuple(cv)
    for i in range(rounds):
        if i >= 16:
            x, y = words[i - 15], words[i - 2]
            s0 = rotr(x, 1) ^ rotr(x, 8) ^ (x >> 7)
            s1 = rotr(y, 19) ^ rotr(y, 61) ^ (y >> 6)
            words.append((words[i - 16] + s0 + words[i - 7] + s1) & MASK64)
        a, b, c, d, e, f, g, h = state
        ch = g ^ (e & (f ^ g))
        maj = (a & b) | (c & (a | b))
        big1 = rotr(e, 14) ^ rotr(e, 18) ^ rotr(e, 41)
        big0 = rotr(a, 28) ^ rotr(a, 34) ^ rotr(a, 39)
        t1 = (h + big1 + ch + K[i] + words[i]) & MASK64
        t2 = (big0 + maj) & MASK64
        state = ((t1 + t2) & MASK64, a, b, c, (d + t1) & MASK64, e, f, g)
        yield words[i], state


def feed_words(cv: tuple[int, ...], state: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((x + y) & MASK64 for x, y in zip(cv, state))


def feed_hex(cv: tuple[int, ...], state: tuple[int, ...]) -> str:
    return "".join(f"{x:016x}" for x in feed_words(cv, state))


def hash_padded(msg: bytes, rounds: int = 80, iv: tuple[int, ...] = STANDARD_IV) -> str:
    padded = bytearray(msg) + b"\x80"
    while len(padded) % 128 != 112:
        padded.append(0)
    padded.extend((len(msg) * 8).to_bytes(16, "big"))
    cv = iv
    for off in range(0, len(padded), 128):
        blk = struct.unpack(">16Q", padded[off : off + 128])
        last = list(trace(cv, blk, rounds))[-1][1]
        cv = feed_words(cv, last)
    return "".join(f"{x:016x}" for x in cv)


def self_test() -> None:
    vectors = (
        b"",
        b"abc",
        b"abcdefghbcdefghicdefghijdefghijkefghijklfghijklmghijklmnhijklmno"
        b"ijklmnopjklmnopqklmnopqrlmnopqrsmnopqrstnopqrstu",
        bytes(range(128)),
    )
    for data in vectors:
        require(
            hash_padded(data, rounds=80, iv=STANDARD_IV) == hashlib.sha512(data).hexdigest(),
            "Standard 80-round SHA-512 self-test failed",
        )


def parse_hex_words(hex_str: str, count: int, label: str) -> tuple[int, ...]:
    cleaned = hex_str.strip().lower()
    require(
        len(cleaned) == count * 16 and re.fullmatch(r"[0-9a-f]+", cleaned) is not None,
        f"Invalid {label} hex length or characters",
    )
    return tuple(int(cleaned[16 * i : 16 * (i + 1)], 16) for i in range(count))


def read_witness(path: Path, expected_sha256: str, expected_model: str):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == expected_sha256, f"Witness SHA-256 mismatch: {path.name}")
    obj = json.loads(raw.decode("utf-8"))
    require(obj.get("model") == expected_model and obj.get("steps") == 40, f"Unexpected header in {path.name}")
    require(
        isinstance(obj.get("msg1_blocks_hex"), list)
        and isinstance(obj.get("msg2_blocks_hex"), list)
        and len(obj["msg1_blocks_hex"]) == 1
        and len(obj["msg2_blocks_hex"]) == 1,
        f"Expected single-block messages in {path.name}",
    )
    iv1 = parse_hex_words(obj["iv1_hex"], 8, "iv1_hex")
    iv2 = parse_hex_words(obj["iv2_hex"], 8, "iv2_hex")
    m1 = parse_hex_words(obj["msg1_blocks_hex"][0], 16, "msg1_blocks_hex[0]")
    m2 = parse_hex_words(obj["msg2_blocks_hex"][0], 16, "msg2_blocks_hex[0]")
    require(m1 != m2, f"Messages must differ in {path.name}")
    if expected_model == "SFS-COLL":
        require(iv1 == iv2, "SFS-COLL requires shared chaining value iv1 == iv2")
    else:
        require(iv1 != iv2, "FS-COLL expects distinct chaining values iv1 != iv2")
    return iv1, iv2, m1, m2


def verify(paper: Path) -> None:
    self_test()
    sfs_cv1, sfs_cv2, sfs_m1, sfs_m2 = read_witness(SFS_WITNESS, SFS_WITNESS_SHA256, "SFS-COLL")
    fs_cv1, fs_cv2, fs_m1, fs_m2 = read_witness(FS_WITNESS, FS_WITNESS_SHA256, "FS-COLL")

    # Cross-check verification/collisions.json against raw witnesses
    bundle = json.loads(COLLISIONS_JSON.read_text(encoding="utf-8"))
    by_id = {w["id"]: w for w in bundle["witnesses"]}
    require("".join(by_id["sha512_40r_sfs_1blk"]["cv1_hex"]) == "".join(f"{x:016x}" for x in sfs_cv1), "collisions.json SFS CV mismatch")
    require("".join(by_id["sha512_40r_sfs_1blk"]["m1_hex"]) == "".join(f"{x:016x}" for x in sfs_m1), "collisions.json SFS M1 mismatch")
    require("".join(by_id["sha512_40r_sfs_1blk"]["m2_hex"]) == "".join(f"{x:016x}" for x in sfs_m2), "collisions.json SFS M2 mismatch")
    require("".join(by_id["sha512_40r_fs_1blk"]["cv1_hex"]) == "".join(f"{x:016x}" for x in fs_cv1), "collisions.json FS CV1 mismatch")
    require("".join(by_id["sha512_40r_fs_1blk"]["cv2_hex"]) == "".join(f"{x:016x}" for x in fs_cv2), "collisions.json FS CV2 mismatch")

    # Check all nine hexadecimal text blocks displayed in the main Markdown report (4 SFS + 5 FS)
    blocks = re.findall(
        r"^```text[ \t]*\n(.*?)^```[ \t]*$",
        paper.read_text(encoding="utf-8-sig"),
        re.M | re.S,
    )
    require(len(blocks) == 9, f"Expected nine text blocks in {paper.name}, found {len(blocks)}")
    expected_md = (
        ["".join(f"{x:016x}" for x in words) for words in (sfs_cv1, sfs_m1, sfs_m2)]
        + [SFS_OUTPUT]
        + ["".join(f"{x:016x}" for x in words) for words in (fs_cv1, fs_cv2, fs_m1, fs_m2)]
        + [FS_OUTPUT]
    )
    keys = ("SFS CV", "SFS M1", "SFS M2", "SFS output", "FS CV1", "FS CV2", "FS M1", "FS M2", "FS output")
    for key, data, value in zip(keys, blocks, expected_md):
        require("".join(data.split()).lower() == value, f"Markdown mismatch in {key}")

    # 1. Verify 40-round SFS-COLL + exact merge S_26..S_40 + FIPS 180-4 padded digest + 41-round separation
    s1, s2 = [list(trace(sfs_cv1, m, 41)) for m in (sfs_m1, sfs_m2)]
    sfs_out1, sfs_out2 = feed_hex(sfs_cv1, s1[39][1]), feed_hex(sfs_cv2, s2[39][1])
    require(s1[39][1] == s2[39][1] and sfs_out1 == sfs_out2 == SFS_OUTPUT, "40-round SFS output mismatch")
    require(
        all(s1[i][1] != s2[i][1] for i in range(0, 25))
        and all(s1[i][1] == s2[i][1] for i in range(25, 40)),
        "Unexpected 40-round SFS state merge history",
    )
    require(
        (s1[40][0] ^ s2[40][0]) == 0x4080000000000000
        and feed_hex(sfs_cv1, s1[40][1]) != feed_hex(sfs_cv2, s2[40][1]),
        "41-round SFS boundary check failed",
    )
    sfs_b1 = struct.pack(">16Q", *sfs_m1)
    sfs_b2 = struct.pack(">16Q", *sfs_m2)
    require(
        hash_padded(sfs_b1, rounds=40, iv=sfs_cv1)
        == hash_padded(sfs_b2, rounds=40, iv=sfs_cv2)
        == SFS_PADDED,
        "40-round SFS FIPS 180-4 padded digest mismatch",
    )

    # 2. Verify companion 40-round strict 512-bit FS-COLL (genuine 8-word Davies-Meyer closure + R=39,41 separation)
    f1 = list(trace(fs_cv1, fs_m1, 41))
    f2 = list(trace(fs_cv2, fs_m2, 41))
    fs_out1, fs_out2 = feed_hex(fs_cv1, f1[39][1]), feed_hex(fs_cv2, f2[39][1])
    require(f1[39][1] != f2[39][1], "FS-COLL must not collide before feed-forward")
    require(fs_out1 == fs_out2 == FS_OUTPUT, "40-round FS output mismatch")
    require(
        all(f1[i][1] == f2[i][1] for i in range(24, 39)),
        "Expected FS-COLL internal state merge across S_25..S_39",
    )
    require(
        feed_hex(fs_cv1, f1[38][1]) != feed_hex(fs_cv2, f2[38][1])
        and feed_hex(fs_cv1, f1[40][1]) != feed_hex(fs_cv2, f2[40][1]),
        "FS-COLL must separate at both 39 and 41 rounds",
    )

    # 3. Negative 1-bit tamper controls on both pairs
    sfs_m2_bad = (sfs_m2[0] ^ 1,) + sfs_m2[1:]
    fs_m2_bad = (fs_m2[0] ^ 1,) + fs_m2[1:]
    require(
        feed_hex(sfs_cv2, list(trace(sfs_cv2, sfs_m2_bad, 40))[-1][1]) != SFS_OUTPUT,
        "1-bit tamper check failed on SFS-COLL",
    )
    require(
        feed_hex(fs_cv2, list(trace(fs_cv2, fs_m2_bad, 40))[-1][1]) != FS_OUTPUT,
        "1-bit tamper check failed on FS-COLL",
    )

    print("PASS  Standard 80-round SHA-512 self-tests (4 NIST/boundary vectors)")
    print("PASS  Witness SHA-256 hashes, collisions.json, and all 9 Markdown hex blocks (SFS + FS)")
    print("PASS  40-round SFS-COLL: distinct blocks, shared CV, 512-bit feed-forward & FIPS-padded outputs")
    print("      " + sfs_out1)
    print("PASS  40-round SFS-COLL: states merge at S_26..S_40 and separate at round 40 (41 rounds)")
    print("PASS  40-round strict 512-bit FS-COLL: distinct CVs & blocks, Davies-Meyer closure, 39/41r separation")
    print("      " + fs_out1)
    print("PASS  Negative 1-bit tamper controls rejected on both 40-round witnesses")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--markdown", type=Path, default=PAPER, help="Main Markdown file")
    args = parser.parse_args()
    try:
        verify(args.markdown)
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print(f"FAIL  {exc}", file=sys.stderr)
        sys.exit(1)
