"""Find evidence passages for a claim on the web (demo only; the evaluation always uses fixed evidence).

passages = retrieve("The iPhone 16 Pro Max lasts longer than the Galaxy S24 Ultra.")

One Claude call with the server-side web search tool. Passages are built ONLY from the citations Claude attaches
to its answer: each citation's cited_text is a verbatim snippet of a page it searched, so no evidence text is
written by the model. One passage per URL, with the page's domain as the source and its page age as the date.
"""
import re
from datetime import date, datetime, timedelta
from urllib.parse import urlparse

MODEL = "claude-opus-5-5"
MAX_PASSAGES = 6

SYSTEM = """You gather evidence for a fact-checker. Search the web for the claim, then write a short neutral report of
what the sources say, citing them. Look for evidence on BOTH sides: sources that confirm the claim, sources that
contradict it, and sources that measured something close but different (another model, condition, period or
quantity). Prefer independent test labs, peer-reviewed studies, government and scientific agencies, and reputable
news outlets; a maker's own page counts only as the maker's claim. Do not decide whether the claim is true."""


AGO = {"day": 1, "week": 7, "month": 30, "year": 365}


def _date(page_age, today=None):
    """'785 days ago' -> ISO date; 'April 30, 2025' -> '2025-04-30'; anything else with a year -> 'YYYY'; else None."""
    s = (page_age or "").strip()
    m = re.fullmatch(r"(\d+) (day|week|month|year)s? ago", s)
    if m:
        return ((today or date.today()) - timedelta(days=int(m.group(1)) * AGO[m.group(2)])).isoformat()
    for fmt in ("%B %d, %Y", "%b %d, %Y", "%Y-%m-%d", "%d %B %Y"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    m = re.search(r"\b(19|20)\d{2}\b", s)
    return m.group(0) if m else None


def passages_from_content(blocks, limit=MAX_PASSAGES):
    """Response content blocks -> [{pid, text, source, url, date}], one per cited URL, in citation order."""
    ages = {}
    for b in blocks:
        if b.type == "web_search_tool_result" and isinstance(b.content, list):  # an error result is an object
            for r in b.content:  # a URL can come back twice, the second time without its age
                ages[r.url] = ages.get(r.url) or getattr(r, "page_age", None)
    snippets = {}
    for b in blocks:
        for c in (getattr(b, "citations", None) or []) if b.type == "text" else []:
            if getattr(c, "type", "") == "web_search_result_location" and c.cited_text:
                quotes = snippets.setdefault(c.url, [])
                if c.cited_text.strip() not in quotes:
                    quotes.append(c.cited_text.strip())
    out = []
    for url, quotes in list(snippets.items())[:limit]:
        host = urlparse(url).netloc.lower().removeprefix("www.")
        out.append({"pid": f"P{len(out) + 1}", "text": " ... ".join(quotes), "source": host, "url": url,
                    "date": _date(ages.get(url))})
    return out


def retrieve(claim, max_searches=5, client=None):
    """Returns (passages, report_text). Raises on a refusal."""
    import anthropic

    client = client or anthropic.Anthropic(max_retries=3)
    messages = [{"role": "user", "content": f"Claim: {claim}"}]
    content = []
    for _ in range(4):  # a long search turn can pause; resend it and the server continues
        resp = client.messages.create(
            model=MODEL, max_tokens=16000, system=SYSTEM, messages=messages,
            # the basic search tool on purpose: with web_search_20260209 the searches run inside code execution and the
            # answer comes back without citations, so there would be no verbatim snippets to build passages from
            tools=[{"type": "web_search_20250305", "name": "web_search", "max_uses": max_searches}],
            output_config={"effort": "medium"},
        )
        content += resp.content
        if resp.stop_reason != "pause_turn":
            break
        messages = messages + [{"role": "assistant", "content": resp.content}]
    if resp.stop_reason == "refusal":
        raise RuntimeError(f"the model declined to search for this claim: {resp.stop_details}")
    report = "".join(b.text for b in content if b.type == "text")
    return passages_from_content(content), report
