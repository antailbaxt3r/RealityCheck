import pytest

from rc import llm


def test_cache_routing_and_refusal(tmp_path, monkeypatch):
    monkeypatch.setenv("RC_CACHE", str(tmp_path))
    calls = []
    fake = lambda name: lambda *a: (calls.append(name) or ({"ok": name}, {"input_tokens": 10, "output_tokens": 5}))
    monkeypatch.setattr(llm, "_anthropic", fake("anthropic"))
    monkeypatch.setattr(llm, "_openai_compat", fake("openai"))

    out, u = llm.chat_json("claude-opus-5-5", "sys", "user", {"type": "object"})
    assert out == {"ok": "anthropic"} and u["cached"] is False and u["model"] == "claude-opus-5-5"
    out, u = llm.chat_json("claude-opus-5-5", "sys", "user", {"type": "object"})
    assert u["cached"] is True and calls == ["anthropic"]  # second call served from disk
    llm.chat_json("qwen2.5:7b-instruct", "sys", "user", {"type": "object"})
    assert calls == ["anthropic", "openai"]

    def refuse(*a):
        raise llm.Refusal("cyber")
    monkeypatch.setattr(llm, "_anthropic", refuse)
    for _ in range(2):  # refusals are never cached, so both attempts reach the API
        with pytest.raises(llm.Refusal):
            llm.chat_json("claude-opus-5-5", "sys", "other", {"type": "object"})
