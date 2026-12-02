# Results on data/averitec_candidates.jsonl (70 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 70 | 0 | 0.529 | 0.443 | 0.850 | 0.750 | 0.067 | 0.267 | 0.571 | 0.733 | 0.118 | 0.314 | 0.589 | 0.057 | 0.680 | 5.671 |
| B1 | 70 | 0 | 0.614 | 0.524 | 0.900 | 0.850 | 0.067 | 0.467 | 0.467 | 0.533 | 0.125 | 0.184 | 0.696 | 0.100 | 0.775 | 4.901 |
| B2 | 70 | 0 | 0.500 | 0.454 | 0.550 | 0.750 | 0.133 | 0.467 | 0.318 | 0.467 | 0.222 | 0.378 | 0.482 | 0.100 | 0.000 | 0.207 |
| S1 | 70 | 0 | 0.571 | 0.530 | 0.750 | 0.750 | 0.200 | 0.467 | 0.333 | 0.533 | 0.300 | 0.596 | 0.607 | 0.100 | 4.079 | 1.644 |
| S2 | 70 | 0 | 0.471 | 0.449 | 0.550 | 0.550 | 0.133 | 0.600 | 0.273 | 0.400 | 0.211 | 0.657 | 0.464 | 0.129 | 4.079 | 18.474 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |
| S2 | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |

## Accuracy by edge case (n in header)

| run | none (70) |
|---|---|
| B0 | 0.529 |
| B1 | 0.614 |
| B2 | 0.500 |
| S1 | 0.571 |
| S2 | 0.471 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| B0 | -0.081 | -0.201 | 0.041 |
| B2 | -0.069 | -0.215 | 0.090 |
| S1 | 0.006 | -0.146 | 0.157 |
| S2 | -0.075 | -0.217 | 0.062 |

![risk-coverage](report.png)
