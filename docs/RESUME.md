# First-draft status (2026-11-19, ~20:00 UTC)

Milestone 3 draft (Claude Doc): https://claude.ai/artifact/1XcBJ1GS87tbciRh3XXBqH

**Restore on a fresh Colab runtime:** mount Drive, then
`tar xzf /content/drive/MyDrive/realitycheck_backup/rc_latest.tgz -C /content`. That restores `/content/rc` (code,
data, all results, the LLM cache of about 2,600 calls) and `/content/work/.anthropic_key`. Then `cd /content/rc` and set:
- `RC_CACHE=/content/rc/cache`;
- `RC_OPENAI_BASE_URL=http://localhost:11434/v1`;
- `ANTHROPIC_API_KEY` from the key file.

To run the qwen models, reinstall Ollama and pull them.

## Data
- `data/averitec_candidates.jsonl`: 70 evaluation claims (20 Supported / 20 Refuted / 15 Conflicting / 15 NEE).
- `data/dev.jsonl`: 30 dev claims.
- Both use AVeriTeC labels as provisional gold. No constructed claims and no human annotation yet.

## Results on the 70 evaluation claims (Claude Opus 5.5, prompts and thresholds frozen after dev round 1)

| system | macro-F1 | NEE recall | false-verdict rate | AURC |
|---|---|---|---|---|
| B0 | 0.443 | 0.27 | 0.73 | 0.314 |
| B1 | 0.524 | 0.47 | 0.53 | 0.184 |
| B2 | 0.454 | 0.47 | 0.47 | 0.378 |
| S1 | 0.530 | 0.47 | 0.53 | 0.596 |
| S2 | 0.449 | 0.60 | 0.40 | 0.657 |

**Ablations, Δ macro-F1 vs S2:**
- removing reliability: +0.081, CI [0.003, 0.167];
- removing applicability: −0.052, CI [−0.101, −0.012];
- every other ablation: |Δ| ≤ 0.03, CI includes 0.

**Robustness:**
- shuffled passages: S2 0 label flips, B1 4;
- +3 distractors: S2 3 flips, B1 7.

**Open-weight models (B1 / S2 macro-F1):**
- qwen 14B: 0.677 / 0.419;
- qwen 7B: 0.557 / 0.352.

Most of qwen's B1 advantage comes from predicting Conflicting, which AVeriTeC uses for cherry-picking.

Claude spend so far: $17.53.

## Code changes since the plan
- `rc/prep_averitec.py`: topic filter runs in parallel.
- `colab/cells/01_session.py`: `bg()` writes jobs to a script file (fixes `$s` expansion).
- Round-1 prompt edits in `rc/structured.py` (CLAIM_SYSTEM, PASSAGE_SYSTEM) and `rc/baselines.py` (LABEL_DEFS).

## Next
See the doc's "Prioritized plan":
1. constructed claims;
2. annotation and κ;
3. S2 fixes (tiers as tie-breakers, NEE confidence, whole-bundle reading);
4. final runs on the frozen set.
