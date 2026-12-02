import pytest

from rc import structured
from rc.structured import S1_RULES, S2_RULES, S2M3_RULES, aggregate, relation

# the tests below were written for the Milestone 3 rules; pin them (and the threshold values)
S1 = dict(S1_RULES, nee_conf=False, bundle_read=False)
S2 = dict(S2M3_RULES, theta=0.5, threshold=0.3)
V2 = dict(S2_RULES, theta=0.5, threshold=0.3)


def ev(pid, stance, tier, applies=True, on_topic=True, conf=0.9, sc="SC1", date=None, mismatch="none",
       q="incomparable", domain=None):
    return dict(pid=pid, sc=sc, on_topic=on_topic, applies=applies, stance=stance, confidence=conf, tier=tier,
                date=date, mismatch=mismatch, mismatch_reason="", q_check=q, domain=domain or pid)


# The proposal's example: "the new Phone X battery lasts twice as long".
BATTERY = [ev("P1", "refutes", 1, applies=False, mismatch="condition"),                       # lab video-playback test
           ev("P2", "supports", 3, applies=False, mismatch="quantity", q="hedge_mismatch"),   # press release, "up to 2x"
           ev("P3", "neutral", 2, applies=False, mismatch="entity")]                          # review of previous model


def test_relation_gates_in_order():
    assert relation(ev("P", "supports", 1), S2) == "supports"
    assert relation(ev("P", "refutes", 1, on_topic=False), S2) == "irrelevant"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="entity"), S2) == "not_applicable"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="entity"), {**S2, "applicability": False}) == "supports"
    assert relation(ev("P", "neutral", 1), S2) == "not_applicable"
    # numbers decide once entity/condition match: the LLM called +40% vs 2x a "quantity mismatch" that "supports"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="quantity", q="contradicts"), S2) == "refutes"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="quantity", q="contradicts"),
                    {**S2, "quantity": False}) == "not_applicable"
    assert relation(ev("P", "supports", 1, q="hedge_mismatch"), S2) == "not_applicable"


def test_reliable_but_inapplicable_source_has_no_weight():
    # feedback example: a tier-1 study about a different product cannot support the claim, however reliable it is
    label, conf, cited, per = aggregate(["SC1"], [ev("P1", "supports", 1, applies=False, mismatch="entity")], S2)
    assert (label, cited, per["SC1"][3]) == ("NEE", [], 0.0)


def test_battery_example_and_what_each_gate_does():
    assert aggregate(["SC1"], BATTERY, S2)[0] == "NEE"
    assert aggregate(["SC1"], BATTERY, S1)[0] == "NEE"
    no_app = {**S2, "applicability": False}
    assert aggregate(["SC1"], BATTERY, no_app)[0] == "Refuted"  # the lab test now counts; the press release is tier 3
    assert aggregate(["SC1"], BATTERY, {**no_app, "reliability": False, "theta": 0.0})[0] == "Conflicting"


def test_conflict_resolution():
    equal = [ev("P1", "supports", 1), ev("P2", "refutes", 2)]                # reliable and strong on both sides
    assert aggregate(["SC1"], equal, S2)[:3] == ("Conflicting", pytest.approx(0.72), ["P1", "P2"])
    weak_ref = [ev("P1", "supports", 1), ev("P2", "refutes", 2, conf=0.5)]  # R = 0.4 < theta: no conflict
    assert aggregate(["SC1"], weak_ref, S2)[:2] == ("Supported", pytest.approx(0.5))
    mixed = [ev("P1", "supports", 1), ev("P2", "refutes", 4), ev("P3", "refutes", 4)]
    assert aggregate(["SC1"], mixed, S2)[0] == "Supported"                  # two forum posts don't make a conflict
    assert aggregate(["SC1"], mixed, S1)[0] == "Conflicting"                # S1 has no reliability tiers


def test_low_reliability_only_and_one_vote_per_outlet():
    low = [ev("P1", "supports", 3, domain="maker.com"), ev("P2", "supports", 4), ev("P3", "supports", 4)]
    assert aggregate(["SC1"], low, S2)[0] == "NEE"                          # no tier 1-2 support: reliability floor
    assert aggregate(["SC1"], low, S1)[0] == "Supported"
    syndicated = [ev("P1", "supports", 2, conf=0.6, domain="apnews.com"), ev("P2", "supports", 2, conf=0.6, domain="apnews.com")]
    label, _, _, per = aggregate(["SC1"], syndicated, S2)
    assert per["SC1"][3] == pytest.approx(0.48) and label == "NEE"          # one outlet counts once: 0.48 < theta


def test_newer_evidence_supersedes_older():
    old_new = [ev("P1", "refutes", 1, date="2019-03-01"), ev("P2", "supports", 1, date="2023-06-01")]
    assert aggregate(["SC1"], old_new, S2)[:3] == ("Supported", 0.9, ["P2"])
    same_year = [ev("P1", "refutes", 1, date="2023-01-01"), ev("P2", "supports", 1, date="2023-06-01")]
    assert aggregate(["SC1"], same_year, S2)[0] == "Conflicting"


def test_multi_part_claims():
    both = [ev("P1", "supports", 1, sc="SC1"), ev("P2", "supports", 2, sc="SC2", conf=0.7)]
    assert aggregate(["SC1", "SC2"], both, S2)[:3] == ("Supported", pytest.approx(0.56), ["P1", "P2"])
    partial = [ev("P1", "supports", 1, sc="SC1")]
    assert aggregate(["SC1", "SC2"], partial, S2)[0] == "NEE"
    one_false = [ev("P1", "supports", 1, sc="SC1"), ev("P2", "refutes", 1, sc="SC2")]
    assert aggregate(["SC1", "SC2"], one_false, S2)[:3] == ("Refuted", 0.9, ["P2"])


def test_threshold_abstains_on_thin_margins():
    thin = [ev("P1", "supports", 2, conf=0.7)]                              # S = 0.56, margin 0.56 >= 0.3
    assert aggregate(["SC1"], thin, S2)[0] == "Supported"
    assert aggregate(["SC1"], thin, {**S2, "threshold": 0.6})[0] == "NEE"
    contested = [ev("P1", "supports", 1, conf=0.8), ev("P2", "refutes", 1, conf=0.45)]  # R = 0.45 < theta
    label, conf, _, _ = aggregate(["SC1"], contested, S2)
    assert (label, round(conf, 2)) == ("Supported", 0.35)
    assert aggregate(["SC1"], contested, {**S2, "threshold": 0.4})[0] == "NEE"


def test_v2_tiers_break_ties_instead_of_flooring():
    low = [ev("P1", "supports", 3), ev("P2", "supports", 4), ev("P3", "supports", 4)]  # S = 0.57 from three outlets
    assert aggregate(["SC1"], low, V2)[0] == "Supported"
    assert aggregate(["SC1"], low, S2)[0] == "NEE"                          # Milestone 3: no tier 1-2 source
    split = [ev("P1", "supports", 1), ev("P2", "refutes", 2)]
    assert aggregate(["SC1"], split, V2)[:3] == ("Supported", pytest.approx(0.9), ["P1"])  # the better tier wins
    assert aggregate(["SC1"], split, S2)[0] == "Conflicting"


def test_v2_nee_confidence_comes_from_the_judge():
    off = [ev("P1", "supports", 1, applies=False, mismatch="entity", conf=0.6)]
    assert aggregate(["SC1"], off, V2)[:2] == ("NEE", pytest.approx(0.6))
    assert aggregate(["SC1"], off, S2)[:2] == ("NEE", 1.0)


def fake_llm(calls):
    def fake(model, system, user, schema, effort):
        calls.append(user)
        if schema is structured.CLAIM_SCHEMA:
            return {"subclaims": [{"id": "SC1", "text": "Phone X battery lasts twice as long as Phone W in everyday use",
                                   "entity": "Phone X", "comparator": "Phone W", "metric": "battery life",
                                   "quantity": "twice as long", "condition": "everyday use", "time": ""}]}, {}
        lab = user.endswith("lab")
        return {"source_tier": 2, "tier_reason": "",
                "judgments": [{"subclaim_id": "SC1",
                               "measured": {"entity": "Phone X", "comparator": "Phone W", "metric": "battery life",
                                            "quantity": "1.4x" if lab else "2x", "condition": "everyday use", "time": ""},
                               "on_topic": True, "mismatch": "quantity" if lab else "none", "mismatch_reason": "",
                               "applies": not lab, "stance": "supports", "confidence": 0.9}]}, {}
    return fake


VIEW = {"id": "c", "claim": "Phone X battery lasts twice as long as Phone W in everyday use", "claim_date": None,
        "passages": [{"pid": "P1", "source": "notebookcheck.net", "text": "lab"},
                     {"pid": "P2", "source": "reddit.com", "text": "forum"}]}
CFG = {"model": "m", "effort": "low"}


def test_s1_s2_end_to_end(monkeypatch):
    calls = []
    monkeypatch.setattr(structured, "chat_json", fake_llm(calls))
    monkeypatch.setattr(structured, "nli_probs", lambda pairs: [{"entailment": 0.95}] * len(pairs))
    s1, s2 = structured.s1(VIEW, CFG), structured.s2(VIEW, CFG)
    assert calls[:3] == calls[3:]                                     # identical prompts -> shared cache
    # the lab's 1.4x refutes "twice" (numbers override the LLM's "supports"); the forum's 2x supports it
    assert s2["trace"]["passage_relations"] == {"P1": "refutes", "P2": "supports"}
    assert [s2["trace"]["passages"][p]["tier_how"] for p in ("P1", "P2")] == ["registry", "registry"]
    assert (s1["label"], s2["label"]) == ("Conflicting", "Refuted")  # in S2 the forum post is tier 4
    assert structured.s2(VIEW, {**CFG, "ablate": ["quantity"]})["label"] == "NEE"
    with pytest.raises(ValueError):
        structured.s2(VIEW, {**CFG, "ablate": ["typo"]})
    n = len(calls)
    structured.s2({**VIEW, "passages": VIEW["passages"][::-1]}, CFG)
    assert sorted(calls[n:]) == sorted(calls[:3])                     # passage order never changes a prompt


def test_bundle_read_settles_what_no_single_passage_does(monkeypatch):
    base = fake_llm([])

    def fake(model, system, user, schema, effort):
        if schema is structured.BUNDLE_SCHEMA:
            return {"reason": "", "stance": "refutes", "confidence": 0.9, "cited": ["P1", "P9"]}, {}
        out, u = base(model, system, user, schema, effort)
        if schema is structured.PASSAGE_SCHEMA:                           # no passage applies on its own
            out["judgments"][0].update(applies=False, mismatch="entity", stance="neutral")
        return out, u

    monkeypatch.setattr(structured, "chat_json", fake)
    monkeypatch.setattr(structured, "nli_probs", lambda pairs: [{"entailment": 0.95}] * len(pairs))
    out = structured.structured(VIEW, CFG, dict(structured.S2_RULES, bundle_read=True))  # the pre-freeze S2 v2 rule
    assert out["label"] == "Refuted" and out["trace"]["bundle_reads"][0]["cited"] == ["P1"]  # unknown P9 dropped
    assert structured.s2m3(VIEW, CFG)["label"] == "NEE"
    assert structured.s2(VIEW, CFG)["label"] == "NEE"                    # freeze-v2: S2 no longer reads the bundle
    assert structured.s1(VIEW, CFG)["trace"]["bundle_reads"] == []


def test_unfaithful_decomposition_falls_back_to_the_whole_claim(monkeypatch):
    monkeypatch.setattr(structured, "chat_json", fake_llm([]))
    monkeypatch.setattr(structured, "nli_probs",
                        lambda pairs: [{"entailment": 0.2}] + [{"entailment": 0.9}] * (len(pairs) - 1))
    out = structured.s2(VIEW, CFG)
    assert out["trace"]["decomposition"]["mode"] == "fallback"
    assert [s["text"] for s in out["trace"]["subclaims"]] == [VIEW["claim"]]
    assert structured.s2(VIEW, {**CFG, "ablate": ["decomp_check"]})["trace"]["decomposition"]["mode"] == "llm"
    assert structured.s2(VIEW, {**CFG, "ablate": ["decomposition"]})["trace"]["decomposition"]["mode"] == "whole"
    gold = [{"id": "SC1", "text": "g", "entity": "", "comparator": "", "metric": "", "quantity": "", "condition": "", "time": ""}]
    assert structured.s2(VIEW, {**CFG, "gold_subclaims": {"c": gold}})["trace"]["decomposition"]["mode"] == "gold"
