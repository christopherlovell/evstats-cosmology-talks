"""Animation: the fiducial spectrum of the brightest galaxy redshifting through F150W and
F444W (top), and its flux in each band tracking that band's EVS contours (bottom).

    ~/venvs/synth/bin/python tools/make_anim.py

The spectrum is the fiducial model of the flux tables (exponential SFH, BPASS + Cloudy,
Madau96 IGM), per unit mass, scaled by the EVS stellar mass percentiles for COSMOS-Web,
so its band fluxes land on the contours. Writes public/figures/spectrum_z.{mp4,png}
and spectrum_z_end.png.
"""
import sys
from pathlib import Path

import astropy.units as u
import matplotlib.pyplot as plt
import numpy as np
from astropy.cosmology import Planck15 as cosmo
from matplotlib.animation import FFMpegWriter
from synthesizer import galaxy
from synthesizer.emission_models import IntrinsicEmission
from synthesizer.emission_models.attenuation import Madau96
from synthesizer.grid import Grid
from synthesizer.instruments import FilterCollection
from synthesizer.parametric import SFH, Stars, ZDist
from unyt import Gyr, Msun, angstrom

sys.path.insert(0, str(Path(__file__).parent))
import make_figs as mf  # noqa: E402

AREA = 0.28 * u.deg**2
# band: (half-power range / um, pivot / um, dot colour, band tint)
BANDS = {'F150W': ((1.331, 1.668), 1.501, 'royalblue', '#dde5f6'),
         'F444W': ((3.881, 4.982), 4.402, 'crimson', '#f6dfdf')}
FPS, Z0, Z1, NFRAMES, HOLD = 30, 3.0, 17.0, 330, 45
XLIM = (0.3, 8.0)
LINES = {r'Ly$\alpha$': 0.1216, '[OII]': 0.3727, r'H$\beta$+[OIII]': 0.496, r'H$\alpha$': 0.6563}


def spectra(zs):
    """Observed-frame F_nu (nJy per Msun formed), and the flux in each band, at each z."""
    grid = Grid(mf.GRID, grid_dir='/home/chris/code/synthesizer_grids/grids',
                new_lam=np.logspace(2.3, 5, 2500) * angstrom)
    model = IntrinsicEmission(grid=grid, fesc=0.0)
    fc = FilterCollection([f'JWST/NIRCam.{b}' for b in BANDS], new_lam=grid.lam)
    fnu, phot = [], {b: [] for b in BANDS}
    for zz in zs:
        sfh = SFH.Exponential(tau=-0.1 * Gyr, max_age=cosmo.age(zz).value * Gyr)
        stars = Stars(grid.log10ages, grid.metallicities, sf_hist=sfh,
                      metal_dist=ZDist.DeltaConstant(metallicity=0.01), initial_mass=1 * Msun)
        sed = galaxy(stars=stars, redshift=zz).stars.get_spectra(model)
        sed.get_fnu(cosmo, zz, igm=Madau96)
        fnu.append(sed.fnu.value.copy())
        p = sed.get_photo_fnu(fc)
        for b in BANDS:
            phot[b].append(p[f'JWST/NIRCam.{b}'].value)
    return grid.lam.to_value('um'), np.array(fnu), {b: np.array(v) for b, v in phot.items()}


def main():
    zs = np.linspace(Z0, Z1, NFRAMES)
    lam, fnu, phot = spectra(zs)
    mci = mf.mass_limits(AREA)[0]                       # log10 M*, columns -3..+3 sigma
    mz = np.array([[np.interp(zz, mf.z, mci[:, k]) for k in range(7)] for zz in zs])
    lims, med = {}, {}
    for b in BANDS:
        lims[b] = mf.flux_limits(AREA, b)
        # the dots sit on the tabulated median the contours are drawn from; check this
        # spectrum's band flux against it (they differ only where the Lyman break
        # crosses a filter edge, which the coarser tables resolve differently)
        med[b] = np.interp(zs, mf.z, lims[b][0][:, 3])
        ok = med[b] > -1.5
        off = mf.log(phot[b][ok]) + mz[ok, 3] - med[b][ok]
        big = zs[ok][np.abs(off) > 0.05]
        print(f'  {b}: spectrum vs tables {off.min():+.3f} to {off.max():+.3f} dex'
              + (f'; > 0.05 dex only at z = {big.min():.2f}-{big.max():.2f}' if big.size else ''))

    fig, axd = plt.subplot_mosaic([['s', 's'], ['F150W', 'F444W']], figsize=(6.9, 5.6),
                                  height_ratios=[1.15, 1], layout='constrained')
    ax = axd['s']

    # top: the spectrum, shaded by the mass percentiles, with the two bands
    for b, ((lo, hi), piv, col, tint) in BANDS.items():
        ax.axvspan(lo, hi, color=tint, zorder=0)
        ax.text(piv, 0.04, b, transform=ax.get_xaxis_transform(), ha='center', va='bottom', size=11, color=col)
    ax.set(xscale='log', xlim=XLIM, ylim=(-2.5, 9), ylabel=mf.FLUX, xlabel=r'observed wavelength / $\mu$m')
    ax.set_xticks([0.3, 0.5, 1, 2, 3, 5, 8], ['0.3', '0.5', '1', '2', '3', '5', '8'])
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
    line, = ax.plot([], [], c='k', lw=1.0, zorder=4)
    dots = {b: ax.plot([], [], 'o', c=BANDS[b][2], ms=8, zorder=6)[0] for b in BANDS}
    bars = {b: ax.plot([], [], c=BANDS[b][2], lw=2.2, marker='|', ms=9, mew=2.2, zorder=6)[0] for b in BANDS}  # filter width
    labs = {k: ax.text(0, 0, k, ha='center', va='bottom', size=10, color='#555', zorder=5) for k in LINES}
    ticks = {k: ax.plot([], [], c='#999', lw=0.8, zorder=5)[0] for k in LINES}

    # bottom: each band's EVS contours, with its dot tracking the median
    trails, bdots = {}, {}
    for b in BANDS:
        bx = axd[b]
        mf.draw_bands(bx, *lims[b])
        bx.set(xlim=(2, 18), ylim=(-1.5, 8), xlabel='$z$', xticks=range(2, 19, 4))
        bx.text(0.95, 0.94, b, transform=bx.transAxes, ha='right', va='top', size=13, color=BANDS[b][2])
        trails[b], = bx.plot([], [], c=BANDS[b][2], lw=2.2, zorder=5)
        bdots[b], = bx.plot([], [], 'o', c=BANDS[b][2], ms=8, zorder=6)
    axd['F150W'].set_ylabel(mf.FLUX)
    axd['F444W'].tick_params(labelleft=False)
    axd['F444W'].text(0.05, 0.06, r'COSMOS-Web, $0.28\,\mathrm{deg^2}$', transform=axd['F444W'].transAxes,
                      va='bottom', size=10, color='#444')
    ztxt = ax.text(0.02, 0.95, '', transform=ax.transAxes, va='top', size=15)

    fig.canvas.draw()
    fig.set_layout_engine('none')  # freeze the layout so nothing jiggles between frames
    shading = []

    def frame(i):
        i = min(i, NFRAMES - 1)
        zz = zs[i]
        for s in shading:
            s.remove()
        shading.clear()
        lf = mf.log(fnu[i])
        lam_obs = lam * (1 + zz)  # fnu is on the observed-frame grid
        for k, c in enumerate(mf.GREENS):
            shading.append(ax.fill_between(lam_obs, lf + mz[i, k], lf + mz[i, 6 - k], color=c, lw=0, zorder=1))
        line.set_data(lam_obs, lf + mz[i, 3])
        for b in BANDS:
            dots[b].set_data([BANDS[b][1]], [med[b][i]])
            bars[b].set_data(BANDS[b][0], [med[b][i]] * 2)
            trails[b].set_data(zs[:i + 1], med[b][:i + 1])
            bdots[b].set_data([zz], [med[b][i]])
        ztxt.set_text(f'$z = {zz:.1f}$')
        for k, l0 in LINES.items():
            x = l0 * (1 + zz)
            ok = 0.58 < x < 0.95 * XLIM[1]  # clear of the redshift readout, top left
            j = np.searchsorted(lam_obs, x)
            y = min(np.max(lf[max(j - 8, 0):j + 8]) + mz[i, 6] + 0.25, 7.6) if ok else 0
            labs[k].set_position((x, y + 0.35))
            labs[k].set_visible(ok)
            ticks[k].set_data([x, x], [y, y + 0.3])
            ticks[k].set_visible(ok)

    out = mf.OUT / 'spectrum_z'
    writer = FFMpegWriter(fps=FPS, codec='libx264', extra_args=['-pix_fmt', 'yuv420p', '-crf', '20'])
    with writer.saving(fig, f'{out}.mp4', dpi=200):
        for i in range(NFRAMES + HOLD):
            frame(i)
            writer.grab_frame()
    fig.savefig(f'{out}_end.png', dpi=200)  # the last frame, the still for the PDF
    frame(int(np.searchsorted(zs, 8.0)))
    fig.savefig(f'{out}.png', dpi=200)      # the poster, shown while the video loads
    print(f'wrote {out}.mp4, {out}.png and {out}_end.png')


if __name__ == '__main__':
    main()
