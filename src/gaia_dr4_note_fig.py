"""Figure for the Gaia DR4 short note: M_G against G-W2 for the DR4 sample with M_G > 17.

Grey: UltracoolSheet objects, which define the locus (quadratic fit, +-2.5 rms band).
Crosses: other objects not in the UltracoolSheet. Stars: the 15 with a first parallax in DR4.
Writes paper/gaia_dr4_note/fig_locus.png.
"""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


sample = read('results/gaia_dr4/singles_catwise.csv')
new = read('results/gaia_dr4/new_dr4_parallax_ucds.csv')
DROP = {'1557363701402361344', '2142538358236028160'}   # known L2; already had a DR3 parallax
new_ids = {r['source_id'] for r in new}
new15 = [r for r in new if r['source_id'] not in DROP]

ucs = np.array([[num(r['G_W2']), num(r['M_G'])] for r in sample if r['in_ucs'] == 'True'])
ucs = ucs[np.isfinite(ucs).all(1)]
other = np.array([[num(r['G_W2']), num(r['M_G'])] for r in sample
                  if r['in_ucs'] != 'True' and r['source_id'] not in new_ids])
other = other[np.isfinite(other).all(1)]
fresh = np.array([[num(r['G_W2']), num(r['M_G'])] for r in new15])

c = np.polyfit(ucs[:, 1], ucs[:, 0], 2)
rms = np.std(ucs[:, 0] - np.polyval(c, ucs[:, 1]))

fig, ax = plt.subplots(figsize=(3.6, 3.4))
m = np.linspace(ucs[:, 1].min(), ucs[:, 1].max(), 50)
ax.fill_betweenx(m, np.polyval(c, m) - 2.5 * rms, np.polyval(c, m) + 2.5 * rms, color='0.88', zorder=0)
ax.plot(np.polyval(c, m), m, 'k-', lw=0.8)
ax.scatter(ucs[:, 0], ucs[:, 1], s=8, c='0.6', label=f'UltracoolSheet ({len(ucs)})')
ax.scatter(other[:, 0], other[:, 1], s=10, marker='x', c='0.35', lw=0.7, label=f'other, not in UCS ({len(other)})')
ax.scatter(fresh[:, 0], fresh[:, 1], s=40, marker='*', c='k', label=f'first parallax in DR4 ({len(fresh)})')
ax.invert_yaxis()
ax.set_xlabel(r'$G-W2$ (mag)')
ax.set_ylabel(r'$M_G$ (mag)')
ax.legend(fontsize=6.5, loc='lower left')
fig.tight_layout()
fig.savefig('paper/gaia_dr4_note/fig_locus.png', dpi=200)
print(len(ucs), len(other), len(fresh), np.round(c, 4), round(rms, 3))
