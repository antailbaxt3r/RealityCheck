# Results on data/dev.jsonl (30 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 30 | 0 | 0.567 | 0.452 | 1.000 | 0.875 | 0.000 | 0.286 | 0.667 | 0.714 | 0.000 | 0.263 | 0.625 | 0.067 | 0.276 | 5.268 |
| B1 | 30 | 0 | 0.700 | 0.601 | 1.000 | 1.000 | 0.000 | 0.714 | 1.000 | 0.286 | 0.000 | 0.193 | 0.708 | 0.167 | 0.307 | 4.444 |
| B2 | 30 | 0 | 0.467 | 0.445 | 0.500 | 0.625 | 0.143 | 0.571 | 0.308 | 0.429 | 0.222 | 0.394 | 0.500 | 0.133 | 0.000 | 0.407 |
| S1 | 30 | 0 | 0.533 | 0.462 | 0.875 | 0.625 | 0.000 | 0.571 | 0.444 | 0.286 | 0.000 | 0.555 | 0.583 | 0.133 | 1.740 | 3.309 |
| S2 | 30 | 0 | 0.500 | 0.431 | 0.625 | 0.625 | 0.000 | 0.714 | 0.385 | 0.286 | 0.000 | 0.506 | 0.583 | 0.167 | 1.740 | 20.129 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 102 | 0.108 | 0.000 | 0.000 | 0.000 | 0.733 | 0.000 | 0.314 | 0.033 | 0.052 |
| S2 | 102 | 0.108 | 0.000 | 0.000 | 0.000 | 0.733 | 0.000 | 0.314 | 0.033 | 0.052 |

## Accuracy by edge case (n in header)

| run | none (30) |
|---|---|
| B0 | 0.567 |
| B1 | 0.700 |
| B2 | 0.467 |
| S1 | 0.533 |
| S2 | 0.500 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| B0 | -0.149 | -0.283 | -0.034 |
| B2 | -0.155 | -0.370 | 0.058 |
| S1 | -0.138 | -0.260 | -0.041 |
| S2 | -0.170 | -0.304 | -0.059 |

![risk-coverage](report.png)
