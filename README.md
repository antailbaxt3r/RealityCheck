# RealityCheck: judging whether evidence supports a claim

Given a claim and a bundle of evidence passages, a verifier answers **Supported**, **Refuted**, **Conflicting** or
**NEE** (not enough evidence), with a confidence and the passages it relied on. It should say NEE rather than guess.
We compare a single prompt (B1) with a structured verifier (S2) that splits the claim into parts, checks whether each
passage really applies, weighs sources by reliability, and abstains when the evidence is weak.

| id | strategy | code |
|---|---|---|
| B0 | claim only, no evidence | `rc/baselines.py:b0` |
| B1 | one prompt with all the evidence | `rc/baselines.py:b1` |
| B2 | DeBERTa NLI per passage + fixed rules | `rc/baselines.py:b2` |
| S1 | decomposition + applicability + number checks | `rc/structured.py:s1` |
| S2 | S1 + source tiers, conflict rules and abstention (frozen at tag `freeze-v2`) | `rc/structured.py:s2` |
| S2M3 | S2 with the Milestone 3 rules, kept for comparison | `rc/structured.py:s2m3` |

The frozen test set is `data/test_v2.jsonl` (tag `test-v2`): 62 double-annotated claims, 32 unseen AVeriTeC claims and
30 constructed consumer-technology claims. Every final number is in `results/final/`.

## Try it: the web app

Type a claim or upload a screenshot; the app searches the web with Claude, then S2 checks the evidence.

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r web/requirements.txt
export ANTHROPIC_API_KEY=...          # never commit a key
.venv/bin/uvicorn web.app:app --port 8501
```

Open http://localhost:8501. A check takes 30 to 60 seconds and roughly $0.35 of API use. The app turns on the
whole-bundle read (off in the evaluated S2) so that evidence split across pages can settle a comparison. Web results
are not part of the evaluation, which always uses fixed evidence.

## Reproduce the results (Google Colab)

Paste `colab/cells/01_session.py` into a Colab cell and run it (Colab Secrets: `ANTHROPIC_API_KEY`, `GH_TOKEN`). It
clones the repo, installs the requirements, runs the tests and defines `sh()`, `bg()`, `poll()` and `save()`. Every
model call is cached in `cache/` (committed), so re-running any experiment below is free and gives identical outputs.

```bash
python -m pytest -q
T=data/test_v2.jsonl
python -m rc.run --strategy S2 --data $T --out results/final/main/S2                      # also B0 B1 B2 S1 S2M3
python -m rc.run --strategy S2 --ablate reliability --data $T --out results/final/ablation/S2-no-reliability
python -m rc.run --strategy S2 --theta 0.4 --threshold 0 --data $T --out results/final/sensitivity/S2-th0.4-tau0
python -m rc.perturb --data $T --kind distract --k 3 --cross-origin --out data/robust_v2/distract3x.jsonl
python -m rc.evaluate --data $T --runs results/final/main/B1 results/final/main/S2 --baseline results/final/main/B1 --out results/final/main/report.md
python -m rc.label_validation                                                             # A7: our labels vs AVeriTeC's
```

## Layout

| path | what it holds |
|---|---|
| `rc/` | the package: data I/O (`data.py`), cached LLM calls (`llm.py`), strategies (`baselines.py`, `structured.py`), number checks (`quantity.py`), source tiers (`sources.py`), runs and scoring (`run.py`, `evaluate.py`, `metrics.py`), dataset building (`prep_averitec.py`, `variants.py`, `annotate.py`), robustness (`perturb.py`), the dev grid (`replay_grid.py`), label validation (`label_validation.py`), web retrieval (`retrieve.py`) |
| `web/` | the web app: FastAPI server (`app.py`) and page (`index.html`) |
| `tests/` | unit tests (`python -m pytest -q`) |
| `colab/cells/01_session.py` | the Colab session cell |
| `data/test_v2.jsonl` | the frozen test set; built from `gold_fresh.jsonl` and `gold_constructed.jsonl` |
| `data/averitec_fresh.jsonl`, `data/constructed.jsonl`, `data/seeds.jsonl` | the unlabelled fresh sample, the constructed claims and the seeds they come from |
| `data/annotation/` | double-annotation sheets, disagreements with adjudication, justification tags, error coding |
| `data/dev_v2.jsonl`, `data/averitec_candidates.jsonl` | the 100 development claims and the 70 Milestone 3 claims (the "seen" set) |
| `data/robust_v2/` | shuffled and distractor variants of the test set |
| `results/final/` | main comparison, ablations, sensitivity, robustness, seen set, label validation (`robust/README.md` explains the two distractor runs) |
| `results/dev_v2/` | the development runs and θ × τ grid behind the freeze (`docs/freeze_v2.md`) |
| `docs/` | annotation guidelines, the freeze decision, the Milestone 3 report, and the course handout and proposal feedback |

AVeriTeC (Schlichtkrull et al., 2023, CC BY-NC 4.0) supplies the AVeriTeC claims. Milestone 3's own result folders
were removed from the tree; they remain in git history (`git checkout 3439712 -- results/main`).
