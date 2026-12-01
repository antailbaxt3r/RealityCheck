"""Select science/technology claims from AVeriTeC and turn their QA evidence into passage bundles.

python -m rc.prep_averitec --raw data/raw --out-test data/averitec_candidates.jsonl --out-dev data/dev_averitec.jsonl
Downloads train.json + dev.json from github.com/MichSchli/AVeriTeC into --raw if missing.
A fresh, unseen sample: --exclude data/averitec_candidates.jsonl data/dev_averitec.jsonl --quota 8,8,8,8 --no-dev
"""
import argparse
import json
import random
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from rc.data import load_jsonl, save_jsonl, validate
from rc.llm import chat_json
from rc.perturb import distractors, renumber

URL = "https://raw.githubusercontent.com/MichSchli/AVeriTeC/main/data/{}.json"
LABEL_MAP = {"Supported": "Supported", "Refuted": "Refuted", "Not Enough Evidence": "NEE",
             "Conflicting Evidence/Cherrypicking": "Conflicting"}
KEYWORDS = re.compile(
    r"\b(vaccin\w*|covid\w*|coronavirus|virus\w*|stud(y|ies)|scientist\w*|research\w*|climate|5g|phones?|iphone|"
    r"batter(y|ies)|technolog\w*|ai|artificial intelligence|chips?|internet|software|apps?|nasa|cancer|drugs?|fda|"
    r"disease\w*|medic\w*|masks?|temperature|carbon|emissions?|electric|tesla|satellites?|computers?|robots?|"
    r"bacteria|dna|gene\w*|nutrition|diet|cells?|radiation|solar|nuclear|energy)\b", re.I)
TOPIC_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["reason", "topic"],
                "properties": {"reason": {"type": "string"},
                               "topic": {"type": "string", "enum": ["science_health", "technology", "other"]}}}
TOPIC_SYSTEM = """Classify the topic of a fact-checked claim.
science_health: scientific findings, medicine, disease, vaccines, nutrition, climate or environmental science.
technology: consumer technology, devices, software, internet, telecoms, AI, energy or transport technology.
other: politics, policy, economics, crime, celebrities, quotes - even if a science word appears in passing."""
TEST_QUOTA = {"Supported": 20, "Refuted": 20, "Conflicting": 15, "NEE": 15}
DEV_QUOTA = {"Supported": 8, "Refuted": 8, "Conflicting": 7, "NEE": 7}


def iso_date(d):
    try:
        return datetime.strptime(d, "%d-%m-%Y").date().isoformat()
    except (TypeError, ValueError):
        return None


def source_of(url):
    """Domain a passage came from; unwraps web.archive.org links; None for junk like 'Metadata'."""
    if not (url or "").startswith("http"):
        return None, None
    m = re.match(r"https?://web\.archive\.org/web/[^/]+/(.+)", url)
    host = urlparse(m.group(1) if m else url).netloc.lower().removeprefix("www.")
    return host or None, url


def to_record(i, row):
    passages = []
    for q in row["questions"]:
        for a in q["answers"]:
            if a.get("answer_type") == "Unanswerable" or not a.get("answer"):
                continue
            text = f"Q: {q['question']}\nA: {a['answer']}"
            if a.get("answer_type") == "Boolean" and a.get("boolean_explanation"):
                text += f" {a['boolean_explanation']}"
            source, url = source_of(a.get("source_url"))
            passages.append({"text": text, "source": source, "url": url, "date": None,
                             "tier": None, "relation": None, "decisive": None})
    return renumber({"id": f"av-{i:04d}", "origin": "averitec", "claim": row["claim"],
                     "claim_date": iso_date(row.get("claim_date")), "label": LABEL_MAP[row["label"]],
                     "edge_cases": [], "passages": passages[:5],
                     "meta": {"averitec_label": row["label"], "justification": row.get("justification")}})


def sample(records, quota, rng, taken):
    out = []
    for label, k in quota.items():
        pool = [r for r in records if r["label"] == label and r["id"] not in taken]
        rng.shuffle(pool)
        out += pool[:k]
        taken.update(r["id"] for r in pool[:k])
        if len(pool) < k:
            print(f"warning: only {len(pool)} {label} claims available (wanted {k})")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--out-test", default="data/averitec_candidates.jsonl")
    ap.add_argument("--out-dev", default="data/dev_averitec.jsonl")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--exclude", nargs="*", default=[], help="JSONL files whose claim ids are never sampled")
    ap.add_argument("--quota", help="test quota S,R,C,N (default 20,20,15,15, the Milestone 3 split)")
    ap.add_argument("--no-dev", action="store_true", help="write only --out-test")
    a = ap.parse_args(argv)
    quota = dict(zip(TEST_QUOTA, map(int, a.quota.split(",")))) if a.quota else TEST_QUOTA

    raw = Path(a.raw)
    raw.mkdir(parents=True, exist_ok=True)
    rows = []
    for split in ("train", "dev"):
        f = raw / f"{split}.json"
        if not f.exists():
            urllib.request.urlretrieve(URL.format(split), f)
        rows += json.loads(f.read_text())
    records = [to_record(i, r) for i, r in enumerate(rows) if KEYWORDS.search(r["claim"])]
    records = [r for r in records if len(r["passages"]) >= 2]
    print(f"{len(records)} keyword-matched claims with >= 2 answered QA passages")

    classify = lambda r: chat_json(a.model, TOPIC_SYSTEM, f"Claim: {r['claim']}", TOPIC_SCHEMA, "low")[0]["topic"]
    with ThreadPoolExecutor(8) as ex:
        topics = list(ex.map(classify, records))
    kept = []
    for r, topic in zip(records, topics):
        if topic != "other":
            r["meta"]["topic"] = topic
            kept.append(r)
    print(f"{len(kept)} classified science/technology")

    rng = random.Random(a.seed)
    taken = {c["id"] for f in a.exclude for c in load_jsonl(f)}
    print(f"excluding {len(taken)} claim ids already used")
    test = sample(kept, quota, rng, taken)
    dev = [] if a.no_dev else sample(kept, DEV_QUOTA, rng, taken)
    for split in (test, dev):
        for c in split:
            if len(c["passages"]) < 3:  # pad to 3 with topically related distractors from other AVeriTeC claims
                c["passages"] += distractors(c, kept, 3 - len(c["passages"]))
                renumber(c)
            validate(c, gold=False)
    save_jsonl(test, a.out_test)
    if not a.no_dev:
        save_jsonl(dev, a.out_dev)
    counts = {k: sum(c["label"] == k for c in test) for k in quota}
    print(f"test candidates: {len(test)} {counts} -> {a.out_test}; dev: {len(dev)}" + ("" if a.no_dev else f" -> {a.out_dev}"))


if __name__ == "__main__":
    main()
