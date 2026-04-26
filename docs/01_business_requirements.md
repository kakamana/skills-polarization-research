# Business Requirements — Skills Polarization Replication (#122)

## 1. Problem Statement
Macro labor-market debates in the UAE (Emiratization, the post-2030 skill mix, the wage-polarization question) lean heavily on US-derived findings. Atalay et al. (2018) is the most-cited empirical evidence for the *task-content* shift away from routine work — but its analysis stops at 2000 and is US-only. Policy strategists at Dubai-government and ministry level want a **reproducible, extensible replication** of Atalay's task-share estimation that (a) goes through 2020 and (b) adds a directly comparable UAE job-ad layer covering 2010-2024. Outcome: a set of audited polarization metrics that a strategy team can cite without having to re-derive them from raw newspaper text.

## 2. Stakeholders
| Role | Interest | Success criterion |
|------|----------|-------------------|
| Strategy lead (govt / ministry) | Cite UAE polarization vs US benchmark | Side-by-side coefficient table, dated and reproducible |
| Workforce-planning analyst | Forecast role-mix transitions | Decade-by-decade task-share trajectories per region |
| Academic referee | Methodology audit | Published spec, code, synthetic-data card |
| Journalist / public | One headline number | Polarization index per region, per year |
| Internal HR research | Feed into other portfolio projects (#123, #128) | Documented column schema, tested loaders |

## 3. Business Objectives
1. Reproduce Atalay et al. (2018) **trend coefficient signs** on the synthetic occupation-year panel for routine-cognitive, routine-manual, nonroutine-cognitive and nonroutine-manual task shares.
2. Estimate the **polarization index** (defined in `docs/03_methodology.md`) for both the US (1980-2020) and UAE (2010-2024) layers.
3. Ship an API that returns trend coefficients, 95% CIs and the polarization index for any region/year window.
4. Keep all data under `data/processed/` reproducible from `python -m skills_polar.data` — no external downloads required.

## 4. KPIs
| KPI | Definition | Target | Baseline |
|-----|-----------|--------|----------|
| Sign-recovery rate | Coefficient signs match Atalay 2018 Table 2 | 4 / 4 | n/a |
| Within-R² (US fixed-effects) | OLS within-R² on US panel | ≥ 0.55 | 0.30 |
| Polarization-index slope (US) | OLS slope of polarization index on year | > 0 | – |
| Reproducibility | Re-run from scratch yields identical coefficients (seed-stable) | bit-for-bit | – |

## 5. Scope
**In scope:** synthetic occupation-year task-share panel 1980-2020 (US) and 2010-2024 (UAE); OLS / fixed-effects task-share regressions; polarization index; comparative US-vs-UAE dashboard.
**Out of scope:** wage-polarization labor-economics extension (e.g., Autor-Dorn 2013); causal identification claims; sub-national US analysis.

## 6. Constraints & Assumptions
- **Data**: synthetic only. The original Atalay newspaper-ads source is not redistributable; we calibrate marginals to match Table 1/Table 2 in the paper.
- **Compute**: CPU-only; statsmodels OLS on ≤ 50k rows fits in seconds.
- **Reproducibility**: deterministic synthetic-data generation (`seed=42`) is non-negotiable.
- **Latency**: API p95 < 200 ms (precomputed coefficient table).

## 7. Risks
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Synthetic marginals drift from Atalay's published figures | Medium | High | Document target shares in data/data_card.md; CI assertion |
| UAE layer over-extrapolated (only 15 yrs) | High | Medium | Caveat in methodology §6; show wide CIs |
| Confused with the H15 HR-portfolio version | Medium | Low | README explicitly cross-references H15 |
| Polarization-index definition contested | Medium | Medium | Methodology §3 cites Goos-Manning 2007 closed-form |

## 8. Timeline
- **Week 1** — Synthetic data generator + EDA notebook
- **Week 2** — Task-share regressions + polarization index
- **Week 3** — UAE layer + comparative analysis
- **Week 4** — API + UI + model card
- **Week 5** — Content (Medium/LinkedIn); ship
