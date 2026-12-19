#!/usr/bin/env python3
"""
Standalone verifier for practical fixed-IV collisions on 7-round and 8-round AES-192-DM.

Dependencies: Python 3.8+ standard library only.
Usage:
  python3 verification/verify_collisions.py --markdown abstract_7r_8r_aes_192_dm_practical_collision.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import List, Tuple


def gf256_mul(a: int, b: int) -> int:
    """Multiply two bytes in GF(2^8) = F_2[x]/(x^8 + x^4 + x^3 + x + 1)."""
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return p


def gf256_inv(a: int) -> int:
    """Multiplicative inverse a^254 in GF(2^8), mapping 0 -> 0 per FIPS-197."""
    if a == 0:
        return 0
    res, base, exp = 1, a, 254
    while exp > 0:
        if exp & 1:
            res = gf256_mul(res, base)
        base = gf256_mul(base, base)
        exp >>= 1
    return res


def build_sbox_from_fips197_polynomial() -> Tuple[List[int], List[int]]:
    """Construct the AES S-box and inverse S-box directly from GF(2^8) inversion and affine map."""
    sbox: List[int] = []
    inv_sbox = [0] * 256
    for x in range(256):
        b = gf256_inv(x)
        y = 0x63
        for i in range(8):
            bit = (
                ((b >> i) & 1)
                ^ ((b >> ((i + 4) % 8)) & 1)
                ^ ((b >> ((i + 5) % 8)) & 1)
                ^ ((b >> ((i + 6) % 8)) & 1)
                ^ ((b >> ((i + 7) % 8)) & 1)
            )
            y ^= bit << i
        sbox.append(y)
        inv_sbox[y] = x
    return sbox, inv_sbox


SBOX, INV_SBOX = build_sbox_from_fips197_polynomial()


def expand_key_fips197(key: bytes, rounds: int) -> List[bytes]:
    """Standard NIST FIPS-197 key expansion for 128-, 192-, and 256-bit keys."""
    nk = len(key) // 4
    total_words = 4 * (rounds + 1)
    w: List[List[int]] = [list(key[4 * i : 4 * i + 4]) for i in range(nk)]
    rcon = 0x01
    for i in range(nk, total_words):
        temp = list(w[i - 1])
        if i % nk == 0:
            temp = [SBOX[temp[1]] ^ rcon, SBOX[temp[2]], SBOX[temp[3]], SBOX[temp[0]]]
            rcon = gf256_mul(rcon, 0x02)
        elif nk == 8 and i % nk == 4:
            temp = [SBOX[b] for b in temp]
        w.append([w[i - nk][j] ^ temp[j] for j in range(4)])
    return [bytes(w[4 * r] + w[4 * r + 1] + w[4 * r + 2] + w[4 * r + 3]) for r in range(rounds + 1)]


def aes_encrypt_rounds(pt: bytes, key: bytes, rounds: int) -> bytes:
    """Standard r-round AES encryption (omitting MixColumns in final round r)."""
    rks = expand_key_fips197(key, rounds)
    s = [pt[i] ^ rks[0][i] for i in range(16)]
    for r in range(1, rounds + 1):
        s = [SBOX[b] for b in s]
        s = [
            s[0], s[5], s[10], s[15],
            s[4], s[9], s[14], s[3],
            s[8], s[13], s[2], s[7],
            s[12], s[1], s[6], s[11],
        ]
        if r < rounds:
            ns = [0] * 16
            for c in range(4):
                a0, a1, a2, a3 = s[4 * c], s[4 * c + 1], s[4 * c + 2], s[4 * c + 3]
                ns[4 * c + 0] = gf256_mul(2, a0) ^ gf256_mul(3, a1) ^ a2 ^ a3
                ns[4 * c + 1] = a0 ^ gf256_mul(2, a1) ^ gf256_mul(3, a2) ^ a3
                ns[4 * c + 2] = a0 ^ a1 ^ gf256_mul(2, a2) ^ gf256_mul(3, a3)
                ns[4 * c + 3] = gf256_mul(3, a0) ^ a1 ^ a2 ^ gf256_mul(2, a3)
            s = ns
        s = [s[i] ^ rks[r][i] for i in range(16)]
    return bytes(s)


def aes_decrypt_rounds(ct: bytes, key: bytes, rounds: int) -> bytes:
    """Independent r-round AES inverse cipher for round-trip bijectivity check."""
    rks = expand_key_fips197(key, rounds)
    s = [ct[i] ^ rks[rounds][i] for i in range(16)]
    for r in range(rounds - 1, -1, -1):
        s = [
            s[0], s[13], s[10], s[7],
            s[4], s[1], s[14], s[11],
            s[8], s[5], s[2], s[15],
            s[12], s[9], s[6], s[3],
        ]
        s = [INV_SBOX[b] for b in s]
        s = [s[i] ^ rks[r][i] for i in range(16)]
        if r >= 1:
            ns = [0] * 16
            for c in range(4):
                a0, a1, a2, a3 = s[4 * c], s[4 * c + 1], s[4 * c + 2], s[4 * c + 3]
                ns[4 * c + 0] = gf256_mul(0x0E, a0) ^ gf256_mul(0x0B, a1) ^ gf256_mul(0x0D, a2) ^ gf256_mul(0x09, a3)
                ns[4 * c + 1] = gf256_mul(0x09, a0) ^ gf256_mul(0x0E, a1) ^ gf256_mul(0x0B, a2) ^ gf256_mul(0x0D, a3)
                ns[4 * c + 2] = gf256_mul(0x0D, a0) ^ gf256_mul(0x09, a1) ^ gf256_mul(0x0E, a2) ^ gf256_mul(0x0B, a3)
                ns[4 * c + 3] = gf256_mul(0x0B, a0) ^ gf256_mul(0x0D, a1) ^ gf256_mul(0x09, a2) ^ gf256_mul(0x0E, a3)
            s = ns
    return bytes(s)


def davies_meyer(iv: bytes, msg: bytes, block_bytes: int, rounds: int) -> Tuple[bytes, List[bytes]]:
    """Compute iterated Davies-Meyer digest H_{t+1} = AES_r(key=M_t, pt=H_t) XOR H_t."""
    if len(iv) != 16 or len(msg) == 0 or len(msg) % block_bytes != 0:
        raise ValueError("Invalid IV or message byte length.")
    h = iv
    chain = [h]
    for off in range(0, len(msg), block_bytes):
        blk = msg[off : off + block_bytes]
        ct = aes_encrypt_rounds(h, blk, rounds)
        if aes_decrypt_rounds(ct, blk, rounds) != h:
            raise AssertionError("AES round-trip decryption check failed.")
        h = bytes(ct[i] ^ h[i] for i in range(16))
        chain.append(h)
    return h, chain


def verify_nist_fips197_kats() -> None:
    """Verify official NIST FIPS-197 (2001) Appendix B and Appendix C.1-C.3 test vectors."""
    kats = [
        (10, "3243f6a8885a308d313198a2e0370734",
         "2b7e151628aed2a6abf7158809cf4f3c", "3925841d02dc09fbdc118597196a0b32"),
        (10, "00112233445566778899aabbccddeeff",
         "000102030405060708090a0b0c0d0e0f", "69c4e0d86a7b0430d8cdb78070b4c55a"),
        (12, "00112233445566778899aabbccddeeff",
         "000102030405060708090a0b0c0d0e0f1011121314151617", "dda97ca4864cdfe06eaf70a0ec0d7191"),
        (14, "00112233445566778899aabbccddeeff",
         "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f", "8ea2b7ca516745bfeafc49904b496089"),
    ]
    for rounds, pt_h, key_h, ct_h in kats:
        pt, key = bytes.fromhex(pt_h), bytes.fromhex(key_h)
        ct = aes_encrypt_rounds(pt, key, rounds)
        if ct.hex() != ct_h or aes_decrypt_rounds(ct, key, rounds) != pt:
            raise AssertionError(f"NIST FIPS-197 KAT failed for {rounds}-round AES.")


def parse_markdown_pair(md_text: str) -> Tuple[bytes, bytes, bytes]:
    """Extract Message M, Message M', and Common digest code blocks from the Markdown file."""
    pattern = re.compile(
        r"\*\*Message M \([^)]+\)\*\*\s*```text\s*([0-9a-fA-F\s]+?)```\s*"
        r"\*\*Message M' \([^)]+\)\*\*\s*```text\s*([0-9a-fA-F\s]+?)```\s*"
        r"\*\*Common digest \([^)]+\)\*\*\s*```text\s*([0-9a-fA-F\s]+?)```",
        re.DOTALL,
    )
    match = pattern.search(md_text)
    if not match:
        raise ValueError("Could not locate representative Message M / M' / Common digest blocks in Markdown.")
    m_bytes = bytes.fromhex("".join(match.group(1).split()))
    mp_bytes = bytes.fromhex("".join(match.group(2).split()))
    dg_bytes = bytes.fromhex("".join(match.group(3).split()))
    return m_bytes, mp_bytes, dg_bytes


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify 7-round and 8-round AES-192-DM collisions.")
    parser.add_argument("--markdown", type=str, default="", help="Path to main Markdown abstract file.")
    parser.add_argument("--json", type=str, default="", help="Path to machine-readable collisions.json.")
    args = parser.parse_args()

    verify_nist_fips197_kats()
    print("[PASS] Official NIST FIPS-197 Appendix B & C.1-C.3 test vectors verified.")

    json_path = Path(args.json) if args.json else (Path(__file__).resolve().parent / "collisions.json")
    dataset = json.loads(json_path.read_text(encoding="utf-8"))
    blk_bytes = int(dataset["message_block_bytes"])

    if args.markdown:
        md_path = Path(args.markdown)
        if not md_path.exists():
            alt = Path(__file__).resolve().parent.parent / args.markdown
            if alt.exists():
                md_path = alt
        m_md, mp_md, dg_md = parse_markdown_pair(md_path.read_text(encoding="utf-8"))
        if m_md == mp_md:
            raise AssertionError("Displayed Markdown messages M and M' are identical.")
        iv_zero = bytes(16)
        d1, _ = davies_meyer(iv_zero, m_md, blk_bytes, 8)
        d2, _ = davies_meyer(iv_zero, mp_md, blk_bytes, 8)
        if d1 != d2 or d1 != dg_md:
            raise AssertionError("Displayed Markdown collision pair failed 8-round AES-192-DM verification.")
        rep = next(c for c in dataset["collisions"] if c["id"] == dataset["representative_id"])
        if m_md.hex() != "".join(rep["message_m_blocks"]) or mp_md.hex() != "".join(rep["message_m_prime_blocks"]):
            raise AssertionError("Displayed Markdown pair does not match representative entry in collisions.json.")
        print(f"[PASS] Markdown representative pair ({md_path.name}): M != M', digest = {d1.hex()}")

    for idx, entry in enumerate(dataset["collisions"], 1):
        iv = bytes.fromhex(entry["iv_hex"])
        m = bytes.fromhex("".join(entry["message_m_blocks"]))
        mp = bytes.fromhex("".join(entry["message_m_prime_blocks"]))
        exp_dg = bytes.fromhex(entry["digest_hex"])
        rounds = int(entry["rounds"])
        if m == mp:
            raise AssertionError(f"Messages M and M' are identical in {entry['id']}.")
        if entry["ascii_prefix"] is not None:
            pre = str(entry["ascii_prefix"]).encode("ascii")
            if not (m.startswith(pre) and mp.startswith(pre)):
                raise AssertionError(f"Shared ASCII prefix check failed in {entry['id']}.")
        d_m, ch_m = davies_meyer(iv, m, blk_bytes, rounds)
        d_mp, ch_mp = davies_meyer(iv, mp, blk_bytes, rounds)
        if [x.hex() for x in ch_m] != entry["chaining_m"] or [x.hex() for x in ch_mp] != entry["chaining_m_prime"]:
            raise AssertionError(f"Intermediate chaining value mismatch in {entry['id']}.")
        if d_m != d_mp or d_m != exp_dg:
            raise AssertionError(f"Final digest collision failed in {entry['id']}.")
        # Negative control: 1-bit perturbation must break collision
        mp_bad = bytearray(mp)
        mp_bad[-1] ^= 1
        d_bad, _ = davies_meyer(iv, bytes(mp_bad), blk_bytes, rounds)
        if d_m == d_bad:
            raise AssertionError(f"Negative control failed in {entry['id']}.")
        print(f"[PASS] #{idx} {entry['id']} ({rounds}-round, {entry['blocks']}-block): digest = {d_m.hex()}")

    print(f"[PASS] All {len(dataset['collisions'])}/{len(dataset['collisions'])} practical AES-192-DM collisions verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
