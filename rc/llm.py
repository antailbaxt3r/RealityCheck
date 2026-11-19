"""chat_json: send (system, user) to a model, get back a dict matching a JSON schema. Disk-cached.

model "claude-*"  -> Anthropic SDK (structured outputs via output_config.format).
any other model   -> OpenAI-compatible endpoint at $RC_OPENAI_BASE_URL (Ollama on Colab by default).
Cache dir: $RC_CACHE (on Colab: the repo's cache/ dir, committed so reruns are free for the whole team).
"""
import hashlib
import json
import os
import threading
import time
from pathlib import Path

_client = None


class Refusal(Exception):
    pass


def cache_dir():
    return Path(os.environ.get("RC_CACHE", "cache"))


def chat_json(model, system, user, schema, effort="medium"):
    """Returns (output: dict, usage: dict with input_tokens, output_tokens, latency_s, cached)."""
    key = hashlib.sha256(json.dumps([model, system, user, schema, effort], sort_keys=True).encode()).hexdigest()
    path = cache_dir() / key[:2] / f"{key}.json"
    if path.exists():
        hit = json.loads(path.read_text())
        return hit["output"], {**hit["usage"], "cached": True}
    start = time.time()
    call = _anthropic if model.startswith("claude-") else _openai_compat
    output, usage = call(model, system, user, schema, effort)
    usage = {**usage, "model": model, "latency_s": round(time.time() - start, 2)}
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.{threading.get_ident()}.tmp")  # variants of one seed share prompts:
    tmp.write_text(json.dumps({"output": output, "usage": usage}))           # two threads may write one key at once
    os.replace(tmp, path)
    return output, {**usage, "cached": False}


def _anthropic(model, system, user, schema, effort):
    global _client
    import anthropic

    if _client is None:
        _client = anthropic.Anthropic(max_retries=5)
    resp = _client.messages.create(
        model=model,
        max_tokens=16000,
        system=system,
        messages=[{"role": "user", "content": user}],
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": schema}},
    )
    if resp.stop_reason == "refusal":
        raise Refusal(str(resp.stop_details))
    if resp.stop_reason == "max_tokens":
        raise RuntimeError("hit max_tokens; output truncated")
    text = next(b.text for b in resp.content if b.type == "text")
    return json.loads(text), {"input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens}


def _openai_compat(model, system, user, schema, effort):
    import httpx

    base = os.environ.get("RC_OPENAI_BASE_URL", "http://localhost:11434/v1")
    r = httpx.post(
        f"{base}/chat/completions",
        timeout=600,
        headers={"Authorization": f"Bearer {os.environ.get('RC_OPENAI_API_KEY', 'none')}"},
        json={
            "model": model,
            "temperature": 0,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "response_format": {"type": "json_schema", "json_schema": {"name": "output", "schema": schema, "strict": True}},
        },
    )
    r.raise_for_status()
    body = r.json()
    u = body.get("usage") or {}
    content = body["choices"][0]["message"]["content"]
    return json.loads(content), {"input_tokens": u.get("prompt_tokens", 0), "output_tokens": u.get("completion_tokens", 0)}
