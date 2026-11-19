import pytest

from rc.quantity import compare, parse


@pytest.mark.parametrize("text, kind, value, hedge, unit", [
    ("twice as long", "ratio", 2.0, "exact", ""),
    ("up to 2x", "ratio", 2.0, "up_to", ""),
    ("2.5 times faster", "ratio", 2.5, "exact", ""),
    ("40% longer", "ratio", 1.4, "exact", ""),
    ("40% more than Phone W", "ratio", 1.4, "exact", ""),   # "more than" is not a hedge unless a number follows
    ("about 30% less", "ratio", 0.7, "about", ""),
    ("at least 10 hours", "value", 10.0, "at_least", "h"),
    ("13.1 hours", "value", 13.1, "exact", "h"),
    ("5,000 mAh", "value", 5000.0, "exact", "mah"),
    ("95% efficacy", "value", 95.0, "exact", "%"),
])
def test_parse(text, kind, value, hedge, unit):
    q = parse(text)
    assert (q["kind"], q["hedge"], q["unit"]) == (kind, hedge, unit) and q["value"] == pytest.approx(value)


def test_parse_without_a_number():
    assert parse("no effect") is None and parse("") is None


@pytest.mark.parametrize("claimed, measured, expected", [
    ("twice as long", "1.4x", "contradicts"),         # the proposal's battery example: +40% is not 2x
    ("twice as long", "1.92x", "match"),              # within 10% of the claimed +100%
    ("twice as long", "up to 2x", "hedge_mismatch"),  # a best case does not verify a typical claim
    ("up to 2x", "1.4x", "incomparable"),             # a typical value says nothing about a maximum
    ("up to 2x", "up to 2x", "match"),
    ("50% longer", "1.42x", "contradicts"),
    ("about 50% longer", "1.42x", "match"),           # "about" doubles the tolerance
    ("at least 10 hours", "12 hours", "match"),
    ("at least 10 hours", "8 h", "contradicts"),
    ("twice as long", "13.1 hours", "incomparable"),  # ratio vs absolute value
    ("10 hours", "10 mAh", "incomparable"),           # different units
])
def test_compare(claimed, measured, expected):
    assert compare(claimed, measured) == expected
