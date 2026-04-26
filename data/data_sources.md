# Data Sources — Skills Polarization (#122)

## Primary

| # | Source | URL | Use | License |
|---|--------|-----|-----|---------|
| 1 | Atalay et al. (2018) *The Evolution of Work in the United States* | https://doi.org/10.1126/sciadv.aao6030 | Calibration anchor (Table 1, Table 2 marginals + signs) | Sci. Adv. open access |
| 2 | Synthetic occupation-year task-share panel | `src/skills_polar/data.py` | Reproducible analysis substrate | MIT (this repo) |

## Secondary / reference

| Source | URL | Use |
|--------|-----|-----|
| Autor, Levy & Murnane (2003) | QJE 118(4): 1279-1333 | Original task-content framework |
| Goos, Manning & Salomons (2014) | AER 104(8): 2509-26 | Polarization-index closed form |
| Acemoglu & Autor (2011), Handbook of Labor Economics | – | Tasks-and-skills theoretical scaffold |
| O*NET 28.1 | https://www.onetcenter.org/database.html | Cross-checking the occupation list |
| BLS OEWS | https://www.bls.gov/oes/ | Employment-weight sanity checks |
| Dubai Future Foundation 2019 future-of-work | https://www.dubaifuture.gov.ae/ | UAE-layer narrative anchors |
| Federal Competitiveness & Statistics Centre (UAE) | https://fcsa.gov.ae/ | UAE labor-market reports |

## Synthetic generator

`src/skills_polar/data.py::make_panel(seed=42)` builds the panel from scratch using the calibration anchors above. No download needed.

## Attribution

If you publish results using this pipeline, cite:
- Atalay, Phongthiengtham, Sotelo, Tannenbaum, *The Evolution of Work in the United States*, **Sci. Adv.** 4(6): eaao6030 (2018).
- This repository's synthetic-panel methodology in `docs/03_methodology.md`.
