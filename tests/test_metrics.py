import pytest

from rc import metrics

GOLD = ["Supported", "Refuted", "NEE", "NEE", "Conflicting", "Refuted"]
PRED = ["Supported", "Refuted", "Supported", "NEE", "Refuted", "Refuted"]


def test_outcome_metrics_by_hand():
    # per-class F1: Supported 2/3, Refuted 0.8, Conflicting 0, NEE 2/3
    assert metrics.macro_f1(GOLD, PRED) == pytest.approx((2 / 3 + 0.8 + 0 + 2 / 3) / 4)
    assert metrics.false_verdict_rate(GOLD, PRED) == 0.5
    assert metrics.accuracy(GOLD, PRED) == pytest.approx(4 / 6)


def test_risk_coverage():
    points, aurc = metrics.risk_coverage(["A", "B", "C"], ["A", "X", "C"], [0.9, 0.1, 0.5])
    assert points == [(1 / 3, 0.0), (2 / 3, 0.0), (1.0, pytest.approx(1 / 3))]
    assert aurc == pytest.approx(1 / 9)
    assert metrics.selective_accuracy(["A", "B", "C"], ["A", "X", "C"], [0.9, 0.1, 0.5], 0.5) == 1.0


def test_kappa_and_bootstrap():
    assert metrics.cohen_kappa(["a", "a", "b", "b"], ["a", "a", "b", "b"]) == 1.0
    assert metrics.cohen_kappa(["a", "b", "a", "b"], ["a", "a", "b", "b"]) == 0.0
    d, lo, hi = metrics.bootstrap_diff(GOLD, PRED, PRED, n=200)
    assert d == lo == hi == 0.0


def test_right_for_right_reason():
    claim = {"label": "Supported", "passages": [{"pid": "P1", "decisive": True, "relation": "supports"},
                                                  {"pid": "P2", "decisive": False, "relation": "not_applicable"}]}
    assert metrics.right_for_right_reason(claim, {"label": "Supported", "cited": ["P1"]})
    assert not metrics.right_for_right_reason(claim, {"label": "Supported", "cited": ["P1", "P2"]})
    assert not metrics.right_for_right_reason(claim, {"label": "Supported", "cited": []})


def test_decomposition_scores():
    gold = {"c1": [{"text": "Phone X battery lasts twice as long as Phone W", "entity": "Phone X", "comparator": "Phone W",
                    "metric": "battery life", "quantity": "twice as long", "condition": "", "time": ""},
                   {"text": "Phone X charges fully in 30 minutes", "entity": "Phone X", "comparator": "",
                    "metric": "charging time", "quantity": "30 minutes", "condition": "", "time": ""}]}
    pred = [{"id": "c1", "trace": {"subclaims": [
        {"text": "The Phone X battery lasts twice as long as the Phone W battery", "entity": "Phone X",
         "comparator": "Phone W", "metric": "battery life", "quantity": "2x", "condition": "", "time": ""},
        {"text": "Phone X is waterproof", "entity": "Phone X", "comparator": "", "metric": "water resistance",
         "quantity": "", "condition": "", "time": ""}]}}]
    s = metrics.decomposition_scores(gold, pred)
    assert (s["subclaim_precision"], s["subclaim_recall"]) == (0.5, 0.5)   # the charging part was missed, one invented
    assert s["quantity_accuracy"] == 1.0                                      # "2x" and "twice as long" are the same ratio
    assert s["decomposition_exact"] == 0.0
