# Results on data/averitec_candidates.jsonl (70 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 70 | 0 | 0.614 | 0.524 | 0.900 | 0.850 | 0.067 | 0.467 | 0.467 | 0.533 | 0.125 | 0.184 | 0.696 | 0.100 | 0.775 | 4.901 |
| S2 | 70 | 0 | 0.471 | 0.449 | 0.550 | 0.550 | 0.133 | 0.600 | 0.273 | 0.400 | 0.211 | 0.657 | 0.464 | 0.129 | 4.079 | 18.474 |
| B1-14b | 70 | 0 | 0.700 | 0.677 | 0.800 | 0.850 | 0.467 | 0.600 | 0.562 | 0.267 | 0.538 | 0.326 | 0.750 | 0.129 | 0.000 | 8.586 |
| S2-14b | 70 | 0 | 0.443 | 0.419 | 0.650 | 0.350 | 0.133 | 0.600 | 0.281 | 0.400 | 0.222 | 0.575 | 0.518 | 0.129 | 0.000 | 63.690 |
| B1-7b | 70 | 0 | 0.600 | 0.557 | 0.800 | 0.700 | 0.200 | 0.600 | 0.429 | 0.267 | 0.286 | 0.261 | 0.589 | 0.129 | 0.000 | 5.267 |
| S2-7b | 70 | 0 | 0.343 | 0.352 | 0.400 | 0.150 | 0.267 | 0.600 | 0.243 | 0.400 | 0.381 | 0.730 | 0.357 | 0.129 | 0.000 | 30.782 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-14b | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.214 | 0.123 |
| S2-7b | 247 | 0.097 | 0.000 | 0.000 | 0.000 | 0.857 | 0.000 | 0.506 | 0.357 | 0.078 |

## Accuracy by edge case (n in header)

| run | none (70) |
|---|---|
| B1 | 0.614 |
| S2 | 0.471 |
| B1-14b | 0.700 |
| S2-14b | 0.443 |
| B1-7b | 0.600 |
| S2-7b | 0.343 |

## Macro-F1 difference vs S2 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| B1 | 0.075 | -0.062 | 0.217 |
| B1-14b | 0.228 | 0.084 | 0.363 |
| S2-14b | -0.030 | -0.145 | 0.084 |
| B1-7b | 0.108 | -0.024 | 0.250 |
| S2-7b | -0.097 | -0.231 | 0.034 |

![risk-coverage](report.png)
