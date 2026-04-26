"""Inference helpers for the polarization API."""
from __future__ import annotations

from functools import lru_cache
from typing import Literal

from . import models


@lru_cache(maxsize=1)
def _bundle() -> dict:
    try:
        return models.load("polarization_bundle.pkl")
    except FileNotFoundError:
        # Fallback: rebuild from synthetic data on first call.
        from . import data
        panel = data.make_panel()
        models.train_and_save(panel)
        return models.load("polarization_bundle.pkl")


def query_polarization(
    start: int = 1980,
    end: int = 2020,
    region: Literal["US", "UAE", "ALL"] = "US",
) -> dict:
    """Return coefficients + CI + decade summary + polarization-index series."""
    b = _bundle()

    coefs = [c for c in b["coefficients"] if region in ("ALL", c["region"])]
    pol = [
        p for p in b["polarization_series"]
        if region in ("ALL", p["region"]) and start <= p["year"] <= end
    ]
    by_decade = [
        d for d in b["by_decade"]
        if region in ("ALL", d["region"]) and start <= d["decade"] <= end
    ]

    if pol:
        # OLS slope of polarization-index on year per region
        from collections import defaultdict
        slopes: dict[str, float] = {}
        grouped: dict[str, list[tuple[int, float]]] = defaultdict(list)
        for p in pol:
            grouped[p["region"]].append((p["year"], p["polarization_index"]))
        for r, pairs in grouped.items():
            xs = [yr for yr, _ in pairs]
            ys = [v for _, v in pairs]
            mean_x = sum(xs) / len(xs)
            mean_y = sum(ys) / len(ys)
            num = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
            den = sum((x - mean_x) ** 2 for x in xs) or 1.0
            slopes[r] = num / den
    else:
        slopes = {}

    return {
        "coefficients": coefs,
        "ci_low": {c["task"]: c["ci_low"] for c in coefs},
        "ci_high": {c["task"]: c["ci_high"] for c in coefs},
        "by_decade": by_decade,
        "polarization_index_series": pol,
        "polarization_index_slope_per_region": slopes,
    }
