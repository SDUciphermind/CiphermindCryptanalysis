"""Plot manuscript resource estimates; work and storage have separate axes."""
import json
import os
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR', '/tmp/f4-release-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT/'data/results.json').read_text())['trace'][:3]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42,
                     'svg.fonttype': 'none', 'font.size': 10})
fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.7))
names = ['Direct affine F4', 'One guess, separate runs', 'Learning + replay']
colors = ['#647c8a', '#b8c6ce', '#49865b']
for ax, key, title, lo, hi in zip(axes,
        ['field_ops', 'coefficient_bits'],
        ['Matrix work', 'Peak coefficient storage'], [125, 90], [137, 99]):
    values = [r[key] for r in data]
    ax.barh(range(3), [v-lo for v in values], left=lo, color=colors, height=.52)
    ax.set_yticks(range(3), names if ax is axes[0] else ['', '', ''])
    ax.invert_yaxis()
    ax.set_xlim(lo, hi)
    ax.set_title(title, loc='left', weight='bold', pad=15)
    ax.set_xlabel('log2(field operations)' if key == 'field_ops' else 'log2(coefficient bits)')
    for i, v in enumerate(values):
        ax.text(v+.18, i, f'{v:.2f}', va='center', fontsize=10)
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.grid(axis='x', alpha=.15)
    ax.set_axisbelow(True)
fig.text(.5, .035, 'uov-Ip: (q, n, m) = (256, 119, 45), omega = 2.81. Axes start above zero.',
         ha='center', fontsize=9, color='#44515b')
fig.tight_layout(rect=(0,.10,1,1), w_pad=2.8)
for ext in ('pdf', 'png', 'svg'):
    fig.savefig(ROOT/f'figures/fig2_uov_matrix_resources.{ext}', dpi=180)
