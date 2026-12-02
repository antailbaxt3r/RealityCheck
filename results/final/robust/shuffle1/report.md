# Results on data/robust_v2/shuffle1.jsonl (62 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 62 | 0 | 0.855 | 0.886 | 0.929 | 0.947 | 1.000 | 0.741 | 0.952 | 0.259 | 1.000 | 0.057 | 0.940 | 0.629 | 0.645 | 4.340 |
| S2 | 62 | 0 | 0.806 | 0.693 | 0.643 | 0.789 | 0.500 | 0.926 | 0.833 | 0.074 | 0.333 | 0.061 | 0.920 | 0.710 | 3.400 | 2.718 |
| B2 | 62 | 0 | 0.532 | 0.455 | 0.357 | 0.526 | 0.500 | 0.630 | 0.630 | 0.333 | 0.250 | 0.305 | 0.620 | 0.452 | 0.000 | 0.371 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 196 | 0.786 | 0.854 | 0.862 | 0.628 | 1.000 | 0.969 | 0.648 | 0.032 | 0.134 |

## Accuracy by edge case (n in header)

| run | comparison (19) | condition_mismatch (23) | conflict_equal_tier (2) | conflict_mixed_tier (1) | entity_version_mismatch (20) | low_reliability_only (4) | multi_part (20) | none (2) | outdated_evidence (1) | partial_support (9) | quantity_mismatch (12) | topical_distractor (40) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 0.895 | 0.913 | 1.000 | 1.000 | 0.950 | 0.500 | 0.700 | 0.500 | 1.000 | 0.556 | 1.000 | 0.850 |
| S2 | 0.789 | 0.870 | 0.500 | 1.000 | 1.000 | 1.000 | 0.800 | 0.500 | 1.000 | 0.778 | 0.833 | 0.900 |
| B2 | 0.421 | 0.478 | 0.500 | 0.000 | 0.750 | 0.500 | 0.600 | 0.500 | 0.000 | 0.444 | 0.583 | 0.525 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2 | -0.194 | -0.342 | 0.023 |
| B2 | -0.431 | -0.575 | -0.185 |

![risk-coverage](report.png)
