import pytest

from rc.data import public_view, validate


def gold_claim():
    return {"id": "c1", "claim": "X", "label": "Supported", "edge_cases": ["condition_mismatch"], "meta": {"seed_id": "s"},
            "passages": [{"pid": "P1", "text": "t", "source": "s", "url": "u", "date": None,
                          "tier": 1, "relation": "supports", "decisive": True}]}


def test_public_view_hides_gold_fields():
    v = public_view(gold_claim())
    assert set(v) == {"id", "claim", "claim_date", "passages"}
    assert set(v["passages"][0]) == {"pid", "text", "source", "url", "date"}


def test_validate_rejects_bad_gold():
    c = gold_claim()
    validate(c)
    c["passages"][0]["relation"] = "maybe"
    c["label"] = "True"
    with pytest.raises(ValueError, match="bad label.*bad relation"):
        validate(c)
    validate(c, gold=False)  # candidates are not annotated yet
