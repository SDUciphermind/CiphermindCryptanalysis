#!/usr/bin/env python3
"""Verify all seven 5-round Ascon-Hash256 SFS collision pairs.

Python 3.8+, standard library only. The reference uses the NIST SP 800-232
Table 6 S-box directly, little-endian absorption, 0x01 padding, and all 256
digest bits. A supplied common chaining state replaces fixed-IV initialization.
Requires only Python 3.8+ standard library.

Example from the presentation directory:
python3 verification/verify_collisions.py --markdown abstract_5r_ascon_hash256_sfs_practical_collision.md --negative-controls
"""
import argparse
import json
from pathlib import Path
import re
import sys

MASK = (1 << 64) - 1
RC12 = (0xf0, 0xe1, 0xd2, 0xc3, 0xb4, 0xa5,
        0x96, 0x87, 0x78, 0x69, 0x5a, 0x4b)
ROT = ((19, 28), (61, 39), (1, 6), (10, 17), (7, 41))
SBOX = (4, 11, 31, 20, 26, 21, 9, 2, 27, 5, 8, 18, 29, 3, 6, 28,
        30, 19, 7, 14, 0, 13, 17, 24, 16, 12, 1, 25, 22, 10, 15, 23)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def constants(rounds, mode):
    require(1 <= rounds <= 12, 'Round count must be in 1..12')
    require(mode in ('first', 'nist_last'), 'Unknown round-constant convention')
    return RC12[:rounds] if mode == 'first' else RC12[-rounds:]

def ror(x, r):
    return ((x >> r) | (x << (64 - r))) & MASK

def permute(state, rounds=5, mode='first'):
    s = list(state)
    for rc in constants(rounds, mode):
        s[2] ^= rc
        y = [0] * 5
        for j in range(64):
            x = sum(((s[k] >> j) & 1) << (4-k) for k in range(5))
            value = SBOX[x]
            for k in range(5):
                y[k] |= ((value >> (4-k)) & 1) << j
        s = [w ^ ror(w, a) ^ ror(w, b) for w, (a, b) in zip(y, ROT)]
    return s

def sfs_hash(message, iv, rounds=5, mode='first'):
    s = list(iv)
    padded = message + b'\x01' + b'\x00' * ((-len(message)-1) % 8)
    for offset in range(0, len(padded), 8):
        s[0] ^= int.from_bytes(padded[offset:offset+8], 'little')
        s = permute(s, rounds, mode)
    out = bytearray()
    for i in range(4):
        out.extend(s[0].to_bytes(8, 'little'))
        if i != 3:
            s = permute(s, rounds, mode)
    return bytes(out)

def state_after_second_absorption(message, iv, mode):
    s = list(iv)
    s[0] ^= int.from_bytes(message[:8], 'little')
    s = permute(s, 5, mode)
    s[0] ^= int.from_bytes(message[8:16], 'little')
    return s

def check_record(record, negative_controls=False):
    require(record['rounds'] == 5, 'This dataset must describe five-round instances')
    iv = [int(w, 16) for w in record['iv_words']]
    require(len(iv) == 5 and all(0 <= w <= MASK for w in iv), 'Invalid common IV')
    m = bytes.fromhex(record['message'])
    mp = bytes.fromhex(record['message_prime'])
    digest = bytes.fromhex(record['digest'])
    mode = record['rc_mode']
    require(len(m) == len(mp) == 16 and m != mp, 'Messages must be distinct and 16 bytes long')
    require(len(digest) == 32, 'Expected digest must have 256 bits')
    h, hp = sfs_hash(m, iv, 5, mode), sfs_hash(mp, iv, 5, mode)
    require(h == hp == digest, 'Full padded 256-bit digest check failed')
    require(state_after_second_absorption(m, iv, mode) ==
            state_after_second_absorption(mp, iv, mode), '320-bit state merge failed')
    if negative_controls:
        other = 'nist_last' if mode == 'first' else 'first'
        require(sfs_hash(m, iv, 5, other) != sfs_hash(mp, iv, 5, other), 'Other-constant control failed')
        require(sfs_hash(m, iv, 4, mode) != sfs_hash(mp, iv, 4, mode), 'Incorrect-round-count control failed')
        changed = bytes([mp[0] ^ 1]) + mp[1:]
        require(sfs_hash(changed, iv, 5, mode) != h, 'Modified-message control failed')
    return h

def check_markdown(path, records):
    text = path.read_text(encoding='utf-8')
    witnesses = re.findall(r'<!-- collision:([A-Za-z0-9_-]+) -->\s*(.*?)\s*'
                           r'<!-- /collision:\1 -->', text, re.S)
    require(len(witnesses) == 1, 'Expected exactly one representative Markdown witness')
    pair_id, body = witnesses[0]
    by_id = {record['id']: record for record in records}
    require(pair_id in by_id, 'Unknown displayed pair: ' + pair_id)
    record = by_id[pair_id]
    fields = re.findall(r'<!-- field:(iv_words|message|message_prime|digest) -->\s*'
                        r'```text\s*\n([0-9a-fA-F\s]+)\n```', body)
    require(len(fields) == 4 and len({key for key, _ in fields}) == 4,
            'Expected four distinct complete witness code blocks')
    require(len(re.findall(r'^```text\s*$', body, re.M)) == 4,
            'Unexpected extra witness code block')
    found = {key: re.sub(r'\s+', '', value).lower() for key, value in fields}
    expected = {'iv_words': ''.join(record['iv_words']), 'message': record['message'],
                'message_prime': record['message_prime'], 'digest': record['digest']}
    require(found == expected, 'Markdown/data mismatch for ' + pair_id)
    return pair_id

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=Path(__file__).with_name('collisions.json'))
    parser.add_argument('--markdown', type=Path, help='Also check every displayed hexadecimal value')
    parser.add_argument('--negative-controls', action='store_true')
    args = parser.parse_args()
    # NIST SP 800-232 Table 12: official precomputed Ascon-Hash256 initial state.
    kat = [0x9b1e5494e934d681, 0x4bc3a01e333751d2, 0xae65396c6b34b81a,
           0x3c7fd4a4d56a4db3, 0x1a5c464906c5976d]
    require(permute([0x0000080100cc0002, 0, 0, 0, 0], 12) == kat, 'NIST initialization KAT failed')
    data = json.loads(args.data.read_text(encoding='utf-8'))
    require(data['schema'] == 'ascon-hash256-sfs-collisions-v1', 'Unexpected dataset schema')
    records = data['pairs']
    require(bool(records) and len({r['id'] for r in records}) == len(records), 'Missing or duplicate IDs')
    seen = set()
    for record in records:
        digest = check_record(record, args.negative_controls)
        require(digest not in seen, 'Duplicate digest in the seven-instance dataset')
        seen.add(digest)
        print('[PASS] {}: {}, full 256-bit digest, 320-bit merge'.format(record['id'], record['rc_mode']))
    if args.markdown:
        pair_id = check_markdown(args.markdown, records)
        print('[PASS] Displayed {}: complete IV, messages, and digest match the verified dataset'.format(pair_id))
    if args.negative_controls:
        print('[PASS] Other constants, incorrect round counts, and modified messages reject all pairs')
    print('{} / {} collision pairs verified.'.format(len(records), len(records)))

if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as error:
        print('[FAIL] ' + str(error), file=sys.stderr)
        sys.exit(1)
