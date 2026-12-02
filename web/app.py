"""RealityCheck web app: type a claim (or upload a screenshot); evidence is found on the web; S2 gives the verdict.

Local:  python3.12 -m venv .venv && .venv/bin/pip install -r web/requirements.txt
        export ANTHROPIC_API_KEY=...   then   .venv/bin/uvicorn web.app:app --port 8501
        open http://localhost:8501

POST /api/check {claim, evidence?}  -> {id}            (evidence: optional pasted passages, see parse_passages)
GET  /api/check/{id}                -> {status: searching|checking|done|error, elapsed, result?, error?}
POST /api/screenshot {image: data URL} -> {claim}
"""
import base64
import hashlib
import importlib.util
import os
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

# demo calls are cached outside the repo, so they never mix into the committed experiment cache
os.environ.setdefault("RC_CACHE", str(Path.home() / ".cache" / "realitycheck-demo"))

from rc.retrieve import retrieve  # noqa: E402
from rc.structured import S2_RULES, structured  # noqa: E402

MODEL = "claude-opus-5-5"
# The whole-bundle read is on here (off in the frozen, evaluated S2): web evidence for a comparison usually comes
# split across pages (one height per page), and only reading the passages together can settle it.
RULES = dict(S2_RULES, bundle_read=True)
# Without torch (a light local install) skip the DeBERTa check of the claim split; on test-v2 it changed no label.
RULES["decomp_check"] = importlib.util.find_spec("torch") is not None
TIER_LABEL = {1: "Lab, journal or agency", 2: "News or fact-checker", 3: "Maker or interested party",
              4: "Forum, social or unknown"}

app = FastAPI(title="RealityCheck")
pool = ThreadPoolExecutor(4)
jobs, lock = {}, threading.Lock()  # ponytail: in-memory jobs, lost on restart; fine for a single-user demo


class CheckIn(BaseModel):
    claim: str
    evidence: str = ""


class ShotIn(BaseModel):
    image: str  # data URL


def key(claim, evidence=""):
    """Claims that differ only in case and spacing share one job."""
    norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()
    return hashlib.sha256(f"{norm(claim)}\n{norm(evidence)}".encode()).hexdigest()[:16]


def parse_passages(raw):
    """Blocks separated by blank lines; first line of a block is 'source | url | date', the rest is the passage."""
    out = []
    for block in (b for b in raw.strip().split("\n\n") if b.strip()):
        head, _, text = block.strip().partition("\n")
        source, url, date = ([x.strip() for x in head.split("|")] + ["", "", ""])[:3]
        out.append({"pid": f"P{len(out) + 1}", "text": text.strip(), "source": source or None, "url": url or None,
                    "date": date or None})
    return out


def shape(claim, passages, out, report):
    """S2 output -> what the page shows: verdict, plain-language parts, evidence cards (used ones first)."""
    t = out["trace"]
    reads = [r for r in t.get("bundle_reads") or [] if r.get("stance") != "neutral"]
    used = set(out["cited"]) | {pid for r in reads for pid in r.get("cited", [])}
    notes = {}
    for pid, o in t["passages"].items():
        reasons = [j["mismatch_reason"] for j in o.get("judgments", []) if j.get("mismatch") != "none" and j.get("mismatch_reason")]
        notes[pid] = reasons[0] if reasons else ""
    together = {pid: r["stance"] for r in reads for pid in r.get("cited", [])}
    cards = []
    for p in passages:
        tier, rel = t["passages"][p["pid"]]["tier"], t["passage_relations"].get(p["pid"])
        joint = rel not in ("supports", "refutes") and p["pid"] in together  # counts only when read with the others
        cards.append({**p, "tier": tier, "tier_label": TIER_LABEL.get(tier, ""), "relation": together[p["pid"]] if joint else rel,
                      "together": joint, "used": p["pid"] in used, "note": notes.get(p["pid"], "")})
    cards.sort(key=lambda c: not c["used"])
    sc_reads = lambda sc: [pid for r in reads if r.get("sc") == sc for pid in r.get("cited", [])]
    parts = [{"text": s["text"], "label": t["per_subclaim"][s["id"]][0],
              "cited": list(dict.fromkeys(t["per_subclaim"][s["id"]][2] + sc_reads(s["id"])))} for s in t["subclaims"]]
    return {"claim": claim, "label": out["label"], "confidence": out["confidence"], "summary": " ".join(r["reason"] for r in reads),
            "parts": parts, "passages": cards, "report": report, "rationale": out["rationale"]}


def run_check(job_id, claim, evidence):
    def stage(s):
        with lock:
            jobs[job_id]["status"] = s
    try:
        report = ""
        if evidence.strip():
            passages = parse_passages(evidence)
        else:
            passages, report = retrieve(claim)
        if not passages:
            raise RuntimeError("No citable evidence was found for this claim.")
        stage("checking")
        out = structured({"id": "web", "claim": claim, "claim_date": None, "passages": passages},
                         {"model": MODEL, "effort": "medium"}, dict(RULES))
        result = shape(claim, passages, out, report)
        with lock:
            jobs[job_id].update(status="done", result=result)
    except Exception as e:  # shown to the user; the job can be retried
        with lock:
            jobs[job_id].update(status="error", error=str(e))


@app.post("/api/check")
def check(body: CheckIn):
    claim = body.claim.strip()
    if not claim:
        raise HTTPException(400, "Type a claim first.")
    job_id = key(claim, body.evidence)
    with lock:
        job = jobs.get(job_id)
        if job and job["status"] != "error":  # running or done: reuse it
            return {"id": job_id}
        jobs[job_id] = {"status": "checking" if body.evidence.strip() else "searching", "started": time.time()}
    pool.submit(run_check, job_id, claim, body.evidence)
    return {"id": job_id}


@app.get("/api/check/{job_id}")
def status(job_id: str):
    with lock:
        job = jobs.get(job_id)
        if not job:
            raise HTTPException(404, "Unknown check.")
        return {k: v for k, v in job.items() if k != "started"} | {"elapsed": round(time.time() - job["started"])}


@app.post("/api/screenshot")
def screenshot(body: ShotIn):
    import anthropic

    m = re.match(r"data:(image/(?:png|jpeg|webp|gif));base64,(.+)", body.image, re.S)
    if not m:
        raise HTTPException(400, "Upload a PNG, JPG, WebP or GIF image.")
    base64.b64decode(m.group(2), validate=True)
    resp = anthropic.Anthropic().messages.create(
        model=MODEL, max_tokens=4000,
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": m.group(1), "data": m.group(2)}},
            {"type": "text", "text": "State the main factual claim made in this screenshot as one plain sentence. Output only that sentence."},
        ]}],
    )
    return {"claim": next((b.text for b in resp.content if b.type == "text"), "").strip()}


@app.get("/")
def index():
    return FileResponse(Path(__file__).with_name("index.html"))
