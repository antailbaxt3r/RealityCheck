"""Source reliability tiers. A curated registry decides for known sites, a conflict-of-interest rule catches makers
reporting on their own products, and the LLM's guess is only the fallback for unknown sites.

tier(domain, entities, llm_tier) -> (tier, how), how in {"registry", "interested", "llm"}
"""
TIER1 = ["who.int", "cdc.gov", "fda.gov", "nih.gov", "ncbi.nlm.nih.gov", "ema.europa.eu", "nasa.gov", "noaa.gov",
         "ipcc.ch", "nature.com", "science.org", "thelancet.com", "nejm.org", "bmj.com", "jamanetwork.com",
         "cochranelibrary.com", "sciencedirect.com", "springer.com", "wiley.com", "plos.org", "cell.com",
         "notebookcheck.net", "gsmarena.com", "consumerreports.org", "rtings.com", "anandtech.com", "dxomark.com",
         "laptopmag.com"]
TIER2 = ["reuters.com", "apnews.com", "afp.com", "bbc.com", "bbc.co.uk", "nytimes.com", "washingtonpost.com",
         "theguardian.com", "npr.org", "theverge.com", "arstechnica.com", "wired.com", "cnet.com", "engadget.com",
         "tomshardware.com", "techcrunch.com", "politifact.com", "factcheck.org", "snopes.com", "fullfact.org",
         "healthfeedback.org", "sciencefeedback.co", "statnews.com", "scientificamerican.com", "newscientist.com",
         "arxiv.org", "medrxiv.org", "biorxiv.org",
         "macrumors.com", "9to5mac.com", "imore.com", "cultofmac.com", "idropnews.com", "bgr.com", "droid-life.com",
         "beebom.com"]
# press-release wires, plus makers whose product names omit the company (an "iPhone" claim never says "apple")
TIER3 = ["prnewswire.com", "businesswire.com", "globenewswire.com", "apple.com"]
TIER4 = ["reddit.com", "x.com", "twitter.com", "facebook.com", "instagram.com", "tiktok.com", "youtube.com",
         "medium.com", "quora.com", "substack.com", "blogspot.com", "wordpress.com"]
REGISTRY = {d: t for t, ds in ((1, TIER1), (2, TIER2), (3, TIER3), (4, TIER4)) for d in ds}
SUFFIX = [(".gov", 1), (".gov.uk", 1), (".europa.eu", 1), (".edu", 2), (".ac.uk", 2)]


def lookup(domain):
    """Registry tier of a domain or any parent domain (pubmed.ncbi.nlm.nih.gov -> ncbi.nlm.nih.gov), else by suffix."""
    d = (domain or "").lower().strip(".")
    parts = d.split(".")
    for i in range(len(parts) - 1):
        hit = REGISTRY.get(".".join(parts[i:]))
        if hit:
            return hit
    return next((t for suffix, t in SUFFIX if d.endswith(suffix)), None)


def interested(domain, entities):
    """True if the site's organisation is named in the claim's entities (a maker reporting on its own product)."""
    parts = (domain or "").lower().split(".")
    name = parts[-2] if len(parts) >= 2 else ""
    return len(name) >= 3 and any(name in e.lower().replace(" ", "") for e in entities if e)


def tier(domain, entities, llm_tier):
    t = lookup(domain)
    if t:
        return t, "registry"
    if interested(domain, entities):
        return 3, "interested"
    return llm_tier, "llm"
