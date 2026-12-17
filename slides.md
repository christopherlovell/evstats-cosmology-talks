---
# ============================================================
# Cosmology Talks interview, Lovell et al. (arXiv:2610.23016):
# "How bright can a galaxy be? Extreme value predictions for
# high-redshift survey observables". Square slides, so the slides and the
# speakers share the frame (speakers.cosmologytalks.com/instructions-lovell-et-al).
#
#   Part 1, the exciting stuff (~10 min): result 1 (the spectroscopic
#     z ~ 14 galaxies), result 2 over two slides (the photometric z >~ 16
#     candidates, then their P(z)), the optional all-sky tidbit (hidden).
#     The opening and the final sentence are spoken, with no slides: draft
#     wording is in the notes of the title and second result-2 slides.
#   Part 2, the details (~35 min)
#     background: EVS, 2010s clusters (with a line on earlier EVS uses),
#       JWST, Lovell+23, the SED-fitting catch, forward vs inverse
#     the new work: method, the redshifting-spectrum video, SFHs and their
#       spectra, systematics,
#       COSMOS-Web, z > 13 searches, wrong redshifts, SFR plausibility
#     cosmic variance (Jespersen+25a Fig. 1, for Christian), next steps,
#       summary
#   Bonus: backups (SPS / IMF / Z, burstiness, HMF), the
#     paper's multi-panel figures, to eyeball (add `hide: true` to drop any),
#     then the bonus question on under-appreciated work (last slide).
#
# Figures: tools/make_figs.py, run with ~/venvs/synth/bin/python, redrawn
# from ~/code/evstats/example/observables as single square-friendly panels.
#
#   npm run dev            -> localhost:3030; presenter view with notes at
#                             localhost:3030/presenter
#   npm run export:clicks  -> evs_cosmology_talks.pdf, one page per click
# ============================================================
theme: default
title: 'How bright can a galaxy be?'
titleTemplate: '%s — C. Lovell'
author: Chris Lovell
colorSchema: light
aspectRatio: 1/1
canvasWidth: 760
fonts:
  sans: Arial
  provider: none
class: title-slide
footer: false
---

<img src="/img/deep_field.jpg" class="title-banner" alt="">

<div class="absolute left-0 right-0 bottom-0 px-10 pb-9">

<h1 class="title-main">How bright can a galaxy be?</h1>

<div class="title-sub">Extreme value predictions for high-redshift survey observables</div>

<div class="eyebrow mt-6">Presented by</div>
<div class="presenters">
  <div class="pres"><div class="nm">Chris Lovell</div><div class="af">Kavli Institute for Cosmology, Cambridge</div></div>
  <div class="pres"><div class="nm">Theo Martin</div><div class="af">ICG, University of Portsmouth</div></div>
  <div class="pres"><div class="nm">Christian K. Jespersen</div><div class="af">University of Toronto</div></div>
</div>

<div class="mt-2 op75 text-sm">with Sandro Tacchella (Cambridge) & Ian Harrison (Cardiff)</div>

<div class="mt-5 flex items-center gap-4">
  <img src="/logos/kicc.webp" style="height: 44px" alt="Kavli Institute for Cosmology, Cambridge">
  <img src="/logos/cambridge.webp" style="height: 44px" alt="University of Cambridge">
  <img src="/logos/synthesizer_logo.png" style="height: 54px" alt="Synthesizer">
  <div class="ml-auto text-right leading-tight">
    <div class="hl">arXiv:2610.23016</div>
    <div class="text-xs op75 mt-1">github.com/christopherlovell/evstats</div>
  </div>
</div>

</div>

<!--
Opening (no slides, ~1 min). Draft, to rehearse:
JWST keeps finding galaxies at z > 10 that look too bright, or too massive, for our models, and some have been claimed to strain LCDM itself. The right question is not whether a galaxy looks big, but whether it is brighter than the brightest galaxy we should expect in that particular survey. Extreme value statistics answers exactly that, and we've now made the prediction directly in what the telescope measures, the flux in each band, rather than in a stellar mass inferred from it.
-->

---
layout: section
---

<div class="eyebrow">Part 1</div>

# The Universe is not broken (yet)

<ul class="sec-list">
<li>Result 1: the brightest galaxies at <i>z</i> ≈ 14 are typical</li>
<li>Result 2: flux is bounded far more tightly than redshift</li>
</ul>

---

<div class="eyebrow">Result 1</div>

# The brightest galaxies at $z \approx 14$ are exactly as bright as expected

<img src="/figures/f356w_mcleod_stamps.png" class="fig" alt="F356W extreme value prediction over 0.6 square degrees, with the two spectroscopic z of about 14 galaxies near the median, and their NIRCam F150W and F356W postage stamps">
<div class="credit text-right">NIRCam cutouts (1″): DAWN JWST Archive</div>

<div class="takeaway">

Green: the brightest galaxy expected in a survey this size, for **ΛCDM** and **ordinary galaxy formation**. Both redshifts are **spectroscopic**, so we know exactly where they sit: near the **median**.

</div>

<!--
- Each green band is the distribution of the flux of the single brightest galaxy in a Delta z = 0.2 shell, for a survey of this area (McLeod+26, >0.6 deg^2 over >150 sight-lines). Dotted line: median; dashed: the ceiling if every baryon in the halo became a star (f_star = 1), at +3 sigma.
- JADES-GS-z14-1 (Carniani+24, z = 13.90 +- 0.17) at -1.2 sigma, PTE 0.88; MoM-z14 (Naidu+26, z = 14.44 +- 0.02) at +0.1 sigma, PTE 0.48. Typical brightest galaxies, not outliers.
- Spectroscopic redshifts: no ambiguity about where they sit along z. Contrast with the photometric candidates on the next two slides.
- Stamps (1 arcsec, DJA mosaics): both vanish in F150W, blueward of the Lyman break at ~1.85 um, and are clear in F356W; the spectra confirm the break.
- Same picture at z ~ 9-14 in COSMOS-Web (Casey+24): the candidates cluster on the median.
- F356W: common to all three z > 13 searches, and above the Lyman break out to z ~ 28.
-->

---

<div class="eyebrow">Result 2</div>

# Some candidates at $z \gtrsim 16$ look far too bright

<img src="/figures/f356w_castellano.png" class="fig" alt="F356W prediction over 615 square arcminutes with five photometric candidates at z of 16 to 17, the brightest at +4.3 sigma">

<div class="takeaway">

Photometric candidates at $z \gtrsim 16$ reach **+4σ** ($P \sim 10^{-5}$), the brightest at the limit where **every baryon** in its halo is a star.

</div>

<!--
- Castellano+25 (ASTRODEEP-JWST, 615 arcmin^2, five F200W dropouts): +0.5 to +4.3 sigma, PTE 0.30 to 1e-5. The brightest, at z = 16.3, is 0.07 dex above the f_star = 1 ceiling.
- Perez-Gonzalez+25's z ~ 25 candidates (MIDIS + NGDEEP): +3.6 to +4.4 sigma, PTE 2e-4 to 5e-6.
- Taken at face value these would be in tension with LCDM plus any reasonable galaxy formation. But note the points are placed at their best-fit photometric redshifts...
-->

---

<div class="eyebrow">Result 2</div>

# Flux is bounded far more tightly than redshift

<img src="/figures/f356w_castellano_pz.png" class="fig" alt="F356W prediction over 615 square arcminutes with five photometric candidates and their bimodal redshift posteriors">
<div class="credit text-right">P(z): zphot, digitised from Castellano+25 Fig. 3</div>

<div class="takeaway">

These redshifts are **photometric**: each posterior is broad, with a second solution at $z \approx 1$–$6$. There the same flux is unremarkable: these are most naturally **wrong redshifts**.

</div>

<!--
- Unlike the spectroscopic z ~ 14 galaxies, these redshifts come from SED fits to a handful of bands.
- Shaded strips: each candidate's zphot P(z) at its measured flux; below, the same P(z) in full (digitised from their Fig. 3; brightest on top). All are bimodal. Fraction of P(z) at z < 7: 0.28 for the brightest (z_high 16.3, z_low 3.3 in their Table 1, near-equal chi^2), 0.16 to 0.67 for the others. Castellano+25 note that COSMOS_84213 and COSMOS_118438 favour the low-z peaks. Other codes in their Fig. 3 (EAzY, BAGPIPES, CIGALE) shift the balance.
- [click] The prediction falls steeply with z, but the flux at fixed z is tightly bounded. At the low-z solutions these fluxes sit far below the brightest galaxy expected for this area. A wrong redshift is a much cheaper explanation than a broken LCDM.
- The sigmas use the best-fit redshifts, with no marginalisation over p(z), so if anything they overstate the tension.

Final sentence of Part 1 (no slide). Draft, to rehearse:
Before a galaxy can break cosmology, it has to be too bright for the survey that found it, measured in flux, not inferred mass; so far, the only ones that are have photometric redshifts, so check the redshift first.
-->

---

<div class="discuss">
<div class="half">
<div class="eyebrow">Theo</div>
<h2>Discussion of the results from a personal perspective</h2>
</div>
<div class="half">
<div class="eyebrow">Christian</div>
<h2>One way in which the cosmology community should change or update their beliefs or intuitions because of this research</h2>
</div>
</div>

<!--
- Theo: the results from a personal perspective.
- Christian: one belief or intuition the community should update.
-->

---
hide: true
---

<div class="eyebrow">Tidbit</div>

# The whole sky buys you only ~1 dex

<img src="/figures/allsky.png" class="fig" alt="F277W extreme value prediction over the whole sky, with the COSMOS-Web median for comparison">

<div class="takeaway">

The brightest galaxy in the **entire sky** is only ≈ 12× brighter than in COSMOS-Web, for $1.5 \times 10^5$ times the area: the **exponential tail** of the halo mass function. No candidate comes near this ceiling.

</div>

<!--
- Whole sky vs COSMOS-Web (0.28 deg^2): the median rises by 1.07 dex at z = 6 and 1.16 dex at z = 18.
- A typical JWST-field median sits only ~0.2 dex above the all-sky -3 sigma contour; the all-sky +3 sigma contour is ~2.1 dex above it. An absolute ceiling for any survey that will ever be done.

(The draft final sentence for Part 1 is in the notes of the second Result 2 slide, since this one is hidden.)
-->

---
layout: section
---

<div class="eyebrow">Part 2</div>

# The details

<ul class="sec-list">
<li>Background: extreme value statistics, from galaxy clusters to JWST</li>
<li>Why compare in observational space?</li>
<li>Forward-modelling the brightest galaxy in a survey</li>
<li>Comparison with JWST, and next steps</li>
</ul>

---
clicks: 3
---

<div class="eyebrow">Background</div>

# Extreme value statistics

Draw $N$ objects from a distribution $F(m)$. The largest one, $M_{\max}$, has

$$
P(M_{\max} \le m) = F(m)^N, \qquad p(M_{\max} = m) = N f(m)\, F(m)^{N-1}
$$

<EvsDemo :step="$clicks" />

- A bigger survey means more draws: the maximum moves along the tail, and **narrows**
- A single object beyond the predicted maximum is, in principle, **falsifying**

<div class="ref">Fisher & Tippett 1928; Gumbel 1958</div>

<!--
- Exact, not asymptotic: given F(m) and N, F^N is the full distribution of the maximum. No need for the Gumbel limit.
- [clicks] N = 10, 10^3, 10^5, 10^7: the median of the maximum walks out along the tail of a steep, mass-function-like distribution.
- The point: the prediction is always for a given survey. Area and redshift range set N, so "too extreme" only means something relative to the volume searched.
-->

---
clicks: 2
---

<div class="eyebrow">Background · 2010s</div>

# "Too massive" galaxy clusters

<div class="small op75 mb-3">EVS in astronomy goes back to brightest cluster galaxies as standard candles <span class="ref">Scott 57; Bhavsar & Barrow 85</span>; in cosmology, to the most massive clusters, the largest voids <span class="ref">Chongchitnan 15</span> and now galaxies <span class="ref">Lovell+23</span></div>

<div class="relative">
<div class="grid gap-4 items-start" style="grid-template-columns: 16.5rem 1fr">
<div>
<img src="/img/el_gordo.jpg" class="w-full rounded-lg" alt="El Gordo: X-ray emission in blue over optical and infrared galaxies">
<div class="credit">"El Gordo": hot gas in X-rays (blue), galaxies in optical and IR. X-ray: NASA/CXC/Rutgers/J. Hughes et al.; optical: ESO/VLT/PUC/L. Infante & SOAR/Rutgers/F. Menanteau; IR: NASA/JPL/Rutgers/F. Menanteau</div>
</div>
<div class="cards-col">
<div class="card"><div class="name">ACT-CL J0102−4915, "El Gordo"</div><div class="num">z = 0.87 · M₂₀₀ ≈ 2 × 10¹⁵ M☉</div><span class="ref">Menanteau+12</span></div>
<div class="card"><div class="name">SPT-CL J2106−5844</div><div class="num">z = 1.13 · M₂₀₀ ≈ 1.3 × 10¹⁵ M☉</div>most massive known at z > 1 <span class="ref">Foley+11</span></div>
<div class="card"><div class="name">XMMU J2235.3−2557</div><div class="num">z = 1.39 · M₂₀₀ ≈ 7 × 10¹⁴ M☉</div>"surprisingly massive" <span class="ref">Jee+09</span></div>
</div>
</div>
<div :class="['swap absolute inset-0 bg-white flex items-center gap-4', $clicks >= 2 ? 'opacity-100' : 'opacity-0']">
<img src="/figures/harrison_coles12_fig1.png" class="h-full w-auto" alt="Harrison and Coles 2012 Fig. 1: extreme value contours of the most massive cluster against redshift for LCDM, with the observed extreme clusters inside them">
<div class="text-[0.9rem] leading-snug">
<div class="eyebrow">Harrison & Coles 2012, Fig. 1</div>
EVS contours for the most massive cluster in the <b>whole sky</b> (ΛCDM), with the "extreme" clusters, El Gordo, SPT J2106 and XMMU J2235 among them. <b>None</b> lies above the 99% contour.
</div>
</div>
</div>

<div class="box-red mt-3" style="font-size: 0.9rem">

Each looked improbable in ΛCDM: claims of tension, or of primordial **non-Gaussianity** ($f_{\rm NL} \gtrsim 100$) <span class="ref">Hoyle, Jimenez & Verde 11</span>

</div>

<div v-click="1" class="box-green mt-3" style="font-size: 0.9rem">
<div class="eyebrow">Extreme value statistics: none in significant tension (all &lt; 2<span class="normal-case">σ</span>)</div>

- Over the **whole survey** (or sky), no significant tension
- Correct for **Eddington bias**: errors in the mass alongside a steep mass function means objects scatter to higher masses
- **Mass calibration** errors can bias the inferred masses

<div class="ref mt-1" style="white-space: normal">Davis+11; Harrison & Coles 11, 12; <b>Hotchkiss</b> 11; Mortonson+11; Waizmann+12; Harrison & <b>Hotchkiss</b> 13</div>
</div>

<!--
- [click 2] Harrison & Coles 2012 (MNRAS 421, L19), Fig. 1: 66/95/99% EVS contours and the modal most massive cluster against z, for f_sky = 1 (the conservative and, they argue, correct choice, since testing only regions where something unusual was already seen is an a-posteriori selection). All the observed "extreme" clusters (A2163, A370, RXJ1347, ACT J0102, PLCK G266, SPT J2106, SPT J0546, XMMU J2235, XMMU J0044) sit inside the 99% contour.
- History: Scott 1957 (AJ 62, 248), the "Scott effect" for brightest cluster galaxies as distance indicators; Tremaine & Richstone 1977 (too uniform to be just the brightest draw); Bhavsar & Barrow 1985 (MNRAS 213, 857), the first extreme value treatment; Bernstein & Bhavsar 2001 (two populations fit better). Voids: Chongchitnan 2015 (JCAP). High-z galaxies: Lovell+23; Heather+24.
- Masses: Jee+09 M200 = (7.3 +- 1.3)e14 (z ~ 1.4; spectroscopic 1.39); Foley+11 M200 = (1.27 +- 0.21)e15; Menanteau+12 M200a = (2.16 +- 0.32)e15 / h70.
- Hoyle, Jimenez & Verde 11: 14 clusters at z > 1, f_NL > 123 marginalised.
- [click] Harrison & Coles 2011, 2012 (Ian, a co-author on this paper) gave the exact EVS of the halo mass function; Hotchkiss 11 showed the "at least one above (M, z)" measure is biased towards tension; Harrison & Hotchkiss 13: all < 2 sigma.
- Those lessons carry straight over to JWST: the survey volume, Eddington bias, and the uncertainty in the mass itself.
-->

---

<div class="eyebrow">Background · 2022 onwards</div>

# JWST and the "universe breakers"

<div class="trow"><div class="yr jw">Jul 2022</div><div class="txt">

First NIRCam images: bright candidates at $z \approx 10$–$17$ within weeks <span class="ref">Naidu+22; Finkelstein+22; Castellano+23; Donnan+23</span>

</div></div>
<div class="trow"><div class="yr jw">2023</div><div class="txt">

**Labbé+23**: six red candidates at $7.4 \le z \le 9.1$ with $M_\star > 10^{10}\,{\rm M_\odot}$, one up to $\sim 10^{11}\,{\rm M_\odot}$

</div></div>
<div class="trow"><div class="yr jw">2023</div><div class="txt">

**Boylan-Kolchin 23**: at face value these need star formation efficiencies $\epsilon \gtrsim 0.6$, up to $\epsilon \approx 1$: "stress testing ΛCDM"

</div></div>
<div class="trow"><div class="yr us">2023</div><div class="txt">

**Lovell+23**: the extreme value distribution of the most massive galaxy, for each survey (next slide)

</div></div>
<div class="trow"><div class="yr">2023–24</div><div class="txt">

Masses revised down <span class="ref">Desprez+24; Wang+24</span>; interlopers: CEERS-93316, photo-$z \approx 16.4$ → $z_{\rm spec} = 4.91$ <span class="ref">Arrabal Haro+23</span>

</div></div>
<div class="trow"><div class="yr jw">2023–25</div><div class="txt">

Ultramassive passive galaxies at $3 < z < 5$ <span class="ref">Carnall+23, 24; Glazebrook+24</span>, and a massive passive galaxy at $z = 7.3$ <span class="ref">Weibel+25</span>

</div></div>
<div class="trow"><div class="yr jw">2024–26</div><div class="txt">

<span class="mk">●</span> **Spectroscopic** $z \approx 14$: JADES-GS-z14-0, -1 <span class="ref">Carniani+24</span>; MoM-z14 <span class="ref">Naidu+26</span>

</div></div>
<div class="trow"><div class="yr jw">2025</div><div class="txt">

<span class="mk">○</span> **Photometric** candidates at $z \gtrsim 16$, out to $z \approx 25$ <span class="ref">Pérez-González+25; Castellano+25</span>

</div></div>

<div class="jwst-pic"><img src="/img/jwst.png" alt="the James Webb Space Telescope"><div class="credit">Image: NASA</div></div>

<!--
- Labbe+23 (Nature 616, 266): ID 38094 at z = 7.48, log M* = 10.89 in their catalogue, "as high as ~1e11".
- Boylan-Kolchin 23 (Nat. Astron. 7, 731): eps(z~9) = 0.99, eps(z~7.5) = 0.84; consistency within the errors needs eps >= 0.57, against typical 0.1-0.3.
- Arrabal Haro+23 (Nature 622, 707): CEERS-93316 at z_spec = 4.912; dust plus strong lines mimicked a z ~ 16 break.
- Carniani+24: GS-z14-0 at z = 14.32 (14.18 from ALMA [OIII]), GS-z14-1 at 13.90. MoM-z14 at z = 14.44.
- Passive galaxies: Carnall+23 (Nature 619, 716), GS-9209, a massive quiescent galaxy at z = 4.658; Glazebrook+24, ZF-UDS-7329, an extraordinarily massive galaxy at z ~ 3.2 that formed its stars at z ~ 11; Weibel+25 (ApJ 983, 11), RUBIES, a massive quiescent galaxy at z = 7.3.
- Carnall+24 (EXCELS, MNRAS 534, 325; arXiv:2405.02242): EVS applied to ultramassive quiescent galaxies at 3 < z < 5 (with SFH reconstructions of their earlier assembly): unlikely in their area, implying extreme galaxy formation physics in the first billion years, but no conflict with LCDM.
- Jespersen+25a (ApJ 982, 23): cosmic variance broadens the EVS and lowers its median for small fields (slide on limitations). Jespersen, Carnall & Lovell 25b (ApJ 988, L19; arXiv:2507.05340): conditioning the EVS on each galaxy's environment, the quiescent galaxies are much less of a tension.
- Spectroscopic (filled) vs photometric (open) markers match the plots in Results 1 and 2.
-->

---

<div class="eyebrow">Background · how we tested them</div>

# EVS for the most massive galaxy <span class="ref">Lovell+23</span>

$M_\star = f_{\rm b}\, f_\star\, M_{\rm halo}$: the EVS of the halo mass function, times the baryon fraction and a lognormal stellar fraction

<svg viewBox="0 0 1000 120" class="w-full block mt-1" style="height: 4.4rem" aria-hidden="true">
  <defs>
    <marker id="labbe-arrow-head" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="#555" />
    </marker>
  </defs>
  <path d="M 250 112 C 330 -10, 670 -10, 735 100" fill="none" stroke="#555" stroke-width="9" stroke-linecap="round"
        marker-end="url(#labbe-arrow-head)" />
</svg>

<div class="grid grid-cols-2 gap-4">
<div>
<img src="/figures/labbe_2023.png" class="fig" alt="the 2023 figure: Labbe+22 masses at the all-baryon limit">
<div class="caption">2023: the original (arXiv) masses</div>
</div>
<div>
<img src="/figures/labbe_2026.png" class="fig" alt="the published Labbe+23 masses, mostly within 3 sigma">
<div class="caption">2026: the published masses (this paper, App. D)</div>
</div>
</div>

<div class="takeaway mt-4">

In 2023 several sat at or beyond the **all-baryons** limit ($f_\star = 1$, dashed). With the published masses, all but one lie within 3σ (one at +3.2σ).

</div>

<!--
- Same 38 arcmin^2 area (CEERS); median f_b f_star ~ 2%.
- Masses corrected for Eddington bias: the correction scales as the square of the mass uncertainty, so it matters for SED-fit masses (it is negligible for fluxes).
- Most of the change between the panels is in the masses, not the model.
-->

---

<div class="eyebrow">Background · the catch</div>

# Stellar masses depend on the inverse modelling

<img src="/figures/pg25_masses.png" class="fig" alt="the same photometry fit with BC03 and BPASS gives masses about 1.5 dex apart">

<div class="takeaway">

The **same photometry**, fit with two stellar population models, gives masses ~1.5 dex apart. With BC03 the candidates reach **+4.6σ**; with BPASS none is above **+1.2σ**.

</div>

<!--
- Perez-Gonzalez+25, MIDIS + NGDEEP, 17.6 arcmin^2: their BC03 masses vs the BPASS masses for the same photometry; BC03 uncertainties 0.2-0.6 dex.
- With BC03: -1.6 to +4.6 sigma, the z ~ 25.6 object well outside 3 sigma. With BPASS: -3.6 to +1.2 sigma.
- Whether there is tension depends on the SED-fitting choices as much as on the data. That's the motivation for moving the comparison.
-->

---
clicks: 4
---

<div class="eyebrow">Background · forward and inverse modelling</div>

# Where should we compare?

<div class="mt-1">
<ModellingChain3 :inverse="$clicks >= 1" :forward="$clicks >= 2"
  :highlight="$clicks === 3 ? ['hmf', 'sed-fit'] : $clicks >= 4 ? ['hmf', 'sed'] : []"
  :compare="$clicks === 3 ? 'gal' : $clicks >= 4 ? 'obs' : ''"
  :compare-label="$clicks >= 4 ? 'this work' : 'Lovell+23'" />
</div>

<div class="grid grid-cols-2 gap-3 mt-4">
<div v-click="3" class="box-green">
<div class="eyebrow">Physical space</div>

- Infer $M_\star$ object by object, with each fit's **priors** and SFH, SPS and dust **degeneracies**
- Hard to carry into a population statement

</div>
<div v-click="4" class="box-blue">
<div class="eyebrow">Observational space</div>

- Predict the **flux** in each band, and compare with what was measured
- Every assumption explicit, varied **one at a time**

</div>
</div>

<!--
- Simplified from the full chain: physics -> fields -> galaxies -> observations.
- [click 1] Inverse modelling: SED fitting from photometry to physical properties, phenomenological models back to haloes.
- [click 2] Forward modelling: halo models / simulations to galaxies, SED modelling to observables.
- [click 3] Lovell+23, and most tension claims, compare in the middle, in stellar mass, and so inherit every SED-fitting choice.
- [click 4] This work: forward-model all the way to the observable and compare there. The same choices still have to be made, but in one place, explicitly, and we can vary each and see what it does. And it's cheap: flux is linear in stellar mass.
-->

---

<div class="eyebrow">This work</div>

# From haloes to fluxes

<img src="/logos/synthesizer_logo.png" class="absolute top-5 right-7 h-14" alt="Synthesizer">

<div class="steps">
<div class="step"><div class="n">1</div><div class="what">

**Most massive halo** in the survey: the EVS of the halo mass function, for the survey's area

</div></div>
<div class="step-arrow">▼</div>
<div class="step"><div class="n">2</div><div class="what">

**Stellar mass** $M_\star = f_{\rm b} f_\star M_{\rm h}$: a median $f_{\rm b} f_\star \approx 2\%$, and $f_\star = 1$ as a hard ceiling

</div></div>
<div class="step-arrow">▼</div>
<div class="step"><div class="n">3</div><div class="what">

**Emission**: a parametric star formation history, BPASS stellar populations and Cloudy nebular emission, through the NIRCam filters with **Synthesizer**

</div></div>
<div class="step-arrow">▼</div>
<div class="step"><div class="n">4</div><div class="what">

**Flux** $F_\nu = M_\star\, \mathcal{F}_\nu(z;\theta)$: we **assume** every galaxy at a given $z$ has the same light per unit mass, so flux is linear in $M_\star$ and the mass percentiles map straight onto flux

</div></div>
</div>

<div class="box-grey mt-4">
<div class="eyebrow">Conservative assumptions</div>
No dust · maximal nebular emission (no escaping ionising photons) · no clustering
</div>

<!--
- Halo mass function: Behroozi+13 fit with hmf and a camb transfer function (Eisenstein & Hu extrapolation; App. A). Agrees with the GUREFT calibration of Yung+24 to ~10% (App. B).
- f_star is a distribution common to all haloes in the volume, so the most massive halo hosts the most massive galaxy; restricted to z > 2, where f_star independent of halo mass is reasonable.
- Fiducial: exponentially rising SFH, BPASS v2.2.1 binaries, Chabrier IMF 0.1-300 Msun, Z = 0.01, cloudy c23.01, f_esc = 0, Madau IGM.
- Ignoring clustering lowers the predicted maximum (Jespersen+25a), so ignoring it is conservative.
- The emission model only shifts the distribution; the halo mass function and f_star set its shape and width.
- Step 4 is an assumption: one SFH shape and emission model (theta) per redshift, applied to every galaxy, so light per unit mass is the same for all of them. Galaxy-to-galaxy scatter in the SFH (burstiness, App. C) relaxes it, and raises the prediction by <= 0.1 dex.
-->

---

<div class="eyebrow">This work</div>

# Redshifting the brightest galaxy

<SlideVideo src="/figures/spectrum_z.mp4" poster="/figures/spectrum_z.png" style="width: 100%"
  aria-label="the fiducial spectrum of the brightest galaxy redshifting through F150W and F444W, with each band's flux tracking its EVS contours" />

<!--
- Plays from the start on arriving at the slide, once (~12 s); made by tools/make_anim.py.
- Top: the fiducial exponential spectrum per unit mass, scaled by the EVS stellar mass percentiles for COSMOS-Web (shading = 1, 2, 3 sigma), observed from z = 3 to 17. The dots are its flux in F150W (blue) and F444W (red), which run along the median contours below.
- H-alpha is in F444W at z ~ 4.9-6.6, [OIII] 5007 at z ~ 6.8-9, [OII] at z ~ 9.4-12.4: these are the steps in the F444W curves. The Lyman break enters F150W at z ~ 10 and clears it at z ~ 12.7.
- The same scaling is step 4 of the last slide: the shape is fixed at each z, the mass sets the normalisation.
-->

---
clicks: 1
---

<div class="eyebrow">This work · star formation histories</div>

# Three shapes of star formation history

<img src="/figures/sfh_shapes.png" class="fig" alt="exponentially rising, lognormal and double power law star formation histories for a galaxy observed at z = 9">

<div class="relative mt-2">
<div :class="['swap', $clicks >= 1 ? 'opacity-0' : 'opacity-100']">

- Each normalised to the stellar mass formed by the time of observation, and truncated at the age of the Universe
- Fiducial: **exponentially rising**, doubling every ~70 Myr ($\tau = 0.1$ Gyr), like the rising histories inferred at $z \sim 3$–$8$
- Each form varied over a range: lognormal width, power-law slopes, and $\tau$ from 0.03 to 1 Gyr

</div>
<img src="/figures/sfh_spectra.png" :class="['fig swap absolute top-0 left-0', $clicks >= 1 ? 'opacity-100' : 'opacity-0']"
     alt="rest-frame spectra per unit mass of the three fiducial SFHs, with the NIRCam bands at z = 9">
</div>

<!--
- Lognormal: tau = 0.4, peak ~50 Myr before observation (0.25 bursty to 0.7 extended).
- Double power law: alpha = beta = 5, peak ~100 Myr before observation (alpha = beta = 10, sharp, to 1, a plateau).
- Exponential: tau = 0.1 Gyr, sSFR ~ 10 / Gyr; range 0.03 to 1 Gyr.
- [click] Their spectra per unit stellar mass formed, observed at z = 9 (as paper Fig. 1, but on a common scale). Shaded: the NIRCam bands shifted to the rest frame. The double power law peaked 100 Myr earlier and has almost stopped forming stars, so it has no nebular lines and is ~8x fainter per unit mass in the rest-UV: that's the ~0.9 dex on the next slide.
-->

---

<div class="eyebrow">This work · systematics</div>

# The star formation history matters most

<img src="/figures/sfh_flux.png" class="fig" alt="median brightest-galaxy flux in F444W for the three SFH forms, and the difference from the exponential">

<div class="takeaway">

The median brightest-galaxy flux for each form (lines), over its parameter range (shading). Against the double power law, which peaks ~100 Myr before observation, the rising exponential is **~0.9 dex** brighter by $z \approx 18$.

</div>

<!--
- Older stars at fixed stellar mass = less UV light per unit mass, so an earlier peak means a fainter prediction.
- Bottom panel is relative to the double power law: it gives the lowest 3 sigma limit, so it is the choice against which a candidate is most likely to look in tension. The lognormal sits ~0.8 dex above it by z ~ 18.
- In F115W the prediction drops out at z ~ 9.6 (the Lyman break).
-->

---

<div class="eyebrow">This work · systematics</div>

# The systematic budget

<div class="budget2 mt-4">
<div class="evs-bg" aria-hidden="true">
  <div class="s3" style="width: 89.2%"></div><div class="s2" style="width: 63.1%"></div><div class="s1" style="width: 33.8%"></div>
  <span class="sl" style="left: 33.8%">1σ</span><span class="sl" style="left: 63.1%">2σ</span><span class="sl" style="left: 89.2%">3σ</span>
</div>
<div class="row"><div class="lab">Star formation history<small>form, by z ≈ 18</small></div><div class="track"><div class="bar sfh" style="width: 69.2%"></div><span class="val">0.9</span></div></div>
<div class="row"><div class="lab">Metallicity<small>Z = 10⁻⁴ to 0.04</small></div><div class="track"><div class="bar" style="width: 23.1%"></div><span class="val">~0.3</span></div></div>
<div class="row"><div class="lab">Nebular emission<small>on or off</small></div><div class="track"><div class="bar" style="width: 20.0%"></div><span class="val">0.26</span></div></div>
<div class="row"><div class="lab">Initial mass function<small>Salpeter vs Chabrier, Kroupa</small></div><div class="track"><div class="bar" style="width: 15.4%"></div><span class="val">0.20</span></div></div>
<div class="row"><div class="lab">Stellar populations<small>BPASS, BC03, FSPS</small></div><div class="track"><div class="bar" style="width: 11.5%"></div><span class="val">0.15</span></div></div>
<div class="row"><div class="lab">Burstiness<small>damped random walk</small></div><div class="track"><div class="bar" style="width: 7.7%"></div><span class="val">0.1</span></div></div>
<div class="rule"></div>
<div class="row"><div class="lab"><b>Combined</b><small>in quadrature, approximate</small></div><div class="track"><div class="bar comb" style="width: 78.5%"></div><span class="val">≈ 1.0</span></div></div>
<div class="row axis"><div></div><div class="ticks"><span style="left: 0.0%">0</span><span style="left: 38.5%">0.5</span><span style="left: 76.9%">1</span><span class="unit">dex</span></div></div>
</div>

<div class="caption" style="text-align: right">Bars: shift in the predicted flux. Shading: the EVS itself, from its median to +1, 2 and 3σ (COSMOS-Web)</div>

<div class="takeaway mt-3">

Only the **star formation history** moves the prediction by more than 1σ (about 2σ); each other choice is ≲ 0.3 dex, under 1σ. Combined, ≈ 1 dex: between 2 and 3σ.

</div>

<!--
- Each varied one at a time around the fiducial, for the COSMOS-Web area.
- SFH: ~0.9 dex by z ~ 18; 0.7-1.2 dex by band over the COSMOS-Web redshifts.
- Metallicity 1e-4 to 0.04: +0.13 and -0.21 dex at z ~ 10-18. Nebular: up to +0.26 dex. IMF: Salpeter ~0.2 dex below Chabrier and Kroupa. SPS: <= 0.15 dex (BPASS brightest at z >= 5).
- Burstiness: <= 0.1 dex for the fiducial (0.24 dex, 50 Myr; Caplar & Tacchella 19); the brightest galaxy is then typically in the 2nd or 3rd most massive halo.
- Shading: the upper side of the EVS for COSMOS-Web is 0.44 / 0.82 / 1.16 dex from the median to +1 / 2 / 3 sigma, the same in every band and at every z (its width is set by the halo mass function and the f_star distribution; the emission model only shifts it). So a 0.9 dex SFH systematic is ~2 sigma; the quadrature sum, sqrt(0.9^2 + 0.3^2 + 0.26^2 + 0.2^2 + 0.15^2 + 0.1^2) = 1.02 dex, is ~2.5 sigma. Approximate: these are ranges, not Gaussian errors, and nebular emission and burstiness only push upwards.
- If asked why SED-fit masses move by ~1.5 dex with the SPS model (slide 11): the SPS row holds the SFH fixed. SED fitting can't: change the SPS model and the fit re-chooses the age, SFH, dust and nebular contribution. With rest-UV-only photometry the mass-to-light ratio is set by the age of the population, which the UV barely constrains (outshining), so the mass moves along that degeneracy by far more than the light per unit mass changes. That freedom is what the forward model exposes as the SFH systematic.
-->

---

<div class="eyebrow">This work · comparison</div>

# COSMOS-Web: right where we expect

<img src="/figures/cosmosweb.png" class="fig" style="width: 95%" alt="F150W and F444W predictions over COSMOS-Web, with the Casey+24 candidates around the median">

- Casey+24 candidates at $z \approx 9$–$14$ cluster around the **median**: all ≥ 1.0 dex below +3σ
- Only the most extreme SFH (a slow double power law) lifts the brightest to +3σ

<!--
- COSMOS-Web, 0.28 deg^2, aperture photometry and bagpipes redshifts. The EVS spans 2.5 dex between its +-3 sigma contours. All >= 1.4 dex below f_star = 1.
- Photo-z robustness, F444W: the median falls by 0.24-0.37 dex per unit z at z ~ 9-14, against a 1 sigma half-width of 0.45 dex, so dz = 1 shifts a candidate by 0.5-0.8 sigma. Lower z raises the expected maximum, so an interloper at the median is less, not more, remarkable. Contrast with the z >~ 16 candidates, which sit at the top of the bands.
- The most liberal choice: double power law peaking 200 Myr before observation with alpha = |beta| = 1.
- F150W: the prediction drops at z ~ 12.7 where the Lyman break leaves the band; the upper limits there are not in tension.
-->

---
clicks: 2
---

<div class="eyebrow">This work · comparison</div>

# Beyond $z \approx 13$: three searches in F356W

<div class="stack mx-auto" style="width: 80%">
  <img src="/figures/f356w_mcleod.png" alt="McLeod+26: two spectroscopic z of about 14 galaxies near the median">
  <img src="/figures/f356w_pg25.png" :class="$clicks >= 1 ? 'opacity-100' : 'opacity-0'" alt="Perez-Gonzalez+25: z of about 17 candidates typical, z of about 25 candidates at +4 sigma">
  <img src="/figures/f356w_castellano.png" :class="$clicks >= 2 ? 'opacity-100' : 'opacity-0'" alt="Castellano+25: five candidates, the brightest at +4.3 sigma">
</div>

<table class="stable mt-2">
<thead><tr><th>Search</th><th>Area</th><th>Redshifts</th><th>Position</th></tr></thead>
<tbody>
<tr><td class="s">McLeod+26</td><td>0.6 deg²</td><td><span class="mk">●</span> <b>spectroscopic</b>, z ≈ 14</td><td>−1.2σ, +0.1σ</td></tr>
<tr v-click="1"><td class="s">Pérez-González+25</td><td>17.6 arcmin²</td><td><span class="mk">○</span> photometric, z ≈ 17<br><span class="mk">○</span> photometric, z ≈ 25</td><td>−0.4 to +1.1σ<br><span class="hot">+3.6 to +4.4σ</span></td></tr>
<tr v-click="2"><td class="s">Castellano+25</td><td>615 arcmin²</td><td><span class="mk">○</span> photometric, z ≈ 16–17</td><td>+0.5 to <span class="hot">+4.3σ</span></td></tr>
</tbody>
</table>

<div v-click="2" class="takeaway mt-2">

Only **photometric** candidates reach the tail; both **spectroscopic** galaxies are typical.

</div>

<!--
- Each sample is compared only with the prediction for its own area.
- Position as a Gaussian-equivalent significance of PTE = P(F_max > F_obs), in the shell containing the candidate.
- PTEs: McLeod 0.88 and 0.48; PG25 z ~ 17: 0.64 to 0.13, z ~ 25: 2e-4 to 5e-6; Castellano 0.30 to 1e-5.
- The spectroscopic objects are typical; only photometric candidates are in the tail.
-->

---

<div class="eyebrow">This work · interpretation</div>

# Too bright, or the wrong redshift?

<img src="/figures/f356w_castellano_pz.png" class="fig" style="width: 84%" alt="Castellano+25 candidates with their bimodal redshift posteriors">
<div class="credit text-right">P(z): zphot, digitised from Castellano+25 Fig. 3</div>

- Spectroscopy pins down $z$; photometry gives a **posterior**. Every Castellano+25 candidate has a second solution at $z \approx 1$–$6$, holding 16–67% of the probability
- The brightest ($z = 16.3$, +4.3σ) sits 0.07 dex above the $f_\star = 1$ ceiling, yet its low-$z$ fit ($z \approx 3.3$) is almost as good ($\chi^2$ 0.65 vs 0.59)
- Precedent: CEERS-93316, photo-$z \approx 16.4$ → $z_{\rm spec} = 4.91$ <span class="ref">Arrabal Haro+23</span>

<!--
- Probabilities: zphot P(z < 7) of 0.16, 0.33, 0.67, 0.28 (brightest), 0.62; digitised from their Fig. 3, so approximate. Other codes in that figure (EAzY, BAGPIPES, CIGALE) differ in the balance. Their Table 1 gives z_high / z_low with chi^2 for each.
- At its low-z solutions the brightest's 230 nJy is ~2 dex below the median brightest galaxy for this area: unremarkable. Burstiness raises the f_star = 1 ceiling by about the same 0.07 dex.
- The sigmas use the published (best-fit) redshifts, with no marginalisation over p(z) and no correction for the redshift analogue of Eddington bias, so the quoted offsets may overstate the tension.
- The flux is bounded much more tightly than the redshift.
-->

---

<div class="eyebrow">This work · plausibility</div>

# Are the implied star formation rates physical?

<div class="relative">
<img src="/figures/evs_accretion.png" class="fig" style="width: 92%" alt="SFRs of the +3 sigma galaxy for each SFH form against the baryon accretion rate of the most massive halo">
<div class="absolute" style="top: 2.5%; right: 7%; width: 34%"><HaloAccretion /></div>
</div>

<div class="takeaway">

At $z > 6$ the +3σ galaxy forms stars more slowly than baryons can **accrete** onto its halo, $f_{\rm b}\dot{M}_{\rm h}$, for every SFH form: the bright tail does not need unphysical SFRs.

</div>

<!--
- 40 arcmin^2 field; SFRs averaged over 100 Myr; accretion rates from Yung+24.
- The limit is an efficiency of one: every accreted baryon forms stars immediately, above the <~0.2 usually inferred and above feedback-free starbursts.
- Exceeded only at low z: fiducial exponential at 2.1 < z < 3.9; the fastest exponential and the double power law up to z ~ 6.5 and 6.7. The lognormal never.
-->

---

<div class="eyebrow">Cosmic variance · Jespersen+25a,b</div>

# Galaxies cluster: one field is not the average field

<img src="/figures/jespersen25_fig1.png" class="fig" style="width: 83%" alt="Jespersen+25a Fig. 1: simulated JWST fields under high and low cosmic variance and Poisson sampling, their galaxy counts, and the distribution of the most massive galaxy in a single field">
<div class="credit text-right">Jespersen+25a (arXiv:2403.00050), Fig. 1</div>

- With clustering, small deep fields at $z \gtrsim 10$ are mostly **empty**, with a few **overdense**
- The most-massive distribution **broadens** and grows a **low-mass tail**: for a single JWST pointing the median drops by over 1 dex at $z > 5$ <span class="ref">Jespersen+25a</span>
- Conditioning on a field's **overdensity** can shift a candidate's significance <span class="ref">Jespersen+25b</span>

<!--
CHRISTIAN to talk through.
- The figure (Jespersen+25a, Fig. 1): 100 simulated fields, galaxies above 1e8 Msun, for sigma_CV = 4, 0.2 and 0 (Poisson only); the first two are realistic at z >= 10 for deep JWST surveys.
- Top row: high cosmic variance means most fields are nearly empty and a few are very overdense; low and Poisson look uniform.
- Middle row: counts per field go from Poisson-like to a highly skewed gamma distribution, with a pile-up at zero.
- Bottom row: the distribution of the most massive galaxy in a single field becomes much wider and switches from a positive (high-mass) to a negative (low-mass) skew; mean and median both drop and swap places.
- For this paper: we ignore clustering, which lowers the predicted maximum, so our limits are conservative. Cosmic variance is largest for a single contiguous field and is reduced when the same area is split across separate fields (contiguous geometry would be the liberal assumption).
- Jespersen+25b (with Carnall & Lovell): extreme objects sit preferentially in overdense, protocluster-like regions; conditioning on each galaxy's environment, the ultramassive quiescent galaxies at 3 < z < 5 are much less of a tension.
-->

---

<div class="eyebrow">Next steps</div>

# Where next?

<div class="flex items-center" style="height: 60%">
<div class="next-box">

- **Redshift PDFs** marginalise the probability to exceed over $p(z)$
- **Dust, AGN and bursty star formation** beyond the conservative limits here
- **Wide areas** Euclid and Roman probe the bright end over much larger volumes
- **Cosmic variance and environment** we are working on including these in the EVS framework

</div>
</div>

<div class="scopes">
<figure><img src="/img/euclid.jpg" alt="the Euclid spacecraft"><figcaption>Euclid</figcaption></figure>
<figure><img src="/img/roman.jpg" alt="the Nancy Grace Roman Space Telescope"><figcaption>Roman</figcaption></figure>
</div>
<div class="credit text-center">Euclid: ESA/ATG medialab (CC BY-SA 3.0 IGO) · Roman: NASA</div>

<!--
DRAFT: edit to your actual plans.
- p(z): the offsets here use the published redshifts.
- Cosmic variance: carry Jespersen+25a,b through to the flux predictions.
-->

---

# Summary

<div class="mt-4 big">

- **Extreme value statistics** gives the full distribution of the brightest galaxy expected in a given survey area, redshift and band
- **Forward modelling** allows us to make predictions directly in observed space
- The **star formation history** dominates the systematics (~0.9 dex by $z \approx 18$); SPS, IMF, metallicity and nebular emission are ≲ 0.3 dex
- Spectroscopically confirmed $z \approx 14$ galaxies are **typical**
- Photometric $z \gtrsim 16$ candidates sit at **+4σ**, at or above the most extreme tails
- These tensions are most likely related to **redshift uncertainties** and interlopers

</div>

<div class="flex items-center gap-6 mt-10">
<img src="/img/qr_arxiv.png" style="width: 7rem; height: 7rem" alt="QR code for arXiv:2610.23016">
<div>
<div class="hl" style="font-size: 1.2rem">arXiv:2610.23016</div>
<div class="small mt-1">Lovell, Martin, Tacchella, Jespersen & Harrison (2026)</div>
<div class="small mt-1"><code>pip install evstats</code> · github.com/christopherlovell/evstats</div>
</div>
</div>

---
layout: section
---

<div class="eyebrow">Bonus</div>

# Backups and the paper figures

<ul class="sec-list">
<li>Stellar populations, IMF and metallicity</li>
<li>Burstiness · the halo mass function</li>
<li>The paper's multi-panel figures, as published</li>
</ul>

---

<div class="eyebrow">Bonus · backup</div>

# Stellar populations, IMF and metallicity

<img src="/figures/evs_sps_imf_z_exp.png" class="fig" alt="paper Fig. 3: sensitivity to SPS model, IMF and metallicity">

---

<div class="eyebrow">Bonus · backup</div>

# Burstiness

<div class="grid grid-cols-[1fr_1fr] gap-4 items-center">
<img src="/figures/evs_burstiness.png" class="fig" alt="paper Fig. 9: shift in the median and +3 sigma flux from burstiness">

<div class="small">

- Galaxy-to-galaxy scatter in the SFH as a damped random walk: $\sigma_\delta = 0.24$ dex, $\tau_\delta = 50$ Myr <span class="ref">Caplar & Tacchella 19; SERRA</span>
- Median and +3σ flux rise by ≤ 0.1 dex; the brightest galaxy is typically in the 2nd or 3rd most massive halo
- $\sigma_\delta = 0.5$ dex raises it by 0.2–0.45 dex, but implies more $M_\star$ scatter at fixed halo mass than is inferred

</div>
</div>

---

<div class="eyebrow">Bonus · backup</div>

# The halo mass function

<div class="grid grid-cols-[1fr_1fr] gap-4 items-center">
<img src="/figures/evs_hmf_comparison.png" class="fig" alt="paper Fig. 8: Behroozi+13 against Yung+24 for the most massive halo">

<div class="small">

- Behroozi+13 (fiducial) and the GUREFT calibration of Yung+24 agree to ~10% over $z = 6$–$19$
- The transfer-function extrapolation beyond camb's $k_{\max}$ matters at the highest $z$: ~0.35 dex in $M_{\max}$ by $z \approx 18$ (App. A)

</div>
</div>

---

<div class="eyebrow">Bonus · paper Fig. 1</div>

# Star formation histories and their spectra

<div class="flex items-center" style="height: 86%">
<img src="/figures/sfh_models_comparison.png" class="fig" alt="paper Fig. 1: the three SFH forms and their rest-frame spectra">
</div>

---

<div class="eyebrow">Bonus · paper Fig. 2</div>

# SFH sensitivity in three bands

<div class="flex items-center" style="height: 86%">
<img src="/figures/evs_SFH_exp_shade.png" class="fig" alt="paper Fig. 2: median EVS flux for each SFH form in F115W, F277W and F444W">
</div>

---

<div class="eyebrow">Bonus · paper Fig. 4</div>

# COSMOS-Web in three bands

<div class="flex items-center" style="height: 86%">
<img src="/figures/evs_confs.png" class="fig" alt="paper Fig. 4: EVS flux over COSMOS-Web with the Casey+24 candidates">
</div>

---

<div class="eyebrow">Bonus · paper Fig. 5</div>

# Three searches beyond z ≈ 13

<div class="flex items-center" style="height: 86%">
<img src="/figures/evs_confs_f356w.png" class="fig" alt="paper Fig. 5: F356W predictions against three z > 13 searches">
</div>

---

<div class="eyebrow">Bonus · paper Fig. 6</div>

# The whole sky in three bands

<div class="flex items-center" style="height: 86%">
<img src="/figures/evs_confs_fullsky.png" class="fig" alt="paper Fig. 6: all-sky EVS flux in three bands">
</div>

---

<div class="eyebrow">Bonus · paper Fig. 10</div>

# Stellar mass comparisons

<div class="flex items-center" style="height: 86%">
<img src="/figures/evs_mass_panels.png" class="fig" alt="paper Fig. 10: EVS stellar mass against Labbe+23, Xiao+24 and Perez-Gonzalez+25">
</div>

---
class: flex flex-col justify-center
---

<div class="eyebrow">Bonus question</div>

# Under-appreciated: the optical depth to reionisation

<div class="big mt-4" style="line-height: 1.5">

The case for evolving dark energy from DESI and the CMB leans heavily on one poorly measured number: the optical depth to reionisation, $\tau$, from Planck's large-scale polarisation.

If $\tau$ were nearer 0.09 than 0.055, much of that preference would fade, and what sets $\tau$ is reionisation: the early-galaxy astrophysics JWST is now measuring.

</div>

<!--
- DESI BAO + CMB without Planck low-l EE gives tau = 0.090 +- 0.012; the evolving-DE preference drops from ~3 to ~1.5 sigma and the neutrino-mass problem goes away (Sailer+ PRL 2026, arXiv:2504.16932; Jhaveri, Karwal & Hu 2025, arXiv:2504.21813). That tau is 3-5 sigma from Planck low-l taken at face value.
- ACT, SPT and the other modern CMB analyses all adopt Planck's tau: a "single-point failure" (Sailer+).
- Live debate: Pop III early reionisation could reach tau ~ 0.09 within kSZ and Lya limits (Bansal, Kern & Huterer, arXiv:2611.16005); galaxy-driven models with kSZ + Lya give tau < 0.069 (Thornton+, arXiv:2612.07860); Lya + JWST suggest a late, rapid reionisation with tau ~ 0.049 (Elbers, arXiv:2508.21069).
- Caveat: individual bright galaxies contribute little to tau; it's the total ionising output, dominated by faint galaxies and escape fractions.
-->
