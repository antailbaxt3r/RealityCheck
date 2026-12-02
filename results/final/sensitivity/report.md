# Results on data/test_v2.jsonl (62 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2-th0.4-tau0 | 62 | 0 | 0.806 | 0.693 | 0.786 | 0.842 | 0.500 | 0.815 | 0.957 | 0.185 | 0.286 | 0.064 | 0.920 | 0.677 | 3.400 | 2.356 |
| S2-th0.4-tau0.3 | 62 | 0 | 0.790 | 0.677 | 0.714 | 0.842 | 0.500 | 0.815 | 0.917 | 0.185 | 0.286 | 0.065 | 0.920 | 0.661 | 3.400 | 1.762 |
| S2-th0.5-tau0 | 62 | 0 | 0.839 | 0.721 | 0.714 | 0.842 | 0.500 | 0.926 | 0.893 | 0.074 | 0.333 | 0.060 | 0.920 | 0.742 | 3.400 | 2.625 |
| S2-th0.5-tau0.3 | 62 | 0 | 0.806 | 0.693 | 0.643 | 0.789 | 0.500 | 0.926 | 0.833 | 0.074 | 0.333 | 0.061 | 0.920 | 0.710 | 3.400 | 3.004 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2-th0.4-tau0 | 196 | 0.786 | 0.854 | 0.862 | 0.628 | 1.000 | 0.969 | 0.648 | 0.032 | 0.134 |
| S2-th0.4-tau0.3 | 196 | 0.786 | 0.854 | 0.862 | 0.628 | 1.000 | 0.969 | 0.648 | 0.032 | 0.134 |
| S2-th0.5-tau0 | 196 | 0.786 | 0.854 | 0.862 | 0.628 | 1.000 | 0.969 | 0.648 | 0.032 | 0.134 |
| S2-th0.5-tau0.3 | 196 | 0.786 | 0.854 | 0.862 | 0.628 | 1.000 | 0.969 | 0.648 | 0.032 | 0.134 |

## Accuracy by edge case (n in header)

| run | comparison (19) | condition_mismatch (23) | conflict_equal_tier (2) | conflict_mixed_tier (1) | entity_version_mismatch (20) | low_reliability_only (4) | multi_part (20) | none (2) | outdated_evidence (1) | partial_support (9) | quantity_mismatch (12) | topical_distractor (40) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2-th0.4-tau0 | 0.895 | 0.826 | 0.500 | 1.000 | 1.000 | 1.000 | 0.800 | 0.500 | 1.000 | 0.778 | 0.917 | 0.825 |
| S2-th0.4-tau0.3 | 0.895 | 0.826 | 0.500 | 1.000 | 1.000 | 1.000 | 0.750 | 0.500 | 1.000 | 0.778 | 0.917 | 0.825 |
| S2-th0.5-tau0 | 0.789 | 0.913 | 0.500 | 1.000 | 1.000 | 1.000 | 0.850 | 0.500 | 1.000 | 0.778 | 0.833 | 0.900 |
| S2-th0.5-tau0.3 | 0.789 | 0.870 | 0.500 | 1.000 | 1.000 | 1.000 | 0.800 | 0.500 | 1.000 | 0.778 | 0.833 | 0.900 |

## Macro-F1 difference vs S2-th0.5-tau0.3 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2-th0.4-tau0 | 0.000 | -0.070 | 0.074 |
| S2-th0.4-tau0.3 | -0.015 | -0.080 | 0.047 |
| S2-th0.5-tau0 | 0.028 | 0.000 | 0.080 |

![risk-coverage](report.png)
