# Model Card — Skills Polarization Bundle (#122)

## Intended use
Reproducible artifact replicating Atalay et al. (2018) task-share trend coefficients on a synthetic US occupation-year panel (1980-2020) and extending to a UAE layer (2010-2024). Decision-support for strategy / research, not for individual labor decisions.

## Training data
Synthetic occupation-year panel built by `src/skills_polar/data.py`. ≥ 30,000 rows. Calibrated to Atalay 2018 Table 1/Table 2. See `data/data_card.md`.

## Model family
- Within-OLS year-trend per (region, task category) — fixed effects on occupation
- Polarization-index (closed-form, Goos-Manning-flavoured)
- Bundle artifact = coefficients + CI + polarization series

## Metrics (held-out, to be filled)
| Metric | Target |
|--------|--------|
| Sign-recovery (US, 4 categories) | 4 / 4 |
| Within-R² (US) | ≥ 0.55 |
| Polarization-index slope (US) | > 0 |
| API p95 latency | < 200 ms |

## Limitations
- Synthetic data only — see `docs/02_feasibility_study.md` §1.
- UAE layer is short and modelled.
- Non-causal estimation; no wage layer.

## Ethical considerations
- Every API response carries a synthetic-data disclaimer.
- Methodology cites Atalay 2018 as the substantive source.
- UAE results are labelled as a modelled extrapolation.

## Retraining
Static artifact; rebuild on calibration-anchor changes only.

## Ownership
- On-call DS: Asad
- Runbook: `mlops/runbook.md`
