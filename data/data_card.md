# Data Card — Skills Polarization Panel (#122)

## Dataset composition

| Layer | Built by | Rows × cols | Purpose |
|-------|----------|-------------|---------|
| US occupation-year task shares (1980-2020) | `src/skills_polar/data.py::make_us_panel` | ≥ 24,000 × 7 | Atalay 2018 replication |
| UAE occupation-year task shares (2010-2024) | `src/skills_polar/data.py::make_uae_panel` | ≥ 6,000 × 7 | Comparative extension |
| Combined panel (output of `make_panel`) | concat above | **≥ 30,000 × 7** | Single artifact for analysis |

## Schema

| Column | Type | Description |
|--------|------|-------------|
| `occupation` | str | Occupation name (200 distinct, drawn from a fixed seed list) |
| `year` | int | Calendar year |
| `routine_cognitive_share` | float ∈ [0, 1] | RC task share |
| `routine_manual_share` | float ∈ [0, 1] | RM task share |
| `nonroutine_cognitive_share` | float ∈ [0, 1] | NRC task share |
| `nonroutine_manual_share` | float ∈ [0, 1] | NRM task share |
| `region` | {`US`, `UAE`} | Region the row belongs to |

The four task-share columns sum to 1.0 within numerical noise.

## Calibration anchors

The synthetic generator is calibrated to:
- Atalay et al. 2018, **Table 1** mean task shares c. 1960 and c. 2000 (US).
- Atalay et al. 2018, **Table 2** trend signs over 1960-2000.

For the UAE layer, knowledge-economy oversampling post-2015 is informed by Dubai Future Foundation 2019 and FCSC labor-market reports.

## Known limitations

- **Synthetic only**: the original Atalay newspaper-ad corpus is not redistributable; this panel is a calibrated stand-in.
- **UAE layer is short** (15 years) — wide confidence intervals; do not extrapolate beyond 2024.
- **Occupation list is curated**, not exhaustive — 200 SOC-style names representative of the labor market.
- **No wage data** (this project is task-share only; wage polarization is a downstream extension).

## PII
None. The panel is occupation-year aggregates; no individual records.

## Reproducing

```bash
python -m skills_polar.data
```

Deterministic output under `data/processed/`:
- `task_share_panel.parquet` — combined panel (≥ 30,000 rows)
- `task_share_panel_us.parquet` — US-only slice
- `task_share_panel_uae.parquet` — UAE-only slice

Seed = 42; output is bit-for-bit reproducible.

## Licensing
- Synthetic data — MIT (this repo).
- Methodology cites Atalay et al. 2018 (Sci. Adv., open access).
