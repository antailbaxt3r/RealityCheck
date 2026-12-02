"""Replay S2's deterministic decision step (aggregate) from saved run traces over a theta x tau grid. No model calls.

python -m rc.replay_grid --data data/dev_v2.jsonl --runs results/dev_v2/S2 results/dev_v2/abl/S2-no-bundle_read

The passage judgments come from each run's predictions.jsonl trace. Sources and dates (for the one-outlet-counts-once
and recency rules) are restored from the dataset. Each run is first replayed at its own theta/tau as a check that the
replay reproduces its saved labels.
"""
import argparse
import json
from pathlib import Path

from rc import metrics
from rc.data import load_jsonl
from rc.structured import TIER_WEIGHT, combine, subclaim_verdict

THETAS = (0.3, 0.4, 0.5, 0.6)
TAUS = (0.0, 0.1, 0.2, 0.3, 0.4)


def replay(pred, claim, theta, tau):
    t = pred["trace"]
    rules = dict(t["rules"], theta=theta, threshold=tau)
    meta = {p["pid"]: p for p in claim["passages"]}
    per = {}
    for s in t["subclaims"]:
        items = [{**e, "w": e["confidence"] * (TIER_WEIGHT[e["tier"]] if rules["reliability"] else 1.0),
                  "domain": meta.get(e["pid"], {}).get("source"), "date": meta.get(e["pid"], {}).get("date")}
                 for e in t["evidence"] if e["sc"] == s["id"]]
        per[s["id"]] = subclaim_verdict(items, rules)
    label, conf, _ = combine(per)
    return label, conf


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--runs", nargs="+", required=True)
    a = ap.parse_args(argv)
    claims = {c["id"]: c for c in load_jsonl(a.data)}
    for run in a.runs:
        preds = load_jsonl(Path(run) / "predictions.jsonl")
        gold = [claims[p["id"]]["label"] for p in preds]
        own = preds[0]["trace"]["rules"]
        same = sum(replay(p, claims[p["id"]], own["theta"], own["threshold"])[0] == p["label"] for p in preds)
        print(f"\n## {run} (bundle_read={own['bundle_read']}): replay reproduces {same}/{len(preds)} saved labels")
        print("| theta | tau | macro_f1 | nee_recall | false_verdict_rate | aurc |\n|---|---|---|---|---|---|")
        for th in THETAS:
            for tau in TAUS:
                out = [replay(p, claims[p["id"]], th, tau) for p in preds]
                labels, confs = [o[0] for o in out], [o[1] for o in out]
                print(f"| {th} | {tau} | {metrics.macro_f1(gold, labels):.3f} | {metrics.prf(gold, labels, 'NEE')[1]:.3f} "
                      f"| {metrics.false_verdict_rate(gold, labels):.3f} | {metrics.risk_coverage(gold, labels, confs)[1]:.3f} |")


if __name__ == "__main__":
    main()
