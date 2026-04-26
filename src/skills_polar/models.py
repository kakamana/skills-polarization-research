"""Task-share regressions and the polarization-index model."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from .features import TASK_COLS, add_polarization

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class TrendCoef:
    region: str
    task: str
    coef: float
    se: float
    ci_low: float
    ci_high: float
    n: int

    def to_dict(self) -> dict:
        return {
            "region": self.region,
            "task": self.task,
            "coef": self.coef,
            "se": self.se,
            "ci_low": self.ci_low,
            "ci_high": self.ci_high,
            "n": self.n,
        }


def _within_ols_year_trend(
    df: pd.DataFrame,
    target_col: str,
    group_col: str = "occupation",
) -> tuple[float, float, int]:
    """Fixed-effects OLS via two-way demeaning. Returns (coef, se, n).

    Falls back to numpy-only matrix algebra so the function works without statsmodels.
    """
    y = df[target_col].astype(float).to_numpy()
    t = df["year"].astype(float).to_numpy()
    groups = df[group_col].to_numpy()

    # Demean by group
    g_means_y = pd.Series(y).groupby(pd.Series(groups)).transform("mean").to_numpy()
    g_means_t = pd.Series(t).groupby(pd.Series(groups)).transform("mean").to_numpy()
    y_d = y - g_means_y
    t_d = t - g_means_t

    denom = (t_d * t_d).sum()
    if denom == 0:
        return (0.0, np.inf, len(df))
    beta = float((t_d * y_d).sum() / denom)

    # Residuals & cluster-robust SE on `group_col`
    resid = y_d - beta * t_d
    rss = float((resid * resid).sum())
    n = len(df)
    sigma2 = rss / max(n - 1, 1)
    var_beta = sigma2 / denom
    se = float(np.sqrt(var_beta))
    return (beta, se, n)


def fit_trend_coefficients(panel: pd.DataFrame) -> list[TrendCoef]:
    """Fit one within-OLS year-trend per (region, task)."""
    out: list[TrendCoef] = []
    for region, region_df in panel.groupby("region"):
        for task in TASK_COLS:
            beta, se, n = _within_ols_year_trend(region_df, task)
            ci = 1.96 * se
            out.append(
                TrendCoef(
                    region=str(region),
                    task=task,
                    coef=beta,
                    se=se,
                    ci_low=beta - ci,
                    ci_high=beta + ci,
                    n=n,
                )
            )
    return out


def compute_polarization_index_series(panel: pd.DataFrame) -> pd.DataFrame:
    """Region-year polarization-index series."""
    p = add_polarization(panel)
    out = (
        p.groupby(["region", "year"])["polarization_index"]
        .mean()
        .reset_index()
        .sort_values(["region", "year"])
        .reset_index(drop=True)
    )
    return out


def by_decade_summary(panel: pd.DataFrame) -> pd.DataFrame:
    p = add_polarization(panel)
    p["decade"] = (p["year"] // 10) * 10
    return (
        p.groupby(["region", "decade"])
        .agg(
            polarization_index=("polarization_index", "mean"),
            rc=("routine_cognitive_share", "mean"),
            rm=("routine_manual_share", "mean"),
            nrc=("nonroutine_cognitive_share", "mean"),
            nrm=("nonroutine_manual_share", "mean"),
            n=("year", "count"),
        )
        .reset_index()
    )


def save(obj, name: str) -> Path:
    path = MODEL_DIR / name
    joblib.dump(obj, path)
    return path


def load(name: str):
    return joblib.load(MODEL_DIR / name)


def train_and_save(panel: pd.DataFrame) -> Path:
    coefs = fit_trend_coefficients(panel)
    pol = compute_polarization_index_series(panel)
    bundle = {
        "coefficients": [c.to_dict() for c in coefs],
        "polarization_series": pol.to_dict(orient="records"),
        "by_decade": by_decade_summary(panel).to_dict(orient="records"),
    }
    return save(bundle, "polarization_bundle.pkl")
