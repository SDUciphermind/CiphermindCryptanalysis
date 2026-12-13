#!/usr/bin/env python3
"""
Standalone verifier for round-reduced Tip5 / Tip4 / Tip4' collision witnesses.

Implements the Tip5 family over the Goldilocks field p = 2^64 - 2^32 + 1 with the
Python 3 standard library only (fixed-length and variable-length sponge modes,
round constants re-derived with a pure-Python single-block BLAKE3).

Checks performed:
  1. Official round constants, the 7 official 5-round Tip5 fixed-length test
     vectors, and the official 20-length variable-length aggregate.
  2. Reference pairs published by Liu et al. (ToSC 2024(4)): the 3-round Tip4
     2-word near collision and the 3-round Tip4' and Tip5 SFS collisions.
  3. Every witness stored in verification/collisions.json.
  4. Optionally (--markdown), the two representative pairs printed in the main
     Markdown file (one per official mode): the displayed hexadecimal blocks
     must equal the stored witnesses and must collide under the stated model.

Usage:
  python3 verification/verify_collisions.py --markdown <abstract>.md
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------------------
# Field, S-box and MDS constants (Tip5 specification, ePrint 2023/107)
# ---------------------------------------------------------------------------
P = (1 << 64) - (1 << 32) + 1
R_MONT = (1 << 64) % P
R_MONT_INV = pow(R_MONT, -1, P)
ALPHA = 7

LOOKUP = tuple((pow(x + 1, 3, 257) - 1) for x in range(256))

MDS_FIRST_COLUMN = (
    61402, 1108, 28750, 33823, 7454, 43244, 53865, 12034,
    56951, 27521, 41351, 40901, 12021, 59689, 26798, 17845,
)

# Official 5 x 16 round constants (Neptune twenty-first, tip5.rs).
OFFICIAL_RC_M16 = (
    13630775303355457758, 16896927574093233874, 10379449653650130495, 1965408364413093495,
    15232538947090185111, 15892634398091747074, 3989134140024871768, 2851411912127730865,
    8709136439293758776, 3694858669662939734, 12692440244315327141, 10722316166358076749,
    12745429320441639448, 17932424223723990421, 7558102534867937463, 15551047435855531404,
    17532528648579384106, 5216785850422679555, 15418071332095031847, 11921929762955146258,
    9738718993677019874, 3464580399432997147, 13408434769117164050, 264428218649616431,
    4436247869008081381, 4063129435850804221, 2865073155741120117, 5749834437609765994,
    6804196764189408435, 17060469201292988508, 9475383556737206708, 12876344085611465020,
    13835756199368269249, 1648753455944344172, 9836124473569258483, 12867641597107932229,
    11254152636692960595, 16550832737139861108, 11861573970480733262, 1256660473588673495,
    13879506000676455136, 10564103842682358721, 16142842524796397521, 3287098591948630584,
    685911471061284805, 5285298776918878023, 18310953571768047354, 3142266350630002035,
    549990724933663297, 4901984846118077401, 11458643033696775769, 8706785264119212710,
    12521758138015724072, 11877914062416978196, 11333318251134523752, 3933899631278608623,
    16635128972021157924, 10291337173108950450, 4142107155024199350, 16973934533787743537,
    11068111539125175221, 17546769694830203606, 5315217744825068993, 4609594252909613081,
    3350107164315270407, 17715942834299349177, 9600609149219873996, 12894357635820003949,
    4597649658040514631, 7735563950920491847, 1663379455870887181, 13889298103638829706,
    7375530351220884434, 3502022433285269151, 9231805330431056952, 9252272755288523725,
    10014268662326746219, 15565031632950843234, 1209725273521819323, 6024642864597845108,
)

# ---------------------------------------------------------------------------
# Single-block BLAKE3 (input <= 64 bytes) for round-constant derivation
# ---------------------------------------------------------------------------
_B3_IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
          0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
_B3_PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
_M32 = 0xFFFFFFFF


def _rotr32(x: int, n: int) -> int:
    return ((x >> n) | ((x << (32 - n)) & _M32)) & _M32


def _g(st: List[int], a: int, b: int, c: int, d: int, mx: int, my: int) -> None:
    st[a] = (st[a] + st[b] + mx) & _M32
    st[d] = _rotr32(st[d] ^ st[a], 16)
    st[c] = (st[c] + st[d]) & _M32
    st[b] = _rotr32(st[b] ^ st[c], 12)
    st[a] = (st[a] + st[b] + my) & _M32
    st[d] = _rotr32(st[d] ^ st[a], 8)
    st[c] = (st[c] + st[d]) & _M32
    st[b] = _rotr32(st[b] ^ st[c], 7)


def blake3_short(data: bytes, out_len: int) -> bytes:
    block = data + b"\x00" * (64 - len(data))
    m = list(struct.unpack("<16I", block))
    st = list(_B3_IV) + list(_B3_IV[:4]) + [0, 0, len(data), 11]  # CHUNK_START|CHUNK_END|ROOT
    for r in range(7):
        _g(st, 0, 4, 8, 12, m[0], m[1])
        _g(st, 1, 5, 9, 13, m[2], m[3])
        _g(st, 2, 6, 10, 14, m[4], m[5])
        _g(st, 3, 7, 11, 15, m[6], m[7])
        _g(st, 0, 5, 10, 15, m[8], m[9])
        _g(st, 1, 6, 11, 12, m[10], m[11])
        _g(st, 2, 7, 8, 13, m[12], m[13])
        _g(st, 3, 4, 9, 14, m[14], m[15])
        if r < 6:
            m = [m[i] for i in _B3_PERM]
    for i in range(8):
        st[i] ^= st[i + 8]
        st[i + 8] ^= _B3_IV[i]
    return struct.pack("<16I", *st)[:out_len]


def round_constants(state_size: int, num_rounds: int = 5) -> List[List[int]]:
    rc = []
    for r in range(num_rounds):
        row = []
        for i in range(state_size):
            dig = blake3_short(b"Tip5" + bytes([i + r * state_size]), state_size)
            row.append((int.from_bytes(dig, "little") % P) * R_MONT_INV % P)
        rc.append(row)
    return rc


# ---------------------------------------------------------------------------
# Tip5 / Tip4 / Tip4' permutation and sponge modes
# ---------------------------------------------------------------------------
class Tip:
    # name, state size m, rate r, capacity c, digest d, number of S&L boxes s
    PARAMS = {
        "tip5": ("Tip5", 16, 10, 6, 5, 4),
        "tip4": ("Tip4", 16, 12, 4, 4, 4),
        "tip4p": ("Tip4'", 12, 8, 4, 4, 4),
    }

    def __init__(self, variant: str, rounds: int) -> None:
        self.name, self.m, self.r, self.c, self.d, self.s = self.PARAMS[variant]
        self.rounds = rounds
        col = MDS_FIRST_COLUMN[: self.m]
        self.mds = [[col[(i - j) % self.m] for j in range(self.m)] for i in range(self.m)]
        self.rc = round_constants(self.m, 5)[:rounds]

    @staticmethod
    def sbox(x: int) -> int:
        xm = (R_MONT * x) % P
        ym = 0
        for shift in range(56, -1, -8):
            ym = (ym << 8) | LOOKUP[(xm >> shift) & 0xFF]
        return (R_MONT_INV * ym) % P

    def permute(self, state: Sequence[int]) -> List[int]:
        st = list(state)
        for k in range(self.rounds):
            nl = [self.sbox(st[i]) if i < self.s else pow(st[i], ALPHA, P) for i in range(self.m)]
            st = [(sum(self.mds[i][j] * nl[j] for j in range(self.m)) + self.rc[k][i]) % P
                  for i in range(self.m)]
        return st

    def hash_fixed(self, msg: Sequence[int], iv: Sequence[int]) -> List[int]:
        assert len(msg) == self.r and len(iv) == self.c
        return self.permute(list(msg) + list(iv))[: self.d]

    def hash_varlen(self, msg: Sequence[int]) -> Tuple[List[int], List[int]]:
        """Official variable-length mode: IV = 0^c, 10* padding, overwrite absorption."""
        padded = list(msg) + [1]
        padded += [0] * ((-len(padded)) % self.r)
        st = [0] * self.m
        for off in range(0, len(padded), self.r):
            st[: self.r] = padded[off: off + self.r]
            st = self.permute(st)
        return st[: self.d], st


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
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


def le_bytes_hex(vec: Sequence[int]) -> str:
    return "".join(x.to_bytes(8, "little").hex() for x in vec)


class Failure(Exception):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise Failure(msg)


# ---------------------------------------------------------------------------
# 1-2. Official test vectors and published reference pairs
# ---------------------------------------------------------------------------
TV_TIP5_FIXED = [
    ([0] * 10,
     [941080798860502477, 5295886365985465639, 14728839126885177993, 10358449902914633406, 14220746792122877272]),
    ([941080798860502477, 5295886365985465639, 14728839126885177993, 10358449902914633406, 14220746792122877272, 0, 0, 0, 0, 0],
     [15888421881075650037, 8699648354187865464, 6719068786850902915, 16188941274693647820, 4768361305800190493]),
    ([941080798860502477, 15888421881075650037, 8699648354187865464, 6719068786850902915, 16188941274693647820, 4768361305800190493, 0, 0, 0, 0],
     [11494362724359741120, 2984169814429715553, 11021746812971026026, 5102281498552384717, 5023112854146751042]),
    ([941080798860502477, 15888421881075650037, 11494362724359741120, 2984169814429715553, 11021746812971026026, 5102281498552384717, 5023112854146751042, 0, 0, 0],
     [627201255727529993, 2530132417472465719, 15134374672529870482, 10586143339158028166, 13810271029904013559]),
    ([941080798860502477, 15888421881075650037, 11494362724359741120, 627201255727529993, 2530132417472465719, 15134374672529870482, 10586143339158028166, 13810271029904013559, 0, 0],
     [4790238723037855394, 13717377209729127271, 8994982932799814404, 18004412270774820131, 5877166878145340765]),
    ([941080798860502477, 15888421881075650037, 11494362724359741120, 627201255727529993, 4790238723037855394, 13717377209729127271, 8994982932799814404, 18004412270774820131, 5877166878145340765, 0],
     [16959020643814878453, 12118009629857908438, 10239930869937551135, 6889489196156760098, 5774309862903741805]),
    ([941080798860502477, 15888421881075650037, 11494362724359741120, 627201255727529993, 4790238723037855394, 16959020643814878453, 12118009629857908438, 10239930869937551135, 6889489196156760098, 5774309862903741805],
     [10869784347448351760, 1853783032222938415, 6856460589287344822, 17178399545409290325, 7650660984651717733]),
]
VARLEN_AGGREGATE_HEX = "efbafa86622a9c69652f8a1c4ffd734f021ad23a0a8085412a877de0f9170b18ea4ff69b6fff9a03"


def check_official() -> None:
    print("[1/4] Official Tip5 constants and test vectors")
    flat = [x for row in round_constants(16, 5) for x in row]
    require(flat == list(OFFICIAL_RC_M16), "round constants differ from the official tip5.rs values")
    tip5 = Tip("tip5", 5)
    for idx, (inp, exp) in enumerate(TV_TIP5_FIXED):
        require(tip5.hash_fixed(inp, [1] * 6) == exp, f"fixed-length test vector {idx} mismatch")
    acc = [0] * 5
    for length in range(20):
        dig, _ = tip5.hash_varlen(list(range(length)))
        acc = [(a + b) % P for a, b in zip(acc, dig)]
    require(le_bytes_hex(acc) == VARLEN_AGGREGATE_HEX, "variable-length aggregate mismatch")
    print("      PASS  80 round constants, 7/7 fixed-length vectors, 20-length variable-length aggregate")


def check_published_pairs() -> None:
    print("[2/4] Reference pairs published by Liu et al. (ToSC 2024(4))")
    # Sect. 5.3: 3-round Tip4 fixed-length (IV = 1^4) near collision on 2 of 4 words.
    t4 = Tip("tip4", 3)
    a = hx(("c6302a9416e1e7b3 191740c2110b592d 12b397fb06e33789 29f060477c46d55f "
            "16994cb4ce4f0cc8 076bdd4505177614 44ffcea890f7f274 295542230aec227e "
            "6cc6658831bc4f72 2cc445c05ac6250c 4721e7d54ca12911 a487829e83cdc2a9").split())
    b = hx(("1c0032b4ce793a22 721d6b79e9cfb508 c8b06bb2c12f1015 a3458bf3e71280c6 "
            "ab4623ee67400e0b 4d3744b090c37448 2425f22fe08cb9d4 830f280903acb5ef "
            "9b62df4108d31f9c b63b522d993f6526 3ed2820678c991ed 06d101604089fa5c").split())
    da, db = t4.hash_fixed(a, [1] * 4), t4.hash_fixed(b, [1] * 4)
    require(da[:2] == db[:2] and fmt(da[:2]) == "ea4442b2c6cde046 94587130d50f9581",
            "Tip4 3-round near-collision reference pair mismatch")
    # Sect. 5.4: 3-round Tip4' SFS collision.
    t4p = Tip("tip4p", 3)
    iv = hx("84aefeb85e1c736a 99852f9ac85c8be0 aa2ccabaf5e705e1 6206827be78f9cd2".split())
    a = hx(("f9e8311f95cb2b77 4835b953ea03ed41 0b47521c88b06001 ac8436d8c449aa10 "
            "4ae194055c249e8e 41ffa5ff7fc583ca dd37c9a863fe195b ad014cca15abdc41").split())
    b = hx(("abf3f56fbab88503 2f73090e75f87967 1144a30cef40aee0 c975f46f94e8a65e "
            "22b84ee8dd304de5 b37f710c695a5ea3 bc57a1d2c071fd0a 16604e2c176495ae").split())
    da, db = t4p.hash_fixed(a, iv), t4p.hash_fixed(b, iv)
    require(da == db and fmt(da) == "4f885efd35b10b46 3ce80cda16752fc8 93a563d23acb5028 a2cc2fdf2b4b0d6f",
            "Tip4' 3-round SFS reference pair mismatch")
    # Sect. 5.4: 3-round Tip5 SFS collision.
    t5 = Tip("tip5", 3)
    iv = hx(("63b5be0187fa05b0 8f4db2bfcabd2302 0a5c6021ee35d565 11f40c2b7c8d452b "
             "bce318baebb56f57 e98b25e991ed9829").split())
    a = hx(("0510053a63393b5e 070b433153c77856 a9df7ece7c71c3b6 dea507128a64faa1 a567a4cd0d87dbc1 "
            "e4e0df5a55148b11 189548e9e2d5578e f021f746d17c1717 3c5e5bdf6e27f570 f54e8c4543ed13c8").split())
    b = hx(("ac95d195f2bd7273 967bebc4a6922bf0 4447e4bfc03b125f a8c7a57ed55a84ac 76fda4ee213a7dc1 "
            "de3f65a907005d3f ee35e7d8c8ae4ed0 910d60b34fad5797 c9821c0110240935 201466ca5a0de071").split())
    da, db = t5.hash_fixed(a, iv), t5.hash_fixed(b, iv)
    require(da == db and fmt(da) == ("acb46c393decc891 e3abad309c016a4d 2ffb1a0ba6264680 "
                                     "4ba83933b09c17b5 6fabfd5b7b5ac0e3"),
            "Tip5 3-round SFS reference pair mismatch")
    print("      PASS  Tip4 near collision (Sect. 5.3), Tip4' and Tip5 SFS collisions (Sect. 5.4)")


# ---------------------------------------------------------------------------
# 3. Stored witnesses
# ---------------------------------------------------------------------------
def check_witness(w: Dict) -> str:
    tip = Tip(w["variant"], w["rounds"])
    mode = w["mode"]
    iv = hx(w["iv"])
    require(len(iv) == tip.c, f"{w['id']}: IV must have {tip.c} words")
    if mode == "varlen_inner":
        require(iv == [0] * tip.c, f"{w['id']}: variable-length mode requires IV = 0^{tip.c}")
        b1, b2 = hx(w["m1"]), hx(w["m2"])
        require(len(b1) == tip.r and len(b2) == tip.r and b1 != b2, f"{w['id']}: invalid prefix blocks")
        s1 = tip.permute(b1 + iv)
        s2 = tip.permute(b2 + iv)
        cap = hx(w["capacity"])
        require(s1[tip.r:] == s2[tip.r:] == cap, f"{w['id']}: capacity words differ after the first block")
        require(s1[: tip.r] != s2[: tip.r], f"{w['id']}: rate words unexpectedly equal")
        for chk in w["suffix_checks"]:
            suffix = hx(chk["suffix"])
            d1, f1 = tip.hash_varlen(b1 + suffix)
            d2, f2 = tip.hash_varlen(b2 + suffix)
            require(f1 == f2, f"{w['id']}: final states differ for suffix {chk['label']}")
            require(d1 == d2 == hx(chk["digest"]), f"{w['id']}: digest mismatch for suffix {chk['label']}")
        return (f"capacity collision {fmt(cap)}; {len(w['suffix_checks'])} suffixes give "
                f"identical {tip.m}-word final states")
    m1, m2 = hx(w["m1"]), hx(w["m2"])
    require(len(m1) == tip.r and len(m2) == tip.r, f"{w['id']}: messages must have {tip.r} words")
    require(m1 != m2, f"{w['id']}: messages are identical")
    if mode == "fixed_length":
        require(iv == [1] * tip.c, f"{w['id']}: fixed-length mode requires IV = 1^{tip.c}")
    elif mode == "sfs":
        pass  # semi-free-start: any common IV
    else:
        raise Failure(f"{w['id']}: unknown mode {mode}")
    d1, d2 = tip.hash_fixed(m1, iv), tip.hash_fixed(m2, iv)
    require(d1 == d2, f"{w['id']}: digests differ")
    require(d1 == hx(w["digest"]), f"{w['id']}: digest differs from the stored value")
    return f"{tip.d}/{tip.d} digest words equal ({64 * tip.d} bits): {fmt(d1)}"


def check_witnesses(payload: Dict) -> None:
    print("[3/4] Stored witnesses")
    for w in payload["instances"]:
        info = check_witness(w)
        print(f"      PASS  {w['id']}: {info}")


# ---------------------------------------------------------------------------
# 4. Representative pair in the Markdown file
# ---------------------------------------------------------------------------
LABEL_KEYS = (
    ("message m'", "m2"),
    ("message m", "m1"),
    ("first block b'", "m2"),
    ("first block b", "m1"),
    ("common iv", "iv"),
    ("fixed-length iv", "iv"),
    ("common capacity", "capacity"),
    ("common digest", "digest"),
)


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


def markdown_section(text: str, title: str) -> str:
    """Return the text under the heading '### <title>' up to the next heading of level <= 3."""
    m = re.search(r"^###\s+" + re.escape(title) + r"[^\n]*\n(?P<body>.*?)(?=^#{1,3}\s|\Z)", text, re.M | re.S)
    require(m is not None, f"Markdown section '### {title}' not found")
    return m.group("body")


def check_markdown(md_path: Path, payload: Dict) -> None:
    print("[4/4] Representative pairs in the Markdown file")
    text = md_path.read_text(encoding="utf-8")
    for rep in (w for w in payload["instances"] if w.get("representative")):
        blocks = parse_markdown(markdown_section(text, rep["markdown_section"]))
        if rep["mode"] == "varlen_inner":
            keys = ["m1", "m2", "capacity"]  # IV = 0^c is stated as a formula in the text
        else:
            keys = ["iv", "m1", "m2", "digest"]
        for key in keys:
            require(key in blocks, f"{rep['markdown_section']}: Markdown block for '{key}' not found")
            require(blocks[key] == hx(rep[key]), f"{rep['markdown_section']}: block '{key}' differs from {rep['id']}")
        if rep["mode"] == "varlen_inner":
            empty = next(s for s in rep["suffix_checks"] if not s["suffix"])
            require("digest" in blocks and blocks["digest"] == hx(empty["digest"]),
                    "Variable-length mode: digest block differs from the stored empty-suffix digest")
        shown = dict(rep)
        for key in keys:
            shown[key] = [f"{x:016x}" for x in blocks[key]]
        info = check_witness(shown)
        print(f"      PASS  {rep['markdown_section']}: displayed pair equals {rep['id']}; {info}")


def main() -> int:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--json", type=Path, default=here / "collisions.json")
    ap.add_argument("--markdown", type=Path, default=None)
    args = ap.parse_args()
    payload = json.loads(args.json.read_text(encoding="utf-8"))
    try:
        check_official()
        check_published_pairs()
        check_witnesses(payload)
        if args.markdown is not None:
            check_markdown(args.markdown, payload)
        else:
            print("[4/4] Skipped (pass --markdown <abstract>.md to check the displayed pair)")
    except Failure as exc:
        print(f"FAIL  {exc}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
