"""Digitise the zphot P(z) (orange, 'tomato') of the five Castellano+25 F200W dropouts
from the panels of their Fig. 3 (arXiv:2504.05893 source, PLOTS/SED/ALL/ALLBANDS/<id>_thumbs.png).

    python3 -I tools/digitise_castellano_pz.py <dir with the *_thumbs.png> [check_dir]

Writes data/castellano25_pz.csv: z, then P(z) per object (peak-normalised, as plotted).
Panel calibration, from the frame and ticks: z = (col - 100) / 30, P = (323 - row) / 128.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

IDS = ['17384', '9538', '84213', '107923', '118438']
TOMATO = np.array([255, 99, 71])
COLS = np.arange(101, 850)
Z = (COLS - 100) / 30


def digitise(path):
    im = np.asarray(Image.open(path).convert('RGB')).astype(int)[190:328]
    on = np.abs(im - TOMATO).max(2) < 45
    p = np.full(len(COLS), np.nan)
    for k, c in enumerate(COLS):
        rows = np.nonzero(on[:, c])[0]
        if len(rows):
            p[k] = (323 - (190 + rows.mean())) / 128
    # gaps are where later curves cover the orange one: interpolate across them
    ok = np.isfinite(p)
    p = np.interp(Z, Z[ok], p[ok])
    return np.clip(p, 0, None), ok.mean()


def check(path, p, out):
    """The digitised curve drawn in black over the original panel."""
    im = Image.open(path).convert('RGB')
    px = im.load()
    for c, v in zip(COLS, p):
        r = int(round(323 - 128 * v))
        for dr in (-1, 0, 1):
            px[int(c), r + dr] = (0, 0, 0)
    im.crop((80, 180, 870, 360)).save(out)


if __name__ == '__main__':
    src = Path(sys.argv[1])
    out = Path(__file__).resolve().parent.parent / 'data' / 'castellano25_pz.csv'
    out.parent.mkdir(exist_ok=True)
    cols = [Z]
    for i in IDS:
        p, cover = digitise(src / f'{i}_thumbs.png')
        print(f'{i}: orange found in {100 * cover:.0f}% of columns; '
              f'P(z < 7) / P(total) = {p[Z < 7].sum() / p.sum():.2f}')
        cols.append(p)
        if len(sys.argv) > 2:
            check(src / f'{i}_thumbs.png', p, Path(sys.argv[2]) / f'check_{i}.png')
    np.savetxt(out, np.column_stack(cols), delimiter=',', fmt='%.4f',
               header='Castellano+25 (arXiv:2504.05893) Fig. 3, zphot P(z), digitised; peak-normalised\n'
                      'z,' + ','.join(IDS))
    print(f'wrote {out}')
