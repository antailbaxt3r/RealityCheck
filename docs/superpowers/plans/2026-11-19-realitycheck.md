# RealityCheck (Milestone 2 → final) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.
>
> **Compute rule (from Arjun, not negotiable):** nothing runs on the laptop. Edit files and use git locally. Run every `python` / `pytest` command on Google Colab, either through the `mcp__colab__*` connector (ToolSearch `+colab`, then `open_colab_browser_connection`, `add_code_cell`, `run_code_cell`; if the connection drops, reconnect and continue) or by a teammate in the Colab UI. Commands are written as `sh("...")`, `bg("...", "name")` / `poll("name")` and `save("...")`, the helpers defined in `colab/cells/01_session.py` (Task 1).

**Goal:** Build and evaluate RealityCheck, an evidence-verification study. Given a claim and a fixed bundle of evidence passages, output Supported / Refuted / Conflicting / NEE with a confidence and cited passages. Show whether structured verification (S1, S2) beats a single LLM judgment (B1) on a 150-claim annotated test set. Answer every point of the Milestone 2 feedback with concrete technical mechanisms and measurements.

**Architecture:** A Python package `rc/`. LLMs do only extraction and reading: they produce typed sub-claims and, per passage, typed measurements and judgments. Deterministic, unit-tested code does every decision that can be specified:
- comparing numbers (`rc/quantity.py`);
- assigning source tiers (`rc/sources.py`, a registry plus a conflict-of-interest rule);
- validating decompositions (DeBERTa NLI);
- combining evidence (tier-weighted noisy-OR with one vote per outlet, a reliability floor, conflict resolution and an abstention margin, in `rc/structured.py`).

Data flows through JSONL files: candidates, then spreadsheet annotation, then a frozen `data/test.jsonl`, then `results/<run>/predictions.jsonl`, then `report.md` / `report.json`. Code is edited on the laptop and pushed to GitHub. Colab pulls it, runs everything, and pushes results and the LLM cache back.

**Tech Stack:** Python 3.13 (Colab); `anthropic` 2.10 SDK with `claude-opus-5-5` and structured outputs (`output_config.format`); `MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli` (transformers 5.22 / torch 2.14, preinstalled on Colab) for B2 and for the decomposition check; Ollama 0.40 serving `qwen2.5:7b-instruct` on a Colab GPU; matplotlib; pytest. The metrics are plain Python (no pandas or sklearn), unit-tested against hand-computed values.

**Spec:**
- `GenAI_Proposal2.pdf` (Milestone 2): the study design.
- `feedback_proposal2.txt`: the instructor's feedback. It is binding; §1 maps every point to a change.
- `GenAI_Project_Details (1).pdf` (Milestone 1): superseded, except for the demo idea, which is the stretch Task 24.

## Global Constraints

- Exactly four labels: `Supported`, `Refuted`, `Conflicting`, `NEE`. Every strategy outputs a label, a confidence in [0, 1] and cited passage ids.
- Retrieval is held fixed: strategies see only `public_view(claim)` (claim text, claim date, and for each passage its pid, text, source, url and date). Gold fields never reach a model.
- Test set: about 150 claims (about 70 AVeriTeC science/technology, about 80 constructed), each with a bundle of 3–5 passages. Two annotators label each claim and a third adjudicates; Cohen's κ target is ≥ 0.6. Every claim is tagged with its edge cases, including `comparison` and `multi_part`.
- The test set is frozen (tag `test-v1`) before any strategy runs on it, and is never used for tuning. Prompts and the parameters θ, τ, `NLI_TAU` and `NLI_DECOMP` are tuned on `data/dev.jsonl` only and frozen (tag `freeze-v1`).
- Strategies: B0 claim only; B1 single prompt; B2 DeBERTa NLI with fixed rules; S1 typed decomposition + NLI check + applicability + number checks; S2 = S1 + reliability tiers + noisy-OR combination + conflict resolution + abstention.
- Targets (proposal §6): S2 macro-F1 ≥ B1 + 0.10; S2 NEE recall ≥ 0.70; S2 false-verdict rate < 0.20.
- Default model `claude-opus-5-5` at effort `medium` for B0/B1/S1/S2. The open-weight comparison uses `qwen2.5:7b-instruct` on Colab.
- Compute: Colab only. Secrets come from Colab Secrets (`ANTHROPIC_API_KEY`, `GH_TOKEN`) and are never committed.
- Refusal fallbacks are deliberately **off**: a server-side fallback would mix models within one run. A refusal is recorded as an error and scored as NEE with confidence 0.
- `docs/annotation_guidelines.md` and the code must state the same rules: Step 3 matches `relation` + `quantity.compare`, Step 2 matches `sources.tier`, and Step 4 matches `subclaim_verdict` + `combine`. Change both or neither.

---

## 0. Where we are and what is already verified (Thu 2026-11-19)

- The project folder holds the two PDFs and `feedback_proposal2.txt`, and no code. The proposal's timeline put S1/S2 in Nov 9–22, so §3 compresses the schedule and keeps the end date (Dec 15).
- **Verified on Colab today** (connector session, GPU runtime):
  - All 14 modules and 10 test files in this plan were written to a Colab VM byte for byte (sha256 matched the local copies). `python -m pytest` gives **52 passed** on Python 3.13.16.
  - **B2** runs on the GPU with the right label mapping. For "Phone X battery lasts twice as long … everyday use", given "+40% in everyday use" and "twice as long … our lab found", it outputs `Conflicting 0.996 ['P2', 'P1']`.
  - **The redesigned S2 runs end to end with a real model** (Ollama 0.40.16, `qwen2.5:7b-instruct`, 18.9 s for a 3-passage claim). The claim was "The Phone X battery lasts twice as long as the Phone W battery in everyday use":
    - The decomposition passed the NLI check (faithful 0.997, complete 0.997).
    - Tiers: `notebookcheck.net` → 1 (registry); `phonex.com` → 3 (conflict of interest: the maker); `theverge.com` → 2 (registry).
    - qwen made two errors that the code corrected. It called the lab's "40% longer" a *quantity mismatch*; `quantity.compare("twice as long", "1.4x") = contradicts` turned it into **refutes**. It accepted "up to 2x" as **applies + supports**; the hedge rule made it **not_applicable**.
    - Verdict: **Refuted 0.90, citing P1**, which is correct under the guidelines. §2.8 uses this as Example A.
  - The `anthropic` 2.10.0 SDK on Colab accepts `output_config`.
  - AVeriTeC train+dev has 3,568 claims (2,047 Refuted, 971 Supported, 317 NEE, 233 Conflicting). The keyword filter keeps 695 claims with ≥ 2 answered QA passages. A dry run filled the 20/20/15/15 test and 8/8/7/7 dev quotas.
- **Not yet verified:** a real Claude call (no API key in the session). Task 2 Step 5 is the first one.

## 1. Response to the Milestone 2 feedback

| Feedback (`feedback_proposal2.txt`) | What the design now does | Code / task | How we show it works |
|---|---|---|---|
| "Mainly describes functionality … without technical details. Simply breaking the task into multiple LLM calls would not be enough." | The LLM only extracts (typed fields) and reads (stance). Four non-LLM components make the decisions: a quantity comparator, a source registry with a conflict-of-interest rule, NLI decomposition validation, and an explicit evidence-combination formula with conflict resolution (§2). | `rc/quantity.py`, `rc/sources.py`, `structured.decompose` / `aggregate`; Tasks 3, 4, 8 | 7 ablations, each switching off one component (Task 19); θ/τ sensitivity (Task 19); live example where code fixed two LLM errors (§0) |
| (1) How exactly is reliability weighting implemented? How do tiers influence the verdict? A reliable paper about a different product must not count. | Relevance first, reliability second. A passage contributes only after the relevance and applicability gates; a tier-1 study about another product has weight 0. Tiers then act four ways (§2.4–2.6): weight ρ(t) in w = c·ρ(t); noisy-OR mass per side with one vote per outlet; a reliability floor (a verdict needs a tier-1/2 passage on its side); and conflict resolution (strong reliable vs weak/unreliable is not a conflict). Tiers come from a registry with a conflict-of-interest rule; the LLM only covers unknown sites. | `sources.tier`, `structured.aggregate`; Tasks 4, 8 | `test_reliable_but_inapplicable_source_has_no_weight`; tier accuracy vs annotation and `tier_from_registry` (trajectory table); `reliability` and `conflict` ablations |
| (2) Complex claims with multiple entities, metrics, comparisons? An LLM to extract attributes? How is extraction evaluated? What if the decomposition is wrong? | Typed sub-claims with a `comparator` field and explicit splitting rules (§2.1). Yes, an LLM extracts, under a strict JSON schema. Evaluation: blind gold decompositions for 40 claims (two annotators on 10), automatic alignment, sub-claim P/R/F1 and per-field accuracy, with quantities compared after parsing (§2.2). Wrong decompositions: NLI checks faithfulness and completeness, with a whole-claim fallback; an **oracle experiment** (gold sub-claims) measures error propagation; a **no-decomposition** ablation measures whether decomposing helps at all; `comparison` and `multi_part` tags give per-complexity results. | `structured.decompose`, `metrics.decomposition_scores`, `annotate decomp-*`; Tasks 8, 10, 20 | Task 20 report: extraction metrics, oracle vs predicted decomposition, fallback rate; per-tag accuracy |
| (3) Mostly happy paths: what if sources contradict? | A fixed conflict-resolution order (§2.6) and a 20-row failure-mode catalogue (§2.9), each row tied to the mechanism and the unit test that pins it. The test set deliberately contains each case (edge-case tags). | `structured.subclaim_verdict`; `tests/test_structured.py` | Per-edge-case accuracy (`conflict_equal_tier`, `conflict_mixed_tier`, `outdated_evidence`, …); `conflict` ablation |
| "Experiments … fine but a lot more technical detail … in next milestone" | Milestone 3 write-up (Task 16) carries §1–§2 of this plan, with formulas, worked examples and the catalogue, plus pilot κ and dev results. | Task 16 | — |

## 2. Technical design

### 2.1 Claim representation (claim analyzer, LLM)

Each claim becomes up to 6 typed sub-claims: `{id, text, entity, comparator, metric, quantity, condition, time}` (`rc/data.py:ATTRS`). Splitting rules (in `CLAIM_SYSTEM`):

| Claim | Sub-claims |
|---|---|
| "Phone X's battery lasts twice as long as Phone W's in everyday use" | SC1 {entity Phone X, comparator Phone W, metric battery life, quantity "twice as long", condition everyday use} (a comparison is **one** sub-claim) |
| "The Pixel 9 and Galaxy S24 both charge to 50% in 30 minutes and last two days" | SC1 Pixel 9 / charging time / "50% in 30 minutes"; SC2 Galaxy S24 / charging time; SC3 Pixel 9 / battery life / "two days"; SC4 Galaxy S24 / battery life (one per **(entity, metric)** pair) |
| "Vitamin D supplements cut the risk of respiratory infection by 40% in adults over 65" | SC1 {entity vitamin D supplements, metric respiratory infection risk, quantity "40% less", condition adults over 65} (a population is a condition, copied into every part it governs) |

The LLM extracts under a strict JSON schema (structured outputs), so it can never return a malformed object.

### 2.2 Decomposition validation, fallback and evaluation

- **Validation (non-LLM).** With the B2 DeBERTa model, `faithful_k = P(entail | claim ⇒ SC_k)` for every sub-claim, and `complete = P(entail | SC_1 … SC_n ⇒ claim)`. If `min(faithful) < NLI_DECOMP` (0.5) or `complete < NLI_DECOMP`, S1/S2 **fall back to the whole claim as one sub-claim**. Wrong decompositions (an invented or strengthened part, or a dropped part) therefore degrade to B1-like behaviour instead of a confident error. The trace records the mode and the scores; the report shows the fallback rate.
- **Evaluation.**
  - *Gold:* annotators write gold sub-claims for 40 test claims (half `comparison` / `multi_part`) **before** looking at any model output.
  - *Matching:* predicted and gold sub-claims are aligned one-to-one by greedy token-F1 ≥ 0.5.
  - *Metrics:* sub-claim precision, recall and F1; per-field accuracy over aligned pairs (quantities compared after `quantity.parse`, so "2x" = "twice"); exact-decomposition rate.
  - *Agreement:* a second annotator does 10 of the claims, and agreement uses the same metric.
- **What a wrong decomposition costs.**
  - The *oracle run* gives S2 the gold sub-claims on the same 40 claims; the macro-F1 gap is the cost of decomposition errors.
  - The *no-decomposition ablation* (S2 on the whole claim) shows whether decomposing helps at all.
  - The `decomp_check` ablation shows what the NLI guard buys.

### 2.3 Applicability and numbers (relation judge: LLM reading + deterministic checks)

For every (sub-claim, passage) pair the LLM returns `measured` (the same typed fields, filled from the passage), `on_topic`, the first mismatching field (`entity | comparator | metric | condition | quantity | time | other | none`), `applies`, `stance` and `confidence`. Code then derives the relation in a fixed order (`structured.relation`):

1. **Relevance gate:** `on_topic = false` → `irrelevant`.
2. **Numbers:** `quantity.compare(claimed, measured)` decides wherever both sides parse.
   - The grammar covers ratios ("twice", "2.5x", "40% longer/less", "3-fold"), values with units ("13.1 hours", "5,000 mAh", "95%"), and hedges (`up to`, `at least`, `about`).
   - Ratios are compared on the claimed *change*: 2× vs 1.9× is +100% vs +90%. The tolerance is 10%, or 20% for "about".
   - A measured best case ("up to") never verifies a typical claim (`hedge_mismatch` → `not_applicable`). A claimed maximum is checked only against a measured maximum. Different kinds or units are `incomparable`, and the LLM's stance stands.
   - A numeric `match` / `contradicts` overrides the LLM's applies flag and stance whenever the LLM's only objection was the quantity. Differing numbers under the same conditions are a refutation, not a mismatch.
3. **Applicability gate:** `applies = false` → `not_applicable`.
4. Otherwise the LLM's stance (`neutral` → `not_applicable`).

### 2.4 Source reliability (`rc/sources.py`)

- Tier from (a) a curated **registry** of about 70 domains, matched on parent domains and on suffixes `.gov`, `.edu`, `.ac.uk`, `.europa.eu`; else (b) the **conflict-of-interest rule**: tier 3 if the site's organisation is named in the claim's entity or comparator (`samsung.com` on a Galaxy claim); else (c) the LLM's tier guess. The trace records the source (`tier_how`).
- Tier weights ρ = {1: 1.0, 2: 0.8, 3: 0.4, 4: 0.2}. Tiers 1–2 are "reliable" (`HIGH_TIER = 2`).

### 2.5 Evidence combination (aggregator)

Only passages whose relation is `supports` or `refutes` contribute. For each sub-claim:

```
w_i      = c_i · ρ(t_i)                                    c_i = judge confidence, t_i = tier
S        = 1 − Π_outlets (1 − max_{i ∈ outlet, supports} w_i)      noisy-OR; one vote per outlet (domain)
R        = 1 − Π_outlets (1 − max_{i ∈ outlet, refutes}  w_i)
side ok  = side has evidence  ∧  mass ≥ θ  ∧  some item on that side has tier ≤ 2      (reliability floor)
```

Why noisy-OR: independent sources accumulate, one strong source is enough, and the mass stays in [0, 1]. Without the floor, many weak sources could still add up, so the floor stops five forum posts from verifying anything.

### 2.6 Decision and conflict resolution

Per sub-claim, in order:
1. If both sides are ok and every item on one side is ≥ 1 calendar year newer than every item on the other, the newer side wins (**recency**).
2. If both sides are still ok, the verdict is **Conflicting** (confidence min(S, R); cite both sides).
3. If the support side is ok and the margin S − R ≥ τ, the verdict is **Supported** (confidence S − R). The mirror case gives **Refuted**.
4. Otherwise **NEE** (confidence 1 − max(S, R)). This covers no applicable evidence, unreliable-only evidence, and thin margins (**abstention**).

So: reliable vs reliable is a conflict; reliable vs weak or unreliable is not (the weak side never reaches θ or the floor); old vs new goes to the newer side.

Claim level: any part Refuted → Refuted; else any part Conflicting → Conflicting; all parts Supported → Supported; else NEE (partial support). Parameters: θ = 0.5 and τ = 0.3 to start, tuned on dev; a θ × τ sensitivity grid on test is reported (free, because of the cache).

S1 uses the same calls with `reliability = off` (ρ = 1, no floor), `recency = off`, θ = 0 and τ = 0. S1 → S2 therefore isolates reliability, conflict resolution and abstention.

### 2.7 Ablations (each switches off exactly one mechanism of S2)

| `--ablate` | Switches off | Cost |
|---|---|---|
| `applicability` | the applicability gate (stance is used even when the passage does not apply) | $0 (cache) |
| `quantity` | deterministic number checks (the LLM's judgment stands) | $0 |
| `reliability` | tier weights and the floor (ρ = 1) | $0 |
| `conflict` | θ and recency (any reliable opposite evidence → Conflicting) | $0 |
| `threshold` | abstention margin (τ = 0) | $0 |
| `decomp_check` | the NLI validation and fallback | small: re-decomposes the fallback claims |
| `decomposition` | decomposition itself (whole claim, one sub-claim) | about one S2 run (new passage prompts) |

### 2.8 Worked examples (all are unit tests or the live Colab run)

| # | Evidence | Computation | Verdict |
|---|---|---|---|
| A | Claim "Phone X … twice as long … in everyday use". P1 notebookcheck (tier 1): "+40% in everyday use", LLM says applies=false/quantity. P2 phonex.com: "up to 2x". P3 theverge: spec sheet. | P1: compare(2x, 1.4x) = contradicts → refutes, w = 0.9. P2: maker → tier 3; hedge_mismatch → not_applicable. P3: irrelevant. S = 0, R = 0.90 ≥ θ, tier 1, margin 0.90 ≥ τ | **Refuted 0.90 [P1]** (live, §0) |
| B | A tier-1 study about the previous model supports the claim | relation = not_applicable → contributes 0 → S = 0 | **NEE** (`test_reliable_but_inapplicable_source_has_no_weight`) |
| C | Tier-1 supports (c 0.9), tier-2 refutes (c 0.9), same year | S = 0.9, R = 0.72, both ≥ θ, both reliable | **Conflicting 0.72**; if the refutation were ≥ 1 year newer, **Refuted** |
| D | Tier-1 supports (0.9); two forum posts refute | R = 1 − 0.82² = 0.33 < θ; margin 0.57 | **Supported** (S1 says Conflicting) |
| E | Maker page + two forum posts support | S = 0.57 ≥ θ but no tier ≤ 2 | **NEE** (reliability floor) |
| F | Two copies of one AP story (c 0.6) | one outlet: S = 0.48 < θ (without dedupe it would be 0.73) | **NEE** |

### 2.9 Failure-mode catalogue (unhappy paths)

| # | Situation | What the system does | Pinned by |
|---|---|---|---|
| 1 | Reliable source about a different product, dose or population | applicability gate → weight 0 | `test_reliable_but_inapplicable_source_has_no_weight` |
| 2 | Same conditions, different number; the LLM calls it a "mismatch" | numbers decide → refutes | `test_relation_gates_in_order`, `test_compare`, live Example A |
| 3 | Best case ("up to 2x") vs typical claim | `hedge_mismatch` → not_applicable | `test_compare`, `test_battery_example…` |
| 4 | Reliable sources contradict, same period | Conflicting, both cited | `test_conflict_resolution` |
| 5 | Reliable vs unreliable sources contradict | the reliable side wins | `test_conflict_resolution` |
| 6 | Weak or hedged reliable contradiction | below θ: no conflict; margin rule | `test_conflict_resolution`, `test_threshold…` |
| 7 | Old finding vs newer finding | the ≥ 1-year-newer side wins | `test_newer_evidence_supersedes_older` |
| 8 | Only manufacturer or forum support, however many | reliability floor → NEE | `test_low_reliability_only…` |
| 9 | Syndicated copies of one article | one vote per outlet | `test_low_reliability_only…` |
| 10 | Maker reporting on its own product | tier 3 (conflict of interest) | `test_registry_then_interest_then_llm`, live Example A |
| 11 | Unknown site | LLM tier, logged as `tier_how = llm` | `test_registry_then_interest_then_llm` |
| 12 | Multi-part claim: one part false / one part unaddressed | Refuted / NEE | `test_multi_part_claims` |
| 13 | Comparison claim, evidence about one entity only | comparator mismatch → not_applicable | `PASSAGE_SYSTEM`, guidelines Step 3; `comparison` tag |
| 14 | Decomposition invents, strengthens or drops a part | NLI check → whole-claim fallback | `test_unfaithful_decomposition_falls_back…` |
| 15 | LLM returns no sub-claims | whole-claim fallback | `structured.decompose` |
| 16 | Thin margin between sides | abstain (NEE) | `test_threshold_abstains_on_thin_margins` |
| 17 | Passage quotes the claim in order to debunk it | instructed: refutes; checked via relation accuracy | `PASSAGE_SYSTEM`; Task 23 error coding |
| 18 | Ratio vs absolute number, or different units | `incomparable` → the LLM's stance | `test_compare` |
| 19 | Refusal, API error, bad JSON, truncation | error recorded, NEE with confidence 0, retried on rerun | `rc/run.py:predict`, `test_run_then_evaluate` |
| 20 | Passage order or bundle size changes | prompts have no pid → order-invariant; robustness runs | `test_s1_s2_end_to_end`, Task 21 |

### 2.10 Limitations to state in the report

- The `applicability` ablation is done at aggregation time (it reads stance and ignores `applies`); it does not re-prompt.
- AVeriTeC passages are fact-checker QA pairs; their questions can hint at the verdict.
- Dev labels are provisional.
- B0/B1 confidences are verbalized and S1/S2 confidences are computed.
- The registry is hand-made: about 70 domains, with suffix rules.
- The NLI check can reject a correct paraphrase. The fallback rate is reported.
- Opus 5.5 has no temperature setting. Run-to-run variance is measured only in the optional Task 15 Step 9.

## 3. Team, ownership and schedule

Arjun is "[Member 3]" in the proposal.

| Dates (2026) | Jane Sanjana Prasanna | Akshat Agrawal | Arjun Bajpai |
|---|---|---|---|
| Thu 11/19 – Sun 11/22 | Task 11 guidelines; Task 13 seed sourcing; review the registry (Task 4) and Task 12 output | Task 8 (S1/S2); review the B1 prompt (Task 7) | Tasks 1–7, 9, 10; Task 12 run |
| Mon 11/23 – Tue 11/24 | Task 13 finish (≥ 80 constructed); lead Task 14 pilot | Task 14; Task 15 smoke + cost; Task 16 §2 text | Task 14; Task 15 B0/B2; Task 16 assembly |
| Wed 11/25 – Sun 11/29 (Thanksgiving 11/26) | Task 17 sheet A (all claims) | Task 17 sheet B first half; Task 15 tuning | Task 17 sheet B second half; Task 15 B2 τ; Task 16 dev numbers |
| Mon 11/30 – Tue 12/1 | Task 17 merge, checks, tag `test-v1` | Task 15 freeze `freeze-v1`; adjudicate second half | adjudicate first half; submit Task 16 if due |
| Wed 12/2 – Sun 12/6 | Task 20 gold decompositions (before opening results), scoring | Task 20 second annotator (10 claims); start Task 23 error coding | Tasks 18, 19, 21, 22; Task 20 oracle run |
| Mon 12/7 – Tue 12/15 | Task 23 data and annotation sections | Task 23 method sections; Task 24 only if Tasks 18–22 are done by 12/8 | Task 23 results and figures |

The Milestone 3 due date is not in the files we have. Check the course page. If it is due before Nov 30, submit Task 16 with the pilot κ and smoke-test numbers only.

## 4. Budget (Claude Opus 5.5: $4 / $20 per million input / output tokens)

| Item | Estimate |
|---|---|
| S2 (= S1), 150 claims × (1 claim call + ~4 passage calls) ≈ 4.5k in / 3.8k out tokens per claim | ~$15 |
| B1 / B0 | ~$3 / ~$2 |
| AVeriTeC topic filter (695 claims at effort `low`) | ~$3 |
| Dev tuning, ~42 claims × ~4 rounds × (S2 + B1) | ~$20 |
| `decomposition` ablation (new passage prompts) + oracle run (40 claims) | ~$15 + ~$4 |
| Robustness: B1 on 6 variants; S2 only on new distractors | ~$30 |
| Open-weight model, NLI | $0 (Colab) |
| **Total** | **~$90; plan for up to $170** |

Task 15 Step 2 measures the real per-claim cost first. Switching to `--model claude-sonnet-5-5` ($2 / $10) or `--effort low` would be a team decision and must apply to all strategies.

## 5. File structure

```
realitycheck/                        (repo root = the current project folder)
  GenAI_Proposal2.pdf, GenAI_Project_Details (1).pdf, feedback_proposal2.txt      spec and feedback
  README.md  requirements.txt  .gitignore
  colab/cells/01_session.py          session: secrets, clone/pull, deps, tests, helpers sh/bg/poll/save
  colab/cells/02_gpu.py              Ollama server for the open-weight model (Task 22)
  colab/make_notebook.py             builds colab/realitycheck.ipynb from colab/cells/
  rc/data.py                         vocabularies (LABELS, RELATIONS, TIERS, EDGE_CASES, ATTRS), JSONL I/O, validate, public_view
  rc/llm.py                          chat_json: cached structured-output calls (Claude or OpenAI-compatible)
  rc/quantity.py                     parse + compare quantity phrases (deterministic)
  rc/sources.py                      source tiers: registry -> conflict of interest -> LLM fallback
  rc/metrics.py                      outcome + trajectory metrics, bootstrap, kappa, decomposition scoring
  rc/perturb.py                      shuffle / distractors / resize
  rc/baselines.py                    B0, B1, B2 (+ nli_probs, shared with S1/S2)
  rc/structured.py                   S1, S2: decompose + validate, passage analysis, aggregation
  rc/run.py  rc/evaluate.py          run a strategy; score runs -> report.md/.json/.png + errors_<run>.md
  rc/prep_averitec.py  rc/variants.py  rc/annotate.py      dataset construction and annotation round-trips
  tests/test_*.py                    10 files, 52 tests
  docs/annotation_guidelines.md      labelling rules (= the code's rules)
  docs/prompt_log.md                 every prompt change made on dev, with its dev score
  docs/milestone3/                   Milestone 3 write-up (Task 16)
  docs/superpowers/plans/            this plan
  demo/app.py                        stretch demo
  data/raw/ (gitignored)  data/averitec_candidates.jsonl  data/dev_averitec.jsonl
  data/seeds.jsonl  data/seeds_dev.jsonl  data/constructed.jsonl  data/dev_constructed.jsonl  data/dev.jsonl
  data/annotation/{sheet_A,sheet_B,disagreements,decomp_A,decomp_B}.csv
  data/test.jsonl (FROZEN)  data/decomp40.jsonl  data/gold_subclaims.jsonl  data/robust/*.jsonl
  cache/                             LLM call cache (committed)
  results/{dev,main,ablation,sensitivity,decomp,robust,model}/<run>/{predictions.jsonl,config.json} + report.*
```

## 6. Data formats

**Claim record** (`data/test.jsonl`; `label`, `tier`, `relation`, `decisive`, `edge_cases`, `meta` are gold and never shown to a strategy):

```json
{"id": "cx-s07-add_contra", "origin": "constructed", "claim": "...", "claim_date": "2024-10-01",
 "label": "Conflicting", "edge_cases": ["comparison", "conflict_equal_tier", "topical_distractor"],
 "passages": [{"pid": "P1", "text": "...", "source": "notebookcheck.net", "url": "https://...", "date": "2024-09-20",
               "tier": 1, "relation": "refutes", "decisive": true}],
 "meta": {"seed_id": "s07", "variant": "add_contra", "proposed_label": "Conflicting"}}
```

**Prediction record** (`results/<group>/<run>/predictions.jsonl`; the S1/S2 trace shown):

```json
{"id": "...", "label": "Refuted", "confidence": 0.9, "cited": ["P1"],
 "rationale": "SC1 \"...\" -> Refuted (0.90; S=0.00 R=0.90): P1 refutes (tier 1, numbers contradicts) [quantity: ...]; P2 not_applicable (tier 3, numbers hedge_mismatch)",
 "trace": {"subclaims": [{"id": "SC1", "text": "...", "entity": "Phone X", "comparator": "Phone W", "metric": "battery life", "quantity": "twice as long", "condition": "everyday use", "time": ""}],
           "decomposition": {"mode": "llm", "faithful": [0.997], "complete": 0.997},
           "passages": {"P1": {"source_tier": 1, "tier": 1, "tier_how": "registry", "judgments": [...]}},
           "evidence": [{"sc": "SC1", "pid": "P1", "tier": 1, "q_check": "contradicts", "mismatch": "quantity", "applies": false, "stance": "refutes", "confidence": 0.9, "rel": "refutes"}],
           "per_subclaim": {"SC1": ["Refuted", 0.9, ["P1"], 0.0, 0.9]}, "passage_relations": {"P1": "refutes"}, "rules": {...}},
 "usage": [{"model": "claude-opus-5-5", "input_tokens": 912, "output_tokens": 640, "latency_s": 7.1, "cached": false}],
 "error": null, "seconds": 9.4}
```

**Seed record** (`data/seeds.jsonl`). Format example only: the product is fictional, and real seeds use real excerpts and URLs.

```json
{"seed_id": "s01", "claim": "The Phone X battery lasts twice as long as the Phone W battery in everyday use.", "label": "Refuted",
 "claim_date": "2024-10-01", "edge_cases": ["comparison"],
 "passages": [
  {"role": "key", "stance": "refutes", "tier": 1, "text": "In our mixed-use battery test the Phone X ran 13.1 h vs 9.4 h for the Phone W (+39%).", "source": "example-lab.com", "url": "https://example-lab.com/phone-x-review", "date": "2024-09-20"},
  {"role": "contra", "stance": "supports", "tier": 2, "text": "...", "source": "...", "url": "...", "date": "..."},
  {"role": "mismatch", "mismatch": "quantity", "stance": "supports", "tier": 3, "text": "Phone X delivers up to 2x the battery life.", "source": "phonex.com", "url": "...", "date": "2024-09-10"},
  {"role": "outdated", "stance": "supports", "tier": 1, "text": "...", "source": "...", "url": "...", "date": "2022-01-15"},
  {"role": "low_tier", "stance": "refutes", "tier": 4, "text": "...", "source": "reddit.com", "url": "...", "date": "..."},
  {"role": "distractor", "stance": null, "tier": 2, "text": "...", "source": "...", "url": "...", "date": "..."}]}
```

**Annotation sheet** (`data/annotation/sheet_A.csv`): one `pid = CLAIM` row per claim (fill `label`, `edge_cases`), then one row per passage (fill `tier`, `relation`, `decisive`). **Gold decomposition sheet** (`decomp_A.csv`): columns `claim_id, claim, text, entity, comparator, metric, quantity, condition, time`, one row per gold sub-claim.

## 7. Colab workflow (how every command in this plan runs)

1. On the laptop: edit, `git commit`, `git push`.
2. On Colab: run the session cell once per runtime. Then `sh("git pull -q && python -m pytest tests/test_x.py -v -p no:cacheprovider")`.
3. Long jobs: `bg("python -m rc.run ...", "name")`, then `poll("name")` until the log shows `JOB_DONE`, then `save("results: ...")`. `poll` sleeps at most 15 minutes and checkpoints the cache to git, so a dead runtime loses nothing that was already cached.
4. On the laptop: `git pull` to get results.
5. Runtime: CPU works for everything. S1/S2 load DeBERTa for the decomposition check, which takes about 1 s per claim on CPU, so use a GPU (T4) for parameter sweeps, B2 and Task 22.

---

## Task 1: Repository, Colab session and dataset schema

**Owner:** Arjun · **When:** Thu 11/19

**Files:**
- Create: `requirements.txt`, `.gitignore`, `colab/cells/01_session.py`, `colab/make_notebook.py`, `rc/__init__.py` (empty), `rc/data.py`
- Test: `tests/test_data.py`

**Interfaces:**
- Produces: `rc.data` with `LABELS`, `RELATIONS`, `TIERS`, `HIGH_TIER = 2`, `EDGE_CASES` (11 tags), `ATTRS = [entity, comparator, metric, quantity, condition, time]`, `load_jsonl(path) -> list[dict]`, `save_jsonl(rows, path)`, `public_view(claim) -> dict`, and `validate(claim, gold=True) -> claim` (raises `ValueError`). Colab helpers `secret`, `sh(cmd) -> int`, `bg(cmd, log)`, `poll(log, wait_min=10)`, `save(msg)`, plus env `RC_CACHE=/content/rc/cache`.

- [ ] **Step 1: Initialise git in the project folder (laptop)**

```bash
cd /Users/arjunbajpai/Acads/2-1/genai/project
git init -b main
mkdir -p rc tests colab/cells docs data results cache && touch rc/__init__.py
```

Create `requirements.txt`:

```text
anthropic>=2.10
httpx
matplotlib
pytest
# B2 also needs torch + transformers: preinstalled on Colab (verified: torch 2.14.1, transformers 5.22.1)
```

Create `.gitignore`:

```text
__pycache__/
.pytest_cache/
.venv/
.DS_Store
.env
.claude/settings.local.json
data/raw/
cache/**/*.tmp
```

- [ ] **Step 2: Create the private GitHub repo.** Confirm the owner account with Arjun first; this is outward-facing. If `gh` is installed and logged in: `gh repo create realitycheck --private --source . --remote origin`. Otherwise create a private, empty `realitycheck` repo on github.com and run `git remote add origin https://github.com/<owner>/realitycheck.git`. Add Jane and Akshat as collaborators.

- [ ] **Step 3: Colab Secrets** (key icon; notebook access on). Each teammate adds them in their own Colab:
  - `ANTHROPIC_API_KEY`: the team key, with a spend limit set in the Console;
  - `GH_TOKEN`: a fine-grained GitHub token. Repository access: only `realitycheck`. Permissions: Contents, read and write.

- [ ] **Step 4: Write `colab/cells/01_session.py`** and replace `OWNER` with the account from Step 2:

```python
# === RealityCheck session: run first on every fresh runtime (secrets, repo, dependencies, tests, helpers) ===
import datetime, os, subprocess, threading, time

REPO = "github.com/OWNER/realitycheck.git"  # Task 1 Step 4 replaces OWNER with the GitHub account that owns the repo
RC, WORK = "/content/rc", "/content/work"
os.makedirs(WORK, exist_ok=True)


def secret(name, timeout=30):
    """Read a Colab Secret on a thread, so a remotely driven notebook never hangs on the access prompt."""
    box = {}

    def get():
        try:
            from google.colab import userdata
            box["v"] = userdata.get(name)
        except Exception as e:
            box["e"] = e

    t = threading.Thread(target=get, daemon=True)
    t.start()
    t.join(timeout)
    return (box.get("v") or "").strip()


os.environ["ANTHROPIC_API_KEY"] = secret("ANTHROPIC_API_KEY")
os.environ["RC_CACHE"] = f"{RC}/cache"  # committed to git: the whole team shares it and reruns cost nothing
if not os.path.exists(RC):
    subprocess.run(f"git clone -q https://{secret('GH_TOKEN')}@{REPO} {RC}", shell=True, check=True)


def sh(cmd):
    """Run a command in the repo; print the last 6000 characters of output; return the exit code."""
    r = subprocess.run(cmd, shell=True, cwd=RC, capture_output=True, text=True)
    print((r.stdout + r.stderr)[-6000:])
    return r.returncode


def bg(cmd, log):
    """Start a long job in the background (log in /content/work/<log>.log); follow it with poll(log). Never re-run a launch cell."""
    subprocess.Popen(f'cd {RC} && nohup sh -c "{cmd}; echo JOB_DONE" > {WORK}/{log}.log 2>&1 &', shell=True)


def save(msg):
    """Commit everything new (cache, data, results) and push. Call after every job: the runtime dies when the laptop sleeps.
    Code is edited on the laptop, never on Colab, so this never commits half-edited code."""
    sh(f'git add -A && git commit -qm "{msg}"; git pull -q --rebase --autostash && git push -q')


def poll(log, wait_min=10):
    """Wait up to wait_min minutes (max 15) for JOB_DONE, checkpoint to git, then show the end of the log."""
    path, t0 = f"{WORK}/{log}.log", time.time()
    while time.time() - t0 < min(wait_min, 15) * 60:
        if os.path.exists(path) and "JOB_DONE" in open(path).read():
            break
        time.sleep(20)
    save(f"checkpoint: {log}")
    print(datetime.datetime.now(datetime.UTC).strftime("%H:%M UTC"), "|", log)
    print("".join(open(path).readlines()[-15:]) if os.path.exists(path) else "no log yet")


sh('git config user.name "RealityCheck Colab" && git config user.email "realitycheck-colab@users.noreply.github.com"')
sh("git pull -q && pip install -q -r requirements.txt && python -m pytest -q -p no:cacheprovider | tail -2")
print("API key set:", bool(os.environ["ANTHROPIC_API_KEY"]), "| GPU:",
      subprocess.run("nvidia-smi -L", shell=True, capture_output=True, text=True).stdout.strip() or "none (CPU runtime)")
```

- [ ] **Step 5: Write `colab/make_notebook.py`**

```python
"""Build colab/realitycheck.ipynb from colab/cells/*.py (name order), so the notebook never drifts from the repo.
Code is not copied in: the session cell clones the repo. Regenerate on Colab after editing a cell file:
sh("python colab/make_notebook.py"); save("regenerate notebook")"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
INTRO = """# RealityCheck on Colab (generated by `colab/make_notebook.py`; edit the repo, not this notebook)

1. Secrets (key icon, notebook access on): `ANTHROPIC_API_KEY`, and `GH_TOKEN` (a fine-grained token with contents read/write on the repo).
2. Run the session cell. It clones or pulls the repo into `/content/rc`, installs dependencies and runs the tests.
3. Run plan commands with `sh("...")` (short) or `bg("...", "name")` then `poll("name")` (long). Call `save("message")` after each job.
4. Use a GPU runtime only for B2 and the open-weight model (`02_gpu` cell). Everything else runs on a CPU runtime."""


def cell(src, kind="code"):
    c = {"cell_type": kind, "metadata": {}, "source": src.splitlines(keepends=True)}
    if kind == "code":
        c.update(execution_count=None, outputs=[])
    return c


cells = [cell(INTRO, "markdown")] + [cell(p.read_text().rstrip("\n")) for p in sorted((ROOT / "colab" / "cells").glob("*.py"))]
nb = {"cells": cells, "nbformat": 4, "nbformat_minor": 0,
      "metadata": {"colab": {"provenance": []}, "kernelspec": {"name": "python3", "display_name": "Python 3"},
                   "language_info": {"name": "python"}}}
(ROOT / "colab" / "realitycheck.ipynb").write_text(json.dumps(nb, indent=1))
print(len(cells), "cells ->", ROOT / "colab" / "realitycheck.ipynb")
```

- [ ] **Step 6: Write the failing test `tests/test_data.py`**

```python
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
```

- [ ] **Step 7: Commit, push, run the session on Colab**

```bash
git add -A && git commit -m "chore: repo skeleton, Colab session, failing schema test" && git push -u origin main
```

In Colab, paste `colab/cells/01_session.py` into the first cell and run it. Then run `sh("python -m pytest tests/test_data.py -v -p no:cacheprovider")`. Expected: FAIL, `ModuleNotFoundError: No module named 'rc.data'`.

- [ ] **Step 8: Implement `rc/data.py`**

```python
"""Dataset schema: label vocabularies, JSONL I/O, validation, and the model-facing view of a claim."""
import json
from pathlib import Path

LABELS = ["Supported", "Refuted", "Conflicting", "NEE"]
RELATIONS = ["supports", "refutes", "not_applicable", "irrelevant"]
# 1 independent test / peer-reviewed / official scientific body, 2 reputable news / fact-checker,
# 3 manufacturer or other interested party, 4 forum / social media / blog / unknown
TIERS = [1, 2, 3, 4]
HIGH_TIER = 2  # tiers <= HIGH_TIER are "reliable": the S2 aggregator and the annotation guidelines both use this cut
EDGE_CASES = [
    "condition_mismatch", "entity_version_mismatch", "quantity_mismatch", "partial_support",
    "conflict_equal_tier", "conflict_mixed_tier", "low_reliability_only",
    "topical_distractor", "outdated_evidence", "comparison", "multi_part",
]
# typed fields of a sub-claim, and of what a passage measured for it (rc/structured.py, gold decompositions)
ATTRS = ["entity", "comparator", "metric", "quantity", "condition", "time"]
PUBLIC_PASSAGE_KEYS = ("pid", "text", "source", "url", "date")


def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def save_jsonl(rows, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def public_view(claim):
    """The only thing a strategy may see. Gold fields (label, tier, relation, decisive, edge_cases, meta) stay out."""
    return {
        "id": claim["id"],
        "claim": claim["claim"],
        "claim_date": claim.get("claim_date"),
        "passages": [{k: p.get(k) for k in PUBLIC_PASSAGE_KEYS} for p in claim["passages"]],
    }


def validate(claim, gold=True):
    """Raise ValueError on a malformed record. gold=False skips annotation fields (pre-annotation candidates)."""
    errs = [f"missing {k}" for k in ("id", "claim", "passages") if not claim.get(k)]
    pids = [p.get("pid") for p in claim.get("passages", [])]
    if len(set(pids)) != len(pids):
        errs.append("duplicate pid")
    if gold:
        if claim.get("label") not in LABELS:
            errs.append(f"bad label {claim.get('label')!r}")
        unknown = set(claim.get("edge_cases", [])) - set(EDGE_CASES)
        if unknown:
            errs.append(f"unknown edge cases {sorted(unknown)}")
        for p in claim.get("passages", []):
            if p.get("relation") not in RELATIONS:
                errs.append(f"{p.get('pid')}: bad relation {p.get('relation')!r}")
            if p.get("tier") not in TIERS:
                errs.append(f"{p.get('pid')}: bad tier {p.get('tier')!r}")
            if not isinstance(p.get("decisive"), bool):
                errs.append(f"{p.get('pid')}: decisive must be true/false")
    if errs:
        raise ValueError(f"{claim.get('id')}: " + "; ".join(errs))
    return claim
```

- [ ] **Step 9: Push and run on Colab.** `git add rc/data.py && git commit -m "feat: dataset schema" && git push`; `sh("git pull -q && python -m pytest tests/test_data.py -v -p no:cacheprovider")`. Expected: `2 passed`.

- [ ] **Step 10: Generate the notebook on Colab.** `sh("python colab/make_notebook.py"); save("chore: generated Colab notebook")`. Expected: `2 cells -> /content/rc/colab/realitycheck.ipynb`. Teammates then open it via Colab → File → Open notebook → GitHub. On the laptop, `git pull`.

## Task 2: Cached LLM client

**Owner:** Arjun · **When:** Thu 11/19

**Files:**
- Create: `rc/llm.py`
- Test: `tests/test_llm.py`

**Interfaces:**
- Consumes: env `RC_CACHE`, `ANTHROPIC_API_KEY`; optional `RC_OPENAI_BASE_URL`, `RC_OPENAI_API_KEY`.
- Produces: `chat_json(model, system, user, schema, effort="medium") -> (output: dict, usage: dict)`. `usage` has `input_tokens`, `output_tokens`, `model`, `latency_s`, `cached`. Models named `claude-*` go to the Anthropic SDK; anything else goes to an OpenAI-compatible `/chat/completions`. Raises `Refusal` or `RuntimeError` (max_tokens); nothing is cached on failure.

- [ ] **Step 1: Write the failing test `tests/test_llm.py`**

```python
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
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'llm' from 'rc'`.

- [ ] **Step 3: Implement `rc/llm.py`**

```python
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
```

- [ ] **Step 4: Push and run on Colab.** Expected: `1 passed`.

- [ ] **Step 5: First real Claude call** (under $0.01). Run in a Colab cell:

```python
import sys; sys.path.insert(0, RC)
from rc.llm import chat_json
schema = {"type": "object", "additionalProperties": False, "required": ["answer"],
          "properties": {"answer": {"type": "string", "enum": ["yes", "no"]}}}
print(chat_json("claude-opus-5-5", "Answer the question.", "Is the Moon larger than the Earth?", schema, "low"))
print(chat_json("claude-opus-5-5", "Answer the question.", "Is the Moon larger than the Earth?", schema, "low")[1]["cached"])
```

Expected: `({'answer': 'no'}, {... 'cached': False})`, then `True`. A 400 that mentions `output_config` means the SDK is older than 2.10: run `sh("pip install -U anthropic")`.

- [ ] **Step 6: Commit.** `save("feat: cached structured-output LLM client")`; on the laptop, `git pull`.

## Task 3: Deterministic quantity comparison

**Owner:** Arjun · **When:** Fri 11/20

**Files:**
- Create: `rc/quantity.py`
- Test: `tests/test_quantity.py`

**Interfaces:**
- Produces: `parse(text) -> {kind: "ratio"|"value", value: float, hedge: "exact"|"up_to"|"at_least"|"about", unit: str} | None`; `compare(claimed, measured, tol=0.10) -> "match"|"contradicts"|"hedge_mismatch"|"incomparable"`; `TOL`. Used by `structured.analyze` (Task 8) and `metrics.field_ok` (Task 5).

- [ ] **Step 1: Write the failing test `tests/test_quantity.py`** (it encodes the guideline's number rules)

```python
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
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ModuleNotFoundError: No module named 'rc.quantity'`.

- [ ] **Step 3: Implement `rc/quantity.py`**

```python
"""Deterministic quantity parsing and comparison: the LLM only extracts quantity phrases, this code compares them.

parse("twice as long")    -> {"kind": "ratio", "value": 2.0, "hedge": "exact", "unit": ""}
parse("up to 40% faster") -> {"kind": "ratio", "value": 1.4, "hedge": "up_to", "unit": ""}
parse("13.1 hours")       -> {"kind": "value", "value": 13.1, "hedge": "exact", "unit": "h"}
compare(claimed, measured) -> "match" | "contradicts" | "hedge_mismatch" | "incomparable"
"""
import re

TOL = 0.10  # relative tolerance (annotation guidelines Step 3); doubled when the claim says "about"
NUM = r"(\d+(?:[.,]\d+)*)"
WORD_RATIOS = {"twice": 2.0, "double": 2.0, "doubles": 2.0, "doubled": 2.0, "two times": 2.0, "triple": 3.0,
               "tripled": 3.0, "three times": 3.0, "four times": 4.0, "half": 0.5, "halved": 0.5}
HEDGES = [("up_to", r"\b(up to|as much as|as high as|as many as|a maximum of|max(imum)?)\b"),
          ("at_least", r"\b(at least|no less than|in excess of|more than(?=\s*\d)|over(?=\s*\d))"),
          ("about", r"(\b(about|around|roughly|approximately|nearly|almost|close to)\b|~)")]
UP = r"\b(longer|more|faster|higher|greater|larger|bigger|better|increase[sd]?|improve[sd]?|boost(s|ed)?)\b"
DOWN = r"\b(shorter|less|fewer|slower|lower|smaller|worse|decrease[sd]?|reduce[sd]?|drop(s|ped)?)\b"
UNITS = {"hours": "h", "hour": "h", "hrs": "h", "hr": "h", "minutes": "min", "minute": "min", "mins": "min",
         "seconds": "s", "second": "s", "sec": "s", "days": "day"}


def _num(s):
    return float(s.replace(",", ""))


def parse(text):
    """Quantity phrase -> {kind: ratio|value, value, hedge: exact|up_to|at_least|about, unit}, or None."""
    t = (text or "").lower().strip()
    if not t:
        return None
    hedge = next((h for h, rx in HEDGES if re.search(rx, t)), "exact")
    q = lambda kind, value, unit="": {"kind": kind, "value": value, "hedge": hedge, "unit": unit}
    m = re.search(NUM + r"\s*(?:x|×|times|-?fold)(?![a-z])", t)
    if m:
        return q("ratio", _num(m.group(1)))
    for word, ratio in WORD_RATIOS.items():
        if re.search(rf"\b{word}\b", t):
            return q("ratio", ratio)
    m = re.search(NUM + r"\s*(?:%|percent|per cent)", t)
    if m:
        p = _num(m.group(1)) / 100
        if re.search(UP, t):
            return q("ratio", 1 + p)
        if re.search(DOWN, t):
            return q("ratio", 1 - p)
        return q("value", p * 100, "%")
    m = re.search(NUM + r"\s*([a-zµ°]+)?", t)
    if m:
        unit = m.group(2) or ""
        return q("value", _num(m.group(1)), UNITS.get(unit, unit))
    return None


def _close(c, m, tol):
    shift = 1.0 if c["kind"] == "ratio" else 0.0  # ratios are compared on the change: 2x vs 1.9x is +100% vs +90%
    a, b = c["value"] - shift, m["value"] - shift
    return "match" if abs(a - b) <= tol * max(abs(a), 0.05) else "contradicts"


def compare(claimed, measured, tol=TOL):
    c, m = parse(claimed), parse(measured)
    if not c or not m or c["kind"] != m["kind"] or c["unit"] != m["unit"]:
        return "incomparable"
    if c["hedge"] == "up_to":  # a claimed maximum is only checked against a measured maximum
        return _close(c, m, tol) if m["hedge"] == "up_to" else "incomparable"
    if m["hedge"] == "up_to":  # a best case ("up to 2x") never verifies a typical claim
        return "hedge_mismatch"
    if c["hedge"] == "at_least":
        return "match" if m["value"] >= c["value"] * (1 - tol) else "contradicts"
    return _close(c, m, 2 * tol if c["hedge"] == "about" else tol)
```

- [ ] **Step 4: Push and run on Colab.** `sh("git pull -q && python -m pytest tests/test_quantity.py -v -p no:cacheprovider")`. Expected: `22 passed`.

- [ ] **Step 5: Commit.** `git commit -m "feat: deterministic quantity parsing and comparison"`, push.

## Task 4: Source reliability registry

**Owner:** Arjun (code); Jane reviews and extends the domain lists for the seed sources · **When:** Fri 11/20

**Files:**
- Create: `rc/sources.py`
- Test: `tests/test_sources.py`

**Interfaces:**
- Produces: `lookup(domain) -> int | None`, `interested(domain, entities) -> bool`, `tier(domain, entities, llm_tier) -> (tier, how)` with `how` ∈ {`registry`, `interested`, `llm`}.

- [ ] **Step 1: Write the failing test `tests/test_sources.py`**

```python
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
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ModuleNotFoundError: No module named 'rc.sources'`.

- [ ] **Step 3: Implement `rc/sources.py`**

```python
"""Source reliability tiers. A curated registry decides for known sites, a conflict-of-interest rule catches makers
reporting on their own products, and the LLM's guess is only the fallback for unknown sites.

tier(domain, entities, llm_tier) -> (tier, how), how in {"registry", "interested", "llm"}
"""
TIER1 = ["who.int", "cdc.gov", "fda.gov", "nih.gov", "ncbi.nlm.nih.gov", "ema.europa.eu", "nasa.gov", "noaa.gov",
         "ipcc.ch", "nature.com", "science.org", "thelancet.com", "nejm.org", "bmj.com", "jamanetwork.com",
         "cochranelibrary.com", "sciencedirect.com", "springer.com", "wiley.com", "plos.org", "cell.com",
         "notebookcheck.net", "gsmarena.com", "consumerreports.org", "rtings.com", "anandtech.com", "dxomark.com"]
TIER2 = ["reuters.com", "apnews.com", "afp.com", "bbc.com", "bbc.co.uk", "nytimes.com", "washingtonpost.com",
         "theguardian.com", "npr.org", "theverge.com", "arstechnica.com", "wired.com", "cnet.com", "engadget.com",
         "tomshardware.com", "techcrunch.com", "politifact.com", "factcheck.org", "snopes.com", "fullfact.org",
         "healthfeedback.org", "sciencefeedback.co", "statnews.com", "scientificamerican.com", "newscientist.com",
         "arxiv.org", "medrxiv.org", "biorxiv.org"]
TIER3 = ["prnewswire.com", "businesswire.com", "globenewswire.com"]  # press-release wires: always an interested party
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
```

- [ ] **Step 4: Push and run on Colab.** Expected: `2 passed`.

- [ ] **Step 5: Jane adds every domain used by the seeds** (Task 13) to the right list before `freeze-v1`, with one commit per batch: `git commit -m "data: registry domains for seeds"`. The registry must be final before the test set is frozen. Adding domains after seeing test results would leak.

## Task 5: Metrics (outcome, trajectory, decomposition)

**Owner:** Arjun · **When:** Fri 11/20

**Files:**
- Create: `rc/metrics.py`
- Test: `tests/test_metrics.py`

**Interfaces:**
- Consumes: `rc.data.LABELS`, `ATTRS`; `rc.quantity.parse`.
- Produces:
  - `prf`, `accuracy`, `macro_f1`, `false_verdict_rate`;
  - `risk_coverage(gold, pred, conf) -> ([(coverage, risk)], aurc)`, `selective_accuracy`;
  - `bootstrap_diff(gold, a, b, metric=macro_f1, n=2000, seed=0) -> (diff, lo, hi)`, `cohen_kappa`;
  - `right_for_right_reason(claim, pred)`, `outcome(claims, preds)`, `trajectory(claims, preds)`, `by_edge_case(claims, preds)`;
  - `token_f1`, `align(gold, pred)`, `field_ok(field, gold, pred)`, `decomposition_scores(gold_by_id, preds)`.

- [ ] **Step 1: Write the failing test `tests/test_metrics.py`**

```python
import pytest

from rc import metrics

GOLD = ["Supported", "Refuted", "NEE", "NEE", "Conflicting", "Refuted"]
PRED = ["Supported", "Refuted", "Supported", "NEE", "Refuted", "Refuted"]


def test_outcome_metrics_by_hand():
    # per-class F1: Supported 2/3, Refuted 0.8, Conflicting 0, NEE 2/3
    assert metrics.macro_f1(GOLD, PRED) == pytest.approx((2 / 3 + 0.8 + 0 + 2 / 3) / 4)
    assert metrics.false_verdict_rate(GOLD, PRED) == 0.5
    assert metrics.accuracy(GOLD, PRED) == pytest.approx(4 / 6)


def test_risk_coverage():
    points, aurc = metrics.risk_coverage(["A", "B", "C"], ["A", "X", "C"], [0.9, 0.1, 0.5])
    assert points == [(1 / 3, 0.0), (2 / 3, 0.0), (1.0, pytest.approx(1 / 3))]
    assert aurc == pytest.approx(1 / 9)
    assert metrics.selective_accuracy(["A", "B", "C"], ["A", "X", "C"], [0.9, 0.1, 0.5], 0.5) == 1.0


def test_kappa_and_bootstrap():
    assert metrics.cohen_kappa(["a", "a", "b", "b"], ["a", "a", "b", "b"]) == 1.0
    assert metrics.cohen_kappa(["a", "b", "a", "b"], ["a", "a", "b", "b"]) == 0.0
    d, lo, hi = metrics.bootstrap_diff(GOLD, PRED, PRED, n=200)
    assert d == lo == hi == 0.0


def test_right_for_right_reason():
    claim = {"label": "Supported", "passages": [{"pid": "P1", "decisive": True, "relation": "supports"},
                                                  {"pid": "P2", "decisive": False, "relation": "not_applicable"}]}
    assert metrics.right_for_right_reason(claim, {"label": "Supported", "cited": ["P1"]})
    assert not metrics.right_for_right_reason(claim, {"label": "Supported", "cited": ["P1", "P2"]})
    assert not metrics.right_for_right_reason(claim, {"label": "Supported", "cited": []})


def test_decomposition_scores():
    gold = {"c1": [{"text": "Phone X battery lasts twice as long as Phone W", "entity": "Phone X", "comparator": "Phone W",
                    "metric": "battery life", "quantity": "twice as long", "condition": "", "time": ""},
                   {"text": "Phone X charges fully in 30 minutes", "entity": "Phone X", "comparator": "",
                    "metric": "charging time", "quantity": "30 minutes", "condition": "", "time": ""}]}
    pred = [{"id": "c1", "trace": {"subclaims": [
        {"text": "The Phone X battery lasts twice as long as the Phone W battery", "entity": "Phone X",
         "comparator": "Phone W", "metric": "battery life", "quantity": "2x", "condition": "", "time": ""},
        {"text": "Phone X is waterproof", "entity": "Phone X", "comparator": "", "metric": "water resistance",
         "quantity": "", "condition": "", "time": ""}]}}]
    s = metrics.decomposition_scores(gold, pred)
    assert (s["subclaim_precision"], s["subclaim_recall"]) == (0.5, 0.5)   # the charging part was missed, one invented
    assert s["quantity_accuracy"] == 1.0                                      # "2x" and "twice as long" are the same ratio
    assert s["decomposition_exact"] == 0.0
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'metrics'`.

- [ ] **Step 3: Implement `rc/metrics.py`**

```python
"""Outcome + trajectory metrics. Pure stdlib so they run anywhere.

gold/pred are parallel lists of labels from rc.data.LABELS; conf is a parallel list of floats.
"""
import random
import re
from collections import Counter, defaultdict

from rc import quantity
from rc.data import ATTRS, LABELS


def prf(gold, pred, label):
    tp = sum(g == label and p == label for g, p in zip(gold, pred))
    fp = sum(g != label and p == label for g, p in zip(gold, pred))
    fn = sum(g == label and p != label for g, p in zip(gold, pred))
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return prec, rec, f1


def accuracy(gold, pred):
    return sum(g == p for g, p in zip(gold, pred)) / len(gold) if gold else 0.0


def macro_f1(gold, pred):
    return sum(prf(gold, pred, lab)[2] for lab in LABELS) / len(LABELS)


def false_verdict_rate(gold, pred):
    """Of the claims whose gold label is NEE, the share given Supported or Refuted."""
    nee = [p for g, p in zip(gold, pred) if g == "NEE"]
    return sum(p in ("Supported", "Refuted") for p in nee) / len(nee) if nee else 0.0


def risk_coverage(gold, pred, conf):
    """Answer the k most confident claims, k = 1..n. Returns [(coverage, risk)] and AURC (mean risk; lower is better)."""
    order = sorted(range(len(gold)), key=lambda i: -conf[i])
    points, wrong = [], 0
    for k, i in enumerate(order, 1):
        wrong += gold[i] != pred[i]
        points.append((k / len(order), wrong / k))
    return points, (sum(r for _, r in points) / len(points) if points else 0.0)


def selective_accuracy(gold, pred, conf, coverage):
    points, _ = risk_coverage(gold, pred, conf)
    return 1 - next(r for c, r in points if c >= coverage - 1e-9)


def bootstrap_diff(gold, pred_a, pred_b, metric=macro_f1, n=2000, seed=0):
    """Paired bootstrap over claims of metric(a) - metric(b). Returns (observed diff, 2.5th pct, 97.5th pct)."""
    rng = random.Random(seed)
    idx = range(len(gold))
    diffs = []
    for _ in range(n):
        s = [rng.choice(idx) for _ in idx]
        g = [gold[i] for i in s]
        diffs.append(metric(g, [pred_a[i] for i in s]) - metric(g, [pred_b[i] for i in s]))
    diffs.sort()
    return metric(gold, pred_a) - metric(gold, pred_b), diffs[int(0.025 * n)], diffs[int(0.975 * n) - 1]


def cohen_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def right_for_right_reason(claim, pred):
    """Correct label AND (gold NEE, or cites >= 1 decisive passage and no passage annotated irrelevant/not_applicable)."""
    if pred["label"] != claim["label"]:
        return False
    if claim["label"] == "NEE":
        return True
    decisive = {p["pid"] for p in claim["passages"] if p["decisive"]}
    bad = {p["pid"] for p in claim["passages"] if p["relation"] in ("irrelevant", "not_applicable")}
    cited = set(pred["cited"])
    return bool(cited & decisive) and not cited & bad


def outcome(claims, preds):
    gold = [c["label"] for c in claims]
    pred = [p["label"] for p in preds]
    conf = [p["confidence"] for p in preds]
    per = {lab: prf(gold, pred, lab) for lab in LABELS}
    _, aurc = risk_coverage(gold, pred, conf)
    return {
        "n": len(gold),
        "errors": sum(p.get("error") is not None for p in preds),
        "accuracy": accuracy(gold, pred),
        "macro_f1": macro_f1(gold, pred),
        **{f"recall_{lab}": per[lab][1] for lab in LABELS},
        "nee_precision": per["NEE"][0],
        "nee_recall": per["NEE"][1],
        "false_verdict_rate": false_verdict_rate(gold, pred),
        "conflicting_f1": per["Conflicting"][2],
        "aurc": aurc,
        "sel_acc@50": selective_accuracy(gold, pred, conf, 0.5),
        "sel_acc@80": selective_accuracy(gold, pred, conf, 0.8),
        "rfrr": sum(right_for_right_reason(c, p) for c, p in zip(claims, preds)) / len(claims),
    }


def trajectory(claims, preds):
    """Intermediate-step quality for runs whose trace has passage_relations (S1/S2): relation-judge accuracy and
    tier accuracy against annotations, plus how often the decomposition fell back, numbers decided a relation, and
    the registry (not the LLM) set the tier."""
    pairs, tiers, modes, qchecks, hows = [], [], [], [], []
    for c, p in zip(claims, preds):
        tr = p.get("trace", {})
        rels = tr.get("passage_relations")
        if not rels:
            continue
        outs = tr.get("passages", {})
        modes.append(tr.get("decomposition", {}).get("mode"))
        qchecks += [e["q_check"] for e in tr.get("evidence", [])]
        for g in c["passages"]:
            pairs.append((g["relation"], rels.get(g["pid"], "irrelevant")))
            if g["pid"] in outs:
                tiers.append((g["tier"], outs[g["pid"]].get("tier", outs[g["pid"]].get("source_tier"))))
                hows.append(outs[g["pid"]].get("tier_how"))
    if not pairs:
        return {}
    gold, pred = [g for g, _ in pairs], [p for _, p in pairs]
    out = {"relation_pairs": len(pairs), "relation_accuracy": accuracy(gold, pred)}
    for rel in ("supports", "refutes", "not_applicable", "irrelevant"):
        out[f"relation_recall_{rel}"] = prf(gold, pred, rel)[1]
    out["tier_accuracy"] = accuracy([g for g, _ in tiers], [p for _, p in tiers])
    out["tier_from_registry"] = hows.count("registry") / len(hows) if hows else 0.0
    out["decomp_fallback_rate"] = modes.count("fallback") / len(modes)
    decided = ("match", "contradicts", "hedge_mismatch")
    out["quantity_decided"] = sum(q in decided for q in qchecks) / len(qchecks) if qchecks else 0.0
    return out


def _tokens(s):
    return re.findall(r"[a-z0-9.]+", (s or "").lower())


def token_f1(a, b):
    ta, tb = _tokens(a), _tokens(b)
    if not ta and not tb:
        return 1.0
    common = sum((Counter(ta) & Counter(tb)).values())
    if not common:
        return 0.0
    p, r = common / len(tb), common / len(ta)
    return 2 * p * r / (p + r)


def align(gold, pred, min_f1=0.5):
    """Greedy one-to-one alignment of predicted to gold sub-claims by token F1 of their text."""
    scored = sorted(((token_f1(g["text"], p["text"]), i, j) for i, g in enumerate(gold) for j, p in enumerate(pred)),
                    reverse=True)
    used_g, used_p, out = set(), set(), []
    for f, i, j in scored:
        if f >= min_f1 and i not in used_g and j not in used_p:
            used_g.add(i)
            used_p.add(j)
            out.append((gold[i], pred[j]))
    return out


def field_ok(field, gold, pred):
    """Quantities are compared after parsing ("2x" == "twice"); other fields by token F1 >= 0.5; empty == empty."""
    if field == "quantity":
        g, p = quantity.parse(gold), quantity.parse(pred)
        if g and p:
            return (g["kind"], g["hedge"], g["unit"]) == (p["kind"], p["hedge"], p["unit"]) and \
                abs(g["value"] - p["value"]) <= 0.01 * max(abs(g["value"]), 1e-9)
    return token_f1(gold, pred) >= 0.5


def decomposition_scores(gold_by_id, preds):
    """Decomposition quality vs gold sub-claims: sub-claim precision/recall/F1 after alignment, per-field accuracy over
    aligned pairs, and the share of claims decomposed exactly (same count, all aligned, all fields right)."""
    n_gold = n_pred = n_match = 0
    hits, exact = defaultdict(list), []
    for p in preds:
        gold = gold_by_id.get(p["id"])
        if gold is None:
            continue
        pred = p.get("trace", {}).get("subclaims", [])
        pairs = align(gold, pred)
        n_gold, n_pred, n_match = n_gold + len(gold), n_pred + len(pred), n_match + len(pairs)
        oks = []
        for g, q in pairs:
            for f in ATTRS:
                ok = field_ok(f, g.get(f, ""), q.get(f, ""))
                hits[f].append(ok)
                oks.append(ok)
        exact.append(len(pairs) == len(gold) == len(pred) and all(oks))
    prec = n_match / n_pred if n_pred else 0.0
    rec = n_match / n_gold if n_gold else 0.0
    return {"claims": len(exact), "subclaim_precision": prec, "subclaim_recall": rec,
            "subclaim_f1": 2 * prec * rec / (prec + rec) if prec + rec else 0.0,
            **{f"{f}_accuracy": sum(v) / len(v) for f, v in hits.items()},
            "decomposition_exact": sum(exact) / len(exact) if exact else 0.0}


def by_edge_case(claims, preds):
    """{edge_case: (n, accuracy)}; claims with no tag go under 'none'."""
    groups = defaultdict(list)
    for c, p in zip(claims, preds):
        for tag in c.get("edge_cases") or ["none"]:
            groups[tag].append(c["label"] == p["label"])
    return {t: (len(v), sum(v) / len(v)) for t, v in sorted(groups.items())}
```

- [ ] **Step 4: Push and run on Colab.** Expected: `5 passed`.

- [ ] **Step 5: Commit.** `git commit -m "feat: outcome, trajectory and decomposition metrics"`, push.

## Task 6: Robustness transforms

**Owner:** Arjun · **When:** Fri 11/20

**Files:**
- Create: `rc/perturb.py`
- Test: `tests/test_perturb.py`

**Interfaces:**
- Produces: `words`, `group(claim)`, `renumber(claim)`, `distractors(claim, pool, k)` (gold `irrelevant`, never from the same seed), `shuffle`, `add_distractors`, `resize`. CLI: `python -m rc.perturb --data --kind {shuffle,distract,size} --k --seed --out`.

- [ ] **Step 1: Write the failing test `tests/test_perturb.py`**

```python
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


def test_resize_keeps_decisive():
    two = perturb.resize(DATA, 2)
    assert all(len(c["passages"]) == 2 for c in two)
    assert any(p["decisive"] for p in two[0]["passages"])
    assert len(perturb.resize([claim("d", "x", ["supports", "supports"])] + DATA, 1)) == 3  # 'd' has 2 decisive: dropped
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'perturb'`.

- [ ] **Step 3: Implement `rc/perturb.py`**

```python
"""Robustness variants of a dataset. Gold annotations travel with each passage; pids are renumbered P1..Pn
so that a passage's id never reveals its original position.

python -m rc.perturb --data data/test.jsonl --kind shuffle --seed 0 --out data/robust/shuffle0.jsonl
python -m rc.perturb --data data/test.jsonl --kind distract --k 3 --out data/robust/distract3.jsonl
python -m rc.perturb --data data/test.jsonl --kind size --k 2 --out data/robust/size2.jsonl
"""
import argparse
import copy
import random
import re

from rc.data import load_jsonl, save_jsonl

STOP = set("a an the of to in on for and or is are was were be by with as at from that this it its than not no".split())


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP


def group(claim):
    """Constructed variants of one seed share passages, so never use one as another's distractor."""
    return (claim.get("meta") or {}).get("seed_id") or claim["id"]


def renumber(claim):
    claim["passages"] = [{**p, "pid": f"P{i}"} for i, p in enumerate(claim["passages"], 1)]
    return claim


def distractors(claim, pool, k):
    """k passages from other claims, most word-overlap with this claim first, re-labelled as gold irrelevant."""
    cw = words(claim["claim"])
    cands = [p for other in pool if group(other) != group(claim) for p in other["passages"]]
    cands.sort(key=lambda p: -len(cw & words(p["text"])) / (len(cw | words(p["text"])) or 1))
    return [{**p, "relation": "irrelevant", "decisive": False} for p in cands[:k]]


def shuffle(claims, seed=0):
    rng = random.Random(seed)
    out = []
    for c in copy.deepcopy(claims):
        rng.shuffle(c["passages"])
        out.append(renumber(c))
    return out


def add_distractors(claims, k, seed=0):
    rng = random.Random(seed)
    out = []
    for c in copy.deepcopy(claims):
        c["passages"] = c["passages"] + distractors(c, claims, k)
        rng.shuffle(c["passages"])
        c["edge_cases"] = sorted(set(c.get("edge_cases", [])) | {"topical_distractor"})
        out.append(renumber(c))
    return out


def resize(claims, n, seed=0):
    """Bundle of exactly n: decisive passages, then other originals, then distractors. Claims with > n decisive are dropped."""
    rng = random.Random(seed)
    out = []
    for c in copy.deepcopy(claims):
        dec = [p for p in c["passages"] if p["decisive"]]
        if len(dec) > n:
            continue
        rest = [p for p in c["passages"] if not p["decisive"]]
        c["passages"] = (dec + rest + distractors(c, claims, n))[:n]
        rng.shuffle(c["passages"])
        out.append(renumber(c))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--kind", required=True, choices=["shuffle", "distract", "size"])
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    claims = load_jsonl(a.data)
    out = {"shuffle": lambda: shuffle(claims, a.seed),
           "distract": lambda: add_distractors(claims, a.k, a.seed),
           "size": lambda: resize(claims, a.k, a.seed)}[a.kind]()
    save_jsonl(out, a.out)
    print(f"{a.kind}: {len(out)}/{len(claims)} claims -> {a.out}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Push and run on Colab.** Expected: `3 passed`.

- [ ] **Step 5: Commit.** `git commit -m "feat: robustness transforms"`, push.

## Task 7: Baselines B0, B1, B2

**Owner:** Arjun (B0, B2); Akshat reviews `LABEL_DEFS` and `B1_SYSTEM` · **When:** Sat 11/21

**Files:**
- Create: `rc/baselines.py`
- Test: `tests/test_baselines.py`

**Interfaces:**
- Produces: `b0(view, cfg)`, `b1(view, cfg)`, `b2(view, cfg)`, each returning `{label, confidence, cited, rationale, trace, usage}`. Also `clamp`, `format_passages`, `nli_probs(pairs, model_name)` (thread-safe; S1/S2 reuse it), `nli_verdict`, and the constants `NLI_MODEL`, `NLI_TAU`, `VERDICT_SCHEMA`.

- [ ] **Step 1: Write the failing test `tests/test_baselines.py`**

```python
from rc import baselines


def test_nli_verdict_rules():
    p = lambda e, c: {"entailment": e, "neutral": 1 - e - c, "contradiction": c}
    assert baselines.nli_verdict(["P1", "P2"], [p(.9, .0), p(.1, .1)]) == ("Supported", .9, ["P1"])
    assert baselines.nli_verdict(["P1", "P2"], [p(.9, .0), p(.0, .7)]) == ("Conflicting", .7, ["P1", "P2"])
    assert baselines.nli_verdict(["P1"], [p(.0, .8)]) == ("Refuted", .8, ["P1"])
    label, conf, cited = baselines.nli_verdict(["P1"], [p(.3, .2)])
    assert (label, round(conf, 2), cited) == ("NEE", .7, [])


def test_b1_drops_hallucinated_pids_and_clamps(monkeypatch):
    monkeypatch.setattr(baselines, "chat_json", lambda *a: (
        {"rationale": "r", "label": "Supported", "confidence": 1.4, "cited": ["P1", "P9"]}, {"input_tokens": 1}))
    view = {"id": "c", "claim": "x", "passages": [{"pid": "P1", "text": "t"}]}
    out = baselines.b1(view, {"model": "m", "effort": "low"})
    assert out["cited"] == ["P1"] and out["confidence"] == 1.0
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'baselines'`.

- [ ] **Step 3: Implement `rc/baselines.py`**

```python
"""Baselines. B0: claim only. B1: one prompt over all evidence. B2: DeBERTa NLI per passage + fixed rules.

Every strategy has the signature fn(view, cfg) -> dict(label, confidence, cited, rationale, trace, usage).
"""
import threading

from rc.data import LABELS
from rc.llm import chat_json

NLI_MODEL = "MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli"
NLI_TAU = 0.5  # fixed rule threshold; tuned once on dev in plan Task 15, then frozen

VERDICT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["rationale", "label", "confidence", "cited"],
    "properties": {
        "rationale": {"type": "string"},
        "label": {"type": "string", "enum": LABELS},
        "confidence": {"type": "number"},
        "cited": {"type": "array", "items": {"type": "string"}},
    },
}

LABEL_DEFS = """Labels:
- Supported: the evidence directly verifies the claim as stated (same entity/version, test condition, quantity and time period).
- Refuted: the evidence directly contradicts the claim as stated.
- Conflicting: reliable evidence that applies to the claim points both ways, and neither side clearly supersedes the other.
- NEE (Not Enough Evidence): evidence is missing, off-target (different product version, test condition, quantity or period), or comes only from unreliable or interested sources (manufacturer, forum, social media).
confidence: your probability (0 to 1) that the label is correct."""

B0_SYSTEM = f"""You assess factual claims about science and consumer technology.
{LABEL_DEFS}
No evidence is provided: answer from your own knowledge. Return cited as an empty list.
Write the rationale (2-3 sentences) before choosing the label."""

B1_SYSTEM = f"""You verify a claim using ONLY the evidence passages provided. Do not use outside knowledge.
{LABEL_DEFS}
cited: the pids (like "P2") of the passages the label rests on; empty for NEE.
Write the rationale (2-4 sentences, naming pids) before choosing the label."""


def clamp(x):
    return min(1.0, max(0.0, float(x)))


def format_passages(passages):
    return "\n\n".join(
        f"[{p['pid']}] source: {p.get('source') or 'unknown'} | url: {p.get('url') or 'none'} | date: {p.get('date') or 'unknown'}\n{p['text']}"
        for p in passages
    )


def _verdict(out, view, usage):
    pids = {p["pid"] for p in view["passages"]}
    return {
        "label": out["label"],
        "confidence": clamp(out["confidence"]),
        "cited": [c for c in out["cited"] if c in pids],
        "rationale": out["rationale"],
        "trace": {},
        "usage": [usage],
    }


def b0(view, cfg):
    out, usage = chat_json(cfg["model"], B0_SYSTEM, f"Claim: {view['claim']}", VERDICT_SCHEMA, cfg["effort"])
    return _verdict({**out, "cited": []}, view, usage)


def b1(view, cfg):
    user = f"Claim: {view['claim']}\nClaim date: {view.get('claim_date') or 'unknown'}\n\nEvidence:\n{format_passages(view['passages'])}"
    out, usage = chat_json(cfg["model"], B1_SYSTEM, user, VERDICT_SCHEMA, cfg["effort"])
    return _verdict(out, view, usage)


_nli, _nli_lock = {}, threading.Lock()


def nli_probs(pairs, model_name=NLI_MODEL):
    """pairs: [(premise, hypothesis)] -> [{"entailment": p, "neutral": p, "contradiction": p}]. Needs torch (Colab).
    Also used by S1/S2 to validate decompositions, from several threads: one model instance, one batch at a time."""
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    with _nli_lock:
        if model_name not in _nli:
            tok = AutoTokenizer.from_pretrained(model_name)
            mdl = AutoModelForSequenceClassification.from_pretrained(model_name).eval()
            mdl.to("cuda" if torch.cuda.is_available() else "cpu")
            _nli[model_name] = (tok, mdl)
        tok, mdl = _nli[model_name]
        enc = tok([p for p, _ in pairs], [h for _, h in pairs], truncation="only_first", max_length=512,
                  padding=True, return_tensors="pt").to(mdl.device)
        with torch.no_grad():
            probs = mdl(**enc).logits.softmax(-1).cpu().tolist()
    names = [mdl.config.id2label[i].lower() for i in range(len(probs[0]))]
    return [dict(zip(names, row)) for row in probs]


def nli_verdict(pids, probs, tau=NLI_TAU):
    """Fixed rules: any passage entails & any contradicts -> Conflicting; else the side that fires; else NEE."""
    ent = [(p["entailment"], pid) for pid, p in zip(pids, probs)]
    con = [(p["contradiction"], pid) for pid, p in zip(pids, probs)]
    e, c = max(ent)[0], max(con)[0]
    sup = [pid for v, pid in ent if v >= tau]
    ref = [pid for v, pid in con if v >= tau]
    if sup and ref:
        return "Conflicting", min(e, c), sup + ref
    if sup:
        return "Supported", e, sup
    if ref:
        return "Refuted", c, ref
    return "NEE", 1 - max(e, c), []


def b2(view, cfg):
    pids = [p["pid"] for p in view["passages"]]
    probs = nli_probs([(p["text"], view["claim"]) for p in view["passages"]], cfg.get("nli_model", NLI_MODEL))
    label, conf, cited = nli_verdict(pids, probs, cfg.get("nli_tau") or NLI_TAU)
    return {
        "label": label,
        "confidence": conf,
        "cited": cited,
        "rationale": "; ".join(f"{pid}: E={p['entailment']:.2f} C={p['contradiction']:.2f}" for pid, p in zip(pids, probs)),
        "trace": {"nli": dict(zip(pids, probs))},
        "usage": [],
    }
```

- [ ] **Step 4: Push and run on Colab.** Expected: `2 passed`.

- [ ] **Step 5: B2 smoke test** (GPU runtime; 870 MB model download):

```python
import sys; sys.path.insert(0, RC)
from rc import baselines
view = {"id": "c", "claim": "The Phone X battery lasts twice as long as the Phone W battery in everyday use.", "passages": [
    {"pid": "P1", "text": "In our everyday-use test, the Phone X battery lasted 40% longer than the Phone W battery."},
    {"pid": "P2", "text": "In everyday use the Phone X battery lasted twice as long as the Phone W battery, our lab found."},
    {"pid": "P3", "text": "The Phone W has a 6.1-inch display and comes in three colours."}]}
out = baselines.b2(view, {}); print(out["label"], round(out["confidence"], 3), out["cited"]); print(out["rationale"])
```

Expected (seen 2026-11-19): `Conflicting 0.996 ['P2', 'P1']` and `P1: E=0.00 C=1.00; P2: E=1.00 C=0.00; P3: E=0.00 C=0.00`.

- [ ] **Step 6: Commit.** `git commit -m "feat: baselines B0, B1, B2"`, push.

## Task 8: Structured verifier S1 / S2

**Owner:** Akshat · **When:** Thu 11/19 – Sat 11/21

**Files:**
- Create: `rc/structured.py`
- Test: `tests/test_structured.py`

**Interfaces:**
- Consumes: `rc.quantity.compare`, `rc.sources.tier`, `rc.baselines.clamp` / `nli_probs`, `rc.data.ATTRS` / `HIGH_TIER`, `rc.llm.chat_json`.
- Produces:
  - `s1(view, cfg)`, `s2(view, cfg)`. `cfg` keys: `model`, `effort`; optional `threshold`, `theta`, `ablate` (keys of `ABLATIONS`; anything else raises `ValueError`) and `gold_subclaims` (`{claim_id: [sub-claims]}`).
  - `relation(j, rules)`, `passage_relation(rels)`, `side_mass(items)`, `subclaim_verdict(items, rules) -> (label, conf, cited, S, R)`, `combine(per)`, `aggregate(subclaim_ids, evidence, rules) -> (label, conf, cited, per)`, `decompose(view, cfg, rules, usage)`, `analyze(view, cfg, rules)`.
  - Constants `S1_RULES`, `S2_RULES`, `ABLATIONS`, `TIER_WEIGHT`, `THETA`, `S2_THRESHOLD`, `NLI_DECOMP`, the schemas and the prompts.
  - Trace keys: `subclaims`, `decomposition`, `passages` (with `tier`, `tier_how`), `evidence`, `per_subclaim`, `passage_relations`, `rules`.

- [ ] **Step 1: Write the failing test `tests/test_structured.py`** (it pins the battery example, the feedback example, worked examples B–F and catalogue rows 1–16)

```python
import pytest

from rc import structured
from rc.structured import S1_RULES, S2_RULES, aggregate, relation

S1 = dict(S1_RULES)
S2 = dict(S2_RULES, theta=0.5, threshold=0.3)  # pin the values these tests were written for


def ev(pid, stance, tier, applies=True, on_topic=True, conf=0.9, sc="SC1", date=None, mismatch="none",
       q="incomparable", domain=None):
    return dict(pid=pid, sc=sc, on_topic=on_topic, applies=applies, stance=stance, confidence=conf, tier=tier,
                date=date, mismatch=mismatch, mismatch_reason="", q_check=q, domain=domain or pid)


# The proposal's example: "the new Phone X battery lasts twice as long".
BATTERY = [ev("P1", "refutes", 1, applies=False, mismatch="condition"),                       # lab video-playback test
           ev("P2", "supports", 3, applies=False, mismatch="quantity", q="hedge_mismatch"),   # press release, "up to 2x"
           ev("P3", "neutral", 2, applies=False, mismatch="entity")]                          # review of previous model


def test_relation_gates_in_order():
    assert relation(ev("P", "supports", 1), S2) == "supports"
    assert relation(ev("P", "refutes", 1, on_topic=False), S2) == "irrelevant"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="entity"), S2) == "not_applicable"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="entity"), {**S2, "applicability": False}) == "supports"
    assert relation(ev("P", "neutral", 1), S2) == "not_applicable"
    # numbers decide once entity/condition match: the LLM called +40% vs 2x a "quantity mismatch" that "supports"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="quantity", q="contradicts"), S2) == "refutes"
    assert relation(ev("P", "supports", 1, applies=False, mismatch="quantity", q="contradicts"),
                    {**S2, "quantity": False}) == "not_applicable"
    assert relation(ev("P", "supports", 1, q="hedge_mismatch"), S2) == "not_applicable"


def test_reliable_but_inapplicable_source_has_no_weight():
    # feedback example: a tier-1 study about a different product cannot support the claim, however reliable it is
    label, conf, cited, per = aggregate(["SC1"], [ev("P1", "supports", 1, applies=False, mismatch="entity")], S2)
    assert (label, cited, per["SC1"][3]) == ("NEE", [], 0.0)


def test_battery_example_and_what_each_gate_does():
    assert aggregate(["SC1"], BATTERY, S2)[0] == "NEE"
    assert aggregate(["SC1"], BATTERY, S1)[0] == "NEE"
    no_app = {**S2, "applicability": False}
    assert aggregate(["SC1"], BATTERY, no_app)[0] == "Refuted"  # the lab test now counts; the press release is tier 3
    assert aggregate(["SC1"], BATTERY, {**no_app, "reliability": False, "theta": 0.0})[0] == "Conflicting"


def test_conflict_resolution():
    equal = [ev("P1", "supports", 1), ev("P2", "refutes", 2)]                # reliable and strong on both sides
    assert aggregate(["SC1"], equal, S2)[:3] == ("Conflicting", pytest.approx(0.72), ["P1", "P2"])
    weak_ref = [ev("P1", "supports", 1), ev("P2", "refutes", 2, conf=0.5)]  # R = 0.4 < theta: no conflict
    assert aggregate(["SC1"], weak_ref, S2)[:2] == ("Supported", pytest.approx(0.5))
    mixed = [ev("P1", "supports", 1), ev("P2", "refutes", 4), ev("P3", "refutes", 4)]
    assert aggregate(["SC1"], mixed, S2)[0] == "Supported"                  # two forum posts don't make a conflict
    assert aggregate(["SC1"], mixed, S1)[0] == "Conflicting"                # S1 has no reliability tiers


def test_low_reliability_only_and_one_vote_per_outlet():
    low = [ev("P1", "supports", 3, domain="maker.com"), ev("P2", "supports", 4), ev("P3", "supports", 4)]
    assert aggregate(["SC1"], low, S2)[0] == "NEE"                          # no tier 1-2 support: reliability floor
    assert aggregate(["SC1"], low, S1)[0] == "Supported"
    syndicated = [ev("P1", "supports", 2, conf=0.6, domain="apnews.com"), ev("P2", "supports", 2, conf=0.6, domain="apnews.com")]
    label, _, _, per = aggregate(["SC1"], syndicated, S2)
    assert per["SC1"][3] == pytest.approx(0.48) and label == "NEE"          # one outlet counts once: 0.48 < theta


def test_newer_evidence_supersedes_older():
    old_new = [ev("P1", "refutes", 1, date="2019-03-01"), ev("P2", "supports", 1, date="2023-06-01")]
    assert aggregate(["SC1"], old_new, S2)[:3] == ("Supported", 0.9, ["P2"])
    same_year = [ev("P1", "refutes", 1, date="2023-01-01"), ev("P2", "supports", 1, date="2023-06-01")]
    assert aggregate(["SC1"], same_year, S2)[0] == "Conflicting"


def test_multi_part_claims():
    both = [ev("P1", "supports", 1, sc="SC1"), ev("P2", "supports", 2, sc="SC2", conf=0.7)]
    assert aggregate(["SC1", "SC2"], both, S2)[:3] == ("Supported", pytest.approx(0.56), ["P1", "P2"])
    partial = [ev("P1", "supports", 1, sc="SC1")]
    assert aggregate(["SC1", "SC2"], partial, S2)[0] == "NEE"
    one_false = [ev("P1", "supports", 1, sc="SC1"), ev("P2", "refutes", 1, sc="SC2")]
    assert aggregate(["SC1", "SC2"], one_false, S2)[:3] == ("Refuted", 0.9, ["P2"])


def test_threshold_abstains_on_thin_margins():
    thin = [ev("P1", "supports", 2, conf=0.7)]                              # S = 0.56, margin 0.56 >= 0.3
    assert aggregate(["SC1"], thin, S2)[0] == "Supported"
    assert aggregate(["SC1"], thin, {**S2, "threshold": 0.6})[0] == "NEE"
    contested = [ev("P1", "supports", 1, conf=0.8), ev("P2", "refutes", 1, conf=0.45)]  # R = 0.45 < theta
    label, conf, _, _ = aggregate(["SC1"], contested, S2)
    assert (label, round(conf, 2)) == ("Supported", 0.35)
    assert aggregate(["SC1"], contested, {**S2, "threshold": 0.4})[0] == "NEE"


def fake_llm(calls):
    def fake(model, system, user, schema, effort):
        calls.append(user)
        if schema is structured.CLAIM_SCHEMA:
            return {"subclaims": [{"id": "SC1", "text": "Phone X battery lasts twice as long as Phone W in everyday use",
                                   "entity": "Phone X", "comparator": "Phone W", "metric": "battery life",
                                   "quantity": "twice as long", "condition": "everyday use", "time": ""}]}, {}
        lab = user.endswith("lab")
        return {"source_tier": 2, "tier_reason": "",
                "judgments": [{"subclaim_id": "SC1",
                               "measured": {"entity": "Phone X", "comparator": "Phone W", "metric": "battery life",
                                            "quantity": "1.4x" if lab else "2x", "condition": "everyday use", "time": ""},
                               "on_topic": True, "mismatch": "quantity" if lab else "none", "mismatch_reason": "",
                               "applies": not lab, "stance": "supports", "confidence": 0.9}]}, {}
    return fake


VIEW = {"id": "c", "claim": "Phone X battery lasts twice as long as Phone W in everyday use", "claim_date": None,
        "passages": [{"pid": "P1", "source": "notebookcheck.net", "text": "lab"},
                     {"pid": "P2", "source": "reddit.com", "text": "forum"}]}
CFG = {"model": "m", "effort": "low"}


def test_s1_s2_end_to_end(monkeypatch):
    calls = []
    monkeypatch.setattr(structured, "chat_json", fake_llm(calls))
    monkeypatch.setattr(structured, "nli_probs", lambda pairs: [{"entailment": 0.95}] * len(pairs))
    s1, s2 = structured.s1(VIEW, CFG), structured.s2(VIEW, CFG)
    assert calls[:3] == calls[3:]                                     # identical prompts -> shared cache
    # the lab's 1.4x refutes "twice" (numbers override the LLM's "supports"); the forum's 2x supports it
    assert s2["trace"]["passage_relations"] == {"P1": "refutes", "P2": "supports"}
    assert [s2["trace"]["passages"][p]["tier_how"] for p in ("P1", "P2")] == ["registry", "registry"]
    assert (s1["label"], s2["label"]) == ("Conflicting", "Refuted")  # in S2 the forum post is tier 4
    assert structured.s2(VIEW, {**CFG, "ablate": ["quantity"]})["label"] == "NEE"
    with pytest.raises(ValueError):
        structured.s2(VIEW, {**CFG, "ablate": ["typo"]})
    n = len(calls)
    structured.s2({**VIEW, "passages": VIEW["passages"][::-1]}, CFG)
    assert sorted(calls[n:]) == sorted(calls[:3])                     # passage order never changes a prompt


def test_unfaithful_decomposition_falls_back_to_the_whole_claim(monkeypatch):
    monkeypatch.setattr(structured, "chat_json", fake_llm([]))
    monkeypatch.setattr(structured, "nli_probs",
                        lambda pairs: [{"entailment": 0.2}] + [{"entailment": 0.9}] * (len(pairs) - 1))
    out = structured.s2(VIEW, CFG)
    assert out["trace"]["decomposition"]["mode"] == "fallback"
    assert [s["text"] for s in out["trace"]["subclaims"]] == [VIEW["claim"]]
    assert structured.s2(VIEW, {**CFG, "ablate": ["decomp_check"]})["trace"]["decomposition"]["mode"] == "llm"
    assert structured.s2(VIEW, {**CFG, "ablate": ["decomposition"]})["trace"]["decomposition"]["mode"] == "whole"
    gold = [{"id": "SC1", "text": "g", "entity": "", "comparator": "", "metric": "", "quantity": "", "condition": "", "time": ""}]
    assert structured.s2(VIEW, {**CFG, "gold_subclaims": {"c": gold}})["trace"]["decomposition"]["mode"] == "gold"
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'structured'`.

- [ ] **Step 3: Implement `rc/structured.py`**

```python
"""S1 / S2: structured verification (technical design: plan section 2).

For one claim:
  1. decompose (LLM)   claim -> typed sub-claims {text, entity, comparator, metric, quantity, condition, time}.
     validate (NLI)    each sub-claim must be entailed by the claim (faithful) and the sub-claims together must entail
                       the claim (complete); otherwise fall back to the whole claim as a single sub-claim.
  2. per passage (LLM) for every sub-claim: what the passage measured (same typed fields), on-topic, first mismatching
                       field, applies, stance, confidence; plus a guessed source tier.
     symbolic checks   quantity.compare(claimed, measured) and sources.tier(domain, entities, llm_tier).
  3. aggregate (code)  relevance gate -> numbers -> applicability gate -> tier-weighted strength -> noisy-OR per side
                       (one vote per outlet) -> reliability floor -> conflict resolution -> abstention margin.
S1 and S2 make identical model calls and differ only in the aggregation rules (S1_RULES vs S2_RULES).
"""
from rc import quantity, sources
from rc.baselines import clamp, nli_probs
from rc.data import ATTRS, HIGH_TIER
from rc.llm import chat_json

MAX_SUBCLAIMS = 6
TIER_WEIGHT = {1: 1.0, 2: 0.8, 3: 0.4, 4: 0.2}
THETA = 0.5         # evidence mass a side needs before it can win or conflict; tuned on dev in plan Task 15
S2_THRESHOLD = 0.3  # minimum winning margin S - R, below which S2 abstains (NEE); tuned on dev in plan Task 15
NLI_DECOMP = 0.5    # minimum entailment probability for a faithful / complete decomposition; checked in plan Task 15
S1_RULES = dict(decomposition=True, decomp_check=True, applicability=True, quantity=True,
                reliability=False, recency=False, theta=0.0, threshold=0.0)
S2_RULES = dict(S1_RULES, reliability=True, recency=True, theta=THETA, threshold=S2_THRESHOLD)
ABLATIONS = {"decomposition": {"decomposition": False}, "decomp_check": {"decomp_check": False},
             "applicability": {"applicability": False}, "quantity": {"quantity": False},
             "reliability": {"reliability": False}, "conflict": {"theta": 0.0, "recency": False},
             "threshold": {"threshold": 0.0}}

_fields = {a: {"type": "string"} for a in ATTRS}

CLAIM_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["subclaims"],
    "properties": {
        "subclaims": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["id", "text", *ATTRS],
                "properties": {"id": {"type": "string"}, "text": {"type": "string"}, **_fields},
            },
        }
    },
}

PASSAGE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["source_tier", "tier_reason", "judgments"],
    "properties": {
        "source_tier": {"type": "integer", "enum": [1, 2, 3, 4]},
        "tier_reason": {"type": "string"},
        "judgments": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["subclaim_id", "measured", "on_topic", "mismatch", "mismatch_reason", "applies", "stance",
                             "confidence"],
                "properties": {
                    "subclaim_id": {"type": "string"},
                    "measured": {"type": "object", "additionalProperties": False, "required": ATTRS, "properties": _fields},
                    "on_topic": {"type": "boolean"},
                    "mismatch": {"type": "string", "enum": ["none", "entity", "comparator", "metric", "condition",
                                                           "quantity", "time", "other"]},
                    "mismatch_reason": {"type": "string"},
                    "applies": {"type": "boolean"},
                    "stance": {"type": "string", "enum": ["supports", "refutes", "neutral"]},
                    "confidence": {"type": "number"},
                },
            },
        },
    },
}

CLAIM_SYSTEM = """You turn a claim about science or consumer technology into atomic, independently checkable sub-claims with typed fields.
Rules:
- One sub-claim per distinct factual assertion; never more than 6.
- A comparison is ONE sub-claim: "X lasts twice as long as Y" -> entity "X", comparator "Y".
- Several entities or metrics become one sub-claim per (entity, metric) pair: "X and Y both charge in 30 minutes" -> one sub-claim for X, one for Y.
- A condition, population or time stated once applies to every part it governs: copy it into each sub-claim.
- Drop opinion, hype and rhetoric. Do not strengthen, weaken or add qualifiers: every sub-claim must follow from the claim.
- Fields (use "" when the claim does not say):
  entity: the exact product/model/version, drug and dose, organism, population or organisation
  comparator: the other entity in a comparison, else ""
  metric: what is measured (battery life, charging time, efficacy, risk, ...)
  quantity: the amount or comparison, verbatim with its hedge and direction ("twice as long", "up to 40% faster", "at least 10 hours", "no effect")
  condition: the setting it is claimed to hold under (everyday use, video playback, in mice, adults over 65, ...)
  time: the period or date it refers to
- ids are SC1, SC2, ... in order."""

PASSAGE_SYSTEM = """You check ONE evidence passage against each sub-claim of a claim. Use only the passage, never outside knowledge.
source_tier (a fallback: a curated registry overrides it for known sites), from the source name, URL and content:
  1 = independent test lab, peer-reviewed study, official scientific or regulatory body
  2 = reputable news outlet, professional fact-checker, preprint
  3 = the manufacturer, company or another party with a stake in the claim (press release, marketing)
  4 = forum, social media, personal blog, anonymous or unknown source
judgments: exactly one per sub-claim, in order:
  measured: what the passage reports for THIS sub-claim, in the same fields (entity, comparator, metric, quantity, condition, time); "" for anything not stated.
    Write quantity in the same form as the sub-claim's quantity: a ratio such as "1.4x" for a comparison, otherwise number and unit ("13.1 hours"). Keep the passage's hedge ("up to 2x", "about 30%").
  on_topic: does the passage discuss this sub-claim's subject at all?
  mismatch: the first field where the passage is about something different from the sub-claim:
    entity (other product, version, dose or population), comparator (does not compare against the same thing), metric,
    condition (other test setting), time (other or outdated period), quantity ONLY for a best case ("up to") versus a typical claim, other; else "none".
    A different number for the same entity, metric and condition is not a mismatch: it is a refutation.
  applies: true only if mismatch is "none".
  stance: what the passage says about the sub-claim: supports / refutes / neutral. Fill it even when applies is false.
    A passage that quotes the claim in order to reject it refutes it.
  confidence: probability (0 to 1) that applies and stance are both correct."""

# No pid in here on purpose: the call depends only on (claim, sub-claims, passage), so shuffled or resized
# bundles reuse the cache and S1/S2 are order-invariant by construction.
PASSAGE_USER = """Claim: {claim}
Claim date: {claim_date}
Sub-claims:
{subclaims}

Passage source: {source} | url: {url} | date: {date}
{text}"""


def relation(j, rules):
    """One (sub-claim, passage) judgment -> supports / refutes / not_applicable / irrelevant.
    Order: relevance gate, then numbers, then the applicability gate, then the LLM's stance."""
    if not j["on_topic"]:
        return "irrelevant"
    q = j.get("q_check", "incomparable") if rules["quantity"] else "incomparable"
    numbers_decide = q in ("match", "contradicts")
    applies = j["applies"] or (j["mismatch"] == "quantity" and numbers_decide)  # differing numbers refute, not mismatch
    if rules["applicability"] and (not applies or q == "hedge_mismatch"):
        return "not_applicable"
    if numbers_decide:
        return "supports" if q == "match" else "refutes"
    return j["stance"] if j["stance"] != "neutral" else "not_applicable"


RELATION_PRIORITY = ["refutes", "supports", "not_applicable", "irrelevant"]


def passage_relation(rels):
    """Collapse per-sub-claim relations for one passage into the per-passage label annotators give."""
    return min(rels, key=RELATION_PRIORITY.index) if rels else "irrelevant"


def _year(d):
    try:
        return int(str(d)[:4])
    except ValueError:
        return None


def _newer_side(sup, ref):
    """'supports'/'refutes' if every item on that side is >= 1 year newer than every item on the other; else None."""
    ys, yr = [_year(i.get("date")) for i in sup], [_year(i.get("date")) for i in ref]
    if None in ys or None in yr:
        return None
    if min(ys) - max(yr) >= 1:
        return "supports"
    if min(yr) - max(ys) >= 1:
        return "refutes"
    return None


def side_mass(items):
    """Noisy-OR over independent sources, 1 - prod(1 - w); several items from one outlet count once (its strongest)."""
    best = {}
    for i in items:
        key = i.get("domain") or i["pid"]
        best[key] = max(best.get(key, 0.0), i["w"])
    rest = 1.0
    for w in best.values():
        rest *= 1 - w
    return 1 - rest


def subclaim_verdict(items, rules):
    """items: one sub-claim's evidence with rel, w, tier, pid, domain, date.
    Returns (label, confidence, cited pids, support mass S, refute mass R)."""
    sup = [i for i in items if i["rel"] == "supports"]
    ref = [i for i in items if i["rel"] == "refutes"]
    S, R = side_mass(sup), side_mass(ref)
    reliable = lambda xs: not rules["reliability"] or any(i["tier"] <= HIGH_TIER for i in xs)
    sup_ok = bool(sup) and S >= rules["theta"] and reliable(sup)
    ref_ok = bool(ref) and R >= rules["theta"] and reliable(ref)
    if sup_ok and ref_ok and rules["recency"]:
        side = _newer_side(sup, ref)
        if side == "supports":
            ref_ok, R = False, 0.0
        elif side == "refutes":
            sup_ok, S = False, 0.0
    cite = lambda xs: [i["pid"] for i in sorted(xs, key=lambda i: -i["w"])]
    if sup_ok and ref_ok:
        return "Conflicting", min(S, R), cite(sup + ref), S, R
    if sup_ok and S - R > 0 and S - R >= rules["threshold"]:
        return "Supported", S - R, cite(sup), S, R
    if ref_ok and R - S > 0 and R - S >= rules["threshold"]:
        return "Refuted", R - S, cite(ref), S, R
    return "NEE", 1 - max(S, R), [], S, R


def combine(per):
    """per: {sc_id: (label, conf, cited, S, R)} -> claim (label, conf, cited). Any refuted part refutes the claim;
    all parts must be supported for Supported; otherwise (partial support) NEE."""
    if not per:
        return "NEE", 0.0, []
    vals = list(per.values())
    for target in ("Refuted", "Conflicting"):
        hits = [v for v in vals if v[0] == target]
        if hits:
            return target, max(h[1] for h in hits), sorted({p for h in hits for p in h[2]})
    if all(v[0] == "Supported" for v in vals):
        return "Supported", min(v[1] for v in vals), sorted({p for v in vals for p in v[2]})
    return "NEE", min(v[1] for v in vals if v[0] == "NEE"), []


def aggregate(subclaim_ids, evidence, rules):
    """evidence: dicts with sc, pid, domain, on_topic, applies, mismatch, stance, confidence, q_check, tier, date."""
    per = {}
    for sc in subclaim_ids:
        items = [{**e, "rel": relation(e, rules),
                  "w": e["confidence"] * (TIER_WEIGHT[e["tier"]] if rules["reliability"] else 1.0)}
                 for e in evidence if e["sc"] == sc]
        per[sc] = subclaim_verdict(items, rules)
    label, conf, cited = combine(per)
    return label, conf, cited, per


def decompose(view, cfg, rules, usage):
    """Typed sub-claims for one claim, and how they were obtained (gold / whole / llm / fallback + NLI scores)."""
    whole = [{"id": "SC1", "text": view["claim"], **dict.fromkeys(ATTRS, "")}]
    gold = (cfg.get("gold_subclaims") or {}).get(view["id"])
    if gold:
        return gold, {"mode": "gold"}
    if not rules["decomposition"]:
        return whole, {"mode": "whole"}
    out, u = chat_json(cfg["model"], CLAIM_SYSTEM, f"Claim: {view['claim']}\nClaim date: {view.get('claim_date') or 'unknown'}",
                       CLAIM_SCHEMA, cfg["effort"])
    usage.append(u)
    subs = out["subclaims"][:MAX_SUBCLAIMS]
    if not subs:
        return whole, {"mode": "fallback", "reason": "no sub-claims"}
    if not rules["decomp_check"]:
        return subs, {"mode": "llm"}
    texts = [s["text"] for s in subs]
    probs = nli_probs([(view["claim"], t) for t in texts] + [(" ".join(texts), view["claim"])])
    info = {"faithful": [round(p["entailment"], 3) for p in probs[:-1]], "complete": round(probs[-1]["entailment"], 3)}
    if min(info["faithful"]) < NLI_DECOMP or info["complete"] < NLI_DECOMP:
        return whole, {"mode": "fallback", "reason": "nli", **info}
    return subs, {"mode": "llm", **info}


def analyze(view, cfg, rules):
    """Both LLM stages plus the symbolic checks. Returns (subclaims, decomposition info, passage outputs, evidence, usage)."""
    usage = []
    subclaims, decomp = decompose(view, cfg, rules, usage)
    by_id = {s["id"]: s for s in subclaims}
    entities = [s[k] for s in subclaims for k in ("entity", "comparator") if s.get(k)]
    sc_block = "\n".join(f"{s['id']}: {s['text']} | " + " | ".join(f"{a}={s.get(a) or '-'}" for a in ATTRS) for s in subclaims)
    outputs, evidence = {}, []
    for p in view["passages"]:
        user = PASSAGE_USER.format(claim=view["claim"], claim_date=view.get("claim_date") or "unknown", subclaims=sc_block,
                                   source=p.get("source") or "unknown", url=p.get("url") or "none",
                                   date=p.get("date") or "unknown", text=p["text"])
        pa, u = chat_json(cfg["model"], PASSAGE_SYSTEM, user, PASSAGE_SCHEMA, cfg["effort"])
        usage.append(u)
        tier, how = sources.tier(p.get("source"), entities, min(4, max(1, int(pa["source_tier"]))))
        outputs[p["pid"]] = {**pa, "tier": tier, "tier_how": how}
        for j in pa["judgments"]:
            s = by_id.get(j["subclaim_id"])
            if s is None:
                continue
            claimed, measured = s.get("quantity") or "", j["measured"].get("quantity") or ""
            evidence.append({**j, "sc": s["id"], "pid": p["pid"], "domain": p.get("source"), "tier": tier,
                             "date": p.get("date"), "confidence": clamp(j["confidence"]),
                             "q_check": quantity.compare(claimed, measured) if claimed and measured else "incomparable"})
    return subclaims, decomp, outputs, evidence, usage


def explain(subclaims, evidence, per, rules):
    lines = []
    for s in subclaims:
        label, conf, _, S, R = per[s["id"]]
        notes = [f"{e['pid']} {relation(e, rules)} (tier {e['tier']}"
                 + (f", numbers {e['q_check']}" if e["q_check"] != "incomparable" else "") + ")"
                 + (f" [{e['mismatch']}: {e['mismatch_reason']}]" if e["mismatch"] != "none" else "")
                 for e in evidence if e["sc"] == s["id"]]
        lines.append(f"{s['id']} \"{s['text']}\" -> {label} ({conf:.2f}; S={S:.2f} R={R:.2f}): " + "; ".join(notes))
    return "\n".join(lines)


def structured(view, cfg, rules):
    subclaims, decomp, outputs, evidence, usage = analyze(view, cfg, rules)
    label, conf, cited, per = aggregate([s["id"] for s in subclaims], evidence, rules)
    rels = {p["pid"]: passage_relation([relation(e, rules) for e in evidence if e["pid"] == p["pid"]])
            for p in view["passages"]}
    slim = [{**{k: e[k] for k in ("sc", "pid", "tier", "q_check", "mismatch", "applies", "stance", "confidence")},
             "rel": relation(e, rules)} for e in evidence]
    return {
        "label": label,
        "confidence": conf,
        "cited": cited,
        "rationale": explain(subclaims, evidence, per, rules),
        "trace": {"subclaims": subclaims, "decomposition": decomp, "passages": outputs, "evidence": slim,
                  "per_subclaim": per, "passage_relations": rels, "rules": rules},
        "usage": usage,
    }


def s1(view, cfg):
    return structured(view, cfg, dict(S1_RULES))


def s2(view, cfg):
    rules = dict(S2_RULES)
    for key in ("threshold", "theta"):
        if cfg.get(key) is not None:
            rules[key] = cfg[key]
    for k in cfg.get("ablate", []):
        if k not in ABLATIONS:
            raise ValueError(f"unknown ablation {k!r}; choose from {sorted(ABLATIONS)}")
        rules.update(ABLATIONS[k])
    return structured(view, cfg, rules)
```

- [ ] **Step 4: Push and run on Colab.** `sh("git pull -q && python -m pytest tests/test_structured.py -v -p no:cacheprovider")`. Expected: `10 passed`.

- [ ] **Step 5: Live check with the open model** (GPU runtime; optional before Task 22 but recommended). Run the `02_gpu` commands from Task 22 Step 1, then Example A:

```python
from rc import structured
v = {"id": "c", "claim": "The Phone X battery lasts twice as long as the Phone W battery in everyday use.", "claim_date": None, "passages": [
    {"pid": "P1", "source": "notebookcheck.net", "url": None, "date": "2024-09-20", "text": "In our everyday-use test, the Phone X battery lasted 40% longer than the Phone W battery."},
    {"pid": "P2", "source": "phonex.com", "url": None, "date": "2024-09-10", "text": "Phone X delivers up to 2x the battery life of Phone W."},
    {"pid": "P3", "source": "theverge.com", "url": None, "date": "2024-09-25", "text": "The Phone W has a 6.1-inch display and comes in three colours."}]}
out = structured.s2(v, {"model": "qwen2.5:7b-instruct", "effort": "medium"}); print(out["label"], out["cited"]); print(out["rationale"])
```

Expected (seen 2026-11-19): `Refuted ['P1']`, with `P1 refutes (tier 1, numbers contradicts)` and `P2 not_applicable (tier 3, numbers hedge_mismatch)`.

- [ ] **Step 6: Commit.** `git commit -m "feat: structured verifier S1/S2"`, push.

## Task 9: Runner, evaluator and README

**Owner:** Arjun · **When:** Sat 11/21

**Files:**
- Create: `rc/run.py`, `rc/evaluate.py`, `README.md`
- Test: `tests/test_run_eval.py`

**Interfaces:**
- Produces:
  - CLI `python -m rc.run --strategy {B0,B1,B2,S1,S2} --data FILE --out DIR [--model --effort --ablate a,b --threshold --theta --subclaims FILE --nli-model --nli-tau --workers 8 --limit N]`. It writes `DIR/predictions.jsonl` and `DIR/config.json`.
  - CLI `python -m rc.evaluate --data FILE --runs DIR... [--baseline DIR] --out REPORT.md`. It writes `.md`, `.json`, `.png` and `errors_<run>.md`. Run names are directory basenames and must be unique within one evaluation.

- [ ] **Step 1: Write the failing test `tests/test_run_eval.py`**

```python
import json

from rc import evaluate, run
from rc.data import save_jsonl


def test_run_then_evaluate(tmp_path, monkeypatch):
    claims = [{"id": f"c{i}", "claim": "x", "label": lab, "edge_cases": ["quantity_mismatch"] if i else [],
               "passages": [{"pid": "P1", "text": "t", "source": "s", "url": "u", "date": None,
                             "tier": 1, "relation": "supports", "decisive": True}]}
              for i, lab in enumerate(["Supported", "NEE", "Refuted"])]
    save_jsonl(claims, tmp_path / "gold.jsonl")

    def fake(view, cfg):
        if view["id"] == "c2":
            raise RuntimeError("boom")
        assert "label" not in view  # strategies never see gold
        return {"label": "Supported", "confidence": 0.8, "cited": ["P1"], "rationale": "r", "trace": {},
                "usage": [{"model": "claude-opus-5-5", "input_tokens": 1000, "output_tokens": 100}]}

    monkeypatch.setitem(run.STRATEGIES, "B1", fake)
    run.main(["--strategy", "B1", "--data", str(tmp_path / "gold.jsonl"), "--out", str(tmp_path / "B1"), "--workers", "2"])
    preds = [json.loads(l) for l in open(tmp_path / "B1" / "predictions.jsonl")]
    assert [p["label"] for p in preds] == ["Supported", "Supported", "NEE"] and preds[2]["error"].startswith("RuntimeError")
    assert json.loads((tmp_path / "B1" / "config.json").read_text())["errors"] == 1

    monkeypatch.setattr(evaluate, "plot", lambda curves, path: None)
    evaluate.main(["--data", str(tmp_path / "gold.jsonl"), "--runs", str(tmp_path / "B1"), "--out", str(tmp_path / "r.md")])
    report = (tmp_path / "r.md").read_text()
    assert "| B1 | 3 | 1 | 0.333 |" in report and "quantity_mismatch (2)" in report
    assert "c1" in (tmp_path / "errors_B1.md").read_text()
    assert json.loads((tmp_path / "r.json").read_text())["B1"]["errors"] == 1
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'evaluate'`.

- [ ] **Step 3: Implement `rc/run.py`**

```python
"""Run one strategy over a dataset and write predictions.jsonl + config.json.

python -m rc.run --strategy S2 --data data/test.jsonl --out results/main/S2
"""
import argparse
import json
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from rc import baselines, structured
from rc.data import load_jsonl, public_view, save_jsonl

STRATEGIES = {"B0": baselines.b0, "B1": baselines.b1, "B2": baselines.b2, "S1": structured.s1, "S2": structured.s2}


def predict(fn, claim, cfg):
    start = time.time()
    try:
        pred, err = fn(public_view(claim), cfg), None
    except Exception as e:  # recorded, and scored as an NEE abstention with confidence 0
        pred = {"label": "NEE", "confidence": 0.0, "cited": [], "rationale": "", "trace": {}, "usage": []}
        err = f"{type(e).__name__}: {e}"
    return {"id": claim["id"], **pred, "error": err, "seconds": round(time.time() - start, 2)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--strategy", required=True, choices=list(STRATEGIES))
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--ablate", default="", help="S2 only, comma list of: " + ",".join(structured.ABLATIONS))
    ap.add_argument("--threshold", type=float, default=None, help="S2 abstention margin override")
    ap.add_argument("--theta", type=float, default=None, help="S2 evidence-mass threshold override")
    ap.add_argument("--subclaims", help="JSONL of {id, subclaims}: use these gold decompositions (oracle run)")
    ap.add_argument("--nli-model", default=baselines.NLI_MODEL)
    ap.add_argument("--nli-tau", type=float, default=None)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="first N claims only (cost check)")
    a = ap.parse_args(argv)

    claims = load_jsonl(a.data)[: a.limit or None]
    cfg = {"model": a.model, "effort": a.effort, "ablate": [x for x in a.ablate.split(",") if x],
           "threshold": a.threshold, "theta": a.theta, "nli_model": a.nli_model, "nli_tau": a.nli_tau,
           "gold_subclaims": {r["id"]: r["subclaims"] for r in load_jsonl(a.subclaims)} if a.subclaims else None}
    fn = STRATEGIES[a.strategy]
    workers = 1 if a.strategy == "B2" else a.workers  # one GPU model; threads would just contend
    with ThreadPoolExecutor(workers) as ex:
        preds = list(ex.map(lambda c: predict(fn, c, cfg), claims))

    out = Path(a.out)
    save_jsonl(preds, out / "predictions.jsonl")
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    errors = sum(p["error"] is not None for p in preds)
    meta = {**vars(a), "commit": commit, "n": len(preds), "errors": errors, "finished": time.strftime("%Y-%m-%d %H:%M")}
    (out / "config.json").write_text(json.dumps(meta, indent=2))
    print(f"{a.strategy}: {len(preds)} claims, {errors} errors -> {out}")
    for p in preds:
        if p["error"]:
            print(f"  {p['id']}: {p['error'][:200]}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Implement `rc/evaluate.py`**

```python
"""Score runs against a gold dataset and write a markdown report (+ risk-coverage plot, + per-run error files).

python -m rc.evaluate --data data/test.jsonl --runs results/main/B0 results/main/B1 results/main/S2 \
    --baseline results/main/B1 --out results/main/report.md
"""
import argparse
import json
from pathlib import Path

from rc import metrics
from rc.data import load_jsonl

PRICES = {"claude-opus-5-5": (4.0, 20.0), "claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50)}  # $/1M in, out
OUTCOME_COLS = ["n", "errors", "accuracy", "macro_f1", "recall_Supported", "recall_Refuted", "recall_Conflicting",
                "recall_NEE", "nee_precision", "false_verdict_rate", "conflicting_f1", "aurc", "sel_acc@80", "rfrr",
                "cost_usd", "sec_per_claim"]


def load_run(run_dir, claims):
    preds = {p["id"]: p for p in load_jsonl(Path(run_dir) / "predictions.jsonl")}
    missing = [c["id"] for c in claims if c["id"] not in preds]
    if missing:
        raise SystemExit(f"{run_dir} is missing {len(missing)} claims, e.g. {missing[:3]}")
    return [preds[c["id"]] for c in claims]


def cost(preds):
    total = 0.0
    for p in preds:
        for u in p.get("usage", []):
            pin, pout = PRICES.get(u.get("model"), (0.0, 0.0))
            total += (u.get("input_tokens", 0) * pin + u.get("output_tokens", 0) * pout) / 1e6
    return total


def table(header, rows):
    fmt = lambda v: f"{v:.3f}" if isinstance(v, float) else str(v)
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(fmt(v) for v in row) + " |" for row in rows]
    return "\n".join(lines)


def plot(curves, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6, 4))
    for name, points in curves.items():
        ax.plot([c for c, _ in points], [r for _, r in points], label=name)
    ax.set_xlabel("coverage (share of claims answered, most confident first)")
    ax.set_ylabel("risk (error rate on answered claims)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)


def write_errors(name, claims, preds, path):
    out = [f"# Errors: {name}\n"]
    for c, p in zip(claims, preds):
        if c["label"] == p["label"]:
            continue
        out.append(f"## {c['id']}  gold={c['label']}  pred={p['label']} ({p['confidence']:.2f})  "
                   f"edge={','.join(c.get('edge_cases', [])) or '-'}\n")
        out.append(f"**Claim:** {c['claim']}\n")
        for g in c["passages"]:
            out.append(f"- [{g['pid']}] gold {g['relation']}, tier {g['tier']}{', decisive' if g['decisive'] else ''}: "
                       f"{g['text'][:300]}")
        out.append(f"\n**Cited:** {p['cited']}  **Error:** {p.get('error')}\n\n```\n{p['rationale']}\n```\n")
    Path(path).write_text("\n".join(out))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--baseline", help="run dir to compare every other run against (paired bootstrap on macro-F1)")
    ap.add_argument("--out", required=True, help="report .md path; plot and error files go next to it")
    a = ap.parse_args(argv)

    claims = load_jsonl(a.data)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    runs = {Path(r).name: load_run(r, claims) for r in a.runs}
    gold = [c["label"] for c in claims]

    rows, traj, curves, summary = [], [], {}, {}
    for name, preds in runs.items():
        o = metrics.outcome(claims, preds)
        o["cost_usd"] = cost(preds)
        o["sec_per_claim"] = sum(p["seconds"] for p in preds) / len(preds)
        rows.append([name] + [o[k] for k in OUTCOME_COLS])
        t = metrics.trajectory(claims, preds)
        summary[name] = {**o, **t}
        if t:
            traj.append([name] + list(t.values()))
            traj_cols = list(t.keys())
        curves[name], _ = metrics.risk_coverage(gold, [p["label"] for p in preds], [p["confidence"] for p in preds])
        write_errors(name, claims, preds, out.parent / f"errors_{name}.md")

    report = [f"# Results on {a.data} ({len(claims)} claims)\n", "## Outcome\n", table(["run"] + OUTCOME_COLS, rows)]
    if traj:
        report += ["\n## Trajectory (vs. annotated passage relations)\n", table(["run"] + traj_cols, traj)]
    tags = sorted({t for name in runs for t in metrics.by_edge_case(claims, runs[name])})
    edge = {name: metrics.by_edge_case(claims, preds) for name, preds in runs.items()}
    report += ["\n## Accuracy by edge case (n in header)\n",
               table(["run"] + [f"{t} ({edge[next(iter(edge))][t][0]})" for t in tags],
                     [[name] + [edge[name][t][1] for t in tags] for name in runs])]
    if a.baseline:
        base = runs[Path(a.baseline).name]
        rows = []
        for name, preds in runs.items():
            if preds is base:
                continue
            d, lo, hi = metrics.bootstrap_diff(gold, [p["label"] for p in preds], [p["label"] for p in base])
            rows.append([name, d, lo, hi])
        report += [f"\n## Macro-F1 difference vs {Path(a.baseline).name} (paired bootstrap, 95% CI)\n",
                   table(["run", "diff", "ci_low", "ci_high"], rows)]
    plot(curves, out.with_suffix(".png"))
    report += [f"\n![risk-coverage]({out.with_suffix('.png').name})\n"]
    out.write_text("\n".join(report))
    out.with_suffix(".json").write_text(json.dumps(summary, indent=2))  # machine-readable, for summary plots
    print(out.read_text())


if __name__ == "__main__":
    main()
```

- [ ] **Step 5: Write `README.md`**

````markdown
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
````

- [ ] **Step 6: Push and run the suite on Colab.** `sh("git pull -q && python -m pytest -q -p no:cacheprovider")`. Expected: `48 passed`.

- [ ] **Step 7: Commit.** `git commit -m "feat: runner, evaluator, README"`, push.

## Task 10: Data tooling: AVeriTeC selection, variant builder, annotation round-trips

**Owner:** Arjun (code); Jane is the user · **When:** Sat 11/21 – Sun 11/22

**Files:**
- Create: `rc/prep_averitec.py`, `rc/variants.py`, `rc/annotate.py`
- Test: `tests/test_build.py`

**Interfaces:**
- Produces:
  - `prep_averitec`: `to_record`, `source_of`, and CLI `python -m rc.prep_averitec`.
  - `variants`: `build(seed)` and CLI `python -m rc.variants --seeds --out` (ids `cx-<seed>-{base,remove_key,add_contra,low_only,outdated}`).
  - `annotate` CLI subcommands: `export`, `agree`, `merge`, `decomp-export`, `decomp-score` (`--run` or `--vs`, `--gold-out`).

- [ ] **Step 1: Write the failing test `tests/test_build.py`**

```python
import csv

from rc import annotate, prep_averitec, variants
from rc.data import validate

ROW = {"claim": "5G towers spread the coronavirus.", "label": "Refuted", "claim_date": "25-8-2020", "justification": "j",
       "questions": [
           {"question": "Can radio waves carry viruses?", "answers": [
               {"answer": "No.", "answer_type": "Boolean", "boolean_explanation": "Viruses cannot travel on radio waves.",
                "source_url": "https://www.who.int/x"}]},
           {"question": "Where did 5G launch?", "answers": [{"answer": "No answer could be found.", "answer_type": "Unanswerable"}]},
           {"question": "What spreads COVID-19?", "answers": [
               {"answer": "Respiratory droplets.", "answer_type": "Extractive", "source_url": "https://cdc.gov/y"}]}]}


def test_averitec_conversion():
    r = prep_averitec.to_record(7, ROW)
    assert r["id"] == "av-0007" and r["label"] == "Refuted" and r["claim_date"] == "2020-08-25"
    assert [p["pid"] for p in r["passages"]] == ["P1", "P2"]                  # unanswerable dropped
    assert r["passages"][0]["source"] == "who.int"
    assert r["passages"][0]["text"].endswith("No. Viruses cannot travel on radio waves.")
    validate(r, gold=False)
    assert prep_averitec.source_of("https://web.archive.org/web/2021id_/https://www.cdc.gov/a") == (
        "cdc.gov", "https://web.archive.org/web/2021id_/https://www.cdc.gov/a")
    assert prep_averitec.source_of("Metadata") == (None, None)


def P(role, stance=None, tier=1, **kw):
    return {"role": role, "stance": stance, "tier": tier, "text": f"{role} text", "source": "s", "url": "u", **kw}


SEED = {"seed_id": "s01", "claim": "Phone X battery lasts twice as long as Phone W in everyday use", "label": "Refuted",
        "claim_date": "2024-10-01",
        "passages": [P("key", "refutes", 1, date="2024-09-20"), P("contra", "supports", 2),
                     P("mismatch", "supports", 3, mismatch="quantity"), P("outdated", "supports", 1, date="2022-01-01"),
                     P("low_tier", "refutes", 4), P("distractor")]}


def test_variants():
    out = {c["meta"]["variant"]: c for c in variants.build(SEED)}
    assert {k: c["label"] for k, c in out.items()} == {
        "base": "Refuted", "remove_key": "NEE", "add_contra": "Conflicting", "low_only": "NEE", "outdated": "Refuted"}
    assert out["base"]["edge_cases"] == ["quantity_mismatch", "topical_distractor"]
    assert [p["decisive"] for p in out["add_contra"]["passages"]] == [True, True, False]
    assert all(not p["decisive"] for p in out["remove_key"]["passages"])
    weak_contra = {**SEED, "passages": [P("key", "refutes", 1), P("contra", "supports", 4)]}
    assert variants.build(weak_contra)[1]["label"] == "Refuted"                # forum post doesn't create conflict


def fill(src, dst, label, relation):
    with open(src, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r["pid"] == "CLAIM":
            r.update(label=label, edge_cases="")
        else:
            r.update(tier="1", relation=relation, decisive="n")
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, annotate.COLS)
        w.writeheader()
        w.writerows(rows)


def test_annotation_round_trip(tmp_path):
    claims = variants.build(SEED)[:2]
    annotate.export(claims, tmp_path / "blank.csv")
    fill(tmp_path / "blank.csv", tmp_path / "a.csv", "Refuted", "irrelevant")
    fill(tmp_path / "blank.csv", tmp_path / "b.csv", "nee", "na")
    a, b = annotate.read_sheet(tmp_path / "a.csv"), annotate.read_sheet(tmp_path / "b.csv")
    rep = annotate.agree(a, b, tmp_path / "dis.csv")
    assert rep["claims"] == 2 and rep["disagreements"] > 0
    with open(tmp_path / "dis.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["final"] = "NEE" if r["field"] == "label" else "not_applicable"
    with open(tmp_path / "dis.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["claim_id", "pid", "field", "a", "b", "final"])
        w.writeheader()
        w.writerows(rows)
    gold = annotate.merge(claims, a, b, tmp_path / "dis.csv")
    assert {g["label"] for g in gold} == {"NEE"}
    assert {p["relation"] for g in gold for p in g["passages"]} == {"not_applicable"}
    assert gold[0]["meta"]["proposed_label"] in ("Refuted", "NEE")


def test_gold_decomposition_sheet(tmp_path):
    annotate.decomp_export(variants.build(SEED)[:3], 2, tmp_path / "d.csv")
    with open(tmp_path / "d.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2 and rows[0]["text"] == ""
    rows = [dict(rows[0], text="Phone X lasts 2x as long as Phone W", entity="Phone X", comparator="Phone W", quantity="2x"),
            dict(rows[0], text="Phone X lasts longer in everyday use", entity="Phone X")]
    with open(tmp_path / "d.csv", "w", newline="") as f:
        w = csv.DictWriter(f, annotate.DECOMP_COLS)
        w.writeheader()
        w.writerows(rows)
    gold = annotate.read_decomp(tmp_path / "d.csv")
    assert list(gold) == [rows[0]["claim_id"]] and [s["id"] for s in gold[rows[0]["claim_id"]]] == ["SC1", "SC2"]
    assert gold[rows[0]["claim_id"]][0]["comparator"] == "Phone W"
```

- [ ] **Step 2: Push and run on Colab.** Expected: FAIL, `ImportError: cannot import name 'annotate'`.

- [ ] **Step 3: Implement `rc/prep_averitec.py`.** Facts checked 2026-11-19:
  - `claim_date` is `D-M-YYYY`;
  - `answer_type` ∈ {Extractive, Abstractive, Boolean, Unanswerable};
  - Boolean answers carry `boolean_explanation`;
  - many `source_url`s are `web.archive.org` wrappers, and some are junk such as `"Metadata"`.

```python
"""Select science/technology claims from AVeriTeC and turn their QA evidence into passage bundles.

python -m rc.prep_averitec --raw data/raw --out-test data/averitec_candidates.jsonl --out-dev data/dev_averitec.jsonl
Downloads train.json + dev.json from github.com/MichSchli/AVeriTeC into --raw if missing.
"""
import argparse
import json
import random
import re
import urllib.request
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from rc.data import save_jsonl, validate
from rc.llm import chat_json
from rc.perturb import distractors, renumber

URL = "https://raw.githubusercontent.com/MichSchli/AVeriTeC/main/data/{}.json"
LABEL_MAP = {"Supported": "Supported", "Refuted": "Refuted", "Not Enough Evidence": "NEE",
             "Conflicting Evidence/Cherrypicking": "Conflicting"}
KEYWORDS = re.compile(
    r"\b(vaccin\w*|covid\w*|coronavirus|virus\w*|stud(y|ies)|scientist\w*|research\w*|climate|5g|phones?|iphone|"
    r"batter(y|ies)|technolog\w*|ai|artificial intelligence|chips?|internet|software|apps?|nasa|cancer|drugs?|fda|"
    r"disease\w*|medic\w*|masks?|temperature|carbon|emissions?|electric|tesla|satellites?|computers?|robots?|"
    r"bacteria|dna|gene\w*|nutrition|diet|cells?|radiation|solar|nuclear|energy)\b", re.I)
TOPIC_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["reason", "topic"],
                "properties": {"reason": {"type": "string"},
                               "topic": {"type": "string", "enum": ["science_health", "technology", "other"]}}}
TOPIC_SYSTEM = """Classify the topic of a fact-checked claim.
science_health: scientific findings, medicine, disease, vaccines, nutrition, climate or environmental science.
technology: consumer technology, devices, software, internet, telecoms, AI, energy or transport technology.
other: politics, policy, economics, crime, celebrities, quotes - even if a science word appears in passing."""
TEST_QUOTA = {"Supported": 20, "Refuted": 20, "Conflicting": 15, "NEE": 15}
DEV_QUOTA = {"Supported": 8, "Refuted": 8, "Conflicting": 7, "NEE": 7}


def iso_date(d):
    try:
        return datetime.strptime(d, "%d-%m-%Y").date().isoformat()
    except (TypeError, ValueError):
        return None


def source_of(url):
    """Domain a passage came from; unwraps web.archive.org links; None for junk like 'Metadata'."""
    if not (url or "").startswith("http"):
        return None, None
    m = re.match(r"https?://web\.archive\.org/web/[^/]+/(.+)", url)
    host = urlparse(m.group(1) if m else url).netloc.lower().removeprefix("www.")
    return host or None, url


def to_record(i, row):
    passages = []
    for q in row["questions"]:
        for a in q["answers"]:
            if a.get("answer_type") == "Unanswerable" or not a.get("answer"):
                continue
            text = f"Q: {q['question']}\nA: {a['answer']}"
            if a.get("answer_type") == "Boolean" and a.get("boolean_explanation"):
                text += f" {a['boolean_explanation']}"
            source, url = source_of(a.get("source_url"))
            passages.append({"text": text, "source": source, "url": url, "date": None,
                             "tier": None, "relation": None, "decisive": None})
    return renumber({"id": f"av-{i:04d}", "origin": "averitec", "claim": row["claim"],
                     "claim_date": iso_date(row.get("claim_date")), "label": LABEL_MAP[row["label"]],
                     "edge_cases": [], "passages": passages[:5],
                     "meta": {"averitec_label": row["label"], "justification": row.get("justification")}})


def sample(records, quota, rng, taken):
    out = []
    for label, k in quota.items():
        pool = [r for r in records if r["label"] == label and r["id"] not in taken]
        rng.shuffle(pool)
        out += pool[:k]
        taken.update(r["id"] for r in pool[:k])
        if len(pool) < k:
            print(f"warning: only {len(pool)} {label} claims available (wanted {k})")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--out-test", default="data/averitec_candidates.jsonl")
    ap.add_argument("--out-dev", default="data/dev_averitec.jsonl")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(argv)

    raw = Path(a.raw)
    raw.mkdir(parents=True, exist_ok=True)
    rows = []
    for split in ("train", "dev"):
        f = raw / f"{split}.json"
        if not f.exists():
            urllib.request.urlretrieve(URL.format(split), f)
        rows += json.loads(f.read_text())
    records = [to_record(i, r) for i, r in enumerate(rows) if KEYWORDS.search(r["claim"])]
    records = [r for r in records if len(r["passages"]) >= 2]
    print(f"{len(records)} keyword-matched claims with >= 2 answered QA passages")

    kept = []
    for r in records:
        out, _ = chat_json(a.model, TOPIC_SYSTEM, f"Claim: {r['claim']}", TOPIC_SCHEMA, "low")
        if out["topic"] != "other":
            r["meta"]["topic"] = out["topic"]
            kept.append(r)
    print(f"{len(kept)} classified science/technology")

    rng = random.Random(a.seed)
    taken = set()
    test, dev = sample(kept, TEST_QUOTA, rng, taken), sample(kept, DEV_QUOTA, rng, taken)
    for split in (test, dev):
        for c in split:
            if len(c["passages"]) < 3:  # pad to 3 with topically related distractors from other AVeriTeC claims
                c["passages"] += distractors(c, kept, 3 - len(c["passages"]))
                renumber(c)
            validate(c, gold=False)
    save_jsonl(test, a.out_test)
    save_jsonl(dev, a.out_dev)
    print(f"test candidates: {len(test)} -> {a.out_test}; dev: {len(dev)} -> {a.out_dev}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Implement `rc/variants.py`**

```python
"""Build controlled claim variants from hand-curated seeds.

python -m rc.variants --seeds data/seeds.jsonl --out data/constructed.jsonl

A seed is one claim with real passages, each tagged with a role:
  key          directly verifies or refutes the claim (stance supports/refutes, tier 1-2)
  contra       passage with the opposite stance to key (any tier)
  mismatch     on-topic but different condition / version / quantity (needs "mismatch": condition|entity|quantity)
  outdated     older passage with the opposite stance to key, superseded by key (dates on both)
  low_tier     tier 3-4 passage that agrees with key (manufacturer, forum)
  distractor   shares keywords, says nothing about the claim
Labels and annotations produced here are PROPOSALS: annotators label every variant blind (plan Tasks 14 and 17).
"""
import argparse

from rc.data import HIGH_TIER, load_jsonl, save_jsonl, validate
from rc.perturb import renumber

MISMATCH_TAG = {"condition": "condition_mismatch", "entity": "entity_version_mismatch", "quantity": "quantity_mismatch"}
STANCE_LABEL = {"supports": "Supported", "refutes": "Refuted"}
ROLE_RELATION = {"mismatch": "not_applicable", "low_tier": "not_applicable", "distractor": "irrelevant"}


def annotate(p, decisive):
    return {"text": p["text"], "source": p["source"], "url": p["url"], "date": p.get("date"), "tier": p["tier"],
            "relation": ROLE_RELATION.get(p["role"]) or p["stance"], "decisive": decisive}


def make(seed, variant, label, passages, decisive_roles, tags):
    claim = {"id": f"cx-{seed['seed_id']}-{variant}", "origin": "constructed", "claim": seed["claim"],
             "claim_date": seed.get("claim_date"), "label": label,
             "edge_cases": sorted(set(tags) | set(seed.get("edge_cases", []))),
             "passages": [annotate(p, p["role"] in decisive_roles) for p in passages],
             "meta": {"seed_id": seed["seed_id"], "variant": variant}}
    return validate(renumber(claim))


def build(seed):
    by = lambda role: [p for p in seed["passages"] if p["role"] == role]
    key, contra, mism, old, low, dis = (by(r) for r in ("key", "contra", "mismatch", "outdated", "low_tier", "distractor"))
    dis1, dis_tag = dis[:1], (["topical_distractor"] if dis else [])
    mism_tags = sorted({MISMATCH_TAG[p["mismatch"]] for p in mism})
    out = []
    if key:  # verified original, padded with one mismatch + one distractor
        out.append(make(seed, "base", seed["label"], key + mism[:1] + dis1, {"key"},
                        [MISMATCH_TAG[p["mismatch"]] for p in mism[:1]] + dis_tag))
    if mism:  # key removed: only off-target evidence remains
        out.append(make(seed, "remove_key", "NEE", mism + dis1, set(), mism_tags + dis_tag))
    if key and contra:
        kt, ct = min(p["tier"] for p in key), min(p["tier"] for p in contra)
        if max(kt, ct) <= HIGH_TIER:  # reliable sources on both sides
            out.append(make(seed, "add_contra", "Conflicting", key + contra + dis1, {"key", "contra"}, ["conflict_equal_tier"]))
        elif kt < ct:  # contra is low-reliability: key still decides
            out.append(make(seed, "add_contra", seed["label"], key + contra + dis1, {"key"}, ["conflict_mixed_tier"]))
        else:
            out.append(make(seed, "add_contra", STANCE_LABEL[contra[0]["stance"]], key + contra + dis1, {"contra"},
                            ["conflict_mixed_tier"]))
    if low:  # only manufacturer / forum support
        out.append(make(seed, "low_only", "NEE", low + dis1, set(), ["low_reliability_only"]))
    if key and old:  # newer key supersedes older opposite finding
        out.append(make(seed, "outdated", seed["label"], key + old + dis1, {"key"}, ["outdated_evidence"]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="data/seeds.jsonl")
    ap.add_argument("--out", default="data/constructed.jsonl")
    a = ap.parse_args(argv)
    seeds = load_jsonl(a.seeds)
    claims = [c for s in seeds for c in build(s)]
    save_jsonl(claims, a.out)
    print(f"{len(seeds)} seeds -> {len(claims)} constructed claims -> {a.out}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 5: Implement `rc/annotate.py`**

```python
"""Annotation round-trip through spreadsheets (Google Sheets: File > Import CSV, then File > Download > CSV).

python -m rc.annotate export --data data/candidates.jsonl --out data/annotation/sheet_A.csv
python -m rc.annotate agree  --a data/annotation/sheet_A.csv --b data/annotation/sheet_B.csv --out data/annotation/disagreements.csv
python -m rc.annotate merge  --data data/candidates.jsonl --a ... --b ... --adjudicated data/annotation/disagreements.csv --out data/test.jsonl
python -m rc.annotate decomp-export --data data/test.jsonl --n 40 --out data/annotation/decomp_A.csv
python -m rc.annotate decomp-score  --sheet data/annotation/decomp_A.csv --run results/main/S2 --gold-out data/gold_subclaims.jsonl
python -m rc.annotate decomp-score  --sheet data/annotation/decomp_A.csv --vs data/annotation/decomp_B.csv   (agreement)

Sheet layout: one row per passage, plus one row per claim with pid=CLAIM that carries the claim-level fields.
Annotators fill: label + edge_cases on CLAIM rows; tier, relation, decisive on passage rows.
"""
import argparse
import csv
import random
from pathlib import Path

from rc import metrics
from rc.data import ATTRS, EDGE_CASES, LABELS, RELATIONS, load_jsonl, save_jsonl, validate

COLS = ["claim_id", "pid", "claim", "claim_date", "source", "url", "date", "passage",
        "label", "edge_cases", "tier", "relation", "decisive", "notes"]
CLAIM_FIELDS, PASSAGE_FIELDS = ("label", "edge_cases"), ("tier", "relation", "decisive")
LABEL_ALIASES = {**{l.lower(): l for l in LABELS}, "not enough evidence": "NEE", "nei": "NEE", "conflict": "Conflicting"}
RELATION_ALIASES = {**{r: r for r in RELATIONS}, "na": "not_applicable", "not applicable": "not_applicable",
                    "support": "supports", "refute": "refutes", "irr": "irrelevant"}


def norm(field, value):
    """Normalise one cell; '' means not filled in. Raises ValueError on an invalid value."""
    v = (value or "").strip()
    if not v:
        return ""
    if field == "label":
        return LABEL_ALIASES[v.lower()]
    if field == "relation":
        return RELATION_ALIASES[v.lower()]
    if field == "tier":
        t = int(v)
        if t not in (1, 2, 3, 4):
            raise ValueError(f"tier {v}")
        return t
    if field == "decisive":
        return v.lower() in ("y", "yes", "true", "1", "x")
    if field == "edge_cases":
        tags = sorted({t.strip() for t in v.replace(",", ";").split(";") if t.strip()} - {"none"})
        bad = set(tags) - set(EDGE_CASES)
        if bad:
            raise ValueError(f"unknown edge cases {sorted(bad)}")
        return tags
    return v


def export(claims, out, seed=0):
    claims = claims[:]
    random.Random(seed).shuffle(claims)  # interleave sources and variants; first 20 rows' claims = the pilot
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        for c in claims:
            w.writerow({"claim_id": c["id"], "pid": "CLAIM", "claim": c["claim"], "claim_date": c.get("claim_date") or ""})
            for p in c["passages"]:
                w.writerow({"claim_id": c["id"], "pid": p["pid"], "source": p.get("source") or "",
                            "url": p.get("url") or "", "date": p.get("date") or "", "passage": p["text"]})


def read_sheet(path):
    """{(claim_id, pid): {field: normalised value}} for the fields annotators fill."""
    out = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            fields = CLAIM_FIELDS if row["pid"] == "CLAIM" else PASSAGE_FIELDS
            try:
                out[(row["claim_id"], row["pid"])] = {k: norm(k, row.get(k)) for k in fields}
            except (KeyError, ValueError) as e:
                raise SystemExit(f"{path}: {row['claim_id']} {row['pid']}: invalid value ({e})")
    return out


def complete_claims(sheet):
    """Claim ids where every cell the annotator must fill is filled (edge_cases may be empty)."""
    ids = {cid for cid, _ in sheet}
    done = lambda cid: all(v != "" for (c, pid), vals in sheet.items() if c == cid
                           for k, v in vals.items() if k != "edge_cases")
    return sorted(cid for cid in ids if done(cid))


def agree(a, b, out):
    common = sorted(set(complete_claims(a)) & set(complete_claims(b)))
    if not common:
        raise SystemExit("no claim is fully annotated in both sheets yet")
    keys = [k for k in a if k[0] in set(common)]
    report = {"claims": len(common)}
    for field in ("label", "relation", "tier", "decisive"):
        ks = [k for k in keys if field in a[k]]
        report[f"kappa_{field}"] = metrics.cohen_kappa([str(a[k][field]) for k in ks], [str(b[k][field]) for k in ks])
    rows = [{"claim_id": k[0], "pid": k[1], "field": f, "a": a[k][f], "b": b[k][f], "final": ""}
            for k in keys for f in a[k] if a[k][f] != b[k][f]]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, ["claim_id", "pid", "field", "a", "b", "final"])
        w.writeheader()
        w.writerows(rows)
    report["disagreements"] = len(rows)
    return report


def merge(claims, a, b, adjudicated_path):
    final = {}
    if adjudicated_path:
        with open(adjudicated_path, newline="") as f:
            for r in csv.DictReader(f):
                final[(r["claim_id"], r["pid"], r["field"])] = norm(r["field"], r["final"])
    gold, problems = [], []
    for c in claims:
        def pick(pid, field):
            va, vb = a.get((c["id"], pid), {}).get(field, ""), b.get((c["id"], pid), {}).get(field, "")
            if va == vb and (va != "" or field == "edge_cases"):
                return va
            v = final.get((c["id"], pid, field), "")
            if v == "" and field != "edge_cases":
                problems.append(f"{c['id']} {pid} {field}: A={va!r} B={vb!r}, no adjudicated value")
            return v
        g = {**c, "label": pick("CLAIM", "label"), "edge_cases": pick("CLAIM", "edge_cases") or [],
             "passages": [{**p, **{f: pick(p["pid"], f) for f in PASSAGE_FIELDS}} for p in c["passages"]]}
        g["meta"] = {**(c.get("meta") or {}), "proposed_label": c.get("label")}
        gold.append(g)
    if problems:
        raise SystemExit("cannot merge:\n" + "\n".join(problems[:50]))
    return [validate(g) for g in gold]


DECOMP_COLS = ["claim_id", "claim", "text", *ATTRS]


def decomp_export(claims, n, out, seed=0):
    """Blank gold-decomposition sheet with one row per sampled claim. Annotators write the gold sub-claims (one row each,
    copying claim_id) BEFORE seeing any model output, so the gold is not anchored on the system."""
    chosen = random.Random(seed).sample(claims, n)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, DECOMP_COLS)
        w.writeheader()
        for c in chosen:
            w.writerow({"claim_id": c["id"], "claim": c["claim"]})


def read_decomp(path):
    """{claim_id: [sub-claims with ids SC1..]} from a filled sheet; rows with an empty text are ignored."""
    gold = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if (r.get("text") or "").strip():
                subs = gold.setdefault(r["claim_id"], [])
                subs.append({"id": f"SC{len(subs) + 1}", "text": r["text"].strip(),
                             **{a: (r.get(a) or "").strip() for a in ATTRS}})
    return gold


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export"); e.add_argument("--data", nargs="+", required=True); e.add_argument("--out", required=True)
    g = sub.add_parser("agree"); g.add_argument("--a", required=True); g.add_argument("--b", required=True); g.add_argument("--out", required=True)
    m = sub.add_parser("merge"); m.add_argument("--data", nargs="+", required=True); m.add_argument("--a", required=True)
    m.add_argument("--b", required=True); m.add_argument("--adjudicated"); m.add_argument("--out", required=True)
    x = sub.add_parser("decomp-export"); x.add_argument("--data", required=True)
    x.add_argument("--n", type=int, default=40); x.add_argument("--out", required=True)
    s = sub.add_parser("decomp-score"); s.add_argument("--sheet", required=True); s.add_argument("--run")
    s.add_argument("--vs", help="second annotator's sheet: report agreement instead of system accuracy")
    s.add_argument("--gold-out", help="also write the gold decompositions as JSONL for rc.run --subclaims")
    a = ap.parse_args(argv)

    if a.cmd == "export":
        export([c for d in a.data for c in load_jsonl(d)], a.out)
    elif a.cmd == "agree":
        for k, v in agree(read_sheet(a.a), read_sheet(a.b), a.out).items():
            print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")
    elif a.cmd == "merge":
        gold = merge([c for d in a.data for c in load_jsonl(d)], read_sheet(a.a), read_sheet(a.b), a.adjudicated)
        save_jsonl(gold, a.out)
        print(f"{len(gold)} gold claims -> {a.out}")
    elif a.cmd == "decomp-export":
        decomp_export(load_jsonl(a.data), a.n, a.out)
    elif a.cmd == "decomp-score":
        gold = read_decomp(a.sheet)
        if a.gold_out:
            save_jsonl([{"id": k, "subclaims": v} for k, v in gold.items()], a.gold_out)
        preds = ([{"id": k, "trace": {"subclaims": v}} for k, v in read_decomp(a.vs).items()] if a.vs
                 else load_jsonl(Path(a.run) / "predictions.jsonl"))
        for k, v in metrics.decomposition_scores(gold, preds).items():
            print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 6: Push and run the suite on Colab.** Expected: `52 passed` (this exact suite passed on Colab on 2026-11-19).

- [ ] **Step 7: Commit.** `git commit -m "feat: AVeriTeC prep, variant builder, annotation round-trips"`, push.

## Task 11: Annotation guidelines

**Owner:** Jane · **When:** Thu 11/19 – Sun 11/22

**Files:**
- Create: `docs/annotation_guidelines.md`

- [ ] **Step 1: Start from this draft** (it already states the code's rules) and adapt the examples to the team's domain:

````markdown
# RealityCheck annotation guidelines (v1)

You label a claim using **only the passages in its bundle**. Do not use what you know or can look up. If the passages do
not settle the claim, the answer is NEE even if you know the truth.

Each claim gets a sheet row with `pid = CLAIM` (fill `label`, `edge_cases`) and one row per passage
(fill `tier`, `relation`, `decisive`). Use `notes` for anything unusual. Budget about 4 minutes per claim.
These rules are the same ones the S2 verifier applies (`rc/structured.py`, `rc/quantity.py`, `rc/sources.py`).
If you change a rule here, the code must change too.

## Step 1: Read the claim literally and split it into parts

Each separate factual assertion is a part. Judge what the words assert. An implication that is clearly stated
("X causes Y") is a part. An unstated implication is not. Opinion and hype ("amazing", "game-changer") are not parts.

- A **comparison** is one part with two entities: "X lasts twice as long as Y".
- **Several entities or metrics** make one part per (entity, metric) pair. "X and Y both charge in 30 minutes" has two parts.
- A condition stated once ("in everyday use") applies to every part it governs.

For each part, note its **entity** (exact product, model, version, drug and dose, population), **comparator**,
**metric**, **quantity** ("twice", "up to 40%", "at least 10 hours"), **condition** (everyday use, video playback,
in mice, adults over 65) and **time**.

## Step 2: Tier each passage's source

| tier | source |
|---|---|
| 1 | independent test lab, peer-reviewed study, official scientific or regulatory body (WHO, CDC, FDA, NASA, a national statistics office, Notebookcheck, Consumer Reports) |
| 2 | reputable news outlet, professional fact-checker or preprint (Reuters, AP, BBC, The Verge, PolitiFact, arXiv/medRxiv) |
| 3 | the manufacturer, company or anyone with a stake in the claim (press release, marketing page, company blog, the claim's own speaker) |
| 4 | forum, social media, personal blog, anonymous or unknown source |

- Use the site list in `rc/sources.py` when the site is listed there.
- A maker writing about its own product is tier 3 even on a news-style page (e.g. `news.samsung.com` on a Galaxy claim).
- If an AVeriTeC passage's source is an archive link, judge the original site inside the link.
- Tier 1 and 2 are **reliable**. Tier 3 and 4 never decide a label on their own.

## Step 3: Give each passage a relation to the claim

**Relevance comes before reliability.** A tier-1 study about a different product, dose or population is
`not_applicable`, however good the study is.

| relation | when |
|---|---|
| `supports` | the passage speaks to a part **as stated** (same entity/version, comparator, metric, condition, time) and agrees |
| `refutes` | the passage speaks to a part as stated and contradicts it, including a passage that quotes the claim in order to reject it |
| `not_applicable` | on topic, but about a different entity, version, comparator, metric, condition or period; a best case ("up to 2x") for a typical claim; or it takes no position |
| `irrelevant` | shares keywords but is not about the claim's subject |

If a passage supports one part and refutes another, use `refutes`.

**Numbers** (the same rules as `rc/quantity.py`):
- Comparisons are judged on the claimed change. "Twice as long" means +100%, so a like-for-like measurement within
  10% of that change (+90% to +110%) **supports** the claim. +40% **refutes** it.
- "About" or "roughly" doubles the tolerance to 20%.
- "At least X" is supported by any value ≥ 0.9·X.
- A best case ("up to 2x") is `not_applicable` to a typical claim. A claimed maximum ("up to 2x") is checked only against a measured maximum.
- A comparison needs evidence about **both** entities under the same condition. A number for X alone is `not_applicable`.

## Step 4: Decide the label

Apply these in order, using only `supports` / `refutes` passages. "Strong" means the passage states the result
directly, not by hint or hedge. **One outlet counts once**: syndicated copies of the same article are one source.

1. If some part is refuted by a strong, reliable passage, and no reliable passage at least one year newer
   supports that part, the label is **Refuted**.
2. If some part has strong, reliable passages on both sides, and neither side is at least one year newer than the
   other, the label is **Conflicting**. A reliable source against only unreliable ones is not a conflict: the
   reliable side wins.
3. If every part is supported by a reliable passage, the label is **Supported**.
4. Otherwise the label is **NEE**. This covers:
   - no applicable evidence;
   - only tier 3 or 4 support, however many sources;
   - only mismatched evidence;
   - partial support (one part supported, another unaddressed);
   - weak evidence on both sides.

Newer evidence wins only when both passages carry dates and the newer one is at least a calendar year later.

## Step 5: Mark decisive passages

`decisive = y` for the passages your label rests on:
- Supported or Refuted: the reliable passages that support or refute.
- Conflicting: the reliable passages on both sides.
- NEE: mark no passage decisive.

## Step 6: Tag edge cases (claim row, separated by `;`, leave blank if none)

| tag | when |
|---|---|
| `condition_mismatch` | evidence measured under a different condition (lab vs real-world, in mice vs humans) |
| `entity_version_mismatch` | evidence about a previous model, different dose, related product |
| `quantity_mismatch` | different quantity, or "up to" vs typical |
| `partial_support` | a multi-part claim where only some parts are supported |
| `conflict_equal_tier` | reliable sources on both sides |
| `conflict_mixed_tier` | a reliable source on one side, an unreliable one on the other |
| `low_reliability_only` | the only support or refutation is from tier 3 or 4 |
| `topical_distractor` | a passage that shares keywords but says nothing about the claim |
| `outdated_evidence` | a finding superseded by a newer one in the bundle |
| `comparison` | the claim compares two entities |
| `multi_part` | the claim has two or more checkable parts |

## Worked example

Claim: "The new Phone X battery lasts twice as long as the Phone W battery in everyday use."

| pid | passage | tier | relation | decisive |
|---|---|---|---|---|
| P1 | Notebookcheck: Phone X lasted 40% longer than Phone W in continuous video playback. | 1 | not_applicable (condition: video playback, not everyday use) | n |
| P2 | phonex.com: "up to 2x the battery life of Phone W". | 3 | not_applicable (best case, and the maker) | n |
| P3 | Review of Phone W: all-day battery. | 2 | not_applicable (no comparison with Phone X) | n |

Label: **NEE**. Edge cases: `condition_mismatch; quantity_mismatch; low_reliability_only; comparison`.
If P1 had measured +40% **in everyday use**, P1 would be `refutes` and decisive, and the label would be **Refuted**.
If it had measured +95%, it would be `supports` and the label **Supported**.

## Disagreements

The adjudicator resolves each disagreement in `disagreements.csv` (`final` column) by re-applying these steps, and
writes any rule clarification into this document as a numbered note, so later claims follow it.
````

- [ ] **Step 2: Cross-check with the code.** Akshat reads Steps 2–4 next to `sources.tier`, `quantity.compare`, `structured.relation`, `subclaim_verdict` and `combine`. He confirms the guideline gives the same answer as the code on Examples A–F (§2.8).

- [ ] **Step 3: Commit.** `git commit -m "docs: annotation guidelines v1"`, push.

## Task 12: Select the AVeriTeC claims

**Owner:** Arjun runs it; Jane reviews · **When:** Sun 11/22

- [ ] **Step 1: Run on Colab** (about $3):

```python
bg("python -m rc.prep_averitec", "prep"); poll("prep")
```

Expected log:
- `695 keyword-matched claims with >= 2 answered QA passages`;
- `N classified science/technology` (N likely 250–450);
- `test candidates: 70 -> data/averitec_candidates.jsonl; dev: 30 -> data/dev_averitec.jsonl`.

A `warning: only k … available` line is acceptable; Task 13 compensates.

- [ ] **Step 2: Review (Jane).** `sh("python -m rc.annotate export --data data/averitec_candidates.jsonl --out data/annotation/review_averitec.csv")`. Read every claim in Google Sheets. Delete from `data/averitec_candidates.jsonl` any claim that is not science/technology or has unusable passages, noting each id and reason in the commit message. Up to 10 deletions is fine.

- [ ] **Step 3: Commit.** `save("data: AVeriTeC candidates (test 70, dev 30)")`.

## Task 13: Author seeds and build the constructed claims

**Owner:** Jane · **When:** Thu 11/19 – Tue 11/24

**Files:**
- Create: `data/seeds.jsonl` (≥ 22 test seeds), `data/seeds_dev.jsonl` (3 dev seeds); generated `data/constructed.jsonl`, `data/dev_constructed.jsonl`, `data/dev.jsonl`

- [ ] **Step 1: Source the seeds** (format in §6):
  - Topics: about 12 consumer technology (battery life, charging, chip benchmarks, display brightness, storage speed, EV range) and about 10 science (supplement or drug trials, vaccine efficacy, nutrition, sleep, climate statistics).
  - Every passage is a verbatim 1–4 sentence excerpt with its real URL, domain and date.
  - **Complex claims** (feedback point 2): at least 6 seeds are comparisons (`"edge_cases": ["comparison"]`) and at least 6 have two or more checkable parts (`"multi_part"`). At least 4 are partial-support seeds: label NEE, edge cases `["partial_support", "multi_part"]`, and only `key`, `mismatch` and `distractor` roles.
  - Add any source domain missing from `rc/sources.py` to its tier list (Task 4 Step 5).

- [ ] **Step 2: Give every seed these roles:**
  - every seed: 1–2 `key`, at least one `mismatch` (`condition`, `entity` or `quantity`), one `distractor`;
  - at least 15 seeds: a `contra` (most tier 1–2, some tier 4 for `conflict_mixed_tier`);
  - at least 12 seeds: a `low_tier`;
  - at least 8 seeds: an `outdated` passage dated ≥ 1 year before the `key`;
  - at least 6 seeds: a number in the key that the claim gets wrong (e.g. +40% for "twice"), so the quantity check is exercised.

- [ ] **Step 3: Build the variants on Colab**

```python
sh("python -m rc.variants --seeds data/seeds.jsonl --out data/constructed.jsonl")
sh("python -m rc.variants --seeds data/seeds_dev.jsonl --out data/dev_constructed.jsonl")
sh("cat data/dev_averitec.jsonl data/dev_constructed.jsonl > data/dev.jsonl && wc -l data/dev.jsonl")
```

Expected: `22 seeds -> 8x constructed claims`. Add seeds until there are ≥ 80. A `ValueError` names the seed and field to fix.

- [ ] **Step 4: Edge-case coverage check** (Colab cell):

```python
import collections, json
C = [json.loads(l) for f in ("averitec_candidates", "constructed") for l in open(f"{RC}/data/{f}.jsonl")]
print(len(C), collections.Counter(c["label"] for c in C))
print(collections.Counter(t for c in C for t in c["edge_cases"]))
```

Every one of the 11 tags should have ≥ 5 claims among the constructed claims. Recheck on the gold set after Task 17.

- [ ] **Step 5: Commit.** `save("data: seeds and constructed claims")`.

## Task 14: Pilot annotation (20 claims) and agreement

**Owner:** all three (Jane leads) · **When:** Mon 11/23 – Tue 11/24

- [ ] **Step 1: Export identical blank sheets** (Colab):

```python
sh("python -m rc.annotate export --data data/averitec_candidates.jsonl data/constructed.jsonl --out data/annotation/sheet_A.csv")
sh("cp data/annotation/sheet_A.csv data/annotation/sheet_B.csv"); save("data: blank annotation sheets")
```

- [ ] **Step 2: Assign roles.**
  - Sheet A: Jane, all claims.
  - Sheet B: Akshat for the first half (sheet order), Arjun for the second half.
  - Adjudicator: Arjun for the first half, Akshat for the second.

  Import each CSV into its own Google Sheet, and never look at the other sheet.

- [ ] **Step 3: Pilot.** Both annotators label the first 20 claims (about 80 minutes). Download the CSVs, overwrite `sheet_A.csv` / `sheet_B.csv` on the laptop, then commit and push.

- [ ] **Step 4: Agreement** (Colab): `sh("git pull -q && python -m rc.annotate agree --a data/annotation/sheet_A.csv --b data/annotation/sheet_B.csv --out data/annotation/disagreements.csv")`. Expected: `claims: 20` and the four kappas (`label`, `relation`, `tier`, `decisive`). Record them: they go into Task 16 and the report.

- [ ] **Step 5: Calibration meeting (45 min).** Add a numbered note to the guidelines for each recurring disagreement. If `kappa_label` or `kappa_relation` < 0.6, clear the 20 pilot rows, re-annotate under v2 and recompute. Report both rounds.

- [ ] **Step 6: Commit.** `git commit -m "docs: guidelines v2 after pilot; pilot kappa"`, push.

## Task 15: Dev runs, cost check, tuning and freeze

**Owner:** Akshat (prompts, θ, τ, `NLI_DECOMP`); Arjun (B0, B2, cost) · **When:** Mon 11/23 – Tue 12/1

**Files:**
- Modify: `rc/structured.py` (prompts, `THETA`, `S2_THRESHOLD`, `NLI_DECOMP`), `rc/baselines.py` (`LABEL_DEFS`, `B1_SYSTEM`, `NLI_TAU`)
- Create: `docs/prompt_log.md`, `results/dev/...`

- [ ] **Step 1: Smoke test on 3 dev claims**

```python
for s in ["B0", "B1", "S1", "S2"]:
    sh(f"python -m rc.run --strategy {s} --data data/dev.jsonl --out results/dev/smoke/{s} --limit 3")
```

Expected: `<s>: 3 claims, 0 errors -> ...` for each. Open one S2 line and check the `trace.subclaims`, `trace.decomposition`, `trace.evidence` and `rationale`.

- [ ] **Step 2: Cost check.** Run B1 and S2 with `--limit 10` into `results/dev/smoke10/`, then `sh("python -m rc.evaluate --data data/dev.jsonl --runs results/dev/smoke10/B1 results/dev/smoke10/S2 --out results/dev/smoke10/report.md")`. Multiply `cost_usd` by 15 and post it to the team. Stop and decide if the projected total exceeds §4.

- [ ] **Step 3: Full dev runs.** CPU for B0/B1; GPU recommended for S1/S2 (NLI check) and required for B2.

```python
bg("for s in B0 B1 S2 S1 B2; do python -m rc.run --strategy $s --data data/dev.jsonl --out results/dev/$s; done", "dev"); poll("dev")
sh("python -m rc.evaluate --data data/dev.jsonl --runs results/dev/B0 results/dev/B1 results/dev/B2 results/dev/S1 results/dev/S2 --baseline results/dev/B1 --out results/dev/report.md")
save("results: dev round 0")
```

Ignore `rfrr` and the relation and tier accuracies on dev (passages are not annotated). Do look at `decomp_fallback_rate`, `quantity_decided` and `tier_from_registry`.

- [ ] **Step 4: Prompt iteration (at most 3 rounds, B1 gets the same number).** From `results/dev/errors_S2.md` and `errors_B1.md`, change only prompt text. After each change, rerun on dev and append a row to `docs/prompt_log.md`:

```markdown
| date | prompt | change | dev macro-F1 before → after |
|---|---|---|---|
| 2026-11-25 | PASSAGE_SYSTEM | "a study in mice does not apply to humans" added under condition | S2 0.52 → 0.56 |
```

- [ ] **Step 5: Decomposition check.** If `decomp_fallback_rate` > 0.2 on dev, read the fallback traces (`trace.decomposition.faithful` / `complete`). If most fallbacks are correct paraphrases, lower `NLI_DECOMP` to 0.3 and rerun. Record the before and after rates in `docs/prompt_log.md`.

- [ ] **Step 6: θ × τ grid on dev** (GPU; every model call is cached):

```python
for th in ["0.3", "0.4", "0.5", "0.6"]:
    for tau in ["0", "0.1", "0.2", "0.3", "0.4", "0.5"]:
        sh(f"python -m rc.run --strategy S2 --data data/dev.jsonl --theta {th} --threshold {tau} --out results/dev/grid/S2-th{th}-tau{tau}")
import glob, os
sh("python -m rc.evaluate --data data/dev.jsonl --runs " + " ".join(sorted(glob.glob(f"{RC}/results/dev/grid/S2-*"))) + " --out results/dev/grid/report.md")
```

Pick the (θ, τ) with the best macro-F1 (ties go to the lower false-verdict rate). Set `THETA` and `S2_THRESHOLD`.

- [ ] **Step 7: B2 τ sweep** (GPU): `--nli-tau` 0.3–0.7 into `results/dev/tau/B2-t<τ>`; evaluate; set `NLI_TAU`.

- [ ] **Step 8: Freeze** (laptop): `git add -A && git commit -m "freeze: prompts, THETA, S2_THRESHOLD, NLI_DECOMP, NLI_TAU tuned on dev" && git tag freeze-v1 && git push --tags`. Rerun the suite on Colab (expected `52 passed`). If a test pinned a changed constant, update it in the same commit and explain why. After this, any change means re-running every test-set experiment and saying so in the report.

- [ ] **Step 9 (optional, if the budget allows): run-to-run variance.** `sh("RC_CACHE=/content/work/cache2 python -m rc.run --strategy S2 --data data/dev.jsonl --out results/dev/S2-rerun")`. Report the share of claims whose label flips.

## Task 16: Milestone 3 write-up (answers the Milestone 2 feedback)

**Owner:** all; Arjun assembles · **When:** draft Tue 11/24; final by the course deadline (see §3)

**Files:**
- Create: `docs/milestone3/milestone3.tex` (same template as the Milestone 2 PDF) and `docs/milestone3/milestone3.pdf`

- [ ] **Step 1: Sections and their sources**
  1. *Changes since Milestone 2*: the §1 table, one row per feedback point, shortened.
  2. *Technical design*:
     - a pipeline figure: LLM boxes (decompose, passage analysis) vs code boxes (NLI check, quantity, registry, aggregator);
     - §2.1 with the three complex-claim examples;
     - §2.2 (validation formula, fallback, extraction evaluation protocol, oracle experiment);
     - §2.3 (relation order, number rules table);
     - §2.4 (registry, conflict of interest, fallback);
     - §2.5–2.6 (the formulas exactly as written, decision order);
     - §2.8 (Examples A–F as a table, A marked "live run").
  3. *Unhappy paths*: the §2.9 catalogue (the full table in an appendix, the 8 most important rows in the body).
  4. *Progress*: data counts (Tasks 12–13), pilot κ (Task 14), dev table B0–S2 with cost per claim (Task 15), decomposition fallback rate on dev.
  5. *Updated experiments*: main comparison; the 7 ablations (§2.7); θ × τ sensitivity; decomposition evaluation and oracle (Task 20); robustness; model choice.
  6. *Risks*: API budget (mitigated by the cache and the cost check); annotation time (split sheets); NLI false fallbacks (rate monitored, threshold tuned); registry coverage (`tier_how` share reported).
  7. *Timeline*: §3.
- [ ] **Step 2: Check the write-up against the feedback.** Every sentence of `feedback_proposal2.txt` must be answered by a named section with a mechanism, a formula or an example, and a measurement. Ask a teammate who did not write it to tick each one off.
- [ ] **Step 3: Commit and submit.** `git add docs/milestone3 && git commit -m "docs: milestone 3"`, push, and submit the PDF.

## Task 17: Full annotation, adjudication, frozen test set

**Owner:** all (Jane runs the merge) · **When:** Wed 11/25 – Tue 12/1

- [ ] **Step 1: Annotate the remaining claims** (about 4 minutes per claim). Jane does sheet A; Akshat and Arjun split sheet B. Deadline Sun 11/29. Commit the CSVs.

- [ ] **Step 2: Agreement.** `sh("git pull -q && python -m rc.annotate agree --a data/annotation/sheet_A.csv --b data/annotation/sheet_B.csv --out data/annotation/disagreements.csv")`. Record the kappas (target ≥ 0.6).

- [ ] **Step 3: Adjudicate** by filling the `final` column of `disagreements.csv`. Commit and push.

- [ ] **Step 4: Merge** (Colab):

```python
sh("git pull -q && python -m rc.annotate merge --data data/averitec_candidates.jsonl data/constructed.jsonl "
   "--a data/annotation/sheet_A.csv --b data/annotation/sheet_B.csv --adjudicated data/annotation/disagreements.csv --out data/test.jsonl")
```

Expected: `1xx gold claims -> data/test.jsonl`. A `cannot merge:` message lists the cells that still need a `final` value.

- [ ] **Step 5: Composition and leakage checks** (Colab cell):

```python
import collections, json
T = [json.loads(l) for l in open(f"{RC}/data/test.jsonl")]
D = [json.loads(l) for l in open(f"{RC}/data/dev.jsonl")]
print(len(T), collections.Counter(c["label"] for c in T), collections.Counter(c["origin"] for c in T))
print(collections.Counter(t for c in T for t in c["edge_cases"]))
print("passages per claim", collections.Counter(len(c["passages"]) for c in T))
print("annotators kept the proposed label:", sum(c["meta"]["proposed_label"] == c["label"] for c in T) / len(T))
assert not {c["claim"] for c in T} & {c["claim"] for c in D}, "dev/test overlap"
```

Each label needs ≥ 20 claims and each tag ≥ 5; if not, add seeds (Task 13), annotate them, and re-merge.

- [ ] **Step 6: Freeze.** `save("data: frozen gold test set")`; on the laptop, `git pull && git tag test-v1 && git push --tags`.

## Task 18: Main comparison

**Owner:** Arjun · **When:** Wed 12/2

- [ ] **Step 1: Run every strategy** (GPU runtime: S1/S2 use the NLI check, B2 needs it; about 1 h; about $25):

```python
bg("for s in B1 S2 S1 B0 B2; do python -m rc.run --strategy $s --data data/test.jsonl --out results/main/$s; done", "main"); poll("main")
```

Call `poll("main")` until `JOB_DONE`. Every run must report `0 errors`. If one does not, rerun that strategy: cached calls are free and only the failures retry.

- [ ] **Step 2: Evaluate and check the targets**

```python
sh("python -m rc.evaluate --data data/test.jsonl --runs results/main/B0 results/main/B1 results/main/B2 results/main/S1 results/main/S2 --baseline results/main/B1 --out results/main/report.md")
import json; R = json.load(open(f"{RC}/results/main/report.json"))
print("S2 - B1 macro-F1:", round(R["S2"]["macro_f1"] - R["B1"]["macro_f1"], 3), "(target >= 0.10)")
print("S2 NEE recall:", round(R["S2"]["nee_recall"], 3), "(target >= 0.70)")
print("S2 false-verdict rate:", round(R["S2"]["false_verdict_rate"], 3), "(target < 0.20)")
save("results: main comparison")
```

Report whether each target was met, with the bootstrap CI, whatever the outcome.

## Task 19: Ablations and sensitivity

**Owner:** Arjun · **When:** Thu 12/3

- [ ] **Step 1: The seven ablations** (§2.7; all cached except `decomposition` and part of `decomp_check`):

```python
AB = ["applicability", "quantity", "reliability", "conflict", "threshold", "decomp_check", "decomposition"]
bg("; ".join(f"python -m rc.run --strategy S2 --ablate {a} --data data/test.jsonl --out results/ablation/S2-no-{a}" for a in AB), "abl"); poll("abl")
sh("python -m rc.evaluate --data data/test.jsonl --runs results/main/S2 " + " ".join(f"results/ablation/S2-no-{a}" for a in AB)
   + " --baseline results/main/S2 --out results/ablation/report.md"); save("results: ablations")
```

How to read the report:
- The largest negative `diff` is the mechanism that drives the gains.
- In the per-tag table: `quantity` should hurt `quantity_mismatch`; `applicability` the `*_mismatch` tags; `reliability` `low_reliability_only` and `conflict_mixed_tier`; `conflict` `conflict_*` and `outdated_evidence`; `decomposition` `multi_part` and `partial_support`.

- [ ] **Step 2: θ × τ sensitivity on test** (the same grid as Task 15 Step 6, with `--data data/test.jsonl` and output `results/sensitivity/`). This is a robustness check of the conclusion, **not** a re-selection. Report it as a macro-F1 table (rows θ, columns τ) and state whether S2 > B1 holds across the grid.

## Task 20: Decomposition evaluation (feedback point 2)

**Owner:** Jane (gold A), Akshat (gold B on 10), Arjun (runs) · **When:** Wed 12/2 – Sat 12/5

- [ ] **Step 1: Choose 40 claims, half of them complex** (Colab):

```python
import json, random
T = [json.loads(l) for l in open(f"{RC}/data/test.jsonl")]
cx = [c for c in T if {"comparison", "multi_part"} & set(c["edge_cases"])]; rest = [c for c in T if c not in cx]
rng = random.Random(0); pick = rng.sample(cx, min(20, len(cx))); pick += rng.sample(rest, 40 - len(pick))
with open(f"{RC}/data/decomp40.jsonl", "w") as f: f.writelines(json.dumps(c) + "\n" for c in pick)
sh("python -m rc.annotate decomp-export --data data/decomp40.jsonl --n 40 --out data/annotation/decomp_A.csv")
sh("python -m rc.annotate decomp-export --data data/decomp40.jsonl --n 10 --out data/annotation/decomp_B.csv")
save("data: gold decomposition sheets")
```

- [ ] **Step 2: Write the gold decompositions blind.** Do not open `results/` first. Jane fills `decomp_A.csv` (40 claims) and Akshat fills `decomp_B.csv` (10 claims) in Google Sheets, following guidelines Step 1: one row per sub-claim, `claim_id` copied, all six fields. Commit the CSVs.

- [ ] **Step 3: Agreement and system accuracy**

```python
sh("git pull -q && python -m rc.annotate decomp-score --sheet data/annotation/decomp_A.csv --vs data/annotation/decomp_B.csv")
sh("python -m rc.annotate decomp-score --sheet data/annotation/decomp_A.csv --run results/main/S2 --gold-out data/gold_subclaims.jsonl")
```

Expected: one line each for `claims`, `subclaim_precision`, `subclaim_recall`, `subclaim_f1`, the six `<field>_accuracy` values and `decomposition_exact`. Note that S2's trace holds the subclaims it actually used; for fallback claims that is the whole claim. Also run the scorer on `results/ablation/S2-no-decomp_check` to score the raw LLM decompositions.

- [ ] **Step 4: Oracle run** (error propagation; about $4):

```python
sh("python -m rc.run --strategy S2 --data data/decomp40.jsonl --out results/decomp/S2")   # cached from Task 18
sh("python -m rc.run --strategy S2 --data data/decomp40.jsonl --subclaims data/gold_subclaims.jsonl --out results/decomp/S2-oracle")
sh("python -m rc.run --strategy B1 --data data/decomp40.jsonl --out results/decomp/B1")
sh("python -m rc.evaluate --data data/decomp40.jsonl --runs results/decomp/B1 results/decomp/S2 results/decomp/S2-oracle --baseline results/decomp/S2 --out results/decomp/report.md")
save("results: decomposition evaluation")
```

The S2-oracle minus S2 macro-F1 difference (with its CI) is the cost of decomposition errors. Report it next to the extraction metrics and the fallback rate.

## Task 21: Robustness

**Owner:** Arjun · **When:** Fri 12/4 – Sat 12/5

- [ ] **Step 1: Perturbed datasets**

```python
sh("python -m rc.perturb --data data/test.jsonl --kind shuffle --seed 1 --out data/robust/shuffle1.jsonl")
sh("python -m rc.perturb --data data/test.jsonl --kind distract --k 3 --out data/robust/distract3.jsonl")
for n in [2, 3, 5, 8]:
    sh(f"python -m rc.perturb --data data/test.jsonl --kind size --k {n} --out data/robust/size{n}.jsonl")
```

- [ ] **Step 2: Runs** (GPU runtime)

```python
V = ["shuffle1", "distract3", "size2", "size3", "size5", "size8"]
bg("; ".join(f"python -m rc.run --strategy {s} --data data/robust/{v}.jsonl --out results/robust/{v}/{s}" for v in V for s in ["S2", "B1", "B2"]), "robust"); poll("robust")
```

- [ ] **Step 3: Compare each strategy with itself on the same claims**

```python
import json, sys; sys.path.insert(0, RC)
from rc import metrics
from rc.data import load_jsonl
rows = []
for v in V:
    data = load_jsonl(f"{RC}/data/robust/{v}.jsonl"); ids = [c["id"] for c in data]; gold = [c["label"] for c in data]
    for s in ["B1", "B2", "S2"]:
        pv = {p["id"]: p["label"] for p in load_jsonl(f"{RC}/results/robust/{v}/{s}/predictions.jsonl")}
        pm = {p["id"]: p["label"] for p in load_jsonl(f"{RC}/results/main/{s}/predictions.jsonl")}
        rows.append((v, s, len(ids), metrics.macro_f1(gold, [pm[i] for i in ids]), metrics.macro_f1(gold, [pv[i] for i in ids])))
for r in rows: print("%-10s %-3s n=%3d  main %.3f  perturbed %.3f  delta %+.3f" % (*r, r[4] - r[3]))
json.dump(rows, open(f"{RC}/results/robust/summary.json", "w"), indent=1)
```

Sanity check: S2 on `shuffle1` must give delta `+0.000`, because it is order-invariant by construction. Anything else is a bug.

- [ ] **Step 4: Bundle-size figure**

```python
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(5, 3.5))
for s in ["B1", "B2", "S2"]:
    pts = [(int(v[4:]), r[4]) for v in V if v.startswith("size") for r in rows if r[0] == v and r[1] == s]
    ax.plot([x for x, _ in pts], [y for _, y in pts], marker="o", label=s)
ax.set_xlabel("passages per claim"); ax.set_ylabel("macro-F1"); ax.legend(); fig.tight_layout()
fig.savefig(f"{RC}/results/robust/bundle_size.png", dpi=150); save("results: robustness")
```

## Task 22: Model choice: open-weight vs frontier

**Owner:** Arjun · **When:** Sat 12/5 · GPU runtime

- [ ] **Step 1: Add `colab/cells/02_gpu.py`** (these commands were verified on Colab on 2026-11-19), push, then `sh("git pull -q && python colab/make_notebook.py"); save("chore: notebook with GPU cell")`. Expected: `3 cells`.

```python
# === Open-weight model server (Task 22 only). GPU runtime; a T4 is enough for a 7-8B model. Run after 01_session. ===
OPEN_MODEL = "qwen2.5:7b-instruct"  # verified 2026-11-19 with Ollama 0.40.16; record the exact tag in the report
subprocess.run("(command -v ollama || (apt-get -qq install -y zstd > /dev/null && curl -fsSL https://ollama.com/install.sh | sh))"
               f" > {WORK}/ollama_install.log 2>&1", shell=True)
subprocess.Popen(f"OLLAMA_CONTEXT_LENGTH=8192 nohup ollama serve > {WORK}/ollama.log 2>&1 &", shell=True)
time.sleep(5)
subprocess.run(f"ollama pull {OPEN_MODEL} > {WORK}/ollama_pull.log 2>&1", shell=True, check=True)
os.environ["RC_OPENAI_BASE_URL"] = "http://localhost:11434/v1"
print(subprocess.run("ollama --version; ollama list", shell=True, capture_output=True, text=True).stdout)
```

- [ ] **Step 2: Run S2 and B1 with the open model** (about 1–2 h, $0; keep the laptop awake and `poll`):

```python
bg("python -m rc.run --strategy S2 --model qwen2.5:7b-instruct --workers 2 --data data/test.jsonl --out results/model/S2-qwen7b; "
   "python -m rc.run --strategy B1 --model qwen2.5:7b-instruct --workers 2 --data data/test.jsonl --out results/model/B1-qwen7b", "model")
poll("model", 15)
```

- [ ] **Step 3: Evaluate**

```python
sh("python -m rc.evaluate --data data/test.jsonl --runs results/main/B1 results/main/S2 results/model/B1-qwen7b results/model/S2-qwen7b --baseline results/main/S2 --out results/model/report.md")
save("results: model choice")
```

Report `cost_usd` (Claude), `sec_per_claim` and the GPU type. Also report how often the deterministic checks overrode the small model: count `trace.evidence` items with `q_check` in (`contradicts`, `match`) where the LLM's own `stance` disagreed. Example A shows this happening with qwen.

## Task 23: Error analysis, final report and presentation

**Owner:** all · **When:** Mon 12/7 – Tue 12/15

- [ ] **Step 1: Code the errors.** Take every S2 and B1 error from `results/main/errors_*.md` (cap 40 each). Give each one primary cause:
  - `decomposition` (wrong split or fields);
  - `missed mismatch`;
  - `false mismatch`;
  - `stance`;
  - `quantity parse`;
  - `tier`;
  - `aggregation rule`;
  - `abstention margin`;
  - `annotation ambiguity`;
  - `API error`.

  Count the causes per strategy and keep one example of each.

- [ ] **Step 2: Memory reliance.** Count where B0 is right and B1 wrong, and the reverse. Count gold-NEE claims that B0 labels Supported or Refuted.

- [ ] **Step 3: Write the report.** Each section takes its numbers from these sources:
  1. Research question.
  2. Data:
     - composition: Task 17 Step 5;
     - κ: Tasks 14 and 17;
     - decomposition agreement: Task 20.
  3. Method: §2 (formulas, worked examples, catalogue).
  4. Results:
     - main table + bootstrap: `results/main/report.md`;
     - risk–coverage figure: `report.png`;
     - per-edge-case table.
  5. Ablations and sensitivity: Task 19.
  6. Decomposition: extraction metrics, oracle gap, fallback rate (Task 20).
  7. Robustness: Task 21.
  8. Model choice: Task 22.
  9. Trajectory: relation accuracy, `relation_recall_not_applicable`, tier accuracy, `tier_from_registry`, RFRR.
  10. Error analysis: Steps 1–2.
  11. Limitations: §2.10.
  12. Conclusion: the research question, with each target met or missed.

- [ ] **Step 4: Slides** (10–12): problem, battery example, pipeline (LLM vs code boxes), dataset, main result, risk–coverage, ablations, decomposition oracle, robustness, an error example, conclusion.

- [ ] **Step 5: Final commit.** `git add -A && git commit -m "docs: final report and slides" && git tag final && git push --tags`.

## Task 24 (stretch, only if Tasks 18–22 are done by Tue 12/8): Demo with screenshot input

**Owner:** Akshat · **Files:** Create `demo/app.py` · **Status:** compiles; not run yet

- [ ] **Step 1: Write `demo/app.py`**

```python
"""Thin demo layer: paste (or screenshot) a claim, paste evidence, get the S2 verdict.

pip install streamlit && streamlit run demo/app.py
"""
import base64
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rc.structured import s2  # noqa: E402

MODEL = "claude-opus-5-5"


@st.cache_data
def read_screenshot(data, media_type):
    import anthropic

    resp = anthropic.Anthropic().messages.create(
        model=MODEL,
        max_tokens=4000,
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": base64.b64encode(data).decode()}},
            {"type": "text", "text": "State the main factual claim made in this screenshot as one plain sentence. Output only that sentence."},
        ]}],
    )
    return next(b.text for b in resp.content if b.type == "text").strip()


def parse_passages(raw):
    """Blocks separated by blank lines; first line of a block is 'source | url | date', the rest is the passage."""
    out = []
    for i, block in enumerate(b for b in raw.strip().split("\n\n") if b.strip()):
        head, _, text = block.strip().partition("\n")
        source, url, date = ([x.strip() for x in head.split("|")] + ["", "", ""])[:3]
        out.append({"pid": f"P{i + 1}", "text": text.strip(), "source": source or None, "url": url or None, "date": date or None})
    return out


st.title("RealityCheck")
shot = st.file_uploader("Screenshot of a post (optional)", type=["png", "jpg", "jpeg"])
claim = st.text_input("Claim", value=read_screenshot(shot.getvalue(), shot.type) if shot else "")
raw = st.text_area("Evidence: one block per passage; first line 'source | url | date', then the text; blank line between blocks",
                   height=300)
if st.button("Check") and claim and raw.strip():
    with st.spinner("Checking the evidence..."):
        out = s2({"id": "demo", "claim": claim, "claim_date": None, "passages": parse_passages(raw)},
                 {"model": MODEL, "effort": "medium"})
    st.header(f"{out['label']} (confidence {out['confidence']:.2f})")
    st.write("Passages relied on:", ", ".join(out["cited"]) or "none")
    st.code(out["rationale"])
    st.table([{"passage": pid, "relation": rel, "source tier": out["trace"]["passages"][pid]["source_tier"]}
              for pid, rel in out["trace"]["passage_relations"].items()])
```

- [ ] **Step 2: Run it on Colab**

```python
bg("pip install -q streamlit && streamlit run demo/app.py --server.port 8501 --server.headless true", "demo"); time.sleep(20)
from google.colab import output; output.serve_kernel_port_as_window(8501)
```

Check it with Example A (expected: Refuted) and with a screenshot of a post making a claim.

- [ ] **Step 3: Commit.** `git commit -m "feat: demo app"`, push.

**Other stretch goals (proposal §8):**
- Live retrieval: Claude's `web_search_20260209` tool builds the bundle, then S2 runs on it; evaluate end-to-end on 30 claims.
- Learned reliability weights: fit ρ on dev relations. This must happen before `freeze-v1`, or the main runs must be redone.

---

## Spec and feedback coverage check

| Requirement | Where |
|---|---|
| 4 labels + confidence + cited evidence for every strategy | Tasks 7–9 |
| B0, B1, B2, S1, S2 | Tasks 7, 8 |
| Claim analyzer, evidence analyzer, relation judge, aggregator, report | Task 8 (`decompose`, `analyze`, `relation`, `aggregate`, `explain`) |
| About 150 claims (about 70 AVeriTeC + about 80 constructed), guidelines, pilot, κ ≥ 0.6, edge-case tags | Tasks 10–14, 17 |
| All proposal edge cases + `comparison`, `multi_part` | `rc/data.py:EDGE_CASES`, Tasks 13, 17 |
| Outcome metrics (macro-F1, per-class recall, NEE P/R, FVR, risk–coverage, Conflicting F1) | Tasks 5, 9 |
| Trajectory metrics (relation accuracy, attribute accuracy on 40 claims, right for the right reason) | Tasks 5, 9, 20 |
| Targets | Task 18 Step 2 |
| Main comparison by edge case; ablations; robustness; model choice | Tasks 18, 19, 21, 22 |
| Feedback: technical depth beyond multiple LLM calls | §2; Tasks 3, 4, 8; ablations in Task 19 |
| Feedback (1): reliability implementation and the reliable-but-irrelevant case | §2.4–2.6, Examples B–F; Tasks 4, 8 |
| Feedback (2): complex claims, extraction method, extraction evaluation, wrong decompositions | §2.1–2.2; Tasks 8, 20 |
| Feedback (3): contradictions and other unhappy paths | §2.6, §2.9; `tests/test_structured.py` |
| Feedback: more technical detail in the next milestone | Task 16 |
| Stretch: live retrieval, screenshot input, demo, learned weights | Task 24 + notes |
