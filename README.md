# How bright can a galaxy be? — Cosmology Talks

Square Slidev deck for the Cosmology Talks interview on Lovell et al. (arXiv:2610.23016),
live at https://www.christopherlovell.co.uk/evstats-cosmology-talks/

    npm ci
    npm run dev            # localhost:3030; presenter view with notes at localhost:3030/presenter
    npm run export:clicks  # evs_cosmology_talks.pdf, one page per click

Pushing to `main` rebuilds and redeploys the site. The slide map is at the top of `slides.md`.

Figures are redrawn as square-friendly single panels from the paper scripts
(`~/code/evstats/example/observables`):

    ~/venvs/synth/bin/python tools/make_figs.py [name ...]
    ~/venvs/synth/bin/python tools/make_anim.py   # the redshifting-spectrum video on the SFH slide

Third-party material is credited on the slides: Harrison & Coles 2012 Fig. 1 (arXiv:1111.1184),
Jespersen+25a Fig. 1 (arXiv:2403.00050), the El Gordo
image (NASA/CXC et al.), the JWST and Roman renders (NASA, public domain), the Euclid render (ESA/ATG medialab, CC BY-SA 3.0 IGO), NIRCam
cutouts (DAWN JWST Archive, `data/*.fits`), and the Castellano+25 P(z), digitised from their
Fig. 3 with `tools/digitise_castellano_pz.py` (`data/castellano25_pz.csv`).
