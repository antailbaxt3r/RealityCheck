# RealityCheck: judging whether evidence supports a claim

Given a claim and a fixed bundle of evidence passages, a verifier outputs **Supported**, **Refuted**, **Conflicting** or
**NEE** (not enough evidence), with a confidence and the passages it relied on. It should abstain (NEE) instead of guessing.
We compare five strategies on a 150-claim annotated test set (science and consumer technology):

| id | strategy | code |
|---|---|---|
| B0 | claim only, no evidence | `rc/baselines.py:b0` |
| B1 | one prompt with all evidence (the simplest credible baseline) | `rc/baselines.py:b1` |
| B2 | DeBERTa NLI per passage + fixed rules | `rc/baselines.py:b2` |
| S1 | typed decomposition (NLI-validated) + per-passage applicability + deterministic number checks | `rc/structured.py:s1` |
| S2 | S1 + source-reliability tiers (registry, conflict of interest) + noisy-OR evidence combination + conflict resolution + abstention margin | `rc/structured.py:s2` |

Plan: `docs/superpowers/plans/2026-11-19-realitycheck.md`. Annotation rules: `docs/annotation_guidelines.md`.

## Everything runs on Google Colab

The laptop is only for editing and git. On Colab, open `colab/realitycheck.ipynb` (File → Open notebook → GitHub),
add the Colab Secrets `ANTHROPIC_API_KEY` and `GH_TOKEN`, and run the session cell. It gives you:

- `sh("cmd")` to run a short command;
- `bg("cmd", "name")` then `poll("name")` for a long job;
- `save("msg")` to commit and push the cache, data and results.

Model calls are cached in `cache/` (committed), so re-running any experiment is free and gives identical outputs.

## Layout

| path | role |
|---|---|
| `rc/data.py` | label vocabularies, JSONL I/O, `validate`, `public_view` (what strategies may see) |
| `rc/llm.py` | `chat_json`: cached structured-output calls to Claude or an OpenAI-compatible server (Ollama) |
| `rc/baselines.py`, `rc/structured.py` | the five strategies |
| `rc/quantity.py`, `rc/sources.py` | deterministic number comparison; source-tier registry with conflict-of-interest rule |
| `rc/run.py`, `rc/evaluate.py` | run a strategy over a dataset; score runs into a markdown + JSON report |
| `rc/metrics.py` | macro-F1, NEE precision/recall, false-verdict rate, risk-coverage, bootstrap CI, kappa, right-for-right-reason |
| `rc/perturb.py` | robustness variants: shuffle, distractors, bundle size |
| `rc/prep_averitec.py`, `rc/variants.py`, `rc/annotate.py` | build the dataset and run the annotation round-trip |
| `colab/` | session cells and the generated notebook |
| `data/` | candidates, seeds, annotation sheets, frozen `test.jsonl` and `dev.jsonl` |
| `results/` | one folder per run (`predictions.jsonl`, `config.json`) and the reports |

## Commands (run with `sh(...)` on Colab)

```bash
python -m pytest -q
python -m rc.run --strategy S2 --data data/test.jsonl --out results/main/S2          # --limit 10 first to check cost
python -m rc.evaluate --data data/test.jsonl --runs results/main/B1 results/main/S2 --baseline results/main/B1 --out results/main/report.md
python -m rc.perturb --data data/test.jsonl --kind distract --k 3 --out data/robust/distract3.jsonl
python -m rc.annotate agree --a data/annotation/sheet_A.csv --b data/annotation/sheet_B.csv --out data/annotation/disagreements.csv
```

AVeriTeC (Schlichtkrull et al., 2023, CC BY-NC 4.0) supplies about 70 of the test claims.
