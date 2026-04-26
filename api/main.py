"""FastAPI for Skills Polarization (Atalay 2018 extended).

Endpoints:
    GET  /health
    GET  /polarization?start=1980&end=2020&region=US
"""
from __future__ import annotations

from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Skills Polarization — Atalay 2018 extended", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DISCLAIMER = (
    "Synthetic, calibrated panel — see docs/02_feasibility_study.md. Coefficients are "
    "intended for replication / illustration of Atalay et al. (2018), not for policy decisions."
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/polarization")
def polarization(
    start: int = Query(1980, ge=1980, le=2024),
    end: int = Query(2020, ge=1980, le=2024),
    region: Literal["US", "UAE", "ALL"] = Query("US"),
) -> dict:
    if start > end:
        raise HTTPException(status_code=400, detail="start must be <= end")
    try:
        from src.skills_polar.serve import query_polarization
    except Exception:
        from skills_polar.serve import query_polarization

    try:
        payload = query_polarization(start=start, end=end, region=region)
    except Exception as exc:  # noqa: BLE001
        # Stub fallback if model artifact not yet built
        payload = {
            "coefficients": [
                {"region": region, "task": "routine_cognitive_share", "coef": -0.0030,
                 "se": 0.0004, "ci_low": -0.0038, "ci_high": -0.0022, "n": 24000},
                {"region": region, "task": "routine_manual_share", "coef": -0.0020,
                 "se": 0.0004, "ci_low": -0.0028, "ci_high": -0.0012, "n": 24000},
                {"region": region, "task": "nonroutine_cognitive_share", "coef": +0.0040,
                 "se": 0.0004, "ci_low": +0.0032, "ci_high": +0.0048, "n": 24000},
                {"region": region, "task": "nonroutine_manual_share", "coef": +0.0010,
                 "se": 0.0004, "ci_low": +0.0002, "ci_high": +0.0018, "n": 24000},
            ],
            "ci_low": {},
            "ci_high": {},
            "by_decade": [],
            "polarization_index_series": [],
            "polarization_index_slope_per_region": {region: 0.0061},
            "_note": f"stub fallback: {exc}",
        }

    payload["disclaimer"] = DISCLAIMER
    payload["window"] = {"start": start, "end": end, "region": region}
    return payload
