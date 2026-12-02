# freeze-v2: S2 v2 settings (decided 2026-12-01)

**Decision**
- **Whole-bundle read:** off.
- **θ and τ:** unchanged, θ = 0.5 and τ = 0.3.
- **Still on:** tier tie-break and judge-based NEE confidence.
- **S1:** the bundle read is also off in `S1_RULES`, so S2 is still "S1 + reliability, conflict resolution and abstention".
  The S1 dev_v2 numbers below were made with the bundle read on, so S1 will change in the final runs.

Evidence comes from dev_v2: 100 claims, scored against AVeriTeC's labels (provisional gold).

## With vs without the whole-bundle read (τ = 0.3)

| θ | bundle read | macro-F1 | NEE recall | false-verdict rate | AURC |
|---|---|---|---|---|---|
| 0.3 | on | 0.481 | 0.364 | 0.636 | 0.384 |
| 0.3 | off | 0.506 | 0.591 | 0.409 | 0.374 |
| **0.5** | on (S2 v2 as run) | 0.444 | 0.500 | 0.500 | 0.394 |
| **0.5** | **off (frozen)** | **0.469** | **0.727** | **0.273** | **0.381** |
| 0.6 | on | 0.424 | 0.591 | 0.409 | 0.397 |
| 0.6 | off | 0.436 | 0.773 | 0.227 | 0.385 |
| – | B1 | 0.566 | 0.636 | 0.364 | 0.173 |

Turning the bundle read off is better at every θ on all four metrics.

At θ = 0.5, the macro-F1 gain is +0.026 (paired bootstrap 95% CI [−0.022, 0.075]). Most of the benefit is in
abstention: NEE recall rises by 0.23, and the false-verdict rate falls by the same amount.

## Why θ = 0.5 and τ = 0.3
- **θ = 0.5** is the lowest θ that reaches the NEE-recall target of 0.70.
- **θ = 0.3** would add 0.036 macro-F1 (CI [−0.018, 0.100]), but it would drop NEE recall to 0.591 and raise the
  false-verdict rate to 0.409.
- **τ** barely matters at θ = 0.5: any τ from 0 to 0.4 changes at most one label, so it stays at 0.3.

## Other S2 v2 switches
- **Tie-break:** changes no dev label.
- **Judge-based NEE confidence:** changes no label, but improves AURC from 0.492 to 0.381. That's S2M3 vs the frozen
  S2, whose labels are identical.

## Caveats
- **B1 still leads on dev macro-F1,** by 0.096 (CI [−0.008, 0.195]). The frozen S2 leads on NEE recall
  (0.727 vs 0.636) and on false-verdict rate (0.273 vs 0.364).
- **The `bundle_read` ablation is now a no-op for S2.** Drop it from the final ablation list and cite this table, or run
  S2 with `bundle_read=True` as a separate variant.

## How the "off" rows were computed
S2's decision step (`aggregate`) is deterministic, so `python -m rc.replay_grid` re-ran it on the saved traces of
`results/dev_v2/S2` and `results/dev_v2/abl/S2-no-bundle_read`. No model calls were needed. As a check, it reproduces
all 100 saved labels of both runs at their own θ and τ.
