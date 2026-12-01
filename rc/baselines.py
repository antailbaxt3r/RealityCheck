"""Baselines. B0: claim only. B1: one prompt over all evidence. B2: DeBERTa NLI per passage + fixed rules.

Every strategy has the signature fn(view, cfg) -> dict(label, confidence, cited, rationale, trace, usage).
"""
import threading

from rc.data import LABELS
from rc.llm import chat_json

NLI_MODEL = "MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli"
NLI_TAU = 0.5  # fixed rule threshold; tuned once on dev in plan Task 15, then frozen

VERDICT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["rationale", "label", "confidence", "cited"],
    "properties": {
        "rationale": {"type": "string"},
        "label": {"type": "string", "enum": LABELS},
        "confidence": {"type": "number"},
        "cited": {"type": "array", "items": {"type": "string"}},
    },
}

LABEL_DEFS = """Labels:
- Supported: the evidence directly verifies the claim as stated (same entity/version, test condition, quantity and time period).
- Refuted: the evidence directly contradicts the claim as stated.
- Conflicting: reliable evidence that applies to the claim points both ways, and neither side clearly supersedes the other.
- NEE (Not Enough Evidence): evidence is missing, off-target (different product version, test condition, quantity or period), or comes only from unreliable or interested sources (manufacturer, forum, social media).
Evidence can refute without restating the claim (the correct figure for the same thing, a reliable statement that the effect does not exist). A source saying a figure cannot be confirmed, or that something is still being studied, is not a refutation: without contrary evidence, that is NEE.
confidence: your probability (0 to 1) that the label is correct."""

B0_SYSTEM = f"""You assess factual claims about science and consumer technology.
{LABEL_DEFS}
No evidence is provided: answer from your own knowledge. Return cited as an empty list.
Write the rationale (2-3 sentences) before choosing the label."""

B1_SYSTEM = f"""You verify a claim using ONLY the evidence passages provided. Do not use outside knowledge.
{LABEL_DEFS}
cited: the pids (like "P2") of the passages the label rests on; empty for NEE.
Write the rationale (2-4 sentences, naming pids) before choosing the label."""


def clamp(x):
    return min(1.0, max(0.0, float(x)))


def format_passages(passages):
    return "\n\n".join(
        f"[{p['pid']}] source: {p.get('source') or 'unknown'} | url: {p.get('url') or 'none'} | date: {p.get('date') or 'unknown'}\n{p['text']}"
        for p in passages
    )


def _verdict(out, view, usage):
    pids = {p["pid"] for p in view["passages"]}
    return {
        "label": out["label"],
        "confidence": clamp(out["confidence"]),
        "cited": [c for c in out["cited"] if c in pids],
        "rationale": out["rationale"],
        "trace": {},
        "usage": [usage],
    }


def b0(view, cfg):
    out, usage = chat_json(cfg["model"], B0_SYSTEM, f"Claim: {view['claim']}", VERDICT_SCHEMA, cfg["effort"])
    return _verdict({**out, "cited": []}, view, usage)


def b1(view, cfg):
    user = f"Claim: {view['claim']}\nClaim date: {view.get('claim_date') or 'unknown'}\n\nEvidence:\n{format_passages(view['passages'])}"
    out, usage = chat_json(cfg["model"], B1_SYSTEM, user, VERDICT_SCHEMA, cfg["effort"])
    return _verdict(out, view, usage)


_nli, _nli_lock = {}, threading.Lock()


def nli_probs(pairs, model_name=NLI_MODEL):
    """pairs: [(premise, hypothesis)] -> [{"entailment": p, "neutral": p, "contradiction": p}]. Needs torch (Colab).
    Also used by S1/S2 to validate decompositions, from several threads: one model instance, one batch at a time."""
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    with _nli_lock:
        if model_name not in _nli:
            tok = AutoTokenizer.from_pretrained(model_name)
            mdl = AutoModelForSequenceClassification.from_pretrained(model_name).eval()
            mdl.to("cuda" if torch.cuda.is_available() else "cpu")
            _nli[model_name] = (tok, mdl)
        tok, mdl = _nli[model_name]
        enc = tok([p for p, _ in pairs], [h for _, h in pairs], truncation="only_first", max_length=512,
                  padding=True, return_tensors="pt").to(mdl.device)
        with torch.no_grad():
            probs = mdl(**enc).logits.softmax(-1).cpu().tolist()
    names = [mdl.config.id2label[i].lower() for i in range(len(probs[0]))]
    return [dict(zip(names, row)) for row in probs]


def nli_verdict(pids, probs, tau=NLI_TAU):
    """Fixed rules: any passage entails & any contradicts -> Conflicting; else the side that fires; else NEE."""
    ent = [(p["entailment"], pid) for pid, p in zip(pids, probs)]
    con = [(p["contradiction"], pid) for pid, p in zip(pids, probs)]
    e, c = max(ent)[0], max(con)[0]
    sup = [pid for v, pid in ent if v >= tau]
    ref = [pid for v, pid in con if v >= tau]
    if sup and ref:
        return "Conflicting", min(e, c), sup + ref
    if sup:
        return "Supported", e, sup
    if ref:
        return "Refuted", c, ref
    return "NEE", 1 - max(e, c), []


def b2(view, cfg):
    pids = [p["pid"] for p in view["passages"]]
    probs = nli_probs([(p["text"], view["claim"]) for p in view["passages"]], cfg.get("nli_model", NLI_MODEL))
    label, conf, cited = nli_verdict(pids, probs, cfg.get("nli_tau") or NLI_TAU)
    return {
        "label": label,
        "confidence": conf,
        "cited": cited,
        "rationale": "; ".join(f"{pid}: E={p['entailment']:.2f} C={p['contradiction']:.2f}" for pid, p in zip(pids, probs)),
        "trace": {"nli": dict(zip(pids, probs))},
        "usage": [],
    }
