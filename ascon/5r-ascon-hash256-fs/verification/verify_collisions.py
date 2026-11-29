#!/usr/bin/env python3
"""Verify the displayed FS pair and all 37 archived 5-round FS pairs.

Python standard library only. IVs are BEFORE the initial p[5] call. The rate
is 64 bits, loading/squeezing is little-endian, padding appends byte 0x01 and
zero bytes to a multiple of eight, and every permutation uses the same five
round constants.
"""
import argparse
import json
from pathlib import Path
import re

MASK64 = (1 << 64) - 1
SBOX = (4,11,31,20,26,21,9,2,27,5,8,18,29,3,6,28,
        30,19,7,14,0,13,17,24,16,12,1,25,22,10,15,23)
ROTATIONS = ((19,28),(61,39),(1,6),(10,17),(7,41))
CONSTANTS = (0x87,0x78,0x69,0x5a,0x4b)
HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rotate_right(value, distance):
    return ((value >> distance) | (value << (64-distance))) & MASK64


def permute(state, constants=CONSTANTS, with_trace=False):
    state=list(state);trace=[]
    require(len(state)==5 and all(0<=x<=MASK64 for x in state), 'Invalid state')
    for rc in constants:
        before=list(state)
        state[2]^=rc
        output=[0]*5
        for c in range(64):
            x=sum(((state[w]>>c)&1)<<(4-w) for w in range(5))
            y=SBOX[x]
            for w in range(5):output[w]|=((y>>(4-w))&1)<<c
        state=[v^rotate_right(v,a)^rotate_right(v,b)
               for v,(a,b) in zip(output,ROTATIONS)]
        trace.append((before,output,list(state)))
    return (state,trace) if with_trace else state


def padded_blocks(message):
    padded=message+b'\x01'+b'\x00'*((7-len(message))%8)
    return [int.from_bytes(padded[i:i+8],'little') for i in range(0,len(padded),8)]


def hash_fs(iv, message, constants=CONSTANTS):
    state=permute(iv,constants)
    for block in padded_blocks(message):
        state[0]^=block
        state=permute(state,constants)
    digest=bytearray()
    for j in range(4):
        digest.extend(state[0].to_bytes(8,'little'))
        if j<3:state=permute(state,constants)
    return bytes(digest)


def words(hex_words):
    return [int(x,16) for x in hex_words]


def check_displayed_pair(witness):
    text=(HERE.parent/'abstract_5r_ascon_hash256_fs_practical_collision.md').read_text(encoding='utf-8')
    part=text.split('<!-- collision:fs-w299-01:start -->')[1].split('<!-- collision:fs-w299-01:end -->')[0]
    expected={'iv_a':''.join(witness['iv_a']), 'iv_b':''.join(witness['iv_b']),
              'message_a':witness['message_a'], 'message_b':witness['message_b'],
              'digest':witness['digest']}
    for label,value in expected.items():
        row=re.search(r'<!-- collision-field:'+re.escape(label)+r' -->\s*```text\s*\n(.*?)\n```',part,re.S)
        require(row is not None, 'Missing displayed field: '+label)
        actual=re.sub(r'\s','',row.group(1))
        require(actual==value, 'Displayed value differs from JSON: '+label)


def verify(data):
    require(data['round_constants']==[f'{c:02x}' for c in CONSTANTS], 'Wrong constants')
    require(data['rounds']==5 and data['iv_position']=='before_initial_permutation', 'Wrong model')
    seen=set();counts={};representative=None
    for witness in data['witnesses']:
        a,b=words(witness['iv_a']),words(witness['iv_b'])
        ma,mb=bytes.fromhex(witness['message_a']),bytes.fromhex(witness['message_b'])
        require(a!=b and a[0]==b[0], 'FS IV conditions fail')
        require(ma!=mb and len(ma)==len(mb)==8, 'Distinct one-block messages required')
        delta=[x^y for x,y in zip(a,b)]
        trail=data['trails'][witness['trail']]
        require(delta==words(trail[0]['dx']), 'Prescribed IV difference mismatch')
        pa,ta=permute(a,with_trace=True);pb,tb=permute(b,with_trace=True)
        for j,row in enumerate(trail):
            require([x^y for x,y in zip(ta[j][0],tb[j][0])]==words(row['dx']), 'Input trail mismatch')
            require([x^y for x,y in zip(ta[j][1],tb[j][1])]==words(row['dy']), 'Output trail mismatch')
        require(pa[1:]==pb[1:], 'Capacity does not collide')
        pa[0]^=int.from_bytes(ma,'little');pb[0]^=int.from_bytes(mb,'little')
        require(pa==pb, 'Full states do not merge after message absorption')
        ha,hb=hash_fs(a,ma),hash_fs(b,mb)
        require(ha==hb and ha.hex()==witness['digest'], 'Digest verification failed')
        identity=tuple(sorted((tuple(a),tuple(b))))
        require(identity not in seen, 'Duplicate IV pair')
        seen.add(identity);counts[witness['trail']]=counts.get(witness['trail'],0)+1
        if witness['id']=='fs-w299-01':representative=witness
    require(representative is not None and len(seen)==37, 'Incomplete witness bundle')
    check_displayed_pair(representative)
    iv=words(representative['iv_a']);message=bytes.fromhex(representative['message_a'])
    mutated=bytes([message[0]^1])+message[1:]
    require(hash_fs(iv,mutated).hex()!=representative['digest'], 'Message negative control failed')
    altered=(CONSTANTS[0]^1,)+CONSTANTS[1:]
    require(hash_fs(iv,message,altered).hex()!=representative['digest'], 'Constant negative control failed')
    return {'verified_fs_pairs':len(seen),'by_trail':counts,'displayed_pair':'fs-w299-01',
            'displayed_digest':representative['digest'],'full_trails_checked':37,
            'negative_controls_passed':['message bit flip','round constant change']}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,default=HERE/'fs_collisions.json')
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    result=verify(json.loads(args.data.read_text(encoding='utf-8')))
    rendered=json.dumps(result,indent=2)+'\n'
    if args.report:args.report.write_text(rendered,encoding='utf-8')
    print(rendered,end='')


if __name__=='__main__':main()
