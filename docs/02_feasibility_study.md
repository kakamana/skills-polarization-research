# Feasibility Study — Skills Polarization Replication (#122)

## 1. Data feasibility

### Primary (synthetic, calibrated)
- **Source**: `src/skills_polar/data.py::make_panel()` builds an occupation-year task-share panel.
  - 200 occupations × 41 years (1980-2020) for the US layer = 8,200 rows.
  - 200 occupations × 15 years (2010-2024) for the UAE layer = 3,000 rows.
  - Multiple draws per occupation-year (sub-sector noise) bring the total to **≥ 30,000 rows**.
- **Calibration anchor**: Atalay, Phongthiengtham, Sotelo & Tannenbaum (2018) *The Evolution of Work in the United States* (Sci. Adv. 2018; DOI 10.1126/sciadv.aao6030), Table 1 reports mean task shares circa 1960 and 2000; we interpolate and extrapolate while preserving the published trend signs.
- **License**: Synthetic; MIT (this repo).

### Why no real data
- The Atalay source — a hand-coded newspaper-ad corpus — is not publicly redistributable.
- The US BLS / O*NET task tables are public but use a different taxonomy (post-2003 SOC) and don't go back to 1980, so they cannot replicate Atalay 2018 directly.
- A truly faithful replication therefore requires either author access or a calibrated synthetic stand-in — we use the latter, **transparently**, with marginals anchored to the published tables.

### UAE layer (synthetic)
- Calibrated to the few public anchors that do exist: Tahseen 2017 / Dubai Future Foundation 2019 future-of-work scans; Dubai Statistics Center labor reports; UAE Vision 2030 documents. We oversample knowledge-economy roles starting 2015 to reflect the documented shift.

## 2. Technical feasibility
- **Algorithmic shortlist**
  - Baseline: pooled OLS, year as regressor (`statsmodels.OLS`).
  - Main: occupation fixed-effects + year trend (within-OLS via demeaning).
  - Polarization index: closed-form weighted task-share variance (Goos-Manning 2007 spirit).
  - Stretch: random-effects panel (`statsmodels.MixedLM`) for sensitivity.
- **Compute**: CPU-only; full panel fits OLS in < 1 s.
- **Serving**: precomputed coefficient table → FastAPI in-memory dict + statsmodels cached fit.

## 3. Economic feasibility
| Line item | Monthly cost |
|-----------|--------------|
| 1× small container | ~$8 |
| Storage | ~$1 |
| **Total** | **~$9 / mo** |

**Value:** policy / strategy decks routinely cite Atalay 2018; an audited, extended, UAE-aware replication is a one-time research artifact that pays back across many citations.

## 4. Operational feasibility
- **Retraining**: not applicable in the supervised-ML sense; the panel is a static estimation artifact. Re-build trigger = updated Atalay marginals or new UAE anchor data.
- **Monitoring**: a deterministic-build CI step asserts coefficient signs match the paper.
- **Human review**: methodology PR review by an economist before any quoted-coefficient release.

## 5. Ethical / legal feasibility
- **Synthetic data**: no PII, no proprietary newspaper text reproduced.
- **Citation discipline**: every output cites Atalay et al. 2018 explicitly; this work is a *replication*, not original empirical evidence.
- **UAE layer** is a *modelled extrapolation* — the UI labels it as such.
- **Policy use**: results are intended as background reading material, not the basis for individual labor-market interventions.

## 6. Recommendation
**Go.** Synthetic-only, deterministic, sign-anchored to a peer-reviewed paper. The main risk — confusion with the H15 HR-portfolio version — is mitigated by explicit cross-referencing.
