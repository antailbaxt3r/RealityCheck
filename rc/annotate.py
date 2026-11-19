"""Annotation round-trip through spreadsheets (Google Sheets: File > Import CSV, then File > Download > CSV).

python -m rc.annotate export --data data/candidates.jsonl --out data/annotation/sheet_A.csv
python -m rc.annotate agree  --a data/annotation/sheet_A.csv --b data/annotation/sheet_B.csv --out data/annotation/disagreements.csv
python -m rc.annotate merge  --data data/candidates.jsonl --a ... --b ... --adjudicated data/annotation/disagreements.csv --out data/test.jsonl
python -m rc.annotate decomp-export --data data/test.jsonl --n 40 --out data/annotation/decomp_A.csv
python -m rc.annotate decomp-score  --sheet data/annotation/decomp_A.csv --run results/main/S2 --gold-out data/gold_subclaims.jsonl
python -m rc.annotate decomp-score  --sheet data/annotation/decomp_A.csv --vs data/annotation/decomp_B.csv   (agreement)

Sheet layout: one row per passage, plus one row per claim with pid=CLAIM that carries the claim-level fields.
Annotators fill: label + edge_cases on CLAIM rows; tier, relation, decisive on passage rows.
"""
import argparse
import csv
import random
from pathlib import Path

from rc import metrics
from rc.data import ATTRS, EDGE_CASES, LABELS, RELATIONS, load_jsonl, save_jsonl, validate

COLS = ["claim_id", "pid", "claim", "claim_date", "source", "url", "date", "passage",
        "label", "edge_cases", "tier", "relation", "decisive", "notes"]
CLAIM_FIELDS, PASSAGE_FIELDS = ("label", "edge_cases"), ("tier", "relation", "decisive")
LABEL_ALIASES = {**{l.lower(): l for l in LABELS}, "not enough evidence": "NEE", "nei": "NEE", "conflict": "Conflicting"}
RELATION_ALIASES = {**{r: r for r in RELATIONS}, "na": "not_applicable", "not applicable": "not_applicable",
                    "support": "supports", "refute": "refutes", "irr": "irrelevant"}


def norm(field, value):
    """Normalise one cell; '' means not filled in. Raises ValueError on an invalid value."""
    v = (value or "").strip()
    if not v:
        return ""
    if field == "label":
        return LABEL_ALIASES[v.lower()]
    if field == "relation":
        return RELATION_ALIASES[v.lower()]
    if field == "tier":
        t = int(v)
        if t not in (1, 2, 3, 4):
            raise ValueError(f"tier {v}")
        return t
    if field == "decisive":
        return v.lower() in ("y", "yes", "true", "1", "x")
    if field == "edge_cases":
        tags = sorted({t.strip() for t in v.replace(",", ";").split(";") if t.strip()} - {"none"})
        bad = set(tags) - set(EDGE_CASES)
        if bad:
            raise ValueError(f"unknown edge cases {sorted(bad)}")
        return tags
    return v


def export(claims, out, seed=0):
    claims = claims[:]
    random.Random(seed).shuffle(claims)  # interleave sources and variants; first 20 rows' claims = the pilot
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        for c in claims:
            w.writerow({"claim_id": c["id"], "pid": "CLAIM", "claim": c["claim"], "claim_date": c.get("claim_date") or ""})
            for p in c["passages"]:
                w.writerow({"claim_id": c["id"], "pid": p["pid"], "source": p.get("source") or "",
                            "url": p.get("url") or "", "date": p.get("date") or "", "passage": p["text"]})


def read_sheet(path):
    """{(claim_id, pid): {field: normalised value}} for the fields annotators fill."""
    out = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            fields = CLAIM_FIELDS if row["pid"] == "CLAIM" else PASSAGE_FIELDS
            try:
                out[(row["claim_id"], row["pid"])] = {k: norm(k, row.get(k)) for k in fields}
            except (KeyError, ValueError) as e:
                raise SystemExit(f"{path}: {row['claim_id']} {row['pid']}: invalid value ({e})")
    return out


def complete_claims(sheet):
    """Claim ids where every cell the annotator must fill is filled (edge_cases may be empty)."""
    ids = {cid for cid, _ in sheet}
    done = lambda cid: all(v != "" for (c, pid), vals in sheet.items() if c == cid
                           for k, v in vals.items() if k != "edge_cases")
    return sorted(cid for cid in ids if done(cid))


def agree(a, b, out):
    common = sorted(set(complete_claims(a)) & set(complete_claims(b)))
    if not common:
        raise SystemExit("no claim is fully annotated in both sheets yet")
    keys = [k for k in a if k[0] in set(common)]
    report = {"claims": len(common)}
    for field in ("label", "relation", "tier", "decisive"):
        ks = [k for k in keys if field in a[k]]
        report[f"kappa_{field}"] = metrics.cohen_kappa([str(a[k][field]) for k in ks], [str(b[k][field]) for k in ks])
    rows = [{"claim_id": k[0], "pid": k[1], "field": f, "a": a[k][f], "b": b[k][f], "final": ""}
            for k in keys for f in a[k] if a[k][f] != b[k][f]]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, ["claim_id", "pid", "field", "a", "b", "final"])
        w.writeheader()
        w.writerows(rows)
    report["disagreements"] = len(rows)
    return report


def merge(claims, a, b, adjudicated_path):
    final = {}
    if adjudicated_path:
        with open(adjudicated_path, newline="") as f:
            for r in csv.DictReader(f):
                final[(r["claim_id"], r["pid"], r["field"])] = norm(r["field"], r["final"])
    gold, problems = [], []
    for c in claims:
        def pick(pid, field):
            va, vb = a.get((c["id"], pid), {}).get(field, ""), b.get((c["id"], pid), {}).get(field, "")
            if va == vb and (va != "" or field == "edge_cases"):
                return va
            v = final.get((c["id"], pid, field), "")
            if v == "" and field != "edge_cases":
                problems.append(f"{c['id']} {pid} {field}: A={va!r} B={vb!r}, no adjudicated value")
            return v
        g = {**c, "label": pick("CLAIM", "label"), "edge_cases": pick("CLAIM", "edge_cases") or [],
             "passages": [{**p, **{f: pick(p["pid"], f) for f in PASSAGE_FIELDS}} for p in c["passages"]]}
        g["meta"] = {**(c.get("meta") or {}), "proposed_label": c.get("label")}
        gold.append(g)
    if problems:
        raise SystemExit("cannot merge:\n" + "\n".join(problems[:50]))
    return [validate(g) for g in gold]


DECOMP_COLS = ["claim_id", "claim", "text", *ATTRS]


def decomp_export(claims, n, out, seed=0):
    """Blank gold-decomposition sheet with one row per sampled claim. Annotators write the gold sub-claims (one row each,
    copying claim_id) BEFORE seeing any model output, so the gold is not anchored on the system."""
    chosen = random.Random(seed).sample(claims, n)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, DECOMP_COLS)
        w.writeheader()
        for c in chosen:
            w.writerow({"claim_id": c["id"], "claim": c["claim"]})


def read_decomp(path):
    """{claim_id: [sub-claims with ids SC1..]} from a filled sheet; rows with an empty text are ignored."""
    gold = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if (r.get("text") or "").strip():
                subs = gold.setdefault(r["claim_id"], [])
                subs.append({"id": f"SC{len(subs) + 1}", "text": r["text"].strip(),
                             **{a: (r.get(a) or "").strip() for a in ATTRS}})
    return gold


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export"); e.add_argument("--data", nargs="+", required=True); e.add_argument("--out", required=True)
    g = sub.add_parser("agree"); g.add_argument("--a", required=True); g.add_argument("--b", required=True); g.add_argument("--out", required=True)
    m = sub.add_parser("merge"); m.add_argument("--data", nargs="+", required=True); m.add_argument("--a", required=True)
    m.add_argument("--b", required=True); m.add_argument("--adjudicated"); m.add_argument("--out", required=True)
    x = sub.add_parser("decomp-export"); x.add_argument("--data", required=True)
    x.add_argument("--n", type=int, default=40); x.add_argument("--out", required=True)
    s = sub.add_parser("decomp-score"); s.add_argument("--sheet", required=True); s.add_argument("--run")
    s.add_argument("--vs", help="second annotator's sheet: report agreement instead of system accuracy")
    s.add_argument("--gold-out", help="also write the gold decompositions as JSONL for rc.run --subclaims")
    a = ap.parse_args(argv)

    if a.cmd == "export":
        export([c for d in a.data for c in load_jsonl(d)], a.out)
    elif a.cmd == "agree":
        for k, v in agree(read_sheet(a.a), read_sheet(a.b), a.out).items():
            print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")
    elif a.cmd == "merge":
        gold = merge([c for d in a.data for c in load_jsonl(d)], read_sheet(a.a), read_sheet(a.b), a.adjudicated)
        save_jsonl(gold, a.out)
        print(f"{len(gold)} gold claims -> {a.out}")
    elif a.cmd == "decomp-export":
        decomp_export(load_jsonl(a.data), a.n, a.out)
    elif a.cmd == "decomp-score":
        gold = read_decomp(a.sheet)
        if a.gold_out:
            save_jsonl([{"id": k, "subclaims": v} for k, v in gold.items()], a.gold_out)
        preds = ([{"id": k, "trace": {"subclaims": v}} for k, v in read_decomp(a.vs).items()] if a.vs
                 else load_jsonl(Path(a.run) / "predictions.jsonl"))
        for k, v in metrics.decomposition_scores(gold, preds).items():
            print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")


if __name__ == "__main__":
    main()
