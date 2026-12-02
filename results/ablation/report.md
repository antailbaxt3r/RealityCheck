# Results on data/averitec_candidates.jsonl (70 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 70 | 0 | 0.471 | 0.449 | 0.550 | 0.550 | 0.133 | 0.600 | 0.273 | 0.400 | 0.211 | 0.657 | 0.464 | 0.129 | 4.079 | 18.474 |
| S2-no-applicability | 70 | 0 | 0.414 | 0.398 | 0.500 | 0.500 | 0.133 | 0.467 | 0.233 | 0.400 | 0.182 | 0.629 | 0.411 | 0.100 | 4.079 | 1.634 |
| S2-no-quantity | 70 | 0 | 0.471 | 0.447 | 0.550 | 0.550 | 0.133 | 0.600 | 0.281 | 0.400 | 0.211 | 0.645 | 0.464 | 0.129 | 4.079 | 1.647 |
| S2-no-reliability | 70 | 0 | 0.571 | 0.530 | 0.750 | 0.750 | 0.200 | 0.467 | 0.333 | 0.533 | 0.300 | 0.596 | 0.607 | 0.100 | 4.079 | 1.629 |
| S2-no-conflict | 70 | 0 | 0.486 | 0.467 | 0.600 | 0.600 | 0.200 | 0.467 | 0.259 | 0.533 | 0.300 | 0.655 | 0.464 | 0.100 | 4.079 | 1.647 |
| S2-no-threshold | 70 | 0 | 0.471 | 0.447 | 0.550 | 0.550 | 0.133 | 0.600 | 0.281 | 0.400 | 0.211 | 0.657 | 0.464 | 0.129 | 4.079 | 1.655 |
| S2-no-decomp_check | 70 | 0 | 0.457 | 0.437 | 0.500 | 0.550 | 0.133 | 0.600 | 0.273 | 0.400 | 0.200 | 0.641 | 0.482 | 0.129 | 4.127 | 1.252 |
| S2-no-decomposition | 70 | 0 | 0.429 | 0.422 | 0.550 | 0.550 | 0.200 | 0.333 | 0.172 | 0.667 | 0.316 | 0.642 | 0.429 | 0.071 | 3.186 | 11.713 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-no-applicability | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-no-quantity | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-no-reliability | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-no-conflict | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-no-threshold | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2-no-decomp_check | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.000 | 0.068 |
| S2-no-decomposition | 247 | 0.097 | 0.000 | 0.000 | 0.000 | 0.857 | 0.000 | 0.506 | 0.000 | 0.000 |

## Accuracy by edge case (n in header)

| run | none (70) |
|---|---|
| S2 | 0.471 |
| S2-no-applicability | 0.414 |
| S2-no-quantity | 0.471 |
| S2-no-reliability | 0.571 |
| S2-no-conflict | 0.486 |
| S2-no-threshold | 0.471 |
| S2-no-decomp_check | 0.457 |
| S2-no-decomposition | 0.429 |

## Macro-F1 difference vs S2 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2-no-applicability | -0.052 | -0.101 | -0.012 |
| S2-no-quantity | -0.003 | -0.010 | 0.000 |
| S2-no-reliability | 0.081 | 0.003 | 0.167 |
| S2-no-conflict | 0.018 | -0.041 | 0.088 |
| S2-no-threshold | -0.003 | -0.010 | 0.000 |
| S2-no-decomp_check | -0.012 | -0.039 | 0.000 |
| S2-no-decomposition | -0.028 | -0.102 | 0.053 |

![risk-coverage](report.png)
