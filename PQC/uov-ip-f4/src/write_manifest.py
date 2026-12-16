"""Write checksums after deliberate release changes."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
lines = []
for p in sorted(ROOT.rglob('*')):
    if p.is_file() and p.name != 'SHA256SUMS.txt' and '__pycache__' not in p.parts and not any(x.startswith('.') for x in p.relative_to(ROOT).parts):
        lines.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}')
(ROOT/'SHA256SUMS.txt').write_text('\n'.join(lines)+'\n')
print(f'Wrote checksums for {len(lines)} files.')
