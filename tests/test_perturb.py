from rc import perturb


def claim(cid, text, rels, seed=None):
    return {"id": cid, "claim": text, "label": "Supported", "edge_cases": [], "meta": {"seed_id": seed} if seed else {},
            "passages": [{"pid": f"P{i}", "text": f"{text} {r} {i}", "tier": 1, "relation": r, "decisive": r == "supports"}
                         for i, r in enumerate(rels, 1)]}


DATA = [claim("a", "phone battery life", ["supports", "irrelevant", "not_applicable"], seed="s1"),
        claim("b", "phone battery life test", ["refutes"], seed="s1"),
        claim("c", "vaccine trial efficacy", ["supports", "irrelevant"])]


def test_shuffle_renumbers_and_keeps_annotations_with_text():
    out = perturb.shuffle(DATA, seed=3)
    assert [p["pid"] for p in out[0]["passages"]] == ["P1", "P2", "P3"]
    assert {(p["text"], p["relation"]) for p in out[0]["passages"]} == {(p["text"], p["relation"]) for p in DATA[0]["passages"]}
    assert DATA[0]["passages"][0]["pid"] == "P1" and DATA[0]["passages"][0]["text"].endswith("supports 1")  # input untouched


def test_distractors_skip_same_seed_and_are_irrelevant():
    out = perturb.add_distractors(DATA, k=2)
    added = [p for p in out[0]["passages"] if p["text"].startswith("vaccine")]
    assert len(added) == 2 and all(p["relation"] == "irrelevant" and not p["decisive"] for p in added)
    assert "topical_distractor" in out[0]["edge_cases"]


def test_cross_origin_distractors_come_from_the_other_origin():
    mixed = [{**DATA[0], "origin": "constructed"}, {**claim("e", "phone battery life drain", ["refutes"]), "origin": "constructed"},
             {**DATA[2], "origin": "averitec"}]
    same = perturb.add_distractors(mixed, k=1)[0]["passages"]
    cross = perturb.add_distractors(mixed, k=1, cross_origin=True)[0]["passages"]
    assert any(p["text"].startswith("phone battery life drain") for p in same)  # closest, but same origin
    assert any(p["text"].startswith("vaccine") for p in cross) and not any(p["text"].startswith("phone battery life drain") for p in cross)


def test_resize_keeps_decisive():
    two = perturb.resize(DATA, 2)
    assert all(len(c["passages"]) == 2 for c in two)
    assert any(p["decisive"] for p in two[0]["passages"])
    assert len(perturb.resize([claim("d", "x", ["supports", "supports"])] + DATA, 1)) == 3  # 'd' has 2 decisive: dropped
