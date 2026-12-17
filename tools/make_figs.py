"""Figures for the Cosmology Talks deck, redrawn from the paper scripts
(~/code/evstats/example/observables) as single panels sized for a square slide.

    ~/venvs/synth/bin/python tools/make_figs.py [name ...]

Writes public/figures/<name>.png; with no arguments it makes all of them.
"""
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import h5py
import matplotlib
import numpy as np

matplotlib.use('Agg')
import astropy.units as u  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from evstats import evs  # noqa: E402
from evstats.stats import compute_conf_ints, eddington_bias  # noqa: E402
from evstats.stellar import apply_fs_distribution  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'public' / 'figures'
EX = Path('/home/chris/code/evstats/example')
PAPERS = Path('/home/chris/Documents/papers')
plt.style.use(HERE / 'matplotlibrc.txt')

with h5py.File(EX / 'data/evs_all.h5') as hf:
    log10m, f, F, N, z = (hf[k][:] for k in ('log10m', 'f', 'F', 'N', 'z'))

F_B = 0.16
WHOLE_SKY = 41252.96 * u.deg**2
GRID = 'bpass-2.2.1-bin_chabrier03-0.1,300.0_cloudy-c23.01-sps'
FID = 'Exponential_tau-0.1'
GREENS = [plt.get_cmap('Greens')(x) for x in (0.7, 0.45, 0.25)]  # 3, 2, 1 sigma
REDS = ['brown', 'lightcoral', 'mistyrose']                        # Lovell+23 scheme
FLUX = r'$\log_{10}(F_\nu \,/\, \mathrm{nJy})$'
MASS = r'$\log_{10}(M^{\star}_{\mathrm{max}} \,/\, \mathrm{M_{\odot}})$'
PHOTZ = dict(fmt='o', c='crimson', mfc='white', mew=1.6, ms=8, lw=1.3, zorder=5)
SPECZ = dict(fmt='o', c='crimson', ms=9, lw=1.3, zorder=5)
BOX = dict(boxstyle='round,pad=0.25', fc='white', ec='none', alpha=0.85)


def ab_to_njy(mag):
    return 3631e9 * 10**(-0.4 * mag)


def log(a):
    return np.log10(np.where(a > 0, a, 1e-30))


@lru_cache
def evs_pdfs(area_arcmin2):
    """Halo EVS PDF per redshift shell, and the stellar mass PDF (lognormal f_star)."""
    phi = evs.apply_fsky(N, f, F, area_arcmin2 / WHOLE_SKY.to_value(u.arcmin**2))
    return phi, np.vstack([apply_fs_distribution(p, log10m, f_b=F_B) for p in phi])


def arcmin2(area):
    return float(area.to_value(u.arcmin**2))


def mass_limits(area):
    """Stellar mass intervals (columns -3..+3 sigma) and the f_star = 1, +3 sigma limit."""
    phi, pdf = evs_pdfs(arcmin2(area))
    return compute_conf_ints(pdf, log10m), compute_conf_ints(phi, log10m)[:, 6] + np.log10(F_B)


def flux_limits(area, band, sfh=FID, grid=GRID):
    """As mass_limits, in log10 nJy: flux is linear in stellar mass at fixed z."""
    phi, pdf = evs_pdfs(arcmin2(area))
    fpm = np.loadtxt(EX / f'observables/data/flux_per_mass_NIRCam.{band}_{sfh}_{grid}.txt')
    ci = np.vstack([compute_conf_ints(pdf[i], log10m, 10**log10m * fpm[i]) for i in range(len(z))])
    fs1 = 10**(compute_conf_ints(phi, log10m)[:, 6] + np.log10(F_B)) * fpm
    return log(ci), log(fs1)


def draw_bands(ax, ci, fs1, colors=GREENS, zmin=0):
    m = z >= zmin  # the predictions are only defined for z > 2 (paper Sec. 2.2)
    for k, c in enumerate(colors):
        ax.fill_between(z[m], ci[m, k], ci[m, 6 - k], color=c, lw=0, zorder=1)
    ax.plot(z[m], ci[m, 3], ls=':', c='k', lw=2.2, zorder=3)
    ax.plot(z[m], fs1[m], ls='--', c='k', lw=1.5, zorder=3)


def band_legend(ax, extra=(), colors=GREENS, med=r'$\mathrm{med}(F_\nu^{\max})$', **kw):
    h = [plt.Line2D([], [], color=c, lw=8) for c in colors[::-1]]
    h += [plt.Line2D([], [], c='k', ls=':', lw=2.2), plt.Line2D([], [], c='k', ls='--', lw=1.5)]
    lab = [r'$1\sigma$', r'$2\sigma$', r'$3\sigma$', med, r'$f_\star = 1$; $+3\sigma$']
    for handle, label in extra:
        h.append(handle)
        lab.append(label)
    kw = dict(loc='upper right', markerfirst=False, alignment='right', handlelength=1.8) | kw
    return ax.legend(h, lab, **kw)


def corner(ax, text, x=0.03, y=0.03, **kw):
    ax.text(x, y, text, transform=ax.transAxes, va='bottom', ha='left', **kw)


def save(fig, name):
    fig.savefig(OUT / f'{name}.png')
    plt.close(fig)
    print(f'wrote public/figures/{name}.png')


# ---- observed samples (as in the paper scripts) -----------------------------

# Casey+24 COSMOS-Web, bagpipes redshifts, aperture photometry (nJy)
CASEY_Z = np.array([9.69, 12.08, 11.46, 11.46, 9.15, 9.82, 10.20, 11.19, 10.63, 13.2, 13.4, 14.0])
CASEY_ZERR = np.array([[0.25, 0.16, 0.04, 0.23, 0.35, 0.45, 0.54, 0.3, 0.46, 0.9, 1.2, 2.4],
                       [0.24, 0.13, 0.43, 0.28, 0.29, 0.22, 0.51, 0.31, 0.52, 0.6, 0.7, 1.1]])
CASEY = {
    'F150W': (np.array([60.1, 12.1, 26.2, 18.7, 22.5, 37.1, 24.3, 20.6, 20.8, 0.0, 2.4, 3.4]),
              np.array([7.1, 6.3, 6.3, 6.4, 6.7, 6.5, 6.3, 6.8, 6.3, 0.0, 7.5, 6.3])),
    'F277W': (np.array([67.4, 56.2, 82.0, 94.2, 29.3, 46.3, 41.0, 43.5, 39.2, 44.6, 44.9, 27.8]),
              np.full(12, 3.5)),
    'F444W': (np.array([92.3, 47.3, 80.3, 142.5, 89.7, 58.4, 47.1, 44.5, 45.7, 27.1, 32.2, 21.1]),
              np.full(12, 3.9)),
}

# Perez-Gonzalez+25 MIDIS + NGDEEP: eazy redshifts, F356W AB, and masses (BC03, BPASS)
PG_Z = np.array([18.4, 17.4, 17.3, 18.0, 17.5, 16.8, 25.7, 25.1, 25.6])
PG_ZERR = np.array([[1.5, 1.1, 0.2, 1.5, 2.4, 0.8, 1.4, 1.0, 1.6],
                    [1.5, 1.4, 1.1, 1.7, 2.3, 2.4, 1.8, 1.5, 1.5]])
PG_MAG = np.array([31.26, 31.84, 30.12, 30.60, 30.76, 29.89, 30.48, 31.14, 31.07])
PG_MAGERR = np.array([0.16, 0.29, 0.07, 0.12, 0.18, 0.15, 0.10, 0.16, 0.11])
PG_BC03 = np.array([7.5, 6.5, 7.3, 7.7, 6.7, 8.3, 7.1, 6.8, 7.9])
PG_BC03_ERR = np.array([[0.5, 0.1, 0.2, 0.3, 0.5, 0.2, 0.5, 0.1, 0.6],
                        [0.5, 0.6, 0.2, 0.6, 0.6, 0.2, 0.6, 0.1, 0.6]])
PG_BPASS = np.array([5.9, 5.9, 5.6, 6.8, 6.2, 6.8, 5.6, 6.5, 6.3])
PG_BPASS_ERR = np.array([[0.1, 0.1, 0.2, 0.1, 0.1, 0.1, 0.2, 0.1, 0.3],
                         [0.4, 0.4, 0.2, 0.6, 0.3, 0.1, 0.4, 0.1, 0.7]])

# Castellano+25 ASTRODEEP-JWST, the five reference F200W dropouts (F356W AB)
CA_Z = np.array([17.2, 16.1, 15.6, 16.3, 17.1])
CA_MAG = np.array([27.11, 28.90, 28.14, 25.48, 27.86])
CA_MAGERR = np.array([0.08, 0.13, 0.18, 0.10, 0.19])

# McLeod+26, spectroscopically confirmed: JADES-GS-z14-1 (Carniani+24), MoM-z14 (Naidu+26)
MC_Z = np.array([13.90, 14.44])
MC_FLUX = np.array([7.6, 20.0])
MC_FERR = np.array([0.3, 2.0])

# Labbe+23 (Nature), published masses over CEERS
LB_Z = np.array([7.41, 7.48, 7.97, 8.10, 9.09, 8.87])
LB_ZERR = np.array([[0.38, 0.04, 1.68, 1.61, 0.35, 0.09],
                    [0.18, 0.04, 0.50, 0.45, 0.29, 0.13]])
LB_M = np.array([10.18, 10.90, 10.08, 10.10, 10.40, 10.04])
LB_MERR = np.array([[0.09, 0.06, 0.22, 0.19, 0.20, 0.11],
                    [0.09, 0.07, 0.23, 0.16, 0.18, 0.15]])


def mag_points(ax, zz, mag, magerr, **kw):
    ax.errorbar(zz, np.log10(ab_to_njy(mag)), yerr=0.4 * magerr, **(PHOTZ | kw))


def f356w_axes(area, label, figsize=(6.9, 5.2), xlim=(2, 28), legend=True, extra=()):
    fig, ax = plt.subplots(figsize=figsize, layout='constrained')
    draw_bands(ax, *flux_limits(area, 'F356W'))
    ax.set(xlim=xlim, ylim=(-1.5, 8.3), xlabel='$z$', ylabel=FLUX)
    ax.text(0.04, 0.96, 'F356W', transform=ax.transAxes, va='top', size=15)
    corner(ax, label, size=14, linespacing=1.3)
    if legend:
        band_legend(ax, extra)
    return fig, ax


PHOT_H = plt.Line2D([], [], c='crimson', marker='o', mfc='white', mew=1.6, ms=8, ls='none')
SPEC_H = plt.Line2D([], [], c='crimson', marker='o', ms=9, ls='none')


# ---- figures ------------------------------------------------------------------

STAMP_BANDS = ['F150W', 'F356W']


def stamps(ax, rows, rect=(0.20, 0.64, 0.47, 0.345)):
    """NIRCam postage stamps inset into ax: one row per (label, fits file), columns STAMP_BANDS.
    Cutouts from the DAWN JWST Archive (grizli-cutout), 1.6 arcsec at 0.025 arcsec/px; shown
    as the central 1 arcsec, smoothed by 0.8 px, asinh-stretched in units of each band's noise."""
    from astropy.io import fits
    from scipy.ndimage import gaussian_filter
    ax.figure.canvas.draw()  # fix the constrained layout, so the axes aspect is known
    pos = ax.get_position()
    fw, fh = ax.figure.get_size_inches()
    aspect = (pos.width * fw) / (pos.height * fh)  # axes width / height, in inches
    x0, y0, w, h = rect
    title_h, gap_h = 0.055, 0.015
    side_h = (h - title_h - gap_h) / len(rows)  # stamp height, axes-height units
    side_w, gap_w = side_h / aspect, gap_h / aspect
    x_img = x0 + w - len(STAMP_BANDS) * side_w - (len(STAMP_BANDS) - 1) * gap_w
    for r, (label, f) in enumerate(rows):
        hdus = {e.name.split('-')[0]: e.data.astype(float) for e in fits.open(HERE.parent / 'data' / f)}
        yb = y0 + h - title_h - (r + 1) * side_h + gap_h / 2
        ax.text(x_img - 0.012, yb + side_h / 2, label, transform=ax.transAxes, ha='right', va='center',
                size=11, linespacing=1.25, zorder=6)
        for c, band in enumerate(STAMP_BANDS):
            d = gaussian_filter(hdus[band], 0.8)[12:52, 12:52]
            mad = 1.4826 * np.median(np.abs(d - np.median(d)))
            iax = ax.inset_axes([x_img + c * (side_w + gap_w), yb, side_w, side_h - gap_h])
            iax.imshow(np.arcsinh(d / (2 * mad)), origin='lower', cmap='gray_r', vmin=-1, vmax=5, aspect='auto')
            for (a0, b0, da, db) in [(19.5, 25, 0, 6), (19.5, 14, 0, -6)]:
                iax.plot([a0, a0 + da], [b0, b0 + db], c='crimson', lw=1.3)
            iax.set(xticks=[], yticks=[], xlim=(0, 39), ylim=(0, 39))
            for sp in iax.spines.values():
                sp.set_linewidth(0.6)
            if r == 0:
                iax.set_title(band, size=11, pad=2)


def mcleod(with_stamps=False):
    fig, ax = f356w_axes(0.6 * u.deg**2, 'McLeod+26\n' + r'$0.6\,\mathrm{deg^2}$, $>150$ sight-lines',
                         extra=[(SPEC_H, 'spec-$z$')])
    lf = np.log10(MC_FLUX)
    ax.errorbar(MC_Z, lf, yerr=(lf - np.log10(MC_FLUX - MC_FERR), np.log10(MC_FLUX + MC_FERR) - lf), **SPECZ)
    ax.annotate(r'JADES-GS-z14-1  $-1.2\sigma$', (MC_Z[0], lf[0]), xytext=(15.2, -0.55),
                size=13, arrowprops=dict(arrowstyle='-', lw=0.8, color='#555'), bbox=BOX)
    ax.annotate(r'MoM-z14  $+0.1\sigma$', (MC_Z[1], lf[1]), xytext=(17.2, 2.6),
                size=13, arrowprops=dict(arrowstyle='-', lw=0.8, color='#555'), bbox=BOX)
    if with_stamps:
        stamps(ax, [('MoM-z14\n' + r'$z = 14.44$', 'momz14.fits'),
                    ('JADES-GS-z14-1\n' + r'$z = 13.90$', 'gs14_1.fits')])
    save(fig, 'f356w_mcleod_stamps' if with_stamps else 'f356w_mcleod')


def pg25():
    fig, ax = f356w_axes(17.6 * u.arcmin**2, 'Pérez-González+25\nMIDIS + NGDEEP, '
                         + r'$17.6\,\mathrm{arcmin^2}$', extra=[(PHOT_H, 'photo-$z$')])
    mag_points(ax, PG_Z, PG_MAG, PG_MAGERR, xerr=PG_ZERR)
    ax.text(25.4, 1.25, r'$+3.6$ to $+4.4\sigma$', ha='center', size=13, bbox=BOX)
    ax.text(17.5, 1.45, r'$-0.4$ to $+1.1\sigma$', ha='center', size=13, bbox=BOX)
    save(fig, 'f356w_pg25')


def castellano(shift=False):
    area = 615 * u.arcmin**2
    fig, ax = f356w_axes(area, 'Castellano+25\nASTRODEEP-JWST, ' + r'$615\,\mathrm{arcmin^2}$',
                         extra=[(PHOT_H, 'photo-$z$')])
    mag_points(ax, CA_Z, CA_MAG, CA_MAGERR)
    zb, fb = CA_Z[3], np.log10(ab_to_njy(CA_MAG[3]))
    ax.annotate(r'$+4.3\sigma$', (zb, fb), xytext=(zb + 1.6, fb + 0.9), size=14, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.8, color='#555'))
    if shift:
        ci, _ = flux_limits(area, 'F356W')
        i5 = np.argmin(abs(z - 5))
        print(f'  z=5: median {ci[i5, 3]:.2f}, -3 sigma {ci[i5, 0]:.2f}; object {fb:.2f}')
        ax.annotate('', (5.0, fb), xytext=(zb - 0.4, fb),
                    arrowprops=dict(arrowstyle='-|>', lw=2, color='#0b6bc4', ls='--',
                                    mutation_scale=18))
        ax.plot(5.0, fb, 'o', mfc='white', mec='#0b6bc4', mew=1.8, ms=9, zorder=6)
        ax.text(10.5, fb - 0.42, r'same flux at $z \approx 5$', ha='center', va='top',
                size=14, color='#0b6bc4', bbox=BOX)
    save(fig, 'f356w_castellano_shift' if shift else 'f356w_castellano')


def castellano_pz():
    """Castellano+25 candidates with their zphot P(z), digitised from their Fig. 3
    (tools/digitise_castellano_pz.py): a strip at each candidate's flux, shaded by P(z),
    and the curves themselves in a panel below."""
    from matplotlib.collections import LineCollection
    from matplotlib.colors import to_rgba

    pz = np.loadtxt(HERE.parent / 'data/castellano25_pz.csv', delimiter=',')
    zp, P = pz[:, 0], pz[:, 1:] / pz[:, 1:].max(0)
    area = 615 * u.arcmin**2
    fig, (ax, rax) = plt.subplots(2, 1, figsize=(6.9, 5.2), sharex=True, height_ratios=[2.4, 1],
                                  layout='constrained')
    draw_bands(ax, *flux_limits(area, 'F356W'), zmin=2)
    lf = np.log10(ab_to_njy(CA_MAG))
    red = np.array(to_rgba('crimson'))
    order = np.argsort(lf)[::-1]  # brightest first
    for k in order:
        seg = np.stack([np.column_stack([zp[:-1], np.full(len(zp) - 1, lf[k])]),
                        np.column_stack([zp[1:], np.full(len(zp) - 1, lf[k])])], axis=1)
        rgba = np.tile(red, (len(zp) - 1, 1))
        rgba[:, 3] = 0.9 * P[:-1, k]
        ax.add_collection(LineCollection(seg, colors=rgba, linewidths=3.2, zorder=4, capstyle='butt'))
    ax.errorbar(CA_Z, lf, yerr=0.4 * CA_MAGERR, **PHOTZ)
    ib = order[0]
    ax.annotate(r'$+4.3\sigma$', (CA_Z[ib], lf[ib]), xytext=(CA_Z[ib] + 1.6, lf[ib] + 0.9), size=14,
                bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.8, color='#555'))
    ax.set(xlim=(0, 28), ylim=(-1.5, 8.3), ylabel=FLUX)
    ax.text(0.04, 0.96, 'F356W', transform=ax.transAxes, va='top', size=15)
    corner(ax, 'Castellano+25\nASTRODEEP-JWST, ' + r'$615\,\mathrm{arcmin^2}$', size=14, linespacing=1.3)
    strip = plt.Line2D([], [], c='crimson', lw=3.2, alpha=0.6)
    band_legend(ax, [(PHOT_H, 'photo-$z$ (best fit)'), (strip, '$P(z)$')], fontsize=12, labelspacing=0.3)

    # ridgeline of the P(z), brightest at the top
    for row, k in enumerate(order):
        off = len(order) - 1 - row
        hot = k == ib
        rax.fill_between(zp, off, off + 0.85 * P[:, k], color='crimson', alpha=0.55 if hot else 0.2, lw=0)
        rax.plot(zp, off + 0.85 * P[:, k], color='crimson', lw=1.6 if hot else 0.9, alpha=1 if hot else 0.7)
        rax.text(27.6, off + 0.15, f'{CA_MAG[k]:.1f} mag', ha='right', va='bottom', size=11,
                 color='#222' if hot else '#777', fontweight='bold' if hot else 'normal')
        print(f'  {CA_MAG[k]:.2f} mag, z_high {CA_Z[k]}: P(z < 7) = {P[zp < 7, k].sum() / P[:, k].sum():.2f}')
    rax.set(ylim=(-0.1, len(order)), yticks=[], xlabel='$z$', ylabel='$P(z)$')
    rax.minorticks_off()
    rax.tick_params(axis='x', which='both', top=False)
    rax.set_xticks(range(0, 29, 5))
    save(fig, 'f356w_castellano_pz')


def cosmosweb():
    area = 0.28 * u.deg**2
    fig, axes = plt.subplots(2, 1, figsize=(6.9, 5.6), sharex=True, layout='constrained')
    for ax, band in zip(axes, ['F150W', 'F444W']):
        draw_bands(ax, *flux_limits(area, band))
        flux, err = CASEY[band]
        det = (err > 0) & (flux > err)
        lim = (err > 0) & (flux <= err)
        lf = np.log10(flux[det])
        ax.errorbar(CASEY_Z[det], lf, xerr=CASEY_ZERR[:, det],
                    yerr=(lf - np.log10(flux[det] - err[det]), np.log10(flux[det] + err[det]) - lf), **PHOTZ)
        ax.errorbar(CASEY_Z[lim], np.log10(flux[lim] + err[lim]), xerr=CASEY_ZERR[:, lim], yerr=0.4,
                    uplims=True, **PHOTZ)
        ax.set(xlim=(2, 18), ylim=(-1.5, 8.3), ylabel=FLUX)
        ax.text(0.04, 0.95, band, transform=ax.transAxes, va='top', size=15)
    axes[0].text(15.5, 4.2, 'Lyman break\nleaves F150W', size=13, ha='center', color='#444')
    band_legend(axes[1], [(PHOT_H, 'Casey+24 (photo-$z$)')], fontsize=11, labelspacing=0.3)
    corner(axes[1], r'COSMOS-Web, $0.28\,\mathrm{deg^2}$', size=14)
    axes[1].set_xlabel('$z$')
    save(fig, 'cosmosweb')


def allsky():
    band = 'F277W'
    fig, ax = plt.subplots(figsize=(6.9, 5.5), layout='constrained')
    ci, fs1 = flux_limits(WHOLE_SKY, band)
    draw_bands(ax, ci, fs1)
    cw, _ = flux_limits(0.28 * u.deg**2, band)
    ax.plot(z, cw[:, 3], c='#0b6bc4', lw=2.2, zorder=4)
    for zz in (6, 14, 18):
        i = np.argmin(abs(z - zz))
        print(f'  z={z[i]:.1f}: all-sky - COSMOS-Web median {ci[i, 3] - cw[i, 3]:.2f} dex; '
              f'all-sky +3sig - CW median {ci[i, 6] - cw[i, 3]:.2f}')
    i = np.argmin(abs(z - 13))
    ax.annotate('', (z[i], ci[i, 3]), xytext=(z[i], cw[i, 3]),
                arrowprops=dict(arrowstyle='<|-|>', lw=1.6, color='#222', mutation_scale=14))
    ax.text(10.2, 0.85, r'$\approx 1.1$ dex brighter for' + '\n' + r'$1.5 \times 10^5\times$ the area',
            va='top', size=13)
    ax.set(xlim=(2, 18), ylim=(-1.5, 8.6), xlabel='$z$', ylabel=FLUX)
    ax.text(0.04, 0.96, band, transform=ax.transAxes, va='top', size=15)
    band_legend(ax, [(plt.Line2D([], [], c='#0b6bc4', lw=2.2), 'median, COSMOS-Web')], fontsize=12)
    corner(ax, r'All sky, $41\,253\,\mathrm{deg^2}$', size=14)
    save(fig, 'allsky')


SFH_FORMS = {
    'Exponential': dict(color='steelblue', fid='Exponential_tau-0.1',
                        sweep=['Exponential_tau-0.03', 'Exponential_tau-0.05', 'Exponential_tau-0.1',
                               'Exponential_tau-0.3', 'Exponential_tau-1.0']),
    'Lognormal': dict(color='darkorange', fid='LogNormal_tau0.4_peak_age0.05',
                      sweep=['LogNormal_tau0.25_peak_age0.03', 'LogNormal_tau0.4_peak_age0.05',
                             'LogNormal_tau0.7_peak_age0.08']),
    'Double power law': dict(color='seagreen', fid='DoublePowerLaw_peak_age0.1_alpha5_beta-5',
                             sweep=['DoublePowerLaw_peak_age0.2_alpha1_beta-1',
                                    'DoublePowerLaw_peak_age0.1_alpha5_beta-5',
                                    'DoublePowerLaw_peak_age0.05_alpha10_beta-10']),
}


def sfh_flux():
    """Median EVS flux in F444W over COSMOS-Web for each SFH form (paper Fig. 2, one band)."""
    area, band, cut = 0.28 * u.deg**2, 'F444W', -1
    fig, (ax, dax) = plt.subplots(2, 1, figsize=(6.9, 5.0), sharex=True, height_ratios=[1.5, 1],
                                  layout='constrained')
    med = lambda tag: flux_limits(area, band, tag)[0][:, 3]  # noqa: E731
    # differences relative to the double power law: the faintest form, and so the
    # one against which a candidate most easily looks in tension
    ref = med(SFH_FORMS['Double power law']['fid'])
    lo, hi = 0, 0
    for name, m in SFH_FORMS.items():
        sweep = np.vstack([med(t) for t in m['sweep']])
        fid = med(m['fid'])
        ax.fill_between(z, sweep.min(0), sweep.max(0), color=m['color'], alpha=0.2, lw=0)
        ax.plot(z, fid, color=m['color'], lw=2.6, label=name)
        dax.fill_between(z, (sweep - ref).min(0), (sweep - ref).max(0), color=m['color'], alpha=0.2, lw=0)
        dax.plot(z, fid - ref, color=m['color'], lw=2.6)
        shown = (sweep - ref)[:, (z >= 2) & (z <= 18)]
        lo, hi = min(lo, shown.min()), max(hi, shown.max())
    i = np.argmin(abs(z - 18))
    print(f'  exp - DPL at z=18: {med(SFH_FORMS["Exponential"]["fid"])[i] - ref[i]:.2f}; '
          f'difference range {lo:.2f} to {hi:.2f}')
    ax.set(ylim=(cut, 7.5), ylabel=FLUX)
    ax.text(0.04, 0.06, band + r', COSMOS-Web $0.28\,\mathrm{deg^2}$', transform=ax.transAxes, size=14)
    ax.legend(handles=ax.lines + [plt.Rectangle((0, 0), 1, 1, color='grey', alpha=0.3)],
              labels=[*SFH_FORMS, 'parameter range'], loc='upper right')
    dax.axhline(0, c='#999', lw=0.8, zorder=0)
    dax.set(xlim=(2, 18), ylim=(lo - 0.15, hi + 0.08), xlabel='$z$', ylabel=r'$\Delta\log_{10}F_\nu$ [dex]')
    dax.text(0.97, 0.05, 'relative to the double power law', transform=dax.transAxes,
             ha='right', va='bottom', size=13, color='#555')
    save(fig, 'sfh_flux')


def sfh_shapes():
    """The three fiducial SFH forms (and their sweeps) for a galaxy observed at z = 9."""
    from astropy.cosmology import Planck15 as cosmo
    from synthesizer.parametric import SFH
    from unyt import Gyr

    max_age = cosmo.age(9).to_value('Gyr') * Gyr
    ages = np.linspace(0, max_age.to_value('yr'), 600, endpoint=False)
    t_obs = max_age.to_value('Myr')
    time = t_obs - ages / 1e6

    def sfr(kind, **p):
        s = {'Exponential': SFH.Exponential, 'Lognormal': SFH.LogNormal,
             'Double power law': SFH.DoublePowerLaw}[kind](max_age=max_age, **p)
        y = np.asarray(s.get_sfr(ages), float)
        return y / (y.sum() * (ages[1] - ages[0]) / 1e6)

    frac = np.linspace(0, 1, 7)
    sweeps = {
        'Exponential': ([dict(tau=-t * Gyr) for t in np.logspace(np.log10(0.03), 0, 7)], dict(tau=-0.1 * Gyr)),
        'Lognormal': ([dict(tau=t, peak_age=p * Gyr) for t, p in zip(0.25 + 0.45 * frac, 0.03 + 0.05 * frac)],
                      dict(tau=0.4, peak_age=0.05 * Gyr)),
        'Double power law': ([dict(peak_age=p * Gyr, alpha=a, beta=-a)
                              for a, p in zip(10 - 9 * frac, 0.05 + 0.15 * frac)],
                             dict(peak_age=0.1 * Gyr, alpha=5, beta=-5)),
    }
    fig, ax = plt.subplots(figsize=(6.9, 3.15), layout='constrained')
    # fiducials only: the sweeps (paper Fig. 1) are too busy at this size
    for kind, (_, fid) in sweeps.items():
        ax.plot(time, sfr(kind, **fid), color=SFH_FORMS[kind]['color'], lw=2.8, label=kind)
    ax.set(xlim=(0, t_obs), ylim=(0, 0.0175), xlabel='cosmic time / Myr', ylabel='SFR (normalised)')
    ax.legend(loc='upper left')
    ax.text(t_obs - 8, 0.0168, r'observed at $z = 9$', ha='right', va='top', size=13, color='#444')
    zax = ax.secondary_xaxis('top', functions=(lambda t: t, lambda t: t))
    zt = [30, 20, 15, 12, 10, 9]
    zax.set_xticks([cosmo.age(x).to_value('Myr') for x in zt], [str(x) for x in zt])
    zax.minorticks_off()
    zax.set_xlabel('$z$')
    save(fig, 'sfh_shapes')


def sfh_spectra():
    """Rest-frame spectra per unit mass formed of the fiducial SFHs at z = 9 (cf. paper Fig. 1),
    relative to the exponential at 1500 A, with the NIRCam bands shifted to the rest frame."""
    from astropy.cosmology import Planck15 as cosmo
    from synthesizer import galaxy
    from synthesizer.emission_models import IntrinsicEmission
    from synthesizer.grid import Grid
    from synthesizer.parametric import SFH, Stars, ZDist
    from unyt import Gyr, Msun, angstrom

    z_obs = 9
    max_age = cosmo.age(z_obs).to_value('Gyr') * Gyr
    grid = Grid(GRID, grid_dir='/home/chris/code/synthesizer_grids/grids',
                new_lam=np.logspace(2.95, 4.05, 1200) * angstrom)
    model = IntrinsicEmission(grid=grid, fesc=0.0)
    lam = grid.lam.to('um').value
    fid = {'Exponential': SFH.Exponential(tau=-0.1 * Gyr, max_age=max_age),
           'Lognormal': SFH.LogNormal(tau=0.4, peak_age=0.05 * Gyr, max_age=max_age),
           'Double power law': SFH.DoublePowerLaw(peak_age=0.1 * Gyr, alpha=5, beta=-5, max_age=max_age)}

    def lnu(sfh):
        stars = Stars(grid.log10ages, grid.metallicities, sf_hist=sfh,
                      metal_dist=ZDist.DeltaConstant(metallicity=0.01), initial_mass=1 * Msun)
        return galaxy(stars=stars, redshift=z_obs).stars.get_spectra(model).lnu.value

    spec = {k: lnu(v) for k, v in fid.items()}
    ref = np.interp(0.15, lam, spec['Exponential'])
    fig, ax = plt.subplots(figsize=(6.9, 2.9), layout='constrained')
    # NIRCam half-power ranges (um), divided by (1 + z)
    for name, (lo, hi) in {'F150W': (1.331, 1.668), 'F277W': (2.416, 3.127), 'F444W': (3.881, 4.982)}.items():
        ax.axvspan(lo / (1 + z_obs), hi / (1 + z_obs), color='#eee', zorder=0)
        ax.text(np.sqrt(lo * hi) / (1 + z_obs), 0.93, name, transform=ax.get_xaxis_transform(),
                ha='center', va='top', size=12, color='#777')
    for k, v in spec.items():
        ax.plot(lam, v / ref, color=SFH_FORMS[k]['color'], lw=1.6, label=k)
        print(f'  {k}: F444W at z=9 (0.44 um rest) {np.log10(np.interp(0.444, lam, v) / ref):+.2f} dex')
    ax.set(xscale='log', yscale='log', xlim=(0.1, 1.0), ylim=(0.025, 8),
           xlabel=r'rest wavelength / $\mu$m', ylabel=r'$L_\nu$ per unit mass')
    ax.set_xticks([0.1, 0.2, 0.3, 0.5, 1.0], ['0.1', '0.2', '0.3', '0.5', '1'])
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
    ax.text(0.99, 0.04, 'relative to the exponential at 1500 Å', transform=ax.transAxes,
            ha='right', size=12, color='#555')
    save(fig, 'sfh_spectra')


def labbe_2023():
    """The published Lovell+23 figure, rasterised."""
    src = PAPERS / 'evs_galaxies/images/evs_labbe22.pdf'
    subprocess.run(['pdftoppm', '-png', '-r', '300', '-singlefile', str(src), str(OUT / 'labbe_2023')], check=True)
    print('wrote public/figures/labbe_2023.png')


def labbe_2026():
    """Labbe+23 published masses over the same axes as the 2023 figure (paper App. D)."""
    area = 38 * u.arcmin**2
    fig, ax = plt.subplots(figsize=(5, 5), layout='constrained')
    draw_bands(ax, *mass_limits(area), colors=REDS)
    m_corr, _ = eddington_bias(np.log10(10**LB_M / F_B), LB_MERR)
    ax.errorbar(LB_Z, np.log10(10**m_corr * F_B), xerr=LB_ZERR, yerr=LB_MERR, fmt='o', c='dodgerblue',
                mfc='white', mew=1.6, ms=7, lw=1.3, zorder=5, label='Labbé+23')
    ax.set(xlim=(6, 18), ylim=(6, 13), xlabel='$z$', ylabel=MASS)
    leg = ax.legend(loc='lower left', bbox_to_anchor=(0.0, 0.08))
    ax.add_artist(leg)
    band_legend(ax, colors=REDS, med=r'$\mathrm{med}(M^\star_{\max})$', fontsize=12)
    corner(ax, r'$A = 38\,\mathrm{arcmin^2}$', size=14, color='#333')
    save(fig, 'labbe_2026')


def pg25_masses():
    area = 17.6 * u.arcmin**2
    fig, ax = plt.subplots(figsize=(6.9, 5.4), layout='constrained')
    draw_bands(ax, *mass_limits(area), colors=REDS)
    kw = dict(mfc='white', mew=1.6, ms=8, lw=1.3)
    ax.errorbar(PG_Z, PG_BC03, xerr=PG_ZERR, yerr=PG_BC03_ERR, fmt='o', c='dodgerblue', zorder=5,
                label='BC03', **kw)
    ax.errorbar(PG_Z, PG_BPASS, xerr=PG_ZERR, yerr=PG_BPASS_ERR, fmt='s', c='darkorange', zorder=4,
                label='BPASS', **kw)
    ax.set(xlim=(8, 28), ylim=(3, 11), xlabel='$z$', ylabel=MASS, xticks=[10, 15, 20, 25])
    leg = ax.legend(loc='lower left', bbox_to_anchor=(0.0, 0.1), title='Pérez-González+25\nsame photometry',
                    alignment='left', title_fontsize=13)
    ax.add_artist(leg)
    band_legend(ax, colors=REDS, med=r'$\mathrm{med}(M^\star_{\max})$', fontsize=12)
    corner(ax, r'$A = 17.6\,\mathrm{arcmin^2}$', size=14, color='#333')
    save(fig, 'pg25_masses')


def backups():
    """Paper figures used as-is on the hidden backup slides."""
    for name in ['evs_accretion', 'evs_burstiness', 'evs_hmf_comparison']:
        subprocess.run(['pdftoppm', '-png', '-r', '250', '-singlefile',
                        str(PAPERS / f'evs_observables/plots/{name}.pdf'), str(OUT / name)], check=True)
    for name in ['evs_sps_imf_z_exp', 'evs_confs_f356w', 'evs_confs', 'evs_confs_fullsky',
                 'sfh_models_comparison', 'evs_SFH_exp_shade']:
        (OUT / f'{name}.png').write_bytes((PAPERS / f'evs_observables/plots/{name}.png').read_bytes())
    subprocess.run(['pdftoppm', '-png', '-r', '200', '-singlefile',
                    str(PAPERS / 'evs_observables/plots/evs_mass_panels.pdf'), str(OUT / 'evs_mass_panels')], check=True)
    print('wrote the backup figures')


ALL = [mcleod, lambda: mcleod(with_stamps=True), pg25, castellano, lambda: castellano(shift=True), castellano_pz, cosmosweb, allsky, sfh_flux,
       sfh_shapes, sfh_spectra, labbe_2023, labbe_2026, pg25_masses, backups]

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    names = sys.argv[1:]
    for fn in ALL:
        if not names or fn.__name__ in names:
            fn()
