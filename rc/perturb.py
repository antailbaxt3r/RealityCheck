"""Robustness variants of a dataset. Gold annotations travel with each passage; pids are renumbered P1..Pn
so that a passage's id never reveals its original position.

python -m rc.perturb --data data/test.jsonl --kind shuffle --seed 0 --out data/robust/shuffle0.jsonl
python -m rc.perturb --data data/test.jsonl --kind distract --k 3 --out data/robust/distract3.jsonl
python -m rc.perturb --data data/test.jsonl --kind size --k 2 --out data/robust/size2.jsonl
"""
import argparse
import copy
import random
import re

from rc.data import load_jsonl, save_jsonl

STOP = set("a an the of to in on for and or is are was were be by with as at from that this it its than not no".split())


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP


def group(claim):
    """Constructed variants of one seed share passages, so never use one as another's distractor."""
    return (claim.get("meta") or {}).get("seed_id") or claim["id"]


def renumber(claim):
    claim["passages"] = [{**p, "pid": f"P{i}"} for i, p in enumerate(claim["passages"], 1)]
    return claim


def distractors(claim, pool, k, cross_origin=False):
    """k passages from other claims, most word-overlap with this claim first, re-labelled as gold irrelevant.
    cross_origin: take them only from claims of another origin (averitec vs constructed). Within one origin the
    'most overlapping' passage is often real evidence for the claim (another seed about the same phone)."""
    cw = words(claim["claim"])
    keep = lambda o: group(o) != group(claim) and not (cross_origin and o.get("origin") == claim.get("origin"))
    cands = [p for other in pool if keep(other) for p in other["passages"]]
    cands.sort(key=lambda p: -len(cw & words(p["text"])) / (len(cw | words(p["text"])) or 1))
    return [{**p, "relation": "irrelevant", "decisive": False} for p in cands[:k]]


def shuffle(claims, seed=0):
    rng = random.Random(seed)
    out = []
    for c in copy.deepcopy(claims):
        rng.shuffle(c["passages"])
        out.append(renumber(c))
    return out


def add_distractors(claims, k, seed=0, cross_origin=False):
    rng = random.Random(seed)
    out = []
    for c in copy.deepcopy(claims):
        c["passages"] = c["passages"] + distractors(c, claims, k, cross_origin)
        rng.shuffle(c["passages"])
        c["edge_cases"] = sorted(set(c.get("edge_cases", [])) | {"topical_distractor"})
        out.append(renumber(c))
    return out


def resize(claims, n, seed=0):
    """Bundle of exactly n: decisive passages, then other originals, then distractors. Claims with > n decisive are dropped."""
    rng = random.Random(seed)
    out = []
    for c in copy.deepcopy(claims):
        dec = [p for p in c["passages"] if p["decisive"]]
        if len(dec) > n:
            continue
        rest = [p for p in c["passages"] if not p["decisive"]]
        c["passages"] = (dec + rest + distractors(c, claims, n))[:n]
        rng.shuffle(c["passages"])
        out.append(renumber(c))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--kind", required=True, choices=["shuffle", "distract", "size"])
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--cross-origin", action="store_true", help="distract: draw only from claims of another origin")
    a = ap.parse_args(argv)
    claims = load_jsonl(a.data)
    out = {"shuffle": lambda: shuffle(claims, a.seed),
           "distract": lambda: add_distractors(claims, a.k, a.seed, a.cross_origin),
           "size": lambda: resize(claims, a.k, a.seed)}[a.kind]()
    save_jsonl(out, a.out)
    print(f"{a.kind}: {len(out)}/{len(claims)} claims -> {a.out}")


if __name__ == "__main__":
    main()
