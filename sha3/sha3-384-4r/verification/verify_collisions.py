#!/usr/bin/env python3
"""Verify the pair in abstract_4r_sha3_384_practical_collision.md.

Python 3.8+; standard library only.
The 24-round reference is checked against hashlib.sha3_384 before verifying
the first-four-round collision instances. Messages are packed LSB-first.

The permutation follows FIPS 202, Sections 3.2 and 3.3.
Round constants and rotation offsets are generated from their recurrences.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

MASK64 = (1 << 64) - 1
RATE_BITS = 832
RATE_BYTES = 104
HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def round_constants():
    lfsr = 1
    result = []
    for _ in range(24):
        value = 0
        for j in range(7):
            if lfsr & 1:
                value ^= 1 << ((1 << j) - 1)
            lfsr = ((lfsr << 1) ^ (0x71 if lfsr & 0x80 else 0)) & 255
        result.append(value)
    return result


def rotation_offsets():
    offsets = [0] * 25
    x, y = 1, 0
    for t in range(24):
        offsets[x + 5 * y] = ((t + 1) * (t + 2) // 2) % 64
        x, y = y, (2 * x + 3 * y) % 5
    return offsets


RC = round_constants()
RHO = rotation_offsets()


def rotate_left(value, shift):
    return ((value << shift) | (value >> ((64 - shift) % 64))) & MASK64


def permute(state, rounds):
    require(1 <= rounds <= 24, "Round count must lie between 1 and 24.")
    a = list(state)
    for ir in range(rounds):
        c = [a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20]
             for x in range(5)]
        d = [c[(x - 1) % 5] ^ rotate_left(c[(x + 1) % 5], 1)
             for x in range(5)]
        b = [0] * 25
        for y in range(5):
            for x in range(5):
                i = x + 5 * y
                b[y + 5 * ((2 * x + 3 * y) % 5)] = rotate_left(
                    a[i] ^ d[x], RHO[i])
        for y in range(5):
            for x in range(5):
                a[x + 5 * y] = (
                    b[x + 5 * y]
                    ^ ((~b[(x + 1) % 5 + 5 * y] & MASK64)
                       & b[(x + 2) % 5 + 5 * y]))
        a[0] ^= RC[ir]
    return a


def pad_message(message, bit_length):
    """Append '01' and pad10*1 to the exact bit string."""
    require(bit_length >= 0, "Message length must be nonnegative.")
    require(len(message) == (bit_length + 7) // 8,
            "Packed message length does not match bit_length.")
    value = int.from_bytes(message, "little")
    require(value < (1 << bit_length),
            "Unused high bits in the final byte must be zero.")
    total_bits = bit_length + 4 + (-bit_length - 4) % RATE_BITS
    value |= (1 << (bit_length + 1)) | (1 << (bit_length + 2))
    value |= 1 << (total_bits - 1)
    return value.to_bytes(total_bits // 8, "little")


def hash_message(message, bit_length, rounds=4):
    padded = pad_message(message, bit_length)
    state = [0] * 25
    for offset in range(0, len(padded), RATE_BYTES):
        for i in range(13):
            start = offset + 8 * i
            state[i] ^= int.from_bytes(padded[start:start + 8], "little")
        state = permute(state, rounds)
    return b"".join(v.to_bytes(8, "little") for v in state[:6])


def self_test():
    expected_constants = [
        0x0000000000000001, 0x0000000000008082,
        0x800000000000808a, 0x8000000080008000,
    ]
    require(RC[:4] == expected_constants, "First-four-round constants differ.")
    messages = [b"", b"abc", bytes(range(256))]
    messages += [bytes((17 * i + 91) % 256 for i in range(n))
                 for n in (1, 102, 103, 104, 105, 206, 207, 208, 209)]
    for message in messages:
        require(hash_message(message, 8 * len(message), 24)
                == hashlib.sha3_384(message).digest(),
                "24-round SHA3-384 reference comparison failed.")
    # These boundaries straddle the two-block bit and byte message formats.
    for bit_length, block_count in (
            (0, 1), (828, 1), (829, 2),
            (1656, 2), (1660, 2), (1661, 3)):
        message = bytes((bit_length + 7) // 8)
        padded = pad_message(message, bit_length)
        require(len(padded) == block_count * RATE_BYTES,
                "Padding block count differs.")
        expected_suffix = [0, 1, 1] + [0] * (8 * len(padded) - bit_length - 4) + [1]
        suffix = [(padded[i // 8] >> (i % 8)) & 1
                  for i in range(bit_length, 8 * len(padded))]
        require(suffix == expected_suffix, "Bit-oriented padding differs.")
    try:
        pad_message(b"\x10", 4)
    except ValueError:
        pass
    else:
        raise ValueError("Nonzero unused high bits were accepted.")
    return len(messages)


def decode_hex(value, label):
    require(isinstance(value, str) and len(value) % 2 == 0
            and re.fullmatch(r"[0-9a-f]*", value) is not None,
            label + " must be complete lowercase hexadecimal bytes.")
    return bytes.fromhex(value)


def marked_section(markdown, marker):
    pattern = (r"<!-- " + re.escape(marker) + r":start -->(.*?)<!-- "
               + re.escape(marker) + r":end -->")
    match = re.search(pattern, markdown, re.S)
    require(match is not None, "Missing Markdown section: " + marker)
    return match.group(1)


def verify_dataset(dataset, markdown):
    model = dataset["model"]
    expected_model = {
        "state_bits": 1600, "rate_bits": 832, "capacity_bits": 768,
        "digest_bits": 384, "rounds": [0, 1, 2, 3],
        "round_constants_hex": ["%016x" % c for c in RC[:4]],
        "iv_hex": "00" * 200,
        "lane_order": "x+5*y",
        "lane_byte_order": "little",
        "message_bit_order": "LSB-first within each byte",
        "domain_bits": "01", "padding": "pad10*1",
    }
    require(model == expected_model, "Unexpected target model.")
    model_text = marked_section(markdown, "model")
    parameters = (
        r"$IV=0^{1600}$", "832-bit rate", "768-bit capacity",
        "384-bit digest", "two padded blocks", "rounds 0–3",
        "little-endian lanes", r"lane index $x+5y$",
        "Each byte is processed LSB-first",
        "domain separation `01` followed by `pad10*1`",
        "appends the byte `86`",
        "The digest is taken from lanes 0–5 after the second absorption",
    )
    for parameter in parameters:
        require(parameter in model_text,
                "Displayed model parameter differs: " + parameter)
    constants = re.findall(r"```text\n(.*?)\n```", model_text, re.S)
    require(len(constants) == 1 and re.sub(r"\s+", "", constants[0])
            == "".join(model["round_constants_hex"]),
            "Displayed round constants differ.")
    require(len(dataset["collisions"]) == 1,
            "Expected one representative collision pair.")
    rows = []
    for pair in dataset["collisions"]:
        label = pair["id"]
        require(re.fullmatch(r"[a-z0-9_]+", label) is not None,
                "Invalid collision ID.")
        bit_length = pair["bit_length"]
        require(bit_length == 1656, "Expected two 207-byte messages.")
        first = decode_hex(pair["m_hex"], label + " M")
        second = decode_hex(pair["m_prime_hex"], label + " M prime")
        expected = decode_hex(pair["digest_hex"], label + " digest")
        require(len(expected) == 48, "Digest must contain all 384 bits.")
        require(first != second, label + " messages must differ.")
        require(all(len(pad_message(m, bit_length)) == 2 * RATE_BYTES
                    for m in (first, second)), "Expected exactly two padded blocks.")
        h1 = hash_message(first, bit_length)
        h2 = hash_message(second, bit_length)
        require(h1 == h2 == expected, label + " collision verification failed.")
        section = marked_section(markdown, "collision:" + label)
        fields = re.findall(
            r"\*\*(Message M|Message M'|Common digest) \((\d+) bytes\)\*\*"
            r"\s*```text\n([0-9a-f\s]+)\n```", section)
        require(len(fields) == 3, "Expected two messages and one digest.")
        displayed = {
            name: (int(size), re.sub(r"\s+", "", value))
            for name, size, value in fields
        }
        require(displayed == {
            "Message M": (207, pair["m_hex"]),
            "Message M'": (207, pair["m_prime_hex"]),
            "Common digest": (48, pair["digest_hex"]),
        }, label + " Markdown fields differ from the verified values.")
        rows.append({"id": label, "bit_length": bit_length,
                     "padded_blocks": 2, "distinct_messages": True,
                     "digest_hex": h1.hex(), "digest_difference_bits": 0,
                     "markdown_matches": True})
    markers = re.findall(r"<!-- collision:([a-z0-9_]+):start -->", markdown)
    require(markers == [rows[0]["id"]],
            "Expected exactly one displayed collision pair.")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=HERE / "collisions.json")
    parser.add_argument("--markdown", type=Path,
                        default=HERE.parent / "abstract_4r_sha3_384_practical_collision.md")
    parser.add_argument("--receipt", type=Path,
                        help="Optionally write a JSON verification receipt.")
    args = parser.parse_args()
    kat_count = self_test()
    print("PASS: %d hashlib comparisons and bit-padding boundary checks." % kat_count)
    dataset = json.loads(args.data.read_text(encoding="utf-8"))
    markdown = args.markdown.read_text(encoding="utf-8")
    rows = verify_dataset(dataset, markdown)
    for row in rows:
        print("PASS: %s; %d bits; complete 384-bit collision; Markdown matches."
              % (row["id"], row["bit_length"]))
    print("PASS: 1 collision pair and its displayed target parameters.")
    if args.receipt:
        receipt = {
            "model": dataset["model"],
            "hashlib_reference_tests": kat_count,
            "bit_padding_checks": True,
            "inputs_sha256": {
                "collisions.json": hashlib.sha256(args.data.read_bytes()).hexdigest(),
                args.markdown.name: hashlib.sha256(args.markdown.read_bytes()).hexdigest(),
                "verify_collisions.py": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            },
            "collisions": rows,
        }
        args.receipt.write_text(json.dumps(receipt, indent=2) + "\n",
                                encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError) as error:
        print("FAIL: " + str(error), file=sys.stderr)
        sys.exit(1)
