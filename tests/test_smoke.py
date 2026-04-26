from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_polarization_us():
    r = client.get("/polarization?start=1980&end=2020&region=US")
    assert r.status_code == 200
    body = r.json()
    assert "coefficients" in body
    assert body["window"]["region"] == "US"
    tasks = {c["task"] for c in body["coefficients"]}
    assert tasks == {
        "routine_cognitive_share",
        "routine_manual_share",
        "nonroutine_cognitive_share",
        "nonroutine_manual_share",
    }


def test_data_panel_has_required_columns():
    from skills_polar.data import make_us_panel

    df = make_us_panel(seed=42, draws_per_cell=1).head(50)
    for col in [
        "occupation", "year", "region",
        "routine_cognitive_share", "routine_manual_share",
        "nonroutine_cognitive_share", "nonroutine_manual_share",
    ]:
        assert col in df.columns
    # Shares should approximately sum to 1
    s = (
        df["routine_cognitive_share"]
        + df["routine_manual_share"]
        + df["nonroutine_cognitive_share"]
        + df["nonroutine_manual_share"]
    )
    assert (abs(s - 1.0) < 1e-6).all()
