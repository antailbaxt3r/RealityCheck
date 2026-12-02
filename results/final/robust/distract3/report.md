# Results on data/robust_v2/distract3.jsonl (62 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 62 | 0 | 0.677 | 0.611 | 0.929 | 0.947 | 0.500 | 0.370 | 1.000 | 0.593 | 0.400 | 0.305 | 0.680 | 0.274 | 0.804 | 4.686 |
| S2 | 62 | 0 | 0.613 | 0.536 | 0.571 | 0.789 | 0.500 | 0.519 | 0.737 | 0.444 | 0.250 | 0.327 | 0.680 | 0.355 | 6.006 | 8.539 |
| B2 | 62 | 0 | 0.403 | 0.353 | 0.286 | 0.526 | 0.500 | 0.370 | 0.526 | 0.481 | 0.167 | 0.449 | 0.460 | 0.242 | 0.000 | 0.400 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 382 | 0.670 | 0.854 | 0.862 | 0.628 | 0.628 | 0.979 | 0.717 | 0.032 | 0.148 |

## Accuracy by edge case (n in header)

| run | comparison (19) | condition_mismatch (23) | conflict_equal_tier (2) | conflict_mixed_tier (1) | entity_version_mismatch (20) | low_reliability_only (4) | multi_part (20) | outdated_evidence (1) | partial_support (9) | quantity_mismatch (12) | topical_distractor (62) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 0.474 | 0.739 | 0.500 | 1.000 | 0.700 | 0.000 | 0.650 | 1.000 | 0.556 | 0.750 | 0.677 |
| S2 | 0.368 | 0.652 | 0.500 | 1.000 | 0.750 | 0.500 | 0.700 | 1.000 | 0.778 | 0.583 | 0.613 |
| B2 | 0.263 | 0.304 | 0.500 | 0.000 | 0.450 | 0.500 | 0.500 | 0.000 | 0.444 | 0.333 | 0.403 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2 | -0.075 | -0.300 | 0.151 |
| B2 | -0.258 | -0.401 | -0.116 |

![risk-coverage](report.png)
