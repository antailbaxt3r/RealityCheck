from types import SimpleNamespace as NS

from rc.retrieve import _date, passages_from_content


def cite(url, text):
    return NS(type="web_search_result_location", url=url, cited_text=text, title="t")


def test_passages_come_only_from_citations_one_per_url():
    blocks = [
        NS(type="server_tool_use"),
        NS(type="web_search_tool_result", content=[NS(url="https://www.notebookcheck.net/a", page_age="March 3, 2025"),
                                                   NS(url="https://apple.com/b", page_age=None)]),
        NS(type="web_search_tool_result", content=NS(error_code="max_uses_exceeded")),  # error results are skipped
        NS(type="text", text="Lab: ", citations=None),
        NS(type="text", text="x", citations=[cite("https://www.notebookcheck.net/a", "lasted 11 h"),
                                             cite("https://www.notebookcheck.net/a", "lasted 11 h")]),
        NS(type="text", text="y", citations=[cite("https://apple.com/b", "up to 33 hours"),
                                             cite("https://www.notebookcheck.net/a", "S24 lasted 12 h")]),
    ]
    out = passages_from_content(blocks)
    assert [p["pid"] for p in out] == ["P1", "P2"]
    assert out[0] == {"pid": "P1", "text": "lasted 11 h ... S24 lasted 12 h", "source": "notebookcheck.net",
                      "url": "https://www.notebookcheck.net/a", "date": "2025-03-03"}
    assert out[1]["source"] == "apple.com" and out[1]["date"] is None


def test_date_formats():
    from datetime import date
    assert _date("785 days ago", today=date(2026, 12, 2)) == "2024-10-08"
    assert _date("April 30, 2025") == "2025-04-30"
    assert _date("updated in 2023") == "2023"
    assert _date("2 hours ago") is None and _date(None) is None
