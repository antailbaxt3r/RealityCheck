"""Dataset schema: label vocabularies, JSONL I/O, validation, and the model-facing view of a claim."""
import json
from pathlib import Path

LABELS = ["Supported", "Refuted", "Conflicting", "NEE"]
RELATIONS = ["supports", "refutes", "not_applicable", "irrelevant"]
# 1 independent test / peer-reviewed / official scientific body, 2 reputable news / fact-checker,
# 3 manufacturer or other interested party, 4 forum / social media / blog / unknown
TIERS = [1, 2, 3, 4]
HIGH_TIER = 2  # tiers <= HIGH_TIER are "reliable": the S2 aggregator and the annotation guidelines both use this cut
EDGE_CASES = [
    "condition_mismatch", "entity_version_mismatch", "quantity_mismatch", "partial_support",
    "conflict_equal_tier", "conflict_mixed_tier", "low_reliability_only",
    "topical_distractor", "outdated_evidence", "comparison", "multi_part",
]
# typed fields of a sub-claim, and of what a passage measured for it (rc/structured.py, gold decompositions)
ATTRS = ["entity", "comparator", "metric", "quantity", "condition", "time"]
PUBLIC_PASSAGE_KEYS = ("pid", "text", "source", "url", "date")


def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def save_jsonl(rows, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def public_view(claim):
    """The only thing a strategy may see. Gold fields (label, tier, relation, decisive, edge_cases, meta) stay out."""
    return {
        "id": claim["id"],
        "claim": claim["claim"],
        "claim_date": claim.get("claim_date"),
        "passages": [{k: p.get(k) for k in PUBLIC_PASSAGE_KEYS} for p in claim["passages"]],
    }


def validate(claim, gold=True):
    """Raise ValueError on a malformed record. gold=False skips annotation fields (pre-annotation candidates)."""
    errs = [f"missing {k}" for k in ("id", "claim", "passages") if not claim.get(k)]
    pids = [p.get("pid") for p in claim.get("passages", [])]
    if len(set(pids)) != len(pids):
        errs.append("duplicate pid")
    if gold:
        if claim.get("label") not in LABELS:
            errs.append(f"bad label {claim.get('label')!r}")
        unknown = set(claim.get("edge_cases", [])) - set(EDGE_CASES)
        if unknown:
            errs.append(f"unknown edge cases {sorted(unknown)}")
        for p in claim.get("passages", []):
            if p.get("relation") not in RELATIONS:
                errs.append(f"{p.get('pid')}: bad relation {p.get('relation')!r}")
            if p.get("tier") not in TIERS:
                errs.append(f"{p.get('pid')}: bad tier {p.get('tier')!r}")
            if not isinstance(p.get("decisive"), bool):
                errs.append(f"{p.get('pid')}: decisive must be true/false")
    if errs:
        raise ValueError(f"{claim.get('id')}: " + "; ".join(errs))
    return claim
