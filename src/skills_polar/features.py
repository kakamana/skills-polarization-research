"""Feature engineering for the task-share panel."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

TASK_COLS = [
    "routine_cognitive_share",
    "routine_manual_share",
    "nonroutine_cognitive_share",
    "nonroutine_manual_share",
]


def add_decade(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["decade"] = (out["year"] // 10) * 10
    return out


def add_polarization(df: pd.DataFrame) -> pd.DataFrame:
    """Goos-Manning-flavoured polarization index per row."""
    out = df.copy()
    out["polarization_index"] = (
        out["nonroutine_cognitive_share"]
        + out["nonroutine_manual_share"]
        - out["routine_cognitive_share"]
        - out["routine_manual_share"]
    )
    return out


def demean_within(df: pd.DataFrame, by: str, cols: list[str]) -> pd.DataFrame:
    """Two-way demeaning: subtract per-group mean from each numeric column."""
    out = df.copy()
    for c in cols:
        means = out.groupby(by)[c].transform("mean")
        out[f"{c}__within"] = out[c] - means
    return out


def build_feature_pipeline() -> Pipeline:
    """Generic preprocessing pipeline for downstream sklearn models."""
    numeric_cols = [
        "year", "polarization_index",
        "routine_cognitive_share", "routine_manual_share",
        "nonroutine_cognitive_share", "nonroutine_manual_share",
    ]
    categorical_cols = ["region", "occupation"]
    pre = ColumnTransformer(
        transformers=[
            ("num", Pipeline([("scaler", StandardScaler())]), numeric_cols),
            (
                "cat",
                Pipeline([("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False))]),
                categorical_cols,
            ),
        ]
    )
    return Pipeline(steps=[("pre", pre)])


def panel_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Compute the region × decade × task-category mean-share table."""
    df = add_decade(df)
    rows = []
    for (region, decade), g in df.groupby(["region", "decade"]):
        rows.append(
            {
                "region": region,
                "decade": int(decade),
                "n": len(g),
                **{c: float(g[c].mean()) for c in TASK_COLS},
            }
        )
    return pd.DataFrame(rows).sort_values(["region", "decade"]).reset_index(drop=True)


def employment_weighted_mean(df: pd.DataFrame, value_col: str, weight_col: str | None = None) -> float:
    """Employment-weighted mean of `value_col` (synthetic uses uniform weights)."""
    if weight_col is None:
        return float(df[value_col].mean())
    w = df[weight_col].astype(float).to_numpy()
    v = df[value_col].astype(float).to_numpy()
    return float(np.average(v, weights=w))
