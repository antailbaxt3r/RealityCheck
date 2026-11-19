"""Outcome + trajectory metrics. Pure stdlib so they run anywhere.

gold/pred are parallel lists of labels from rc.data.LABELS; conf is a parallel list of floats.
"""
import random
import re
from collections import Counter, defaultdict

from rc import quantity
from rc.data import ATTRS, LABELS


def prf(gold, pred, label):
    tp = sum(g == label and p == label for g, p in zip(gold, pred))
    fp = sum(g != label and p == label for g, p in zip(gold, pred))
    fn = sum(g == label and p != label for g, p in zip(gold, pred))
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return prec, rec, f1


def accuracy(gold, pred):
    return sum(g == p for g, p in zip(gold, pred)) / len(gold) if gold else 0.0


def macro_f1(gold, pred):
    return sum(prf(gold, pred, lab)[2] for lab in LABELS) / len(LABELS)


def false_verdict_rate(gold, pred):
    """Of the claims whose gold label is NEE, the share given Supported or Refuted."""
    nee = [p for g, p in zip(gold, pred) if g == "NEE"]
    return sum(p in ("Supported", "Refuted") for p in nee) / len(nee) if nee else 0.0


def risk_coverage(gold, pred, conf):
    """Answer the k most confident claims, k = 1..n. Returns [(coverage, risk)] and AURC (mean risk; lower is better)."""
    order = sorted(range(len(gold)), key=lambda i: -conf[i])
    points, wrong = [], 0
    for k, i in enumerate(order, 1):
        wrong += gold[i] != pred[i]
        points.append((k / len(order), wrong / k))
    return points, (sum(r for _, r in points) / len(points) if points else 0.0)


def selective_accuracy(gold, pred, conf, coverage):
    points, _ = risk_coverage(gold, pred, conf)
    return 1 - next(r for c, r in points if c >= coverage - 1e-9)


def bootstrap_diff(gold, pred_a, pred_b, metric=macro_f1, n=2000, seed=0):
    """Paired bootstrap over claims of metric(a) - metric(b). Returns (observed diff, 2.5th pct, 97.5th pct)."""
    rng = random.Random(seed)
    idx = range(len(gold))
    diffs = []
    for _ in range(n):
        s = [rng.choice(idx) for _ in idx]
        g = [gold[i] for i in s]
        diffs.append(metric(g, [pred_a[i] for i in s]) - metric(g, [pred_b[i] for i in s]))
    diffs.sort()
    return metric(gold, pred_a) - metric(gold, pred_b), diffs[int(0.025 * n)], diffs[int(0.975 * n) - 1]


def cohen_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def right_for_right_reason(claim, pred):
    """Correct label AND (gold NEE, or cites >= 1 decisive passage and no passage annotated irrelevant/not_applicable)."""
    if pred["label"] != claim["label"]:
        return False
    if claim["label"] == "NEE":
        return True
    decisive = {p["pid"] for p in claim["passages"] if p["decisive"]}
    bad = {p["pid"] for p in claim["passages"] if p["relation"] in ("irrelevant", "not_applicable")}
    cited = set(pred["cited"])
    return bool(cited & decisive) and not cited & bad


def outcome(claims, preds):
    gold = [c["label"] for c in claims]
    pred = [p["label"] for p in preds]
    conf = [p["confidence"] for p in preds]
    per = {lab: prf(gold, pred, lab) for lab in LABELS}
    _, aurc = risk_coverage(gold, pred, conf)
    return {
        "n": len(gold),
        "errors": sum(p.get("error") is not None for p in preds),
        "accuracy": accuracy(gold, pred),
        "macro_f1": macro_f1(gold, pred),
        **{f"recall_{lab}": per[lab][1] for lab in LABELS},
        "nee_precision": per["NEE"][0],
        "nee_recall": per["NEE"][1],
        "false_verdict_rate": false_verdict_rate(gold, pred),
        "conflicting_f1": per["Conflicting"][2],
        "aurc": aurc,
        "sel_acc@50": selective_accuracy(gold, pred, conf, 0.5),
        "sel_acc@80": selective_accuracy(gold, pred, conf, 0.8),
        "rfrr": sum(right_for_right_reason(c, p) for c, p in zip(claims, preds)) / len(claims),
    }


def trajectory(claims, preds):
    """Intermediate-step quality for runs whose trace has passage_relations (S1/S2): relation-judge accuracy and
    tier accuracy against annotations, plus how often the decomposition fell back, numbers decided a relation, and
    the registry (not the LLM) set the tier."""
    pairs, tiers, modes, qchecks, hows = [], [], [], [], []
    for c, p in zip(claims, preds):
        tr = p.get("trace", {})
        rels = tr.get("passage_relations")
        if not rels:
            continue
        outs = tr.get("passages", {})
        modes.append(tr.get("decomposition", {}).get("mode"))
        qchecks += [e["q_check"] for e in tr.get("evidence", [])]
        for g in c["passages"]:
            pairs.append((g["relation"], rels.get(g["pid"], "irrelevant")))
            if g["pid"] in outs:
                tiers.append((g["tier"], outs[g["pid"]].get("tier", outs[g["pid"]].get("source_tier"))))
                hows.append(outs[g["pid"]].get("tier_how"))
    if not pairs:
        return {}
    gold, pred = [g for g, _ in pairs], [p for _, p in pairs]
    out = {"relation_pairs": len(pairs), "relation_accuracy": accuracy(gold, pred)}
    for rel in ("supports", "refutes", "not_applicable", "irrelevant"):
        out[f"relation_recall_{rel}"] = prf(gold, pred, rel)[1]
    out["tier_accuracy"] = accuracy([g for g, _ in tiers], [p for _, p in tiers])
    out["tier_from_registry"] = hows.count("registry") / len(hows) if hows else 0.0
    out["decomp_fallback_rate"] = modes.count("fallback") / len(modes)
    decided = ("match", "contradicts", "hedge_mismatch")
    out["quantity_decided"] = sum(q in decided for q in qchecks) / len(qchecks) if qchecks else 0.0
    return out


def _tokens(s):
    return re.findall(r"[a-z0-9.]+", (s or "").lower())


def token_f1(a, b):
    ta, tb = _tokens(a), _tokens(b)
    if not ta and not tb:
        return 1.0
    common = sum((Counter(ta) & Counter(tb)).values())
    if not common:
        return 0.0
    p, r = common / len(tb), common / len(ta)
    return 2 * p * r / (p + r)


def align(gold, pred, min_f1=0.5):
    """Greedy one-to-one alignment of predicted to gold sub-claims by token F1 of their text."""
    scored = sorted(((token_f1(g["text"], p["text"]), i, j) for i, g in enumerate(gold) for j, p in enumerate(pred)),
                    reverse=True)
    used_g, used_p, out = set(), set(), []
    for f, i, j in scored:
        if f >= min_f1 and i not in used_g and j not in used_p:
            used_g.add(i)
            used_p.add(j)
            out.append((gold[i], pred[j]))
    return out


def field_ok(field, gold, pred):
    """Quantities are compared after parsing ("2x" == "twice"); other fields by token F1 >= 0.5; empty == empty."""
    if field == "quantity":
        g, p = quantity.parse(gold), quantity.parse(pred)
        if g and p:
            return (g["kind"], g["hedge"], g["unit"]) == (p["kind"], p["hedge"], p["unit"]) and \
                abs(g["value"] - p["value"]) <= 0.01 * max(abs(g["value"]), 1e-9)
    return token_f1(gold, pred) >= 0.5


def decomposition_scores(gold_by_id, preds):
    """Decomposition quality vs gold sub-claims: sub-claim precision/recall/F1 after alignment, per-field accuracy over
    aligned pairs, and the share of claims decomposed exactly (same count, all aligned, all fields right)."""
    n_gold = n_pred = n_match = 0
    hits, exact = defaultdict(list), []
    for p in preds:
        gold = gold_by_id.get(p["id"])
        if gold is None:
            continue
        pred = p.get("trace", {}).get("subclaims", [])
        pairs = align(gold, pred)
        n_gold, n_pred, n_match = n_gold + len(gold), n_pred + len(pred), n_match + len(pairs)
        oks = []
        for g, q in pairs:
            for f in ATTRS:
                ok = field_ok(f, g.get(f, ""), q.get(f, ""))
                hits[f].append(ok)
                oks.append(ok)
        exact.append(len(pairs) == len(gold) == len(pred) and all(oks))
    prec = n_match / n_pred if n_pred else 0.0
    rec = n_match / n_gold if n_gold else 0.0
    return {"claims": len(exact), "subclaim_precision": prec, "subclaim_recall": rec,
            "subclaim_f1": 2 * prec * rec / (prec + rec) if prec + rec else 0.0,
            **{f"{f}_accuracy": sum(v) / len(v) for f, v in hits.items()},
            "decomposition_exact": sum(exact) / len(exact) if exact else 0.0}


def by_edge_case(claims, preds):
    """{edge_case: (n, accuracy)}; claims with no tag go under 'none'."""
    groups = defaultdict(list)
    for c, p in zip(claims, preds):
        for tag in c.get("edge_cases") or ["none"]:
            groups[tag].append(c["label"] == p["label"])
    return {t: (len(v), sum(v) / len(v)) for t, v in sorted(groups.items())}
