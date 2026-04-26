# Evaluation Plan — Skills Polarization (#122)

## 1. Held-out test

For panel estimation a literal train/test split is awkward; we use:
- **Decade hold-out**: leave out 1990s, 2000s, 2010s in turn; refit; check coefficient drift < 25%.
- **Occupation hold-out**: drop top 10 occupations by employment; refit; coefficient signs unchanged.

## 2. Sign-recovery scorecard (the headline gate)

| Region | Task category | Atalay 2018 sign | Recovered sign | Pass? |
|--------|---------------|------------------|----------------|-------|
| US | Routine-cognitive | – | – | – |
| US | Routine-manual    | – | – | – |
| US | Nonroutine-cognitive | + | – | – |
| US | Nonroutine-manual | ≈0 | – | – |

Pass condition: 4 / 4 sign matches on the US panel. Filled in after notebook 03.

## 3. Within-R² and standard-error sanity

- Within-R² of the fixed-effects regression per task category, US ≥ 0.55, UAE ≥ 0.40 (lower bar — 15-year panel).
- Cluster-robust standard errors at the occupation level.

## 4. Polarization index

- Plot $P_{\text{US},t}$ for $t \in [1980, 2020]$; expect monotonically increasing.
- Plot $P_{\text{UAE},t}$ for $t \in [2010, 2024]$; expect rising, narrower CI later in panel.
- Plot $\Delta P_t = P_{\text{US},t} - P_{\text{UAE},t}$ for the 2010-2020 overlap.

## 5. Sensitivity tests
- Re-fit with random-effects (statsmodels MixedLM); Hausman test.
- Re-fit with year as categorical (dummies) instead of continuous.
- Inject 5% noise on input shares; verify coefficient stability.

## 6. Robustness reporting
- Coefficient table with 95% cluster-robust CIs in `notebooks/04_eval.ipynb`.
- Diagnostic plot: residuals vs fitted values per region, per category.

## 7. Deployment-readiness checklist
- [ ] Sign-recovery: 4 / 4 US, ≥ 3 / 4 UAE
- [ ] Within-R² gate met
- [ ] Polarization index monotonically increasing on US panel
- [ ] API returns coefficient table + CI + polarization index
- [ ] UI shows region selector and time-series chart
- [ ] Synthetic-data caveat block visible in API docs and UI footer
