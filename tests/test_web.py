import time

from fastapi.testclient import TestClient

from web import app as web


def fake_run(job_id, claim, evidence):
    with web.lock:
        web.jobs[job_id].update(status="done", result={"claim": claim, "label": "Supported"})


def test_post_then_get_returns_done_and_same_claim_shares_a_job(monkeypatch):
    monkeypatch.setattr(web, "run_check", fake_run)
    web.jobs.clear()
    c = TestClient(web.app)
    a = c.post("/api/check", json={"claim": "Kobe is taller than Derulo"}).json()["id"]
    for _ in range(50):
        r = c.get(f"/api/check/{a}").json()
        if r["status"] == "done":
            break
        time.sleep(0.02)
    assert r["status"] == "done" and r["result"]["label"] == "Supported"
    assert c.post("/api/check", json={"claim": "  KOBE is   taller than derulo "}).json()["id"] == a
    assert c.post("/api/check", json={"claim": "   "}).status_code == 400
    assert c.get("/api/check/nope").status_code == 404


def test_parse_passages_and_shape():
    ps = web.parse_passages("nba.com | https://nba.com/kobe | 2020\nKobe is 6'6\".\n\nimdb.com | | \nDerulo is 5'10\".")
    assert [(p["pid"], p["source"], p["url"], p["date"]) for p in ps] == [
        ("P1", "nba.com", "https://nba.com/kobe", "2020"), ("P2", "imdb.com", None, None)]
    out = {"label": "Supported", "confidence": 0.9, "cited": ["P1"], "rationale": "r", "trace": {
        "subclaims": [{"id": "SC1", "text": "Kobe is taller than Derulo"}],
        "per_subclaim": {"SC1": ["Supported", 0.9, ["P1"], 0.9, 0.0]},
        "passages": {"P1": {"tier": 1, "judgments": [{"mismatch": "none", "mismatch_reason": ""}]},
                     "P2": {"tier": 4, "judgments": [{"mismatch": "entity", "mismatch_reason": "only Derulo"}]}},
        "passage_relations": {"P1": "not_applicable", "P2": "not_applicable"},
        "bundle_reads": [{"sc": "SC1", "stance": "supports", "cited": ["P1", "P2"], "reason": "6'6\" > 5'10\""}]}}
    res = web.shape("Kobe is taller than Derulo", ps, out, "")
    assert res["summary"] == "6'6\" > 5'10\"" and [p["used"] for p in res["passages"]] == [True, True]
    assert res["passages"][1]["note"] == "only Derulo" and res["parts"][0]["cited"] == ["P1", "P2"]
    assert [(p["relation"], p["together"]) for p in res["passages"]] == [("supports", True), ("supports", True)]
