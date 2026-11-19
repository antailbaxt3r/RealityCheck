"""Deterministic quantity parsing and comparison: the LLM only extracts quantity phrases, this code compares them.

parse("twice as long")    -> {"kind": "ratio", "value": 2.0, "hedge": "exact", "unit": ""}
parse("up to 40% faster") -> {"kind": "ratio", "value": 1.4, "hedge": "up_to", "unit": ""}
parse("13.1 hours")       -> {"kind": "value", "value": 13.1, "hedge": "exact", "unit": "h"}
compare(claimed, measured) -> "match" | "contradicts" | "hedge_mismatch" | "incomparable"
"""
import re

TOL = 0.10  # relative tolerance (annotation guidelines Step 3); doubled when the claim says "about"
NUM = r"(\d+(?:[.,]\d+)*)"
WORD_RATIOS = {"twice": 2.0, "double": 2.0, "doubles": 2.0, "doubled": 2.0, "two times": 2.0, "triple": 3.0,
               "tripled": 3.0, "three times": 3.0, "four times": 4.0, "half": 0.5, "halved": 0.5}
HEDGES = [("up_to", r"\b(up to|as much as|as high as|as many as|a maximum of|max(imum)?)\b"),
          ("at_least", r"\b(at least|no less than|in excess of|more than(?=\s*\d)|over(?=\s*\d))"),
          ("about", r"(\b(about|around|roughly|approximately|nearly|almost|close to)\b|~)")]
UP = r"\b(longer|more|faster|higher|greater|larger|bigger|better|increase[sd]?|improve[sd]?|boost(s|ed)?)\b"
DOWN = r"\b(shorter|less|fewer|slower|lower|smaller|worse|decrease[sd]?|reduce[sd]?|drop(s|ped)?)\b"
UNITS = {"hours": "h", "hour": "h", "hrs": "h", "hr": "h", "minutes": "min", "minute": "min", "mins": "min",
         "seconds": "s", "second": "s", "sec": "s", "days": "day"}


def _num(s):
    return float(s.replace(",", ""))


def parse(text):
    """Quantity phrase -> {kind: ratio|value, value, hedge: exact|up_to|at_least|about, unit}, or None."""
    t = (text or "").lower().strip()
    if not t:
        return None
    hedge = next((h for h, rx in HEDGES if re.search(rx, t)), "exact")
    q = lambda kind, value, unit="": {"kind": kind, "value": value, "hedge": hedge, "unit": unit}
    m = re.search(NUM + r"\s*(?:x|×|times|-?fold)(?![a-z])", t)
    if m:
        return q("ratio", _num(m.group(1)))
    for word, ratio in WORD_RATIOS.items():
        if re.search(rf"\b{word}\b", t):
            return q("ratio", ratio)
    m = re.search(NUM + r"\s*(?:%|percent|per cent)", t)
    if m:
        p = _num(m.group(1)) / 100
        if re.search(UP, t):
            return q("ratio", 1 + p)
        if re.search(DOWN, t):
            return q("ratio", 1 - p)
        return q("value", p * 100, "%")
    m = re.search(NUM + r"\s*([a-zµ°]+)?", t)
    if m:
        unit = m.group(2) or ""
        return q("value", _num(m.group(1)), UNITS.get(unit, unit))
    return None


def _close(c, m, tol):
    shift = 1.0 if c["kind"] == "ratio" else 0.0  # ratios are compared on the change: 2x vs 1.9x is +100% vs +90%
    a, b = c["value"] - shift, m["value"] - shift
    return "match" if abs(a - b) <= tol * max(abs(a), 0.05) else "contradicts"


def compare(claimed, measured, tol=TOL):
    c, m = parse(claimed), parse(measured)
    if not c or not m or c["kind"] != m["kind"] or c["unit"] != m["unit"]:
        return "incomparable"
    if c["hedge"] == "up_to":  # a claimed maximum is only checked against a measured maximum
        return _close(c, m, tol) if m["hedge"] == "up_to" else "incomparable"
    if m["hedge"] == "up_to":  # a best case ("up to 2x") never verifies a typical claim
        return "hedge_mismatch"
    if c["hedge"] == "at_least":
        return "match" if m["value"] >= c["value"] * (1 - tol) else "contradicts"
    return _close(c, m, 2 * tol if c["hedge"] == "about" else tol)
