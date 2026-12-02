# Results on data/dev_v2.jsonl (100 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 100 | 0 | 0.660 | 0.566 | 0.929 | 0.893 | 0.045 | 0.636 | 0.609 | 0.364 | 0.087 | 0.173 | 0.738 | 0.140 | 1.088 | 0.002 |
| S1 | 100 | 0 | 0.590 | 0.511 | 0.893 | 0.857 | 0.136 | 0.318 | 0.467 | 0.682 | 0.222 | 0.283 | 0.625 | 0.070 | 6.220 | 2.091 |
| S2M3 | 100 | 0 | 0.510 | 0.469 | 0.607 | 0.571 | 0.091 | 0.727 | 0.340 | 0.273 | 0.154 | 0.492 | 0.537 | 0.160 | 5.830 | 2.062 |
| S2 | 100 | 0 | 0.490 | 0.444 | 0.643 | 0.643 | 0.091 | 0.500 | 0.306 | 0.500 | 0.154 | 0.394 | 0.537 | 0.110 | 6.220 | 3.648 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.058 |
| S2M3 | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.059 |
| S2 | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.058 |

## Accuracy by edge case (n in header)

| run | none (100) |
|---|---|
| B1 | 0.660 |
| S1 | 0.590 |
| S2M3 | 0.510 |
| S2 | 0.490 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S1 | -0.055 | -0.161 | 0.049 |
| S2M3 | -0.096 | -0.195 | 0.008 |
| S2 | -0.122 | -0.216 | -0.026 |

![risk-coverage](report.png)
