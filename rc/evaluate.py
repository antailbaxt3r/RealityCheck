"""Score runs against a gold dataset and write a markdown report (+ risk-coverage plot, + per-run error files).

python -m rc.evaluate --data data/test.jsonl --runs results/main/B0 results/main/B1 results/main/S2 \
    --baseline results/main/B1 --out results/main/report.md
"""
import argparse
import json
from pathlib import Path

from rc import metrics
from rc.data import load_jsonl

PRICES = {"claude-opus-5-5": (4.0, 20.0), "claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50)}  # $/1M in, out
OUTCOME_COLS = ["n", "errors", "accuracy", "macro_f1", "recall_Supported", "recall_Refuted", "recall_Conflicting",
                "recall_NEE", "nee_precision", "false_verdict_rate", "conflicting_f1", "aurc", "sel_acc@80", "rfrr",
                "cost_usd", "sec_per_claim"]


def load_run(run_dir, claims):
    preds = {p["id"]: p for p in load_jsonl(Path(run_dir) / "predictions.jsonl")}
    missing = [c["id"] for c in claims if c["id"] not in preds]
    if missing:
        raise SystemExit(f"{run_dir} is missing {len(missing)} claims, e.g. {missing[:3]}")
    return [preds[c["id"]] for c in claims]


def cost(preds):
    total = 0.0
    for p in preds:
        for u in p.get("usage", []):
            pin, pout = PRICES.get(u.get("model"), (0.0, 0.0))
            total += (u.get("input_tokens", 0) * pin + u.get("output_tokens", 0) * pout) / 1e6
    return total


def table(header, rows):
    fmt = lambda v: f"{v:.3f}" if isinstance(v, float) else str(v)
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(fmt(v) for v in row) + " |" for row in rows]
    return "\n".join(lines)


def plot(curves, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6, 4))
    for name, points in curves.items():
        ax.plot([c for c, _ in points], [r for _, r in points], label=name)
    ax.set_xlabel("coverage (share of claims answered, most confident first)")
    ax.set_ylabel("risk (error rate on answered claims)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)


def write_errors(name, claims, preds, path):
    out = [f"# Errors: {name}\n"]
    for c, p in zip(claims, preds):
        if c["label"] == p["label"]:
            continue
        out.append(f"## {c['id']}  gold={c['label']}  pred={p['label']} ({p['confidence']:.2f})  "
                   f"edge={','.join(c.get('edge_cases', [])) or '-'}\n")
        out.append(f"**Claim:** {c['claim']}\n")
        for g in c["passages"]:
            out.append(f"- [{g['pid']}] gold {g['relation']}, tier {g['tier']}{', decisive' if g['decisive'] else ''}: "
                       f"{g['text'][:300]}")
        out.append(f"\n**Cited:** {p['cited']}  **Error:** {p.get('error')}\n\n```\n{p['rationale']}\n```\n")
    Path(path).write_text("\n".join(out))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--baseline", help="run dir to compare every other run against (paired bootstrap on macro-F1)")
    ap.add_argument("--out", required=True, help="report .md path; plot and error files go next to it")
    a = ap.parse_args(argv)

    claims = load_jsonl(a.data)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    runs = {Path(r).name: load_run(r, claims) for r in a.runs}
    gold = [c["label"] for c in claims]

    rows, traj, curves, summary = [], [], {}, {}
    for name, preds in runs.items():
        o = metrics.outcome(claims, preds)
        o["cost_usd"] = cost(preds)
        o["sec_per_claim"] = sum(p["seconds"] for p in preds) / len(preds)
        rows.append([name] + [o[k] for k in OUTCOME_COLS])
        t = metrics.trajectory(claims, preds)
        summary[name] = {**o, **t}
        if t:
            traj.append([name] + list(t.values()))
            traj_cols = list(t.keys())
        curves[name], _ = metrics.risk_coverage(gold, [p["label"] for p in preds], [p["confidence"] for p in preds])
        write_errors(name, claims, preds, out.parent / f"errors_{name}.md")

    report = [f"# Results on {a.data} ({len(claims)} claims)\n", "## Outcome\n", table(["run"] + OUTCOME_COLS, rows)]
    if traj:
        report += ["\n## Trajectory (vs. annotated passage relations)\n", table(["run"] + traj_cols, traj)]
    tags = sorted({t for name in runs for t in metrics.by_edge_case(claims, runs[name])})
    edge = {name: metrics.by_edge_case(claims, preds) for name, preds in runs.items()}
    report += ["\n## Accuracy by edge case (n in header)\n",
               table(["run"] + [f"{t} ({edge[next(iter(edge))][t][0]})" for t in tags],
                     [[name] + [edge[name][t][1] for t in tags] for name in runs])]
    if a.baseline:
        base = runs[Path(a.baseline).name]
        rows = []
        for name, preds in runs.items():
            if preds is base:
                continue
            d, lo, hi = metrics.bootstrap_diff(gold, [p["label"] for p in preds], [p["label"] for p in base])
            rows.append([name, d, lo, hi])
        report += [f"\n## Macro-F1 difference vs {Path(a.baseline).name} (paired bootstrap, 95% CI)\n",
                   table(["run", "diff", "ci_low", "ci_high"], rows)]
    plot(curves, out.with_suffix(".png"))
    report += [f"\n![risk-coverage]({out.with_suffix('.png').name})\n"]
    out.write_text("\n".join(report))
    out.with_suffix(".json").write_text(json.dumps(summary, indent=2))  # machine-readable, for summary plots
    print(out.read_text())


if __name__ == "__main__":
    main()
