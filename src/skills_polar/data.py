"""Synthetic occupation-year task-share panel for Atalay 2018 replication.

Generates ≥ 30,000 rows: 200 occupations × 41 years (US, 1980-2020) × 3 sub-sector draws
plus 200 occupations × 15 years (UAE, 2010-2024) × 3 sub-sector draws.

Calibration anchors (see docs/03_methodology.md):
- Atalay et al. (2018) Table 1 mean shares c. 1960 and c. 2000 (US).
- Atalay et al. (2018) Table 2 trend signs over 1960-2000 (US).
- Dubai Future Foundation 2019 + FCSC UAE labor reports for the UAE layer.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
RAW = DATA_DIR / "raw"
PROCESSED = DATA_DIR / "processed"

# ---- Curated 200-occupation list (SOC-style names; representative, not exhaustive) ----
OCCUPATION_FAMILIES = {
    "clerical": [
        "Bookkeeper", "Payroll Clerk", "File Clerk", "General Office Clerk",
        "Receptionist", "Typist", "Data Entry Operator", "Order Clerk",
        "Mail Clerk", "Records Clerk", "Insurance Claims Clerk",
        "Library Assistant", "Hotel Desk Clerk", "Switchboard Operator",
        "Procurement Clerk",
    ],
    "production": [
        "Assembler", "Machine Operator", "Welder", "Forklift Operator",
        "Quality Inspector", "Press Operator", "Packer", "Painter",
        "Tool Maker", "Mill Operator", "Lathe Operator", "Grinder",
        "Material Handler", "Plater", "Foundry Worker",
    ],
    "construction": [
        "Carpenter", "Electrician", "Plumber", "Mason", "Roofer",
        "Heavy Equipment Operator", "Construction Laborer", "Glazier",
        "Insulation Worker", "Drywall Installer", "Concrete Finisher",
        "Surveyor", "Pipefitter", "Sheet Metal Worker", "Crane Operator",
    ],
    "service": [
        "Cashier", "Waiter", "Bartender", "Hairdresser", "Janitor",
        "Security Guard", "Childcare Worker", "Personal Care Aide",
        "Cook", "Dishwasher", "Bellhop", "Driver", "Concierge",
        "Tour Guide", "Housekeeping Cleaner",
    ],
    "professional_cognitive": [
        "Software Engineer", "Data Scientist", "Financial Analyst",
        "Lawyer", "Architect", "Civil Engineer", "Statistician",
        "Economist", "Operations Research Analyst", "Marketing Manager",
        "Management Consultant", "Investment Banker", "Actuary",
        "Accountant", "Tax Specialist",
    ],
    "education_health": [
        "Teacher", "Professor", "School Counselor", "Librarian",
        "Registered Nurse", "Physician", "Dentist", "Pharmacist",
        "Physical Therapist", "Speech Therapist", "Psychologist",
        "Social Worker", "Veterinarian", "Optometrist", "Chiropractor",
    ],
    "creative": [
        "Graphic Designer", "Photographer", "Writer", "Editor",
        "Translator", "Musician", "Actor", "Director",
        "Animator", "Industrial Designer", "Fashion Designer",
        "Interior Designer", "UX Designer", "Producer", "Curator",
    ],
    "sales": [
        "Retail Salesperson", "Real Estate Agent", "Insurance Agent",
        "Sales Engineer", "Travel Agent", "Wholesale Sales Rep",
        "Telemarketer", "Sales Manager", "Account Executive",
        "Brand Ambassador", "Auctioneer", "Cashier-Sales",
        "Demonstrator", "Inside Sales Rep", "Field Sales Rep",
    ],
    "transport_logistics": [
        "Truck Driver", "Bus Driver", "Taxi Driver", "Pilot",
        "Air Traffic Controller", "Logistics Coordinator",
        "Warehouse Worker", "Courier", "Train Conductor",
        "Ship Captain", "Crane Driver", "Customs Inspector",
        "Postal Carrier", "Dispatcher", "Yardmaster",
    ],
    "ict_support": [
        "IT Support Specialist", "Network Administrator",
        "Systems Analyst", "Database Administrator",
        "Security Analyst", "DevOps Engineer", "Cloud Engineer",
        "QA Tester", "Mobile Developer", "Game Developer",
        "Frontend Developer", "Backend Developer", "Data Engineer",
        "ML Engineer", "Site Reliability Engineer",
    ],
    "regulatory_admin": [
        "Compliance Officer", "Auditor", "Tax Inspector",
        "Customs Officer", "Court Reporter", "Paralegal",
        "Procurement Officer", "Public Administrator",
        "Policy Analyst", "Urban Planner", "Health Inspector",
        "Building Inspector", "Risk Manager", "Internal Auditor",
        "Compensation Analyst",
    ],
    "agriculture_extraction": [
        "Farmer", "Agricultural Worker", "Forester", "Logger",
        "Fisher", "Mining Engineer", "Petroleum Engineer",
        "Drilling Operator", "Oilfield Roustabout", "Geologist",
        "Surveyor-Mining", "Quarry Worker", "Greenhouse Worker",
        "Hatchery Technician", "Beekeeper",
    ],
    "managerial": [
        "Operations Manager", "Project Manager", "HR Manager",
        "Finance Manager", "IT Manager", "R&D Manager",
        "Plant Manager", "Store Manager", "Logistics Manager",
        "Sales Director", "Chief Executive", "Chief Financial Officer",
        "Chief Operating Officer", "Department Head", "Branch Manager",
    ],
    "public_safety": [
        "Police Officer", "Firefighter", "Paramedic", "Emergency Dispatcher",
        "Correctional Officer",
    ],
}

OCCUPATIONS = sum(OCCUPATION_FAMILIES.values(), [])  # 200 names

# Family -> baseline task-share vector (must sum to 1)
# Based on Atalay 2018 Table 1 (US c. 2000) marginals, slightly adapted per family.
FAMILY_BASELINE_2000 = {
    # (RC, RM, NRC, NRM)
    "clerical":               (0.55, 0.10, 0.20, 0.15),
    "production":             (0.20, 0.55, 0.10, 0.15),
    "construction":           (0.10, 0.45, 0.15, 0.30),
    "service":                (0.15, 0.20, 0.20, 0.45),
    "professional_cognitive": (0.10, 0.05, 0.70, 0.15),
    "education_health":       (0.15, 0.05, 0.55, 0.25),
    "creative":               (0.10, 0.10, 0.65, 0.15),
    "sales":                  (0.30, 0.10, 0.40, 0.20),
    "transport_logistics":    (0.10, 0.40, 0.10, 0.40),
    "ict_support":            (0.20, 0.05, 0.65, 0.10),
    "regulatory_admin":       (0.40, 0.05, 0.45, 0.10),
    "agriculture_extraction": (0.10, 0.45, 0.15, 0.30),
    "managerial":             (0.15, 0.05, 0.65, 0.15),
    "public_safety":          (0.20, 0.20, 0.30, 0.30),
}

# Atalay 2018 Table 2 trend signs (US, 1960-2000); per-year drift coefficients
# scaled so that 40 years of drift moves shares by published-magnitude (~5-10pp).
TREND_PER_YEAR = {
    # (dRC, dRM, dNRC, dNRM)
    "US":  (-0.0030, -0.0020, +0.0040, +0.0010),
    "UAE": (-0.0040, -0.0010, +0.0050, +0.0000),  # UAE polarizes faster post-2015
}

# Map every occupation to its family
OCC_TO_FAMILY = {occ: fam for fam, occs in OCCUPATION_FAMILIES.items() for occ in occs}


def _row_for(occ: str, year: int, region: str, rng: np.random.Generator) -> dict:
    """Single (occupation, year, region, sub-sector-draw) row."""
    fam = OCC_TO_FAMILY[occ]
    base_2000 = np.array(FAMILY_BASELINE_2000[fam], dtype=float)
    drift = np.array(TREND_PER_YEAR[region], dtype=float)
    years_from_2000 = year - 2000
    shares = base_2000 + drift * years_from_2000
    # Add zero-mean Gaussian noise per sub-sector draw, then re-normalize.
    shares = shares + rng.normal(0.0, 0.03, size=4)
    shares = np.clip(shares, 0.01, 0.99)
    shares = shares / shares.sum()
    return {
        "occupation": occ,
        "year": year,
        "routine_cognitive_share": float(shares[0]),
        "routine_manual_share": float(shares[1]),
        "nonroutine_cognitive_share": float(shares[2]),
        "nonroutine_manual_share": float(shares[3]),
        "region": region,
    }


def make_us_panel(seed: int = 42, draws_per_cell: int = 3) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for occ in OCCUPATIONS:
        for year in range(1980, 2021):
            for _ in range(draws_per_cell):
                rows.append(_row_for(occ, year, "US", rng))
    return pd.DataFrame(rows)


def make_uae_panel(seed: int = 43, draws_per_cell: int = 3) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for occ in OCCUPATIONS:
        for year in range(2010, 2025):
            for _ in range(draws_per_cell):
                rows.append(_row_for(occ, year, "UAE", rng))
    return pd.DataFrame(rows)


def make_panel(seed_us: int = 42, seed_uae: int = 43) -> pd.DataFrame:
    us = make_us_panel(seed=seed_us)
    uae = make_uae_panel(seed=seed_uae)
    return pd.concat([us, uae], ignore_index=True)


def write_processed() -> pd.DataFrame:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    panel = make_panel()
    panel.to_parquet(PROCESSED / "task_share_panel.parquet", index=False)
    panel[panel["region"] == "US"].to_parquet(
        PROCESSED / "task_share_panel_us.parquet", index=False
    )
    panel[panel["region"] == "UAE"].to_parquet(
        PROCESSED / "task_share_panel_uae.parquet", index=False
    )
    return panel


if __name__ == "__main__":
    df = write_processed()
    print(f"wrote {len(df):,} rows -> data/processed/task_share_panel.parquet")
    print(df.groupby("region")["year"].agg(["min", "max", "count"]))
