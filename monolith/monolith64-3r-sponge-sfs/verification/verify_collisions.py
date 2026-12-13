#!/usr/bin/env python3
"""
Standalone verifier for round-reduced Monolith-64 collision witnesses.

Implements the Monolith-64 permutation (p = 2^64 - 2^32 + 1, u = 4 Bars, Bricks,
circulant Concrete layer, SHAKE128 round constants) for state sizes t = 8 and
t = 12 with the Python 3 standard library only.

Checks performed:
  1. Official 6-round known-answer tests for t = 8 and t = 12.
  2. Every witness stored in verification/collisions.json, for either the
     2-to-1 feed-forward compression function (t = 8) or the one-block sponge
     with a common semi-free-start IV (t = 12, r = 8, c = 4).
  3. Optionally (--markdown), the representative pair printed in the main
     Markdown file: the displayed hexadecimal blocks must equal the stored
     witness and must collide under the stated model.

Round-constant schedules for an R-round permutation:
  N6_truncated : the official 6-round constants, first R-1 rounds kept, last round 0.
  NR_tosc2024  : constants re-derived with seed parameter R (as in Liu et al.,
                 ToSC 2024(4)), last round 0.

Usage:
  python3 verification/verify_collisions.py --markdown <abstract>.md
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Sequence

P = (1 << 64) - (1 << 32) + 1
M8_ROW = [23, 8, 13, 10, 7, 6, 21, 8]
M12_ROW = [7, 23, 8, 26, 13, 10, 9, 7, 6, 22, 21, 8]

# Official 6-round outputs on the inputs [0, 1, ..., t-1].
KAT_6R_T8 = [3656442354255169651, 1088199316401146975, 22941152274975507, 14434181924633355796,
             6981961052218049719, 16492720827407246378, 17986182688944525029, 9161400698613172623]
KAT_6R_T12 = [5867581605548782913, 588867029099903233, 6043817495575026667, 805786589926590032,
              9919982299747097782, 6718641691835914685, 7951881005429661950, 15453177927755089358,
              974633365445157727, 9654662171963364206, 6281307445101925412, 13745376999934453119]


def circulant(row: Sequence[int]) -> List[List[int]]:
    t = len(row)
    return [[row[(j - i) % t] for j in range(t)] for i in range(t)]


MDS = {8: circulant(M8_ROW), 12: circulant(M12_ROW)}


def _rotl8(x: int, k: int) -> int:
    return ((x << k) | (x >> (8 - k))) & 0xFF


def _s8(x: int) -> int:
    z = x ^ (_rotl8((~x) & 0xFF, 1) & _rotl8(x, 2) & _rotl8(x, 3))
    return _rotl8(z, 1)


S8 = [_s8(x) for x in range(256)]


def bar(x: int) -> int:
    out = 0
    for k in range(8):
        out |= S8[(x >> (8 * k)) & 0xFF] << (8 * k)
    return out


def bricks(s: List[int]) -> List[int]:
    return [s[0]] + [(s[i] + s[i - 1] * s[i - 1]) % P for i in range(1, len(s))]


def concrete(s: List[int]) -> List[int]:
    M = MDS[len(s)]
    return [sum(M[i][j] * s[j] for j in range(len(s))) % P for i in range(len(s))]


def shake_constants(t: int, rounds: int) -> List[List[int]]:
    seed = b"Monolith" + bytes([t, rounds]) + P.to_bytes(8, "little") + bytes([8] * 8)
    buf = hashlib.shake_128(seed).digest(8 * t * max(rounds, 1) * 8)
    pos, rcs = 0, []
    for _ in range(rounds - 1):
        row: List[int] = []
        while len(row) < t:
            v = int.from_bytes(buf[pos: pos + 8], "little")
            pos += 8
            if v < P:
                row.append(v)
        rcs.append(row)
    rcs.append([0] * t)
    return rcs


def schedule(t: int, rounds: int, name: str) -> List[List[int]]:
    if name == "N6_truncated":
        return shake_constants(t, 6)[: rounds - 1] + [[0] * t]
    if name == "NR_tosc2024":
        return shake_constants(t, rounds)
    raise ValueError(f"unknown round-constant schedule {name}")


def permute(state: Sequence[int], rounds: int, rc_name: str) -> List[int]:
    t = len(state)
    rcs = schedule(t, rounds, rc_name)
    s = concrete(list(state))
    for r in range(rounds):
        s[:4] = [bar(x) for x in s[:4]]
        s = concrete(bricks(s))
        s = [(x + c) % P for x, c in zip(s, rcs[r])]
    return s


def compress(msg: Sequence[int], rounds: int, rc_name: str) -> List[int]:
    out = permute(msg, rounds, rc_name)
    return [(out[i] + msg[i]) % P for i in range(4)]


def sponge_one_block(iv: Sequence[int], msg: Sequence[int], rounds: int, rc_name: str) -> List[int]:
    return permute(list(msg) + list(iv), rounds, rc_name)[:4]


def hx(items: Sequence[str]) -> List[int]:
    out = []
    for s in items:
        v = int(s, 16)
        if not 0 <= v < P:
            raise ValueError(f"non-canonical field element {s}")
        out.append(v)
    return out


def fmt(vec: Sequence[int]) -> str:
    return " ".join(f"{x:016x}" for x in vec)


class Failure(Exception):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise Failure(msg)


def check_kats() -> None:
    print("[1/3] Official 6-round Monolith-64 known-answer tests")
    require(permute(list(range(8)), 6, "N6_truncated") == KAT_6R_T8, "t = 8 KAT mismatch")
    require(permute(list(range(12)), 6, "N6_truncated") == KAT_6R_T12, "t = 12 KAT mismatch")
    print("      PASS  t = 8 and t = 12")


def check_witness(w: Dict) -> str:
    m1, m2 = hx(w["m1"]), hx(w["m2"])
    require(len(m1) == 8 and len(m2) == 8, f"{w['id']}: messages must have 8 words")
    require(m1 != m2, f"{w['id']}: messages are identical")
    if w["mode"] == "compression_2to1":
        d1 = compress(m1, w["rounds"], w["rc_schedule"])
        d2 = compress(m2, w["rounds"], w["rc_schedule"])
    elif w["mode"] == "sponge_sfs":
        iv = hx(w["iv"])
        require(len(iv) == 4, f"{w['id']}: IV* must have 4 words")
        d1 = sponge_one_block(iv, m1, w["rounds"], w["rc_schedule"])
        d2 = sponge_one_block(iv, m2, w["rounds"], w["rc_schedule"])
    else:
        raise Failure(f"{w['id']}: unknown mode {w['mode']}")
    require(d1 == d2, f"{w['id']}: digests differ")
    require(d1 == hx(w["digest"]), f"{w['id']}: digest differs from the stored value")
    return f"{w['rc_schedule']}, 4/4 digest words equal: {fmt(d1)}"


def check_witnesses(payload: Dict) -> None:
    n = len(payload["instances"])
    print(f"[2/3] Stored witnesses ({n})")
    digests = set()
    for w in payload["instances"]:
        info = check_witness(w)
        digests.add(tuple(w["digest"]))
        print(f"      PASS  {w['id']}: {info}")
    require(len(digests) == n, "stored witnesses are not pairwise distinct")


LABEL_KEYS = (("message m'", "m2"), ("message m", "m1"), ("common iv", "iv"), ("common digest", "digest"))


def parse_markdown(text: str) -> Dict[str, List[int]]:
    blocks: Dict[str, List[int]] = {}
    pattern = re.compile(r"^\*\*(?P<label>[^\n]+?)\*\*\s*\n+```text\n(?P<body>.*?)\n```", re.M | re.S)
    for mt in pattern.finditer(text):
        label = re.sub(r"[\\$^{}*]", "", mt.group("label")).strip().lower()
        for prefix, key in LABEL_KEYS:
            if label.startswith(prefix):
                blocks[key] = hx(mt.group("body").split())
                break
    return blocks


def check_markdown(md_path: Path, payload: Dict) -> None:
    print("[3/3] Representative pair in the Markdown file")
    blocks = parse_markdown(md_path.read_text(encoding="utf-8"))
    rep = next(w for w in payload["instances"] if w.get("representative"))
    keys = ["m1", "m2", "digest"] + (["iv"] if rep["mode"] == "sponge_sfs" else [])
    shown = dict(rep)
    for key in keys:
        require(key in blocks, f"Markdown block for '{key}' not found")
        require(blocks[key] == hx(rep[key]), f"Markdown block '{key}' differs from {rep['id']}")
        shown[key] = [f"{x:016x}" for x in blocks[key]]
    info = check_witness(shown)
    print(f"      PASS  {md_path.name}: displayed pair equals {rep['id']}; {info}")


def main() -> int:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--json", type=Path, default=here / "collisions.json")
    ap.add_argument("--markdown", type=Path, default=None)
    args = ap.parse_args()
    payload = json.loads(args.json.read_text(encoding="utf-8"))
    try:
        check_kats()
        check_witnesses(payload)
        if args.markdown is not None:
            check_markdown(args.markdown, payload)
        else:
            print("[3/3] Skipped (pass --markdown <abstract>.md to check the displayed pair)")
    except Failure as exc:
        print(f"FAIL  {exc}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
