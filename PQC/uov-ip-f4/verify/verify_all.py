"""Verify release consistency and arithmetic, not F4 execution or Lean proofs."""
import hashlib
import json
import math
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))
from recompute_summary import records


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    d = json.loads((ROOT/'data/results.json').read_text())
    require(d == records(), 'Packaged data differs from source extraction.')
    require((len(d['applications']),len(d['experiments']),len(d['trace'])) == (16,8,5),
            'Unexpected table coverage.')
    require(d['applications'][0]['f4_upper'] == 136.05, 'Headline mismatch.')
    print('PASS: 16 application, 8 experiment and 5 matrix-cost rows match manuscript sources.')
    a = d['arithmetic']
    require(abs(a['rounded_stage_sum']-128.9645)<.01, 'Stage sum inconsistent with rounding.')
    require(all(round(x,2)==136.05 for x in a['gate_interval']), 'Gate interval rounding failed.')
    require(round(a['change_order_log2'],2)==118.09, 'Change-of-order exponent mismatch.')
    require(round(100*a['hypothesis_probability'],2)==84.18, 'Probability mismatch.')
    require(round(a['lefschetz_exponent'],4)==3.5649, 'Lefschetz exponent mismatch.')
    require(round(a['storage_ratio'],1)==10.0, 'Storage ratio mismatch.')
    for r in d['experiments']:
        require(r['failing_ops'] < r['model_ops'], 'Experimental cost exceeds model table.')
        require(max(r['passing_peak'],r['failing_peak'])<=r['bound_peak'], 'Width table mismatch.')
    print('PASS: stage sum, gate conversion, storage, probability and theoretical arithmetic.')
    abstract=(ROOT/'abstract_uov_ip_f4_matrix_complexity.md').read_text()
    body=abstract.split('<!-- abstract:start -->')[1].split('<!-- abstract:end -->')[0]
    words=len(re.sub(r'\$[^$]*\$', '', body).split())
    require(100<=words<=200, f'Abstract has {words} non-formula words.')
    checked=0
    for p in ROOT.rglob('*.md'):
        if 'sources' in p.relative_to(ROOT).parts or any(x.startswith('.') for x in p.relative_to(ROOT).parts):
            continue
        content=p.read_text()
        require(not re.search(r'[\u4e00-\u9fff]',content), f'Non-English prose in {p.name}.')
        require('\\(' not in content and '\\[' not in content, f'Math delimiter in {p.name}.')
        for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',content):
            if '://' in target or target.startswith('mailto:'):
                continue
            path, _, anchor = target.partition('#')
            dest = (p.parent/path).resolve() if path else p
            require(dest.exists(), f'Broken link: {p.name}: {target}')
            if anchor:
                require(f'id="{anchor}"' in dest.read_text(), f'Missing anchor: {target}')
            checked += 1
    print(f'PASS: abstract length {words} words excluding formulas; {checked} local links.')
    listed=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        digest, rel=line.split('  ',1)
        p=(ROOT/rel).resolve()
        require(p.is_relative_to(ROOT), 'Manifest path escapes release.')
        require(hashlib.sha256(p.read_bytes()).hexdigest()==digest, f'Checksum mismatch: {rel}')
        listed.add(rel)
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
            if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts and not any(x.startswith('.') for x in p.relative_to(ROOT).parts)}
    require(actual==listed, 'Manifest does not cover the exact release file set.')
    print(f'PASS: integrity of all {len(listed)} release files.')
    print('Scope: source consistency and elementary arithmetic; no solver or Lean execution.')


if __name__ == '__main__':
    main()
