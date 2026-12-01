from rc.sources import lookup, tier


def test_registry_parents_and_suffixes():
    assert lookup("who.int") == 1 and lookup("pubmed.ncbi.nlm.nih.gov") == 1  # parent domain is listed
    assert lookup("reuters.com") == 2 and lookup("reddit.com") == 4
    assert lookup("energy.gov") == 1 and lookup("mit.edu") == 2
    assert lookup("some-blog.net") is None and lookup(None) is None


def test_registry_then_interest_then_llm():
    assert tier("cdc.gov", ["CDC mask guidance"], 4) == (1, "registry")         # an authority stays tier 1 when named
    assert tier("samsung.com", ["Samsung Galaxy S24"], 1) == (3, "interested")  # a maker on its own product
    assert tier("news.samsung.com", ["Galaxy S24", "Samsung Galaxy S23"], 2) == (3, "interested")
    assert tier("phonearena.com", ["Pixel 9"], 2) == (2, "llm")                 # unknown site: the LLM's guess


def test_consumer_tech_seed_domains():
    assert lookup("laptopmag.com") == 1 and lookup("macrumors.com") == 2 and lookup("droid-life.com") == 2
    assert tier("support.apple.com", ["iPhone 16 Pro Max"], 1) == (3, "registry")  # interest rule cannot see "apple"
