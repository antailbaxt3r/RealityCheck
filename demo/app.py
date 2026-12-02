"""RealityCheck demo: type a claim (or upload a screenshot); evidence is found on the web; S2 gives the verdict.

Local:  python3.12 -m venv .venv && .venv/bin/pip install -r demo/requirements.txt
        export ANTHROPIC_API_KEY=...   then   .venv/bin/streamlit run demo/app.py
Optional: paste your own evidence instead of searching the web.
"""
import base64
import importlib.util
import os
import sys
from pathlib import Path

import streamlit as st

# demo calls are cached outside the repo, so they never mix into the committed experiment cache
os.environ.setdefault("RC_CACHE", str(Path.home() / ".cache" / "realitycheck-demo"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rc.retrieve import retrieve  # noqa: E402
from rc.structured import S2_RULES, structured  # noqa: E402

MODEL = "claude-opus-5-5"
# The demo turns on the whole-bundle read (off in the frozen, evaluated S2): web evidence for a comparison usually
# comes split across pages (one height per page), and only reading the passages together can settle it.
RULES = dict(S2_RULES, bundle_read=True)
# Without torch (a light local install) skip the DeBERTa check of the claim split; on test-v2 it changed no label.
HAS_TORCH = importlib.util.find_spec("torch") is not None
RULES["decomp_check"] = HAS_TORCH
COLOR = {"Supported": "green", "Refuted": "red", "Conflicting": "orange", "NEE": "gray"}
NAME = {"Supported": "Supported", "Refuted": "Refuted", "Conflicting": "Conflicting evidence", "NEE": "Not enough evidence"}


@st.cache_data(show_spinner=False)
def read_screenshot(data, media_type):
    import anthropic

    resp = anthropic.Anthropic().messages.create(
        model=MODEL,
        max_tokens=4000,
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": base64.b64encode(data).decode()}},
            {"type": "text", "text": "State the main factual claim made in this screenshot as one plain sentence. Output only that sentence."},
        ]}],
    )
    return next(b.text for b in resp.content if b.type == "text").strip()


@st.cache_data(show_spinner=False, ttl=3600)
def find_evidence(claim):
    return retrieve(claim)


def parse_passages(raw):
    """Blocks separated by blank lines; first line of a block is 'source | url | date', the rest is the passage."""
    out = []
    for i, block in enumerate(b for b in raw.strip().split("\n\n") if b.strip()):
        head, _, text = block.strip().partition("\n")
        source, url, date = ([x.strip() for x in head.split("|")] + ["", "", ""])[:3]
        out.append({"pid": f"P{i + 1}", "text": text.strip(), "source": source or None, "url": url or None, "date": date or None})
    return out


st.set_page_config(page_title="RealityCheck", page_icon="🔎")
st.title("RealityCheck")
st.caption("Type a claim or upload a screenshot. RealityCheck searches the web for evidence on both sides, "
           "then checks what the evidence actually says.")

shot = st.file_uploader("Screenshot of a post (optional)", type=["png", "jpg", "jpeg"])
if shot:
    with st.spinner("Reading the screenshot..."):
        default = read_screenshot(shot.getvalue(), shot.type)
else:
    default = ""
claim = st.text_input("Claim", value=default, placeholder="e.g. The iPhone 16 Pro Max lasts longer than the Galaxy S24 Ultra.")
with st.expander("Use my own evidence instead of a web search"):
    raw = st.text_area("One block per passage: first line 'source | url | date', then the text; blank line between blocks",
                       height=200)

if st.button("Check claim", type="primary"):
    if not claim.strip():
        st.warning("Type a claim or upload a screenshot first.")
        st.stop()
    report = ""
    if raw.strip():
        passages = parse_passages(raw)
    else:
        with st.spinner("Searching the web for evidence (about 30 to 60 seconds)..."):
            try:
                passages, report = find_evidence(claim.strip())
            except Exception as e:
                st.error(f"Search failed: {e}")
                st.stop()
    if not passages:
        st.warning("No citable evidence was found for this claim, so RealityCheck cannot judge it (Not enough evidence).")
        st.stop()
    with st.spinner(f"Checking {len(passages)} passages..."):
        out = structured({"id": "demo", "claim": claim.strip(), "claim_date": None, "passages": passages},
                         {"model": MODEL, "effort": "medium"}, dict(RULES))

    label, reads = out["label"], out["trace"].get("bundle_reads") or []
    cited = sorted(set(out["cited"]) | {pid for r in reads if r.get("stance") != "neutral" for pid in r.get("cited", [])},
                   key=lambda p: int(p[1:]))
    st.markdown(f"## :{COLOR[label]}[{NAME[label]}]")
    st.write(f"Confidence {out['confidence']:.2f}. Passages relied on: {', '.join(cited) or 'none'}.")
    for r in reads:
        if r.get("stance") != "neutral":
            st.info(f"**Read together** ({', '.join(r.get('cited', []))}, {r['stance']}): {r.get('reason', '')}")
    with st.expander("How it decided"):
        st.code(out["rationale"], language=None)

    st.subheader("Evidence")
    rel, tiers = out["trace"]["passage_relations"], out["trace"]["passages"]
    for p in passages:
        t = tiers[p["pid"]]["tier"]
        head = f"**{p['pid']}** · {p['source'] or 'unknown source'} · tier {t}" + (f" · {p['date']}" if p.get("date") else "")
        st.markdown(f"{head} · **{rel.get(p['pid'], '?')}**" + (f"  \n[{p['url']}]({p['url']})" if p.get("url") else ""))
        st.markdown(f"> {p['text']}")
    if report:
        with st.expander("Search summary written while gathering evidence (not used for the verdict)"):
            st.write(report)
    st.caption("Tiers: 1 test lab, journal or agency; 2 reputable news or fact-checker; 3 the maker or an interested "
               "party; 4 forum, social media or unknown. Each passage is judged on its own; when none settles the claim, "
               "the passages are also read together. Web results change over time; this demo is not part of the evaluation.")
