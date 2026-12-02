# Results on data/robust_v2/distract3x.jsonl (62 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 62 | 0 | 0.855 | 0.810 | 1.000 | 0.947 | 0.500 | 0.741 | 1.000 | 0.259 | 0.667 | 0.066 | 0.900 | 0.645 | 0.791 | 4.213 |
| S2 | 62 | 0 | 0.806 | 0.693 | 0.643 | 0.789 | 0.500 | 0.926 | 0.833 | 0.074 | 0.333 | 0.060 | 0.920 | 0.710 | 5.818 | 7.198 |
| B2 | 62 | 0 | 0.532 | 0.452 | 0.357 | 0.526 | 0.500 | 0.630 | 0.630 | 0.296 | 0.222 | 0.314 | 0.600 | 0.419 | 0.000 | 0.249 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 382 | 0.890 | 0.854 | 0.862 | 0.628 | 1.000 | 0.963 | 0.688 | 0.032 | 0.070 |

## Accuracy by edge case (n in header)

| run | comparison (19) | condition_mismatch (23) | conflict_equal_tier (2) | conflict_mixed_tier (1) | entity_version_mismatch (20) | low_reliability_only (4) | multi_part (20) | outdated_evidence (1) | partial_support (9) | quantity_mismatch (12) | topical_distractor (62) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 0.895 | 0.913 | 0.500 | 1.000 | 0.950 | 0.500 | 0.700 | 1.000 | 0.556 | 1.000 | 0.855 |
| S2 | 0.789 | 0.870 | 0.500 | 1.000 | 1.000 | 1.000 | 0.800 | 1.000 | 0.778 | 0.833 | 0.806 |
| B2 | 0.421 | 0.478 | 0.500 | 0.000 | 0.750 | 0.500 | 0.600 | 0.000 | 0.444 | 0.583 | 0.532 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2 | -0.117 | -0.360 | 0.206 |
| B2 | -0.358 | -0.510 | -0.155 |

![risk-coverage](report.png)
