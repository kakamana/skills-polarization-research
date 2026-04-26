# Methodology — Skills Polarization (Atalay 2018 extended)

This project is an extended replication of:

> **Atalay, Phongthiengtham, Sotelo & Tannenbaum (2018).** *The Evolution of Work in the United States.* **Science Advances**, 4(6), eaao6030. DOI [10.1126/sciadv.aao6030](https://doi.org/10.1126/sciadv.aao6030).

Their core estimation strategy: classify newspaper job-ad text into four task categories (routine-cognitive, routine-manual, nonroutine-cognitive, nonroutine-manual), build per-occupation-year task shares, and regress shares on year (with occupation fixed-effects) to recover trend coefficients.

We replicate this on a **synthetic but structurally faithful** occupation-year panel (1980-2020) and extend with a **UAE job-ad layer** (2010-2024).

---

## 1. EDA plan

- Distribution of task shares per region per decade.
- Correlation between the four task-share columns (must approximately sum to 1; numerical-noise check).
- Top occupations by routine-cognitive share — sanity-check against Atalay Table 1 (clerical, bookkeeping, administrative-support).
- US vs UAE side-by-side mean-share evolution.

## 2. Task-share regressions (Atalay's spec)

For occupation $i$, year $t$, region $r$, and task category $k \in \{\text{RC, RM, NRC, NRM}\}$:

$$
\text{share}_{ikrt} = \alpha_{ir} + \beta_{kr} \cdot t + \gamma_{kr} \cdot D_r + \varepsilon_{ikrt}
$$

where $\alpha_{ir}$ is an occupation-by-region fixed effect and $D_r$ is a region dummy. Parameters of interest:
- $\beta_{kr}$ — annual trend in task-share $k$ within region $r$.

**Atalay 2018 (Table 2)** finds (US, 1960-2000): $\beta_{\text{RC}}<0$, $\beta_{\text{RM}}<0$, $\beta_{\text{NRC}}>0$, $\beta_{\text{NRM}} \approx 0$. Our **sign-recovery test** (`docs/04_evaluation.md` §2) requires the same signs on the synthetic 1980-2020 panel.

We fit the within-OLS via two-way demeaning, equivalent to:

$$
\widetilde{y}_{ikrt} = (\text{share}_{ikrt} - \bar{\text{share}}_{i \cdot})\,, \quad
\widetilde{t}_{rt} = (t - \bar{t}_{r})
$$

then estimate $\widetilde{y} = \beta \widetilde{t} + e$. Standard errors are clustered at the occupation level.

## 3. Polarization index

We use a Goos-Manning-flavoured closed-form. Define:

$$
P_{rt} = \text{share}_{\text{NRC}, rt} + \text{share}_{\text{NRM}, rt} - \text{share}_{\text{RC}, rt} - \text{share}_{\text{RM}, rt}
$$

(employment-weighted mean across occupations within region-year). Higher $P$ = more polarized labor market (cognitive/non-routine cluster relative to routine middle).

A positive **slope of $P$ on year** is the headline polarization-rising claim.

Reference: Goos, Manning & Salomons (2014), *Explaining Job Polarization*, *AER*, 104(8): 2509-26.

## 4. UAE comparative layer

UAE-specific calibration:
- Knowledge-economy oversample post-2015 (Vision 2030 / Dubai Future Foundation evidence).
- Public-sector vs private-sector mix held at 18% / 82% in line with FCSC reports.
- Reported with **wide CIs** because the layer covers only 15 years.

We compute the **US-UAE polarization-index gap** $\Delta P_t = P_{\text{US},t} - P_{\text{UAE},t}$ for each shared year (2010-2020) and report its narrowing trajectory.

## 5. Cross-validation / sensitivity

- **Decade hold-out**: drop one decade at a time; check coefficient stability.
- **Occupation hold-out**: drop top 10 occupations by employment; check robustness.
- **Random-effects vs fixed-effects**: Hausman test (statsmodels).

## 6. Caveats (read before quoting any coefficient)

- The 1980-2020 panel is **synthetic, calibrated**; the original Atalay corpus is not redistributable.
- The UAE layer is a **modelled extrapolation** with sparse anchor data.
- Polarization-index magnitudes are not directly comparable across the Atalay-Goos-Manning-Autor literature (different denominators); the *sign* and *slope* are what we audit.

## 7. References

- Atalay, Phongthiengtham, Sotelo, Tannenbaum (2018), *The Evolution of Work in the United States*, **Sci. Adv.** 4(6): eaao6030. DOI [10.1126/sciadv.aao6030](https://doi.org/10.1126/sciadv.aao6030).
- Autor, Levy, Murnane (2003), *The Skill Content of Recent Technological Change*, **QJE**, 118(4): 1279-1333.
- Goos, Manning, Salomons (2014), *Explaining Job Polarization*, **AER**, 104(8): 2509-26.
- Acemoglu & Autor (2011), *Skills, Tasks and Technologies*, **Handbook of Labor Economics**, vol. 4.
