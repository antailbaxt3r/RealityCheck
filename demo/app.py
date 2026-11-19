"""Thin demo layer: paste (or screenshot) a claim, paste evidence, get the S2 verdict.

pip install streamlit && streamlit run demo/app.py
"""
import base64
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rc.structured import s2  # noqa: E402

MODEL = "claude-opus-5-5"


@st.cache_data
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


def parse_passages(raw):
    """Blocks separated by blank lines; first line of a block is 'source | url | date', the rest is the passage."""
    out = []
    for i, block in enumerate(b for b in raw.strip().split("\n\n") if b.strip()):
        head, _, text = block.strip().partition("\n")
        source, url, date = ([x.strip() for x in head.split("|")] + ["", "", ""])[:3]
        out.append({"pid": f"P{i + 1}", "text": text.strip(), "source": source or None, "url": url or None, "date": date or None})
    return out


st.title("RealityCheck")
shot = st.file_uploader("Screenshot of a post (optional)", type=["png", "jpg", "jpeg"])
claim = st.text_input("Claim", value=read_screenshot(shot.getvalue(), shot.type) if shot else "")
raw = st.text_area("Evidence: one block per passage; first line 'source | url | date', then the text; blank line between blocks",
                   height=300)
if st.button("Check") and claim and raw.strip():
    with st.spinner("Checking the evidence..."):
        out = s2({"id": "demo", "claim": claim, "claim_date": None, "passages": parse_passages(raw)},
                 {"model": MODEL, "effort": "medium"})
    st.header(f"{out['label']} (confidence {out['confidence']:.2f})")
    st.write("Passages relied on:", ", ".join(out["cited"]) or "none")
    st.code(out["rationale"])
    st.table([{"passage": pid, "relation": rel, "source tier": out["trace"]["passages"][pid]["source_tier"]}
              for pid, rel in out["trace"]["passage_relations"].items()])
