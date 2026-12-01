"""Run one strategy over a dataset and write predictions.jsonl + config.json.

python -m rc.run --strategy S2 --data data/test.jsonl --out results/main/S2
"""
import argparse
import json
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from rc import baselines, structured
from rc.data import load_jsonl, public_view, save_jsonl

STRATEGIES = {"B0": baselines.b0, "B1": baselines.b1, "B2": baselines.b2, "S1": structured.s1, "S2": structured.s2,
              "S2M3": structured.s2m3}


def predict(fn, claim, cfg):
    start = time.time()
    try:
        pred, err = fn(public_view(claim), cfg), None
    except Exception as e:  # recorded, and scored as an NEE abstention with confidence 0
        pred = {"label": "NEE", "confidence": 0.0, "cited": [], "rationale": "", "trace": {}, "usage": []}
        err = f"{type(e).__name__}: {e}"
    return {"id": claim["id"], **pred, "error": err, "seconds": round(time.time() - start, 2)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--strategy", required=True, choices=list(STRATEGIES))
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--ablate", default="", help="S2 only, comma list of: " + ",".join(structured.ABLATIONS))
    ap.add_argument("--threshold", type=float, default=None, help="S2 abstention margin override")
    ap.add_argument("--theta", type=float, default=None, help="S2 evidence-mass threshold override")
    ap.add_argument("--subclaims", help="JSONL of {id, subclaims}: use these gold decompositions (oracle run)")
    ap.add_argument("--nli-model", default=baselines.NLI_MODEL)
    ap.add_argument("--nli-tau", type=float, default=None)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="first N claims only (cost check)")
    a = ap.parse_args(argv)

    claims = load_jsonl(a.data)[: a.limit or None]
    cfg = {"model": a.model, "effort": a.effort, "ablate": [x for x in a.ablate.split(",") if x],
           "threshold": a.threshold, "theta": a.theta, "nli_model": a.nli_model, "nli_tau": a.nli_tau,
           "gold_subclaims": {r["id"]: r["subclaims"] for r in load_jsonl(a.subclaims)} if a.subclaims else None}
    fn = STRATEGIES[a.strategy]
    workers = 1 if a.strategy == "B2" else a.workers  # one GPU model; threads would just contend
    with ThreadPoolExecutor(workers) as ex:
        preds = list(ex.map(lambda c: predict(fn, c, cfg), claims))

    out = Path(a.out)
    save_jsonl(preds, out / "predictions.jsonl")
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    errors = sum(p["error"] is not None for p in preds)
    meta = {**vars(a), "commit": commit, "n": len(preds), "errors": errors, "finished": time.strftime("%Y-%m-%d %H:%M")}
    (out / "config.json").write_text(json.dumps(meta, indent=2))
    print(f"{a.strategy}: {len(preds)} claims, {errors} errors -> {out}")
    for p in preds:
        if p["error"]:
            print(f"  {p['id']}: {p['error'][:200]}")


if __name__ == "__main__":
    main()
