"""S1 / S2: structured verification (technical design: plan section 2).

For one claim:
  1. decompose (LLM)   claim -> typed sub-claims {text, entity, comparator, metric, quantity, condition, time}.
     validate (NLI)    each sub-claim must be entailed by the claim (faithful) and the sub-claims together must entail
                       the claim (complete); otherwise fall back to the whole claim as a single sub-claim.
  2. per passage (LLM) for every sub-claim: what the passage measured (same typed fields), on-topic, first mismatching
                       field, applies, stance, confidence; plus a guessed source tier.
     symbolic checks   quantity.compare(claimed, measured) and sources.tier(domain, entities, llm_tier).
  3. aggregate (code)  relevance gate -> numbers -> applicability gate -> tier-weighted strength -> noisy-OR per side
                       (one vote per outlet) -> reliability floor -> conflict resolution -> abstention margin.
  4. bundle read (LLM) S2 v2: a sub-claim no single passage settles gets one extra call over the whole bundle.
S1 and S2 make identical model calls and differ only in the aggregation rules (S1_RULES vs S2_RULES).
S2M3 is the Milestone 3 system (reliability floor, NEE confidence 1 - max(S, R), no bundle read).
"""
from rc import quantity, sources
from rc.baselines import clamp, format_passages, nli_probs
from rc.data import ATTRS, HIGH_TIER
from rc.llm import chat_json

MAX_SUBCLAIMS = 6
TIER_WEIGHT = {1: 1.0, 2: 0.8, 3: 0.4, 4: 0.2}
THETA = 0.5         # evidence mass a side needs before it can win or conflict; frozen at freeze-v2 (dev_v2 grid)
S2_THRESHOLD = 0.3  # minimum winning margin S - R, below which S2 abstains (NEE); frozen at freeze-v2 (dev_v2 grid)
NLI_DECOMP = 0.5    # minimum entailment probability for a faithful / complete decomposition; checked in plan Task 15
# freeze-v2: the whole-bundle read is off. On dev_v2 (100 claims) it lowered macro-F1 and NEE recall and raised the
# false-verdict rate at every theta (docs/freeze_v2.md); it stays available as a rule for the write-up comparison.
S1_RULES = dict(decomposition=True, decomp_check=True, applicability=True, quantity=True,
                reliability=False, recency=False, theta=0.0, threshold=0.0,
                tiebreak=False, nee_conf=True, bundle_read=False)
S2_RULES = dict(S1_RULES, reliability=True, recency=True, theta=THETA, threshold=S2_THRESHOLD, tiebreak=True)
S2M3_RULES = dict(S2_RULES, tiebreak=False, nee_conf=False, bundle_read=False)
ABLATIONS = {"decomposition": {"decomposition": False}, "decomp_check": {"decomp_check": False},
             "applicability": {"applicability": False}, "quantity": {"quantity": False},
             "reliability": {"reliability": False}, "conflict": {"theta": 0.0, "recency": False},
             "threshold": {"threshold": 0.0}, "tiebreak": {"tiebreak": False}, "nee_conf": {"nee_conf": False},
             "bundle_read": {"bundle_read": False}}

_fields = {a: {"type": "string"} for a in ATTRS}

CLAIM_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["subclaims"],
    "properties": {
        "subclaims": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["id", "text", *ATTRS],
                "properties": {"id": {"type": "string"}, "text": {"type": "string"}, **_fields},
            },
        }
    },
}

PASSAGE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["source_tier", "tier_reason", "judgments"],
    "properties": {
        "source_tier": {"type": "integer", "enum": [1, 2, 3, 4]},
        "tier_reason": {"type": "string"},
        "judgments": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["subclaim_id", "measured", "on_topic", "mismatch", "mismatch_reason", "applies", "stance",
                             "confidence"],
                "properties": {
                    "subclaim_id": {"type": "string"},
                    "measured": {"type": "object", "additionalProperties": False, "required": ATTRS, "properties": _fields},
                    "on_topic": {"type": "boolean"},
                    "mismatch": {"type": "string", "enum": ["none", "entity", "comparator", "metric", "condition",
                                                           "quantity", "time", "other"]},
                    "mismatch_reason": {"type": "string"},
                    "applies": {"type": "boolean"},
                    "stance": {"type": "string", "enum": ["supports", "refutes", "neutral"]},
                    "confidence": {"type": "number"},
                },
            },
        },
    },
}

CLAIM_SYSTEM = """You turn a claim about science or consumer technology into atomic, independently checkable sub-claims with typed fields.
Rules:
- One sub-claim per distinct factual assertion; never more than 6.
- A comparison is ONE sub-claim: "X lasts twice as long as Y" -> entity "X", comparator "Y".
- Several entities or metrics become one sub-claim per (entity, metric) pair: "X and Y both charge in 30 minutes" -> one sub-claim for X, one for Y.
- A condition, population or time stated once applies to every part it governs: copy it into each sub-claim.
- Drop opinion, hype and rhetoric. Do not strengthen, weaken or add qualifiers: every sub-claim must follow from the claim.
- Background the claim takes for granted (that an event happened, that a product exists) is not a sub-claim unless asserting it is the claim's point: "The plane type that crashed in Ethiopia still flies in the US" has one sub-claim (it still flies in the US).
- Fields (use "" when the claim does not say):
  entity: the exact product/model/version, drug and dose, organism, population or organisation
  comparator: the other entity in a comparison, else ""
  metric: what is measured (battery life, charging time, efficacy, risk, ...)
  quantity: the amount or comparison, verbatim with its hedge and direction ("twice as long", "up to 40% faster", "at least 10 hours", "no effect")
  condition: the setting it is claimed to hold under (everyday use, video playback, in mice, adults over 65, ...)
  time: the period or date it refers to
- ids are SC1, SC2, ... in order."""

PASSAGE_SYSTEM = """You check ONE evidence passage against each sub-claim of a claim. Use only the passage, never outside knowledge.
source_tier (a fallback: a curated registry overrides it for known sites), from the source name, URL and content:
  1 = independent test lab, peer-reviewed study, official scientific or regulatory body
  2 = reputable news outlet, professional fact-checker, preprint
  3 = the manufacturer, company or another party with a stake in the claim (press release, marketing)
  4 = forum, social media, personal blog, anonymous or unknown source
judgments: exactly one per sub-claim, in order:
  measured: what the passage reports for THIS sub-claim, in the same fields (entity, comparator, metric, quantity, condition, time); "" for anything not stated.
    Write quantity in the same form as the sub-claim's quantity: a ratio such as "1.4x" for a comparison, otherwise number and unit ("13.1 hours"). Keep the passage's hedge ("up to 2x", "about 30%").
  on_topic: does the passage discuss this sub-claim's subject at all?
  mismatch: the first field where the passage is about something different from the sub-claim:
    entity (other product, version, dose or population), comparator (does not compare against the same thing), metric,
    condition (other test setting), time (other or outdated period), quantity ONLY for a best case ("up to") versus a typical claim, other; else "none".
    A different number for the same entity, metric and condition is not a mismatch: it is a refutation.
  applies: true only if mismatch is "none". A passage can apply without restating the sub-claim: one that gives the correct figure for the same thing, states that the claimed effect does not exist, or shows the claim's stated basis is false bears directly on it.
  stance: what the passage says about the sub-claim: supports / refutes / neutral. Fill it even when applies is false.
    A passage that quotes the claim in order to reject it refutes it.
    A passage saying a figure cannot be confirmed, or that something is still being studied, is neutral unless it also gives contrary evidence.
  confidence: probability (0 to 1) that applies and stance are both correct."""

BUNDLE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["reason", "stance", "confidence", "cited"],
    "properties": {
        "reason": {"type": "string"},
        "stance": {"type": "string", "enum": ["supports", "refutes", "neutral"]},
        "confidence": {"type": "number"},
        "cited": {"type": "array", "items": {"type": "string"}},
    },
}

BUNDLE_SYSTEM = """You judge ONE sub-claim against ALL the evidence passages together. Use only the passages, never outside knowledge.
Answer supports or refutes only if the passages, read together, settle the sub-claim as stated (same entity,
comparator, metric, condition and time); otherwise answer neutral. cited: the passage ids your answer rests on.
confidence: the probability (0 to 1) that your stance is correct."""

# No pid in here on purpose: the call depends only on (claim, sub-claims, passage), so shuffled or resized
# bundles reuse the cache and S1/S2 are order-invariant by construction.
PASSAGE_USER = """Claim: {claim}
Claim date: {claim_date}
Sub-claims:
{subclaims}

Passage source: {source} | url: {url} | date: {date}
{text}"""


def relation(j, rules):
    """One (sub-claim, passage) judgment -> supports / refutes / not_applicable / irrelevant.
    Order: relevance gate, then numbers, then the applicability gate, then the LLM's stance."""
    if not j["on_topic"]:
        return "irrelevant"
    q = j.get("q_check", "incomparable") if rules["quantity"] else "incomparable"
    numbers_decide = q in ("match", "contradicts")
    applies = j["applies"] or (j["mismatch"] == "quantity" and numbers_decide)  # differing numbers refute, not mismatch
    if rules["applicability"] and (not applies or q == "hedge_mismatch"):
        return "not_applicable"
    if numbers_decide:
        return "supports" if q == "match" else "refutes"
    return j["stance"] if j["stance"] != "neutral" else "not_applicable"


RELATION_PRIORITY = ["refutes", "supports", "not_applicable", "irrelevant"]


def passage_relation(rels):
    """Collapse per-sub-claim relations for one passage into the per-passage label annotators give."""
    return min(rels, key=RELATION_PRIORITY.index) if rels else "irrelevant"


def _year(d):
    try:
        return int(str(d)[:4])
    except ValueError:
        return None


def _newer_side(sup, ref):
    """'supports'/'refutes' if every item on that side is >= 1 year newer than every item on the other; else None."""
    ys, yr = [_year(i.get("date")) for i in sup], [_year(i.get("date")) for i in ref]
    if None in ys or None in yr:
        return None
    if min(ys) - max(yr) >= 1:
        return "supports"
    if min(yr) - max(ys) >= 1:
        return "refutes"
    return None


def side_mass(items):
    """Noisy-OR over independent sources, 1 - prod(1 - w); several items from one outlet count once (its strongest)."""
    best = {}
    for i in items:
        key = i.get("domain") or i["pid"]
        best[key] = max(best.get(key, 0.0), i["w"])
    rest = 1.0
    for w in best.values():
        rest *= 1 - w
    return 1 - rest


def subclaim_verdict(items, rules):
    """items: one sub-claim's evidence with rel, w, tier, pid, domain, date.
    Returns (label, confidence, cited pids, support mass S, refute mass R)."""
    sup = [i for i in items if i["rel"] == "supports"]
    ref = [i for i in items if i["rel"] == "refutes"]
    S, R = side_mass(sup), side_mass(ref)
    # tiebreak (S2 v2): no reliability floor; tiers only weight passages and break conflicts below
    reliable = lambda xs: not rules["reliability"] or rules["tiebreak"] or any(i["tier"] <= HIGH_TIER for i in xs)
    sup_ok = bool(sup) and S >= rules["theta"] and reliable(sup)
    ref_ok = bool(ref) and R >= rules["theta"] and reliable(ref)
    if sup_ok and ref_ok and rules["recency"]:
        side = _newer_side(sup, ref)
        if side == "supports":
            ref_ok, R = False, 0.0
        elif side == "refutes":
            sup_ok, S = False, 0.0
    if sup_ok and ref_ok and rules["tiebreak"] and rules["reliability"]:
        best_sup, best_ref = min(i["tier"] for i in sup), min(i["tier"] for i in ref)
        if best_sup < best_ref:
            ref_ok, R = False, 0.0
        elif best_ref < best_sup:
            sup_ok, S = False, 0.0
    cite = lambda xs: [i["pid"] for i in sorted(xs, key=lambda i: -i["w"])]
    if sup_ok and ref_ok:
        return "Conflicting", min(S, R), cite(sup + ref), S, R
    if sup_ok and S - R > 0 and S - R >= rules["threshold"]:
        return "Supported", S - R, cite(sup), S, R
    if ref_ok and R - S > 0 and R - S >= rules["threshold"]:
        return "Refuted", R - S, cite(ref), S, R
    if rules["nee_conf"] and not sup and not ref:  # nothing applies: trust the judge, not 1 - max(0, 0) = 1.0
        return "NEE", (sum(i["confidence"] for i in items) / len(items)) if items else 0.5, [], S, R
    return "NEE", 1 - max(S, R), [], S, R


def combine(per):
    """per: {sc_id: (label, conf, cited, S, R)} -> claim (label, conf, cited). Any refuted part refutes the claim;
    all parts must be supported for Supported; otherwise (partial support) NEE."""
    if not per:
        return "NEE", 0.0, []
    vals = list(per.values())
    for target in ("Refuted", "Conflicting"):
        hits = [v for v in vals if v[0] == target]
        if hits:
            return target, max(h[1] for h in hits), sorted({p for h in hits for p in h[2]})
    if all(v[0] == "Supported" for v in vals):
        return "Supported", min(v[1] for v in vals), sorted({p for v in vals for p in v[2]})
    return "NEE", min(v[1] for v in vals if v[0] == "NEE"), []


def aggregate(subclaim_ids, evidence, rules):
    """evidence: dicts with sc, pid, domain, on_topic, applies, mismatch, stance, confidence, q_check, tier, date."""
    per = {}
    for sc in subclaim_ids:
        items = [{**e, "rel": relation(e, rules),
                  "w": e["confidence"] * (TIER_WEIGHT[e["tier"]] if rules["reliability"] else 1.0)}
                 for e in evidence if e["sc"] == sc]
        per[sc] = subclaim_verdict(items, rules)
    label, conf, cited = combine(per)
    return label, conf, cited, per


def decompose(view, cfg, rules, usage):
    """Typed sub-claims for one claim, and how they were obtained (gold / whole / llm / fallback + NLI scores)."""
    whole = [{"id": "SC1", "text": view["claim"], **dict.fromkeys(ATTRS, "")}]
    gold = (cfg.get("gold_subclaims") or {}).get(view["id"])
    if gold:
        return gold, {"mode": "gold"}
    if not rules["decomposition"]:
        return whole, {"mode": "whole"}
    out, u = chat_json(cfg["model"], CLAIM_SYSTEM, f"Claim: {view['claim']}\nClaim date: {view.get('claim_date') or 'unknown'}",
                       CLAIM_SCHEMA, cfg["effort"])
    usage.append(u)
    subs = out["subclaims"][:MAX_SUBCLAIMS]
    if not subs:
        return whole, {"mode": "fallback", "reason": "no sub-claims"}
    if not rules["decomp_check"]:
        return subs, {"mode": "llm"}
    texts = [s["text"] for s in subs]
    probs = nli_probs([(view["claim"], t) for t in texts] + [(" ".join(texts), view["claim"])])
    info = {"faithful": [round(p["entailment"], 3) for p in probs[:-1]], "complete": round(probs[-1]["entailment"], 3)}
    if min(info["faithful"]) < NLI_DECOMP or info["complete"] < NLI_DECOMP:
        return whole, {"mode": "fallback", "reason": "nli", **info}
    return subs, {"mode": "llm", **info}


def bundle_read(view, cfg, sc_line, outputs, usage):
    """One call over the whole bundle for a sub-claim no single passage settles -> one evidence item, or None."""
    user = (f"Claim: {view['claim']}\nClaim date: {view.get('claim_date') or 'unknown'}\nSub-claim: {sc_line}\n\n"
            f"Evidence:\n{format_passages(view['passages'])}")
    out, u = chat_json(cfg["model"], BUNDLE_SYSTEM, user, BUNDLE_SCHEMA, cfg["effort"])
    usage.append(u)
    cited = [c for c in out["cited"] if c in outputs]
    read = {"stance": out["stance"], "confidence": clamp(out["confidence"]), "cited": cited, "reason": out["reason"]}
    if out["stance"] == "neutral" or not cited:
        return read, None
    dates = [d for d in (p.get("date") for p in view["passages"] if p["pid"] in cited) if d]
    return read, {"pid": cited[0], "domain": "bundle", "on_topic": True, "applies": True,
                  "mismatch": "none", "mismatch_reason": "whole-bundle reading", "stance": out["stance"],
                  "confidence": read["confidence"], "tier": min(outputs[c]["tier"] for c in cited),
                  "date": max(dates) if dates else None, "q_check": "incomparable", "measured": {}}


def analyze(view, cfg, rules):
    """Both LLM stages, the symbolic checks, then bundle reads (S2 v2).
    Returns (subclaims, decomposition info, passage outputs, evidence, usage, bundle reads)."""
    usage = []
    subclaims, decomp = decompose(view, cfg, rules, usage)
    by_id = {s["id"]: s for s in subclaims}
    entities = [s[k] for s in subclaims for k in ("entity", "comparator") if s.get(k)]
    sc_lines = {s["id"]: f"{s['id']}: {s['text']} | " + " | ".join(f"{a}={s.get(a) or '-'}" for a in ATTRS) for s in subclaims}
    sc_block = "\n".join(sc_lines.values())
    outputs, evidence = {}, []
    for p in view["passages"]:
        user = PASSAGE_USER.format(claim=view["claim"], claim_date=view.get("claim_date") or "unknown", subclaims=sc_block,
                                   source=p.get("source") or "unknown", url=p.get("url") or "none",
                                   date=p.get("date") or "unknown", text=p["text"])
        pa, u = chat_json(cfg["model"], PASSAGE_SYSTEM, user, PASSAGE_SCHEMA, cfg["effort"])
        usage.append(u)
        tier, how = sources.tier(p.get("source"), entities, min(4, max(1, int(pa["source_tier"]))))
        outputs[p["pid"]] = {**pa, "tier": tier, "tier_how": how}
        for j in pa["judgments"]:
            s = by_id.get(j["subclaim_id"])
            if s is None:
                continue
            claimed, measured = s.get("quantity") or "", j["measured"].get("quantity") or ""
            evidence.append({**j, "sc": s["id"], "pid": p["pid"], "domain": p.get("source"), "tier": tier,
                             "date": p.get("date"), "confidence": clamp(j["confidence"]),
                             "q_check": quantity.compare(claimed, measured) if claimed and measured else "incomparable"})
    reads = []
    if rules["bundle_read"]:
        for s in subclaims:
            if any(relation(e, rules) in ("supports", "refutes") for e in evidence if e["sc"] == s["id"]):
                continue
            read, item = bundle_read(view, cfg, sc_lines[s["id"]], outputs, usage)
            reads.append({"sc": s["id"], **read})
            if item:
                evidence.append({**item, "subclaim_id": s["id"], "sc": s["id"]})
    return subclaims, decomp, outputs, evidence, usage, reads


def explain(subclaims, evidence, per, rules):
    lines = []
    for s in subclaims:
        label, conf, _, S, R = per[s["id"]]
        notes = [f"{e['pid']} {relation(e, rules)} (tier {e['tier']}"
                 + (f", numbers {e['q_check']}" if e["q_check"] != "incomparable" else "") + ")"
                 + (f" [{e['mismatch']}: {e['mismatch_reason']}]" if e["mismatch"] != "none" else "")
                 for e in evidence if e["sc"] == s["id"]]
        lines.append(f"{s['id']} \"{s['text']}\" -> {label} ({conf:.2f}; S={S:.2f} R={R:.2f}): " + "; ".join(notes))
    return "\n".join(lines)


def structured(view, cfg, rules):
    subclaims, decomp, outputs, evidence, usage, reads = analyze(view, cfg, rules)
    label, conf, cited, per = aggregate([s["id"] for s in subclaims], evidence, rules)
    rels = {p["pid"]: passage_relation([relation(e, rules) for e in evidence if e["pid"] == p["pid"]])
            for p in view["passages"]}
    slim = [{**{k: e[k] for k in ("sc", "pid", "tier", "q_check", "mismatch", "applies", "stance", "confidence")},
             "rel": relation(e, rules)} for e in evidence]
    return {
        "label": label,
        "confidence": conf,
        "cited": cited,
        "rationale": explain(subclaims, evidence, per, rules),
        "trace": {"subclaims": subclaims, "decomposition": decomp, "passages": outputs, "evidence": slim,
                  "per_subclaim": per, "passage_relations": rels, "rules": rules, "bundle_reads": reads},
        "usage": usage,
    }


def s1(view, cfg):
    return structured(view, cfg, dict(S1_RULES))


def s2m3(view, cfg):
    return structured(view, cfg, dict(S2M3_RULES))


def s2(view, cfg):
    rules = dict(S2_RULES)
    for key in ("threshold", "theta"):
        if cfg.get(key) is not None:
            rules[key] = cfg[key]
    for k in cfg.get("ablate", []):
        if k not in ABLATIONS:
            raise ValueError(f"unknown ablation {k!r}; choose from {sorted(ABLATIONS)}")
        rules.update(ABLATIONS[k])
    return structured(view, cfg, rules)
