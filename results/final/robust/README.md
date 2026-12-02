# Robustness runs on test-v2 (62 claims)

| Run | Data | What it adds | Labels changed vs main (B1 / S2 / B2) |
|---|---|---|---|
| `shuffle1` | `data/robust_v2/shuffle1.jsonl` | passages in a new order | 3 / 0 / 0 |
| `distract3x` (use this) | `data/robust_v2/distract3x.jsonl` | 3 passages from claims of the other origin (`rc.perturb --cross-origin`) | 1 / 0 / 1 |
| `distract3` (do not report as robustness) | `data/robust_v2/distract3.jsonl` | 3 most word-overlapping passages from any other claim | 13 / 12 / 11 |

`distract3` is contaminated. Within one origin, the most overlapping passage is often real evidence for the claim:
another seed about the same phone (for example the Tom's Guide iPhone 16 Pro Max vs 15 Pro Max table added to
`cx-s04-low_only`), or a WHO answer on home remedies added to `av-0729`. 11 of the 14 changed claims are constructed.
Those passages were tagged gold `irrelevant`, which is wrong, so its scores measure new evidence, not noise.
`distract3x` draws only from the other origin (health passages for phone claims and the reverse), which cannot settle the claim.
