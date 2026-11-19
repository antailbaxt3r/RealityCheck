from rc import baselines


def test_nli_verdict_rules():
    p = lambda e, c: {"entailment": e, "neutral": 1 - e - c, "contradiction": c}
    assert baselines.nli_verdict(["P1", "P2"], [p(.9, .0), p(.1, .1)]) == ("Supported", .9, ["P1"])
    assert baselines.nli_verdict(["P1", "P2"], [p(.9, .0), p(.0, .7)]) == ("Conflicting", .7, ["P1", "P2"])
    assert baselines.nli_verdict(["P1"], [p(.0, .8)]) == ("Refuted", .8, ["P1"])
    label, conf, cited = baselines.nli_verdict(["P1"], [p(.3, .2)])
    assert (label, round(conf, 2), cited) == ("NEE", .7, [])


def test_b1_drops_hallucinated_pids_and_clamps(monkeypatch):
    monkeypatch.setattr(baselines, "chat_json", lambda *a: (
        {"rationale": "r", "label": "Supported", "confidence": 1.4, "cited": ["P1", "P9"]}, {"input_tokens": 1}))
    view = {"id": "c", "claim": "x", "passages": [{"pid": "P1", "text": "t"}]}
    out = baselines.b1(view, {"model": "m", "effort": "low"})
    assert out["cited"] == ["P1"] and out["confidence"] == 1.0
