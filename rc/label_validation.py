"""A7 label validation, plus the J3 justification-tag sheet and the error-coding sheet.

python -m rc.label_validation   (writes results/final/label_validation/ and two sheets in data/annotation/)
"""
import csv
import re
import subprocess
from collections import Counter
from pathlib import Path

from rc.data import load_jsonl, save_jsonl
from rc.metrics import cohen_kappa
from rc.prep_averitec import LABEL_MAP

LABELS = ["Supported", "Refuted", "Conflicting", "NEE"]
MAIN = ["B1", "S2", "S1", "S2M3", "B0", "B2"]
OUT, F = Path("results/final/label_validation"), Path("results/final/main")
CODERS = ["Arjun", "Jane", "Akshat"]
HEAD = re.compile(r"^## (\S+)\s+gold=(\S+)\s+pred=(\S+) \(([\d.]+)\)\s+edge=(.*)$")


def confusion(ours, theirs):
    m = Counter(zip(theirs, ours))
    rows = ["| AVeriTeC \\ ours | " + " | ".join(LABELS) + " | total |", "|---" * (len(LABELS) + 2) + "|"]
    for t in LABELS:
        rows.append(f"| {t} | " + " | ".join(str(m[t, o]) for o in LABELS) + f" | {sum(m[t, o] for o in LABELS)} |")
    return "\n".join(rows)


def error_rows(system):
    rows, cur = [], None
    for line in open(F / f"errors_{system}.md"):
        if h := HEAD.match(line.strip()):
            cur = dict(system=system, claim_id=h[1], gold=h[2], pred=h[3], conf=h[4], edge_cases=h[5], claim="")
            rows.append(cur)
        elif cur and line.startswith("**Claim:**"):
            cur["claim"] = line.removeprefix("**Claim:**").strip()
    return rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fresh = [c for c in load_jsonl("data/test_v2.jsonl") if c["origin"] == "averitec"]
    ours = [c["label"] for c in fresh]
    theirs = [LABEL_MAP[c["meta"]["averitec_label"]] for c in fresh]
    agree = sum(a == b for a, b in zip(ours, theirs))

    # every main run scored on the fresh claims, once with our labels and once with AVeriTeC's
    save_jsonl(fresh, OUT / "fresh_ours.jsonl")
    save_jsonl([{**c, "label": t} for c, t in zip(fresh, theirs)], OUT / "fresh_averitec.jsonl")
    for gold in ("ours", "averitec"):
        runs = " ".join(f"{F}/{s}" for s in MAIN)
        subprocess.run(f"python -m rc.evaluate --data {OUT}/fresh_{gold}.jsonl --runs {runs} --baseline {F}/B1 "
                       f"--out {OUT}/rescored_{gold}.md", shell=True, check=True, capture_output=True)

    changed = [(c["id"], t, o) for c, o, t in zip(fresh, ours, theirs) if o != t]
    (OUT / "report.md").write_text(
        f"# Label validation: adjudicated labels vs AVeriTeC (fresh claims, n={len(fresh)})\n\n"
        f"Agreement {agree}/{len(fresh)} = {agree / len(fresh):.3f}; Cohen's kappa = {cohen_kappa(ours, theirs):.3f}\n\n"
        f"{confusion(ours, theirs)}\n\nClaims that differ (id: AVeriTeC -> ours):\n\n"
        + "\n".join(f"- {i}: {t} -> {o}" for i, t, o in changed)
        + "\n\nRescored main runs: rescored_ours.md (our labels) and rescored_averitec.md (AVeriTeC's labels).\n")

    # J3 sheet: AVeriTeC-Conflicting fresh claims, tagged independently by Jane and Akshat
    with open("data/annotation/justification_tags.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["claim_id", "claim", "justification", "tag_jane", "tag_akshat"])
        for c in fresh:
            if theirs[fresh.index(c)] == "Conflicting":
                w.writerow([c["id"], c["claim"], c["meta"].get("justification") or "", "", ""])

    # error-coding sheet: every S2 and B1 error, dealt round-robin to the three coders
    errs = error_rows("S2") + error_rows("B1")
    with open("data/annotation/error_coding.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["coder", "system", "claim_id", "gold", "pred", "conf", "edge_cases", "claim", "cause",
                               "example", "notes"])
        w.writeheader()
        for i, r in enumerate(errs):
            w.writerow({"coder": CODERS[i % 3], **r, "cause": "", "example": "", "notes": ""})
    print((OUT / "report.md").read_text())
    print(f"justification_tags.csv: {theirs.count('Conflicting')} claims; error_coding.csv: {len(errs)} errors")


if __name__ == "__main__":
    main()
