import csv
import json

from rc import annotate, prep_averitec, variants
from rc.data import load_jsonl, validate

ROW = {"claim": "5G towers spread the coronavirus.", "label": "Refuted", "claim_date": "25-8-2020", "justification": "j",
       "questions": [
           {"question": "Can radio waves carry viruses?", "answers": [
               {"answer": "No.", "answer_type": "Boolean", "boolean_explanation": "Viruses cannot travel on radio waves.",
                "source_url": "https://www.who.int/x"}]},
           {"question": "Where did 5G launch?", "answers": [{"answer": "No answer could be found.", "answer_type": "Unanswerable"}]},
           {"question": "What spreads COVID-19?", "answers": [
               {"answer": "Respiratory droplets.", "answer_type": "Extractive", "source_url": "https://cdc.gov/y"}]}]}


def test_averitec_conversion():
    r = prep_averitec.to_record(7, ROW)
    assert r["id"] == "av-0007" and r["label"] == "Refuted" and r["claim_date"] == "2020-08-25"
    assert [p["pid"] for p in r["passages"]] == ["P1", "P2"]                  # unanswerable dropped
    assert r["passages"][0]["source"] == "who.int"
    assert r["passages"][0]["text"].endswith("No. Viruses cannot travel on radio waves.")
    validate(r, gold=False)
    assert prep_averitec.source_of("https://web.archive.org/web/2021id_/https://www.cdc.gov/a") == (
        "cdc.gov", "https://web.archive.org/web/2021id_/https://www.cdc.gov/a")
    assert prep_averitec.source_of("Metadata") == (None, None)


def test_fresh_sample_excludes_claims_already_used(tmp_path, monkeypatch):
    rows = [{**ROW, "claim": f"5G towers spread the coronavirus, version {i}."} for i in range(4)]
    (tmp_path / "train.json").write_text(json.dumps(rows[:3]))
    (tmp_path / "dev.json").write_text(json.dumps(rows[3:]))
    (tmp_path / "used.jsonl").write_text('{"id": "av-0001"}\n{"id": "av-0003"}\n')
    monkeypatch.setattr(prep_averitec, "chat_json", lambda *a: ({"reason": "", "topic": "technology"}, {}))
    out = tmp_path / "fresh.jsonl"
    prep_averitec.main(["--raw", str(tmp_path), "--out-test", str(out), "--out-dev", str(tmp_path / "dev_out.jsonl"),
                        "--exclude", str(tmp_path / "used.jsonl"), "--quota", "0,4,0,0", "--no-dev"])
    assert sorted(c["id"] for c in load_jsonl(out)) == ["av-0000", "av-0002"]  # only the unused ones, quota or not
    assert not (tmp_path / "dev_out.jsonl").exists()


def P(role, stance=None, tier=1, **kw):
    return {"role": role, "stance": stance, "tier": tier, "text": f"{role} text", "source": "s", "url": "u", **kw}


SEED = {"seed_id": "s01", "claim": "Phone X battery lasts twice as long as Phone W in everyday use", "label": "Refuted",
        "claim_date": "2024-10-01",
        "passages": [P("key", "refutes", 1, date="2024-09-20"), P("contra", "supports", 2),
                     P("mismatch", "supports", 3, mismatch="quantity"), P("outdated", "supports", 1, date="2022-01-01"),
                     P("low_tier", "refutes", 4), P("distractor")]}


def test_variants():
    out = {c["meta"]["variant"]: c for c in variants.build(SEED)}
    assert {k: c["label"] for k, c in out.items()} == {
        "base": "Refuted", "remove_key": "NEE", "add_contra": "Conflicting", "low_only": "NEE", "outdated": "Refuted"}
    assert out["base"]["edge_cases"] == ["quantity_mismatch", "topical_distractor"]
    assert [p["decisive"] for p in out["add_contra"]["passages"]] == [True, True, False]
    assert all(not p["decisive"] for p in out["remove_key"]["passages"])
    weak_contra = {**SEED, "passages": [P("key", "refutes", 1), P("contra", "supports", 4)]}
    assert variants.build(weak_contra)[1]["label"] == "Refuted"                # forum post doesn't create conflict


def fill(src, dst, label, relation):
    with open(src, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r["pid"] == "CLAIM":
            r.update(label=label, edge_cases="")
        else:
            r.update(tier="1", relation=relation, decisive="n")
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, annotate.COLS)
        w.writeheader()
        w.writerows(rows)


def test_annotation_round_trip(tmp_path):
    claims = variants.build(SEED)[:2]
    annotate.export(claims, tmp_path / "blank.csv")
    fill(tmp_path / "blank.csv", tmp_path / "a.csv", "Refuted", "irrelevant")
    fill(tmp_path / "blank.csv", tmp_path / "b.csv", "nee", "na")
    a, b = annotate.read_sheet(tmp_path / "a.csv"), annotate.read_sheet(tmp_path / "b.csv")
    rep = annotate.agree(a, b, tmp_path / "dis.csv")
    assert rep["claims"] == 2 and rep["disagreements"] > 0
    with open(tmp_path / "dis.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["final"] = "NEE" if r["field"] == "label" else "not_applicable"
    with open(tmp_path / "dis.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["claim_id", "pid", "field", "a", "b", "final"])
        w.writeheader()
        w.writerows(rows)
    gold = annotate.merge(claims, a, b, tmp_path / "dis.csv")
    assert {g["label"] for g in gold} == {"NEE"}
    assert {p["relation"] for g in gold for p in g["passages"]} == {"not_applicable"}
    assert gold[0]["meta"]["proposed_label"] in ("Refuted", "NEE")


def test_gold_decomposition_sheet(tmp_path):
    annotate.decomp_export(variants.build(SEED)[:3], 2, tmp_path / "d.csv")
    with open(tmp_path / "d.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2 and rows[0]["text"] == ""
    rows = [dict(rows[0], text="Phone X lasts 2x as long as Phone W", entity="Phone X", comparator="Phone W", quantity="2x"),
            dict(rows[0], text="Phone X lasts longer in everyday use", entity="Phone X")]
    with open(tmp_path / "d.csv", "w", newline="") as f:
        w = csv.DictWriter(f, annotate.DECOMP_COLS)
        w.writeheader()
        w.writerows(rows)
    gold = annotate.read_decomp(tmp_path / "d.csv")
    assert list(gold) == [rows[0]["claim_id"]] and [s["id"] for s in gold[rows[0]["claim_id"]]] == ["SC1", "SC2"]
    assert gold[rows[0]["claim_id"]][0]["comparator"] == "Phone W"
