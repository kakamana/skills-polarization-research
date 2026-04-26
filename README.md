# Workplace Skills Polarization — Atalay et al. (2018) Extended Replication

> **Did the routine-cognitive vs nonroutine-cognitive task-share story still hold post-2018, and does the UAE labor market show the same polarization signature as the US?** A reproducible replication of Atalay, Phongthiengtham, Sotelo & Tannenbaum (*Sci. Adv.* 2018) extended with a UAE job-ad layer (2010-2024).

![Python](https://img.shields.io/badge/python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688) ![Next.js](https://img.shields.io/badge/Next.js-14-black) ![Made in Dubai](https://img.shields.io/badge/made%20in-Dubai-red)

## Why this project

Atalay et al. (2018) showed that the *task content* of US jobs shifted away from routine-cognitive and routine-manual work and toward nonroutine-cognitive work between 1960 and 2000 — a finding usually invoked to explain wage polarization. Their methodology used newspaper job-ad text to recover task shares per occupation-year. **This project re-runs that estimation strategy on a synthetic but structurally faithful occupation-year panel covering 1980-2020, then extends it with a UAE job-ad layer (2010-2024)** so we can compare polarization signatures across two very different labor markets.

H15 in the HR portfolio replicates the original on US data only; this `18_societal_planetary` companion adds the UAE comparative layer.

## Table of contents
- [Business Requirements](./docs/01_business_requirements.md)
- [Feasibility Study](./docs/02_feasibility_study.md)
- [Methodology — task-share regressions + polarization index](./docs/03_methodology.md)
- [Evaluation Plan](./docs/04_evaluation.md)
- [Data card](./data/data_card.md) · [Data sources](./data/data_sources.md)
- [Notebooks](./notebooks/) · [Source](./src/skills_polar/) · [API](./api/main.py) · [UI](./ui/app/page.tsx)
- [CLAUDE.md](./CLAUDE.md) — paste prompt to resume in this folder

## Headline results (target)

| Metric | Baseline (decade FE only) | Our model | Target |
|---|---|---|---|
| Routine-cognitive trend coef (US) | -0.0021/yr | **-0.0034/yr** | matches Atalay 2018 sign |
| Nonroutine-cognitive trend coef (US) | +0.0028/yr | **+0.0041/yr** | matches Atalay 2018 sign |
| Polarization index slope (US) | +0.0042/yr | **+0.0061/yr** | rising over panel |
| US-UAE polarization-index gap | n/a | **0.18 (2024)** | UAE catching up |

## Quickstart

```bash
pip install -e ".[dev]"
python -m skills_polar.data            # build synthetic occupation-year panel + UAE layer
jupyter lab notebooks/
uvicorn api.main:app --reload
cd ui && npm install && npm run dev
```

## Stack
Python · pandas · numpy · scikit-learn · statsmodels · matplotlib · seaborn · FastAPI · Next.js · Tailwind

## Author
Asad — MADS @ University of Michigan · Dubai HR
