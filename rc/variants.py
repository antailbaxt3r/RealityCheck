"""Build controlled claim variants from hand-curated seeds.

python -m rc.variants --seeds data/seeds.jsonl --out data/constructed.jsonl

A seed is one claim with real passages, each tagged with a role:
  key          directly verifies or refutes the claim (stance supports/refutes, tier 1-2)
  contra       passage with the opposite stance to key (any tier)
  mismatch     on-topic but different condition / version / quantity (needs "mismatch": condition|entity|quantity)
  outdated     older passage with the opposite stance to key, superseded by key (dates on both)
  low_tier     tier 3-4 passage that agrees with key (manufacturer, forum)
  distractor   shares keywords, says nothing about the claim
Labels and annotations produced here are PROPOSALS: annotators label every variant blind (plan Tasks 14 and 17).
"""
import argparse

from rc.data import HIGH_TIER, load_jsonl, save_jsonl, validate
from rc.perturb import renumber

MISMATCH_TAG = {"condition": "condition_mismatch", "entity": "entity_version_mismatch", "quantity": "quantity_mismatch"}
STANCE_LABEL = {"supports": "Supported", "refutes": "Refuted"}
ROLE_RELATION = {"mismatch": "not_applicable", "low_tier": "not_applicable", "distractor": "irrelevant"}


def annotate(p, decisive):
    return {"text": p["text"], "source": p["source"], "url": p["url"], "date": p.get("date"), "tier": p["tier"],
            "relation": ROLE_RELATION.get(p["role"]) or p["stance"], "decisive": decisive}


def make(seed, variant, label, passages, decisive_roles, tags):
    claim = {"id": f"cx-{seed['seed_id']}-{variant}", "origin": "constructed", "claim": seed["claim"],
             "claim_date": seed.get("claim_date"), "label": label,
             "edge_cases": sorted(set(tags) | set(seed.get("edge_cases", []))),
             "passages": [annotate(p, p["role"] in decisive_roles) for p in passages],
             "meta": {"seed_id": seed["seed_id"], "variant": variant}}
    return validate(renumber(claim))


def build(seed):
    by = lambda role: [p for p in seed["passages"] if p["role"] == role]
    key, contra, mism, old, low, dis = (by(r) for r in ("key", "contra", "mismatch", "outdated", "low_tier", "distractor"))
    dis1, dis_tag = dis[:1], (["topical_distractor"] if dis else [])
    mism_tags = sorted({MISMATCH_TAG[p["mismatch"]] for p in mism})
    out = []
    if key:  # verified original, padded with one mismatch + one distractor
        out.append(make(seed, "base", seed["label"], key + mism[:1] + dis1, {"key"},
                        [MISMATCH_TAG[p["mismatch"]] for p in mism[:1]] + dis_tag))
    if mism:  # key removed: only off-target evidence remains
        out.append(make(seed, "remove_key", "NEE", mism + dis1, set(), mism_tags + dis_tag))
    if key and contra:
        kt, ct = min(p["tier"] for p in key), min(p["tier"] for p in contra)
        if max(kt, ct) <= HIGH_TIER:  # reliable sources on both sides
            out.append(make(seed, "add_contra", "Conflicting", key + contra + dis1, {"key", "contra"}, ["conflict_equal_tier"]))
        elif kt < ct:  # contra is low-reliability: key still decides
            out.append(make(seed, "add_contra", seed["label"], key + contra + dis1, {"key"}, ["conflict_mixed_tier"]))
        else:
            out.append(make(seed, "add_contra", STANCE_LABEL[contra[0]["stance"]], key + contra + dis1, {"contra"},
                            ["conflict_mixed_tier"]))
    if low:  # only manufacturer / forum support
        out.append(make(seed, "low_only", "NEE", low + dis1, set(), ["low_reliability_only"]))
    if key and old:  # newer key supersedes older opposite finding
        out.append(make(seed, "outdated", seed["label"], key + old + dis1, {"key"}, ["outdated_evidence"]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="data/seeds.jsonl")
    ap.add_argument("--out", default="data/constructed.jsonl")
    a = ap.parse_args(argv)
    seeds = load_jsonl(a.seeds)
    claims = [c for s in seeds for c in build(s)]
    save_jsonl(claims, a.out)
    print(f"{len(seeds)} seeds -> {len(claims)} constructed claims -> {a.out}")


if __name__ == "__main__":
    main()
