#!/usr/bin/env python3
"""
Independent, Deterministic, Pure-Stdlib (<5ms) FIPS 202 Oracle
for 6-Round SHA3-224 Classical Collision & Near-Collision Verification.

Target Specification (NIST FIPS 202, strictly classical, single-block, standard zero IV):
- Primitive: SHA3-224 based on Keccak-f[1600] reduced to the first 6 rounds (RC_0 .. RC_5).
- Parameters: b = 1600, r = 1152 (18 lanes = 144 bytes), c = 448 (7 lanes), d = 224 (3.5 lanes = 28 bytes).
- Domain separation & padding: standard SHA-3 suffix '01' followed by pad10*1(1152, |M|+2).
  * Byte-aligned single-block message: 0 <= len(M) <= 143 bytes.
    Byte len(M) XOR= 0x06, byte 143 XOR= 0x80.
  * Bit-oriented single-block message (FIPS 202 general bitstring): 0 <= bitlen <= 1148 bits.
    Bit bitlen = 0, bit bitlen+1 = 1, bit bitlen+2 = 1, bits (bitlen+3..1150) = 0, bit 1151 = 1.
    For max single-block bitlen = 1148, top nibble (bits 60..63) of lane 17 is 0xE (0b1110).
- Digest extraction: first 224 bits = lanes 0, 1, 2 (64 bits each) + low 32 bits of lane 3
  (little-endian byte order, 28 bytes).
- Hard Red Lines:
  * NEVER report a near-collision (even Hamming distance 1) as a full 224-bit collision.
  * Output `FULL 224-BIT COLLISION VERIFIED` strictly if and only if M1 != M2, both inputs
    pass full FIPS 202 single-block zero-IV padding checks, and all 224 digest bits match.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from typing import Dict, List, Optional, Sequence, Tuple

MASK64 = (1 << 64) - 1
RATE_BITS = 1152
CAPACITY_BITS = 448
RATE_LANES = 18
CAPACITY_LANES = 7
DIGEST_BITS = 224
DIGEST_BYTES = 28
TARGET_ROUNDS = 6

# Standard FIPS 202 Keccak-f[1600] round constants (RC_0 .. RC_23)
RC: Tuple[int, ...] = (
    0x0000000000000001,
    0x0000000000008082,
    0x800000000000808A,
    0x8000000080008000,
    0x000000000000808B,
    0x0000000080000001,
    0x8000000080008081,
    0x8000000000008009,
    0x000000000000008A,
    0x0000000000000088,
    0x0000000080008009,
    0x000000008000000A,
    0x000000008000808B,
    0x800000000000008B,
    0x8000000000008089,
    0x8000000000008003,
    0x8000000000008002,
    0x8000000000000080,
    0x000000000000800A,
    0x800000008000000A,
    0x8000000080008081,
    0x8000000000008080,
    0x0000000080000001,
    0x8000000080008008,
)

# Rotation offsets indexed by lane index idx = x + 5*y
RHO_OFFSETS: Tuple[int, ...] = (
     0,  1, 62, 28, 27,
    36, 44,  6, 55, 20,
     3, 10, 43, 25, 39,
    41, 45, 15, 21,  8,
    18,  2, 61, 56, 14,
)

# Pi mapping: B[y + 5*((2*x + 3*y) % 5)] = rotl(A[x + 5*y], RHO[x + 5*y])
PI_DST: Tuple[int, ...] = tuple(
    y + 5 * ((2 * x + 3 * y) % 5)
    for y in range(5)
    for x in range(5)
)


def rotl64(val: int, shift: int) -> int:
    shift &= 63
    if shift == 0:
        return val & MASK64
    return ((val << shift) | (val >> (64 - shift))) & MASK64


def rotr64(val: int, shift: int) -> int:
    return rotl64(val, 64 - (shift & 63))


# Precompute 5-bit Chi S-box and its full 32x32 DDT
def _build_chi_ddt() -> Tuple[Tuple[int, ...], Tuple[Tuple[int, ...], ...]]:
    sbox = []
    for x in range(32):
        y = 0
        for i in range(5):
            xi = (x >> i) & 1
            x1 = (x >> ((i + 1) % 5)) & 1
            x2 = (x >> ((i + 2) % 5)) & 1
            yi = xi ^ ((x1 ^ 1) & x2)
            y |= (yi << i)
        sbox.append(y)
    ddt = [[0] * 32 for _ in range(32)]
    for din in range(32):
        for x in range(32):
            dout = sbox[x] ^ sbox[x ^ din]
            ddt[din][dout] += 1
    return tuple(sbox), tuple(tuple(row) for row in ddt)


CHI_SBOX, CHI_DDT = _build_chi_ddt()
DDT_TO_WEIGHT: Dict[int, int] = {32: 0, 8: 2, 4: 3, 2: 4}


def theta_rho_pi(state: Sequence[int]) -> List[int]:
    """Apply linear layer lambda = pi o rho o theta to a 25-lane state."""
    c = [state[x] ^ state[x + 5] ^ state[x + 10] ^ state[x + 15] ^ state[x + 20] for x in range(5)]
    d = [c[(x - 1) % 5] ^ rotl64(c[(x + 1) % 5], 1) for x in range(5)]
    out = [0] * 25
    for idx in range(25):
        x = idx % 5
        out[PI_DST[idx]] = rotl64(state[idx] ^ d[x], RHO_OFFSETS[idx])
    return out


def chi_layer(state: Sequence[int]) -> List[int]:
    """Apply nonlinear layer chi to a 25-lane state."""
    out = [0] * 25
    for y in range(5):
        base = 5 * y
        a0, a1, a2, a3, a4 = state[base : base + 5]
        out[base + 0] = a0 ^ ((~a1 & MASK64) & a2)
        out[base + 1] = a1 ^ ((~a2 & MASK64) & a3)
        out[base + 2] = a2 ^ ((~a3 & MASK64) & a4)
        out[base + 3] = a3 ^ ((~a4 & MASK64) & a0)
        out[base + 4] = a4 ^ ((~a0 & MASK64) & a1)
    return out


def keccak_round(state: Sequence[int], r: int) -> Tuple[List[int], List[int]]:
    """Run one Keccak-f round r. Returns (after_lambda, after_iota)."""
    b = theta_rho_pi(state)
    a = chi_layer(b)
    a[0] ^= RC[r]
    return b, a


def keccak_f1600(state: Sequence[int], rounds: int = 24) -> List[int]:
    st = [x & MASK64 for x in state]
    for r in range(rounds):
        _, st = keccak_round(st, r)
    return st


def keccak_f1600_trace(state: Sequence[int], rounds: int = TARGET_ROUNDS) -> Dict[str, List[List[int]]]:
    """Return full round-by-round states: alpha[0..rounds], beta[0..rounds-1]."""
    st = [x & MASK64 for x in state]
    alphas: List[List[int]] = [list(st)]
    betas: List[List[int]] = []
    for r in range(rounds):
        b, st = keccak_round(st, r)
        betas.append(b)
        alphas.append(list(st))
    return {"alpha": alphas, "beta": betas}


def bytes_to_lanes(data: bytes) -> List[int]:
    if len(data) != 200:
        raise ValueError(f"Expected 200 bytes for 25-lane state, got {len(data)}")
    return [int.from_bytes(data[8 * i : 8 * i + 8], "little") for i in range(25)]


def lanes_to_bytes(lanes: Sequence[int]) -> bytes:
    if len(lanes) != 25:
        raise ValueError(f"Expected 25 lanes, got {len(lanes)}")
    return b"".join((x & MASK64).to_bytes(8, "little") for x in lanes)


def state_to_digest224_bytes(state: Sequence[int]) -> bytes:
    """Extract standard 224-bit (28-byte) SHA3-224 digest from state."""
    return (
        (state[0] & MASK64).to_bytes(8, "little")
        + (state[1] & MASK64).to_bytes(8, "little")
        + (state[2] & MASK64).to_bytes(8, "little")
        + (state[3] & 0xFFFFFFFF).to_bytes(4, "little")
    )


def pad_sha3_224_bytes(msg: bytes) -> List[List[int]]:
    """Standard FIPS 202 multi-block padding for SHA3-224 byte message."""
    rate_bytes = RATE_BITS // 8  # 144
    buf = bytearray(msg)
    buf.append(0x06)  # domain sep '01' + start '1' of pad10*1
    while len(buf) % rate_bytes != 0:
        buf.append(0x00)
    buf[-1] ^= 0x80   # final '1' of pad10*1
    blocks = []
    for off in range(0, len(buf), rate_bytes):
        blk = bytes(buf[off : off + rate_bytes]) + b"\x00" * (200 - rate_bytes)
        blocks.append(bytes_to_lanes(blk))
    return blocks


def sha3_224_bytes(msg: bytes, rounds: int = 24) -> bytes:
    """Reference FIPS 202 SHA3-224 on arbitrary byte string for given number of rounds."""
    st = [0] * 25
    for blk in pad_sha3_224_bytes(msg):
        for i in range(RATE_LANES):
            st[i] ^= blk[i]
        st = keccak_f1600(st, rounds=rounds)
    return state_to_digest224_bytes(st)


def sha3_224_single_block_state_from_bytes(msg: bytes) -> List[int]:
    if len(msg) > 143:
        raise ValueError(f"Single-block SHA3-224 byte message must have len <= 143, got {len(msg)}")
    blocks = pad_sha3_224_bytes(msg)
    assert len(blocks) == 1
    return blocks[0]


def sha3_224_single_block_state_from_bits(msg_int: int, bitlen: int) -> List[int]:
    """Build padded single-block FIPS 202 SHA3-224 state from bitstring (LSB = bit 0)."""
    if not (0 <= bitlen <= 1148):
        raise ValueError(f"Single-block SHA3-224 bitlen must be in [0, 1148], got {bitlen}")
    if msg_int < 0 or msg_int >= (1 << bitlen):
        raise ValueError("msg_int out of range for bitlen")
    padded = msg_int
    # Domain separation '01': bit[bitlen] = 0, bit[bitlen+1] = 1
    padded |= 1 << (bitlen + 1)
    # pad10*1: bit[bitlen+2] = 1, bit[1151] = 1
    padded |= 1 << (bitlen + 2)
    padded |= 1 << 1151
    raw = padded.to_bytes(144, "little") + b"\x00" * 56
    return bytes_to_lanes(raw)


def validate_single_block_sha3_224_state(state: Sequence[int]) -> Tuple[bool, str, Optional[int]]:
    """
    Strictly validate that a 25-lane initial state is a legal NIST FIPS 202
    single-block SHA3-224 state with standard all-zero IV, domain separation '01',
    and pad10*1 padding.
    Returns (is_valid, reason, inferred_bitlen).
    """
    if len(state) != 25:
        return False, f"State must have 25 lanes, got {len(state)}", None
    for idx in range(RATE_LANES, 25):
        if (state[idx] & MASK64) != 0:
            return False, f"Capacity lane {idx} is nonzero ({state[idx]:016X}); standard all-zero IV violated", None
    # Bit 1151 must be 1 (final '1' of pad10*1)
    if ((state[17] >> 63) & 1) != 1:
        return False, "Bit 1151 (lane 17 bit 63) is 0; pad10*1 final bit violated", None
    # Scan downward from bit 1150 for the opening '1' of pad10*1
    raw_rate = int.from_bytes(b"".join((state[i] & MASK64).to_bytes(8, "little") for i in range(RATE_LANES)), "little")
    pad_start = None
    for bit_idx in range(1150, -1, -1):
        if (raw_rate >> bit_idx) & 1:
            pad_start = bit_idx
            break
    if pad_start is None or pad_start < 2:
        return False, f"No valid pad10*1 opening bit with preceding '01' domain separation (pad_start={pad_start})", None
    dom_b1 = (raw_rate >> (pad_start - 1)) & 1
    dom_b0 = (raw_rate >> (pad_start - 2)) & 1
    if (dom_b0, dom_b1) != (0, 1):
        return (
            False,
            f"Domain separation bits before pad_start={pad_start} are ({dom_b0},{dom_b1}), expected (0,1)",
            None,
        )
    bitlen = pad_start - 2
    return True, f"Valid FIPS 202 single-block SHA3-224 state (bitlen={bitlen}, byte_aligned={bitlen % 8 == 0})", bitlen


def state_xor(a: Sequence[int], b: Sequence[int]) -> List[int]:
    return [(x ^ y) & MASK64 for x, y in zip(a, b)]


def digest224_diff_info(d1: bytes, d2: bytes) -> Dict[str, object]:
    """Compute exact 224-bit Hamming distance and differing (lane, bit) positions."""
    if len(d1) != DIGEST_BYTES or len(d2) != DIGEST_BYTES:
        raise ValueError("Digests must be 28 bytes (224 bits)")
    xor_bytes = bytes(x ^ y for x, y in zip(d1, d2))
    hw = sum(bin(b).count("1") for b in xor_bytes)
    positions: List[Dict[str, int]] = []
    for byte_i, bv in enumerate(xor_bytes):
        if bv:
            for bit_in_byte in range(8):
                if (bv >> bit_in_byte) & 1:
                    bit_pos = byte_i * 8 + bit_in_byte
                    positions.append({"bit": bit_pos, "lane": bit_pos // 64, "z": bit_pos % 64})
    return {
        "hamming_weight": hw,
        "xor_hex": xor_bytes.hex(),
        "diff_positions": positions,
        "is_full_collision": hw == 0,
    }


def chi_transition_stats(beta: Sequence[int], alpha_next: Sequence[int]) -> Dict[str, object]:
    """Verify beta -> alpha_next through chi, returning compatibility, active S-boxes, DDT histogram, and weight."""
    active_sboxes = 0
    weight = 0
    ddt_hist = {2: 0, 4: 0, 8: 0}
    incompatible = []
    for y in range(5):
        base = 5 * y
        b0, b1, b2, b3, b4 = beta[base : base + 5]
        a0, a1, a2, a3, a4 = alpha_next[base : base + 5]
        for z in range(64):
            din = (
                ((b0 >> z) & 1)
                | (((b1 >> z) & 1) << 1)
                | (((b2 >> z) & 1) << 2)
                | (((b3 >> z) & 1) << 3)
                | (((b4 >> z) & 1) << 4)
            )
            dout = (
                ((a0 >> z) & 1)
                | (((a1 >> z) & 1) << 1)
                | (((a2 >> z) & 1) << 2)
                | (((a3 >> z) & 1) << 3)
                | (((a4 >> z) & 1) << 4)
            )
            cnt = CHI_DDT[din][dout]
            if cnt == 0:
                incompatible.append((y, z, din, dout))
            elif din != 0:
                active_sboxes += 1
                ddt_hist[cnt] += 1
                weight += DDT_TO_WEIGHT[cnt]
    return {
        "compatible": len(incompatible) == 0,
        "incompatible_count": len(incompatible),
        "incompatible_sample": incompatible[:10],
        "active_sboxes": active_sboxes,
        "weight": weight,
        "ddt_hist": ddt_hist,
    }


def digest224_last_round_min_weight(beta_last: Sequence[int]) -> Dict[str, object]:
    """
    For a given input difference beta_5 to the final chi_5, compute:
    - minimum achievable differing bits in the 224-bit digest (lanes 0,1,2 and low 32 bits of lane 3),
    - minimum propagation weight (sum of -log2 Pr over S-boxes of plane y=0) to achieve that minimum
      differing bit count, AND exact probability of hitting the minimum-diff digest class!
    Wait: for each slice z in 0..63 of plane y=0, let mask_z = 0b01111 (4 bits: x=0,1,2,3) for z < 32
    and mask_z = 0b00111 (3 bits: x=0,1,2) for z >= 32.
    For each din_z, find min_{dout: DDT[din_z][dout]>0} popcount(dout & mask_z),
    and sum DDT[din_z][dout]/32 over all dout attaining that minimum (and also max single-trail prob).
    """
    min_diff_bits = 0
    forced_diff_slices: List[Dict[str, object]] = []
    sum_min_single_weight = 0
    total_neglog2_prob_exact = 0.0
    active_digest_sboxes = 0
    import math

    for z in range(64):
        din = (
            ((beta_last[0] >> z) & 1)
            | (((beta_last[1] >> z) & 1) << 1)
            | (((beta_last[2] >> z) & 1) << 2)
            | (((beta_last[3] >> z) & 1) << 3)
            | (((beta_last[4] >> z) & 1) << 4)
        )
        mask = 0x0F if z < 32 else 0x07
        if din != 0:
            active_digest_sboxes += 1
        compat = [(dout, CHI_DDT[din][dout]) for dout in range(32) if CHI_DDT[din][dout] > 0]
        best_hw = min(bin(dout & mask).count("1") for dout, _ in compat)
        best_entries = [(dout, cnt) for dout, cnt in compat if bin(dout & mask).count("1") == best_hw]
        prob_class = sum(cnt for _, cnt in best_entries) / 32.0
        # Best single-trail weight among optimal-hw outputs
        best_single_cnt = max(cnt for _, cnt in best_entries)
        single_w = DDT_TO_WEIGHT[best_single_cnt]
        # Note: if ALL outputs of din have the same masked value (prob_class == 1.0), effective weight is 0!
        min_diff_bits += best_hw
        sum_min_single_weight += single_w
        if prob_class < 1.0:
            total_neglog2_prob_exact += -math.log2(prob_class)
        if best_hw > 0:
            forced_diff_slices.append({
                "z": z,
                "din": din,
                "mask": mask,
                "min_hw": best_hw,
                "prob_class": prob_class,
                "optimal_douts": [dout for dout, _ in best_entries],
            })
    return {
        "min_digest_diff_bits": min_diff_bits,
        "forced_diff_slices": forced_diff_slices,
        "active_y0_sboxes": active_digest_sboxes,
        "min_digest_class_weight": round(total_neglog2_prob_exact, 6),
        "sum_min_single_trail_weight": sum_min_single_weight,
    }


def verify_pair_states(
    state1: Sequence[int],
    state2: Sequence[int],
    rounds: int = TARGET_ROUNDS,
) -> Dict[str, object]:
    """Verify a pair of 25-lane initial states for 6-round SHA3-224."""
    t0 = time.perf_counter()
    v1, msg1, bl1 = validate_single_block_sha3_224_state(state1)
    v2, msg2, bl2 = validate_single_block_sha3_224_state(state2)
    distinct = list(state1) != list(state2)

    tr1 = keccak_f1600_trace(state1, rounds=rounds)
    tr2 = keccak_f1600_trace(state2, rounds=rounds)

    d1 = state_to_digest224_bytes(tr1["alpha"][rounds])
    d2 = state_to_digest224_bytes(tr2["alpha"][rounds])
    diff_info = digest224_diff_info(d1, d2)

    round_trace = []
    for r in range(rounds):
        da = state_xor(tr1["alpha"][r], tr2["alpha"][r])
        db = state_xor(tr1["beta"][r], tr2["beta"][r])
        da_next = state_xor(tr1["alpha"][r + 1], tr2["alpha"][r + 1])
        # Verify lambda linearity on difference
        assert db == theta_rho_pi(da), f"Linearity mismatch at round {r}"
        stats = chi_transition_stats(db, da_next)
        assert stats["compatible"], f"Impossible chi transition at round {r}"
        round_trace.append({
            "round": r,
            "active_sboxes_beta": stats["active_sboxes"],
            "weight": stats["weight"],
            "ddt_hist": stats["ddt_hist"],
            "hamming_alpha_in": sum(bin(x).count("1") for x in da),
            "hamming_beta": sum(bin(x).count("1") for x in db),
            "hamming_alpha_out": sum(bin(x).count("1") for x in da_next),
        })

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    full_verified = bool(v1 and v2 and distinct and rounds == TARGET_ROUNDS and diff_info["is_full_collision"])

    return {
        "rounds": rounds,
        "valid_m1": v1,
        "valid_m1_detail": msg1,
        "bitlen_m1": bl1,
        "valid_m2": v2,
        "valid_m2_detail": msg2,
        "bitlen_m2": bl2,
        "distinct_messages": distinct,
        "digest1_hex": d1.hex(),
        "digest2_hex": d2.hex(),
        "digest_diff": diff_info,
        "round_trace": round_trace,
        "elapsed_ms": round(elapsed_ms, 3),
        "status": "FULL 224-BIT COLLISION VERIFIED" if full_verified else (
            f"NEAR-COLLISION ({diff_info['hamming_weight']}-BIT DIFF)" if (v1 and v2 and distinct) else "INVALID INPUT"
        ),
    }


def verify_pair_bytes(m1: bytes, m2: bytes, rounds: int = TARGET_ROUNDS) -> Dict[str, object]:
    s1 = sha3_224_single_block_state_from_bytes(m1)
    s2 = sha3_224_single_block_state_from_bytes(m2)
    return verify_pair_states(s1, s2, rounds=rounds)


def self_test_nist_kat() -> Dict[str, object]:
    """100% verify 24-round implementation against hashlib.sha3_224 (NIST FIPS 202 KATs)."""
    t0 = time.perf_counter()
    test_vectors = [
        b"",
        b"abc",
        b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq",
        bytes(range(143)),
        bytes(range(144)),
        bytes(range(200)),
        b"A" * 142,
        b"A" * 143,
        b"A" * 144,
        b"A" * 288,
        b"The quick brown fox jumps over the lazy dog",
    ]
    for idx, msg in enumerate(test_vectors):
        got = sha3_224_bytes(msg, rounds=24)
        exp = hashlib.sha3_224(msg).digest()
        if got != exp:
            raise AssertionError(f"KAT #{idx} (len={len(msg)}) FAILED: got={got.hex()} exp={exp.hex()}")
    # Also verify single-block bit-oriented matches byte-oriented for byte-aligned lengths
    for msg in [b"", b"abc", bytes(range(143))]:
        st_b = sha3_224_single_block_state_from_bytes(msg)
        st_bit = sha3_224_single_block_state_from_bits(int.from_bytes(msg, "little"), len(msg) * 8)
        assert st_b == st_bit, f"Bit/byte single-block mismatch for len={len(msg)}"
        ok, _, bl = validate_single_block_sha3_224_state(st_b)
        assert ok and bl == len(msg) * 8
    # Verify max bitlen = 1148 passes validation
    st_1148 = sha3_224_single_block_state_from_bits((1 << 1148) - 1, 1148)
    ok, _, bl = validate_single_block_sha3_224_state(st_1148)
    assert ok and bl == 1148 and ((st_1148[17] >> 60) == 0xE)

    # Benchmark single 6-round pair verification time
    t_pair = time.perf_counter()
    res_pair = verify_pair_bytes(b"test1", b"test2", rounds=TARGET_ROUNDS)
    pair_ms = (time.perf_counter() - t_pair) * 1000.0
    total_ms = (time.perf_counter() - t0) * 1000.0
    return {
        "kat_vectors_passed": len(test_vectors),
        "kat_24r_matches_hashlib": True,
        "single_6r_pair_verify_ms": round(pair_ms, 3),
        "total_selftest_ms": round(total_ms, 3),
        "sample_pair_status": res_pair["status"],
    }


def parse_lanes_arg(text: str) -> List[int]:
    """Parse 25 hex lanes (separated by whitespace, commas, or '|') or 18 rate lanes (auto zero capacity)."""
    tokens = [t.strip() for t in text.replace("|", " ").replace(",", " ").split() if t.strip()]
    lanes = [int(t.replace("-", "0"), 16) for t in tokens]
    if len(lanes) == 18:
        lanes.extend([0] * 7)
    if len(lanes) != 25:
        raise ValueError(f"Expected 18 or 25 hex lanes, got {len(lanes)}")
    return lanes


def main() -> None:
    parser = argparse.ArgumentParser(description="Locked FIPS 202 6-round SHA3-224 Oracle")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("selftest", help="Run 24-round NIST FIPS 202 KAT & 6r timing self-test")

    p_hex = sub.add_parser("verify-bytes", help="Verify two single-block messages given as hex strings")
    p_hex.add_argument("m1_hex")
    p_hex.add_argument("m2_hex")
    p_hex.add_argument("--rounds", type=int, default=TARGET_ROUNDS)

    p_lanes = sub.add_parser("verify-lanes", help="Verify two 25-lane (or 18-lane) initial states from JSON file")
    p_lanes.add_argument("json_file", help="JSON file containing {'m1_lanes': [...], 'm2_lanes': [...]}")
    p_lanes.add_argument("--rounds", type=int, default=TARGET_ROUNDS)

    args = parser.parse_args()

    if args.cmd == "selftest":
        res = self_test_nist_kat()
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "verify-bytes":
        m1 = bytes.fromhex(args.m1_hex)
        m2 = bytes.fromhex(args.m2_hex)
        res = verify_pair_bytes(m1, m2, rounds=args.rounds)
        print(json.dumps(res, indent=2))
        if res["status"] == "FULL 224-BIT COLLISION VERIFIED":
            print("FULL 224-BIT COLLISION VERIFIED")
        return

    if args.cmd == "verify-lanes":
        with open(args.json_file, "r", encoding="utf-8") as f:
            obj = json.load(f)
        def _coerce(v):
            if isinstance(v, str):
                return parse_lanes_arg(v)
            return [int(x, 16) if isinstance(x, str) else int(x) for x in v]
        s1 = _coerce(obj["m1_lanes"])
        s2 = _coerce(obj["m2_lanes"])
        if len(s1) == 18:
            s1 = s1 + [0] * 7
        if len(s2) == 18:
            s2 = s2 + [0] * 7
        res = verify_pair_states(s1, s2, rounds=args.rounds)
        print(json.dumps(res, indent=2))
        if res["status"] == "FULL 224-BIT COLLISION VERIFIED":
            print("FULL 224-BIT COLLISION VERIFIED")
        return


if __name__ == "__main__":
    main()
