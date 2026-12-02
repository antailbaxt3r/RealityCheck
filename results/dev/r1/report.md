# Results on data/dev.jsonl (30 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 30 | 0 | 0.600 | 0.478 | 1.000 | 1.000 | 0.000 | 0.286 | 1.000 | 0.714 | 0.000 | 0.282 | 0.583 | 0.067 | 0.282 | 5.672 |
| B1 | 30 | 0 | 0.767 | 0.654 | 1.000 | 1.000 | 0.000 | 1.000 | 0.875 | 0.000 | 0.000 | 0.157 | 0.750 | 0.233 | 0.313 | 4.892 |
| B2 | 30 | 0 | 0.467 | 0.445 | 0.500 | 0.625 | 0.143 | 0.571 | 0.308 | 0.429 | 0.222 | 0.394 | 0.500 | 0.133 | 0.000 | 0.407 |
| S1 | 30 | 0 | 0.667 | 0.567 | 1.000 | 0.875 | 0.000 | 0.714 | 0.833 | 0.286 | 0.000 | 0.262 | 0.750 | 0.167 | 1.750 | 3.270 |
| S2 | 30 | 0 | 0.600 | 0.510 | 0.750 | 0.625 | 0.000 | 1.000 | 0.500 | 0.000 | 0.000 | 0.297 | 0.667 | 0.233 | 1.750 | 21.460 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 102 | 0.118 | 0.000 | 0.000 | 0.000 | 0.800 | 0.000 | 0.314 | 0.033 | 0.053 |
| S2 | 102 | 0.118 | 0.000 | 0.000 | 0.000 | 0.800 | 0.000 | 0.314 | 0.033 | 0.053 |

## Accuracy by edge case (n in header)

| run | none (30) |
|---|---|
| B0 | 0.600 |
| B1 | 0.767 |
| B2 | 0.467 |
| S1 | 0.667 |
| S2 | 0.600 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| B0 | -0.177 | -0.311 | -0.051 |
| B2 | -0.209 | -0.392 | -0.044 |
| S1 | -0.087 | -0.208 | -0.000 |
| S2 | -0.145 | -0.286 | -0.043 |

![risk-coverage](report.png)
