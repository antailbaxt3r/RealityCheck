# Results on data/averitec_candidates.jsonl (70 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2M3 | 70 | 0 | 0.471 | 0.449 | 0.550 | 0.550 | 0.133 | 0.600 | 0.273 | 0.400 | 0.211 | 0.657 | 0.464 | 0.129 | 4.079 | 3.177 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2M3 | 247 | 0.101 | 0.000 | 0.000 | 0.000 | 0.893 | 0.000 | 0.506 | 0.071 | 0.062 |

## Accuracy by edge case (n in header)

| run | none (70) |
|---|---|
| S2M3 | 0.471 |

![risk-coverage](report.png)
