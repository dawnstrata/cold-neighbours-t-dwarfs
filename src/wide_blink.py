"""W2 blinks and per-visit centroid motions for wide-net shortlist objects, using src/blink.py unchanged.

blink.py looks names up in results/candidates.csv and results/highlat/candidates.csv; this wrapper points those two
reads at results/wide/shortlist/shortlist.csv, and writes to docs/blinks_wide/ and results/wide/shortlist/blink_centroids.csv.

  .venv/bin/python src/wide_blink.py J045525.86+531403.3 [...]
  .venv/bin/python src/wide_blink.py --fit
"""
import builtins, os, sys
os.environ.setdefault('CNS_BLINK_DIR', 'docs/blinks_wide')
os.environ.setdefault('CNS_BLINK_CSV', 'results/wide/shortlist/blink_centroids.csv')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blink  # noqa: E402

SHORT = os.path.join(blink.H, os.environ.get('CNS_WIDE_SHORT', 'results/wide/shortlist/shortlist.csv'))   # or nwfail_candidates.csv


def _open(path, *a, **k):
    p = str(path).replace(os.sep, '/')
    if p.endswith('results/candidates.csv') or p.endswith('results/highlat/candidates.csv'):
        path = SHORT
    return builtins.open(path, *a, **k)


blink.open = _open
if __name__ == '__main__':
    os.chdir(blink.H)
    blink.fit(blink.BCSV) if sys.argv[1:2] == ['--fit'] else blink.main(sys.argv[1:])
