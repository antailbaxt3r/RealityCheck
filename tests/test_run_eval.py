import json

from rc import evaluate, run
from rc.data import save_jsonl


def test_run_then_evaluate(tmp_path, monkeypatch):
    claims = [{"id": f"c{i}", "claim": "x", "label": lab, "edge_cases": ["quantity_mismatch"] if i else [],
               "passages": [{"pid": "P1", "text": "t", "source": "s", "url": "u", "date": None,
                             "tier": 1, "relation": "supports", "decisive": True}]}
              for i, lab in enumerate(["Supported", "NEE", "Refuted"])]
    save_jsonl(claims, tmp_path / "gold.jsonl")

    def fake(view, cfg):
        if view["id"] == "c2":
            raise RuntimeError("boom")
        assert "label" not in view  # strategies never see gold
        return {"label": "Supported", "confidence": 0.8, "cited": ["P1"], "rationale": "r", "trace": {},
                "usage": [{"model": "claude-opus-5-5", "input_tokens": 1000, "output_tokens": 100}]}

    monkeypatch.setitem(run.STRATEGIES, "B1", fake)
    run.main(["--strategy", "B1", "--data", str(tmp_path / "gold.jsonl"), "--out", str(tmp_path / "B1"), "--workers", "2"])
    preds = [json.loads(l) for l in open(tmp_path / "B1" / "predictions.jsonl")]
    assert [p["label"] for p in preds] == ["Supported", "Supported", "NEE"] and preds[2]["error"].startswith("RuntimeError")
    assert json.loads((tmp_path / "B1" / "config.json").read_text())["errors"] == 1

    monkeypatch.setattr(evaluate, "plot", lambda curves, path: None)
    evaluate.main(["--data", str(tmp_path / "gold.jsonl"), "--runs", str(tmp_path / "B1"), "--out", str(tmp_path / "r.md")])
    report = (tmp_path / "r.md").read_text()
    assert "| B1 | 3 | 1 | 0.333 |" in report and "quantity_mismatch (2)" in report
    assert "c1" in (tmp_path / "errors_B1.md").read_text()
    assert json.loads((tmp_path / "r.json").read_text())["B1"]["errors"] == 1
