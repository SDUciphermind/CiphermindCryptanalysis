#!/usr/bin/env python3
"""Verify the presentation's 6-round Ascon-Hash256 SFS collision data.

Python 3.9+, standard library only. No search is performed.
The chosen IV is the state immediately before message absorption.
"""
from pathlib import Path
import argparse
import json

MASK = (1 << 64) - 1
RC12 = (0xF0, 0xE1, 0xD2, 0xC3, 0xB4, 0xA5,
        0x96, 0x87, 0x78, 0x69, 0x5A, 0x4B)
RC6 = RC12[6:]
PREFIX6 = RC12[:6]
ROTS = ((19, 28), (61, 39), (1, 6), (10, 17), (7, 41))
SBOX = (4, 11, 31, 20, 26, 21, 9, 2, 27, 5, 8, 18, 29, 3, 6, 28,
        30, 19, 7, 14, 0, 13, 17, 24, 16, 12, 1, 25, 22, 10, 15, 23)
STANDARD_IV = (0x9B1E5494E934D681, 0x4BC3A01E333751D2,
               0xAE65396C6B34B81A, 0x3C7FD4A4D56A4DB3,
               0x1A5C464906C5976D)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def words(items):
    result = tuple(int(x, 16) if isinstance(x, str) else x for x in items)
    require(len(result) == 5 and all(0 <= x <= MASK for x in result),
            "Invalid 320-bit state")
    return result


def difference(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def rotate(x, r):
    return ((x >> r) | (x << (64 - r))) & MASK


def nonlinear(state):
    x0, x1, x2, x3, x4 = state
    return tuple(x & MASK for x in (
        (x4 & x1) ^ x3 ^ (x2 & x1) ^ x2 ^ (x1 & x0) ^ x1 ^ x0,
        x4 ^ (x3 & x2) ^ (x3 & x1) ^ x3 ^ (x2 & x1) ^ x2 ^ x1 ^ x0,
        (x4 & x3) ^ x4 ^ x2 ^ x1 ^ MASK,
        (x4 & x0) ^ x4 ^ (x3 & x0) ^ x3 ^ x2 ^ x1 ^ x0,
        (x4 & x1) ^ x4 ^ x3 ^ (x1 & x0) ^ x1,
    ))


def nonlinear_lut(state):
    result = [0] * 5
    for j in range(64):
        v = sum(((state[i] >> j) & 1) << (4 - i) for i in range(5))
        for i in range(5):
            result[i] |= ((SBOX[v] >> (4 - i)) & 1) << j
    return tuple(result)


def linear(state):
    return tuple(x ^ rotate(x, a) ^ rotate(x, b)
                 for x, (a, b) in zip(state, ROTS))


def permutation(state, constants, sbox=nonlinear):
    for c in constants:
        state = (state[0], state[1], state[2] ^ c, state[3], state[4])
        state = linear(sbox(state))
    return state


def padded_blocks(message):
    padded = message + b"\x01"
    padded += b"\x00" * (-len(padded) % 8)
    return tuple(int.from_bytes(padded[i:i + 8], "little")
                 for i in range(0, len(padded), 8))


def inject(state, block):
    return (state[0] ^ block,) + state[1:]


def hash_sfs(message, iv, absorb_constants, squeeze_constants, sbox=nonlinear):
    state = iv
    for block in padded_blocks(message):
        state = permutation(inject(state, block), absorb_constants, sbox)
    absorbed = state
    digest = bytearray()
    for i in range(4):
        digest.extend(state[0].to_bytes(8, "little"))
        if i != 3:
            state = permutation(state, squeeze_constants, sbox)
    return bytes(digest), absorbed


def check_case(label, iv, m, mp, constants, expected6, expected12, length):
    require(m != mp, f"{label}: equal messages")
    require(len(m) == len(mp) == length, f"{label}: incorrect message length")
    b, bp = padded_blocks(m), padded_blocks(mp)
    first = permutation(inject(iv, b[0]), constants)
    firstp = permutation(inject(iv, bp[0]), constants)
    require(first[1:] == firstp[1:], f"{label}: capacity mismatch")
    require(inject(first, b[1]) == inject(firstp, bp[1]),
            f"{label}: cancellation before the second call failed")
    for squeeze, expected in ((constants, expected6), (RC12, expected12)):
        h, state = hash_sfs(m, iv, constants, squeeze)
        hp, statep = hash_sfs(mp, iv, constants, squeeze)
        require(h == hp and state == statep, f"{label}: collision failed")
        require(h.hex() == expected, f"{label}: stored digest mismatch")
        for msg in (m, mp):
            require(hash_sfs(msg, iv, constants, squeeze, nonlinear_lut)[0] == h,
                    f"{label}: LUT/ANF mismatch")
    print(f"PASS {label}: {length} bytes, {len(b)} padded blocks; "
          "equal 256-bit digests with reduced and 12-round squeezing")
    return {"label": label, "message_bytes": length, "padded_blocks": len(b),
            "digest_reduced_squeeze": expected6, "digest_12r_squeeze": expected12}


def trace_pair(a, b, constants):
    """Derive all round differences and DDT weights from actual state values."""
    trace = []
    for i, c in enumerate(constants):
        alpha = difference(a, b)
        a = nonlinear((a[0], a[1], a[2] ^ c, a[3], a[4]))
        b = nonlinear((b[0], b[1], b[2] ^ c, b[3], b[4]))
        beta = difference(a, b)
        active, weight = 0, 0
        for j in range(64):
            dx = sum(((alpha[k] >> j) & 1) << (4-k) for k in range(5))
            dy = sum(((beta[k] >> j) & 1) << (4-k) for k in range(5))
            count = sum(SBOX[x] ^ SBOX[x ^ dx] == dy for x in range(32))
            require(count > 0 and count & (count - 1) == 0, "Invalid DDT entry")
            active += int(dx != 0)
            weight += 5 - (count.bit_length() - 1)
        trace.append({"round": i, "rc": f"{c:02x}", "active_sboxes": active,
                      "weight": weight,
                      "alpha": [f"{x:016x}" for x in alpha],
                      "beta": [f"{x:016x}" for x in beta]})
        a, b = linear(a), linear(b)
    return a, b, trace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="Write verified cases and derived trails")
    args = parser.parse_args()
    for v in range(32):
        state = tuple(MASK if (v >> (4 - i)) & 1 else 0 for i in range(5))
        require(nonlinear(state) == nonlinear_lut(state), "S-box truth-table mismatch")
    require(permutation((0x0000080100CC0002, 0, 0, 0, 0), RC12) == STANDARD_IV,
            "NIST initialized-state KAT failed")
    kat = hash_sfs(b"", STANDARD_IV, RC12, RC12)[0].hex()
    require(kat == "0b3be5850f2f6b98caf29f8fdea89b64a1fa70aa249b8f839bd53baa304d92b2",
            "Standard empty-message KAT failed")
    require(hash_sfs(b"", STANDARD_IV, RC12, RC12, nonlinear_lut)[0].hex() == kat,
            "Standard empty-message LUT KAT failed")
    print("PASS NIST S-box truth table, initialized state, and empty-message KAT")
    folder = Path(__file__).resolve().parent
    cases = [(i, f"witness_{i}_nist_p6.json", RC6) for i in range(1, 6)]
    cases.append((6, "witness_6_prefix6.json", PREFIX6))
    short_digests = {
        2: ("ce61b894017b242ac13b39828cc1e5e0c0fd620ae32b433403b1e1a1ffc467bf",
            "ce61b894017b242ae1b8a1373c6355f7abcd1ef15b0761fcdec1d13622467a0e"),
        4: ("6e0912c6ca5b50b7522bb394fd84da50bb27671a97fab9158104aeadf046ee72",
            "6e0912c6ca5b50b7cd7940b75b0b5427e71d83625d1b13f54bc1a6d5c5e8073e"),
    }
    summary = {"searched_witnesses": 6, "message_representations": 8,
               "witnesses": [], "cases": []}
    seen_ivs, seen_pairs, seen_digests = set(), set(), set()
    for number, name, constants in cases:
        data = json.loads((folder / name).read_text())
        require(data["rounds"] == 6, "Unexpected round count")
        require(tuple(int(c, 16) for c in data["rcs"]) == constants,
                "Unexpected round constants")
        iv = words(data["IV"])
        m, mp = bytes.fromhex(data["M1_hex"]), bytes.fromhex(data["M2_hex"])
        summary["cases"].append(check_case(f"Witness {number}", iv, m, mp, constants,
                   data["digest_p6_squeeze_nist_le"], data["digest_p12_squeeze_nist_le"], 16))
        a = inject(iv, padded_blocks(m)[0])
        b = inject(iv, padded_blocks(mp)[0])
        require(a == words(data["S1"]) and b == words(data["S2"]),
                "Stored input-state mismatch")
        require(a[1:] == b[1:], "SFS input-capacity condition failed")
        require(difference(a, b)[0] == int(data["dM0"], 16),
                "First message difference mismatch")
        pair = tuple(sorted((a, b)))
        require(iv not in seen_ivs and pair not in seen_pairs
                and data["digest_p6_squeeze_nist_le"] not in seen_digests,
                "Duplicate searched witness")
        seen_ivs.add(iv)
        seen_pairs.add(pair)
        seen_digests.add(data["digest_p6_squeeze_nist_le"])
        a, b, trace = trace_pair(a, b, constants)
        require(a == words(data["H1"]) and b == words(data["H2"]),
                "Stored output-state mismatch")
        require(difference(a, b) == (int(data["dM1"], 16), 0, 0, 0, 0),
                "Second message difference mismatch")
        summary["witnesses"].append({"number": number, "file": name,
            "raw_weight": sum(t["weight"] for t in trace), "traced_trail": trace,
            "output_difference": [f"{x:016x}" for x in difference(a, b)]})
        wrong = PREFIX6 if constants == RC6 else RC6
        require(hash_sfs(m, iv, wrong, wrong)[0] != hash_sfs(mp, iv, wrong, wrong)[0],
                "Wrong-constant negative control unexpectedly collided")
        altered = bytes([mp[0] ^ 1]) + mp[1:]
        require(hash_sfs(m, iv, constants, constants)[0]
                != hash_sfs(altered, iv, constants, constants)[0],
                "Modified-message negative control unexpectedly collided")
        if number in short_digests:
            summary["cases"].append(check_case(f"Witness {number}, derived 15-byte form",
                iv, m[:15], mp[:15], constants, *short_digests[number], 15))
    print("PASS all stored intermediate states and message differences; derived 6-round DDT traces")
    print("PASS pairwise-distinct IVs, state pairs, and digests; wrong-constant and mutation controls")
    print("VERIFIED: 6 collision witnesses, 8 message representations")
    if args.json:
        args.json.write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
