# Results on results/final/label_validation/fresh_averitec.jsonl (32 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 32 | 0 | 0.656 | 0.530 | 0.818 | 0.909 | 0.111 | 1.000 | 0.200 | 0.000 | 0.200 | 0.230 | 0.692 | 0.250 | 0.371 | 5.088 |
| S2 | 32 | 0 | 0.344 | 0.303 | 0.182 | 0.636 | 0.111 | 1.000 | 0.067 | 0.000 | 0.167 | 0.523 | 0.385 | 0.188 | 2.034 | 27.287 |
| S1 | 32 | 0 | 0.438 | 0.352 | 0.364 | 0.727 | 0.222 | 0.000 | 0.000 | 1.000 | 0.267 | 0.461 | 0.462 | 0.156 | 2.034 | 2.933 |
| S2M3 | 32 | 0 | 0.344 | 0.303 | 0.182 | 0.636 | 0.111 | 1.000 | 0.067 | 0.000 | 0.167 | 0.718 | 0.385 | 0.188 | 2.034 | 3.074 |
| B0 | 32 | 0 | 0.562 | 0.350 | 0.636 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.283 | 0.654 | 0.000 | 0.329 | 5.669 |
| B2 | 32 | 0 | 0.281 | 0.266 | 0.182 | 0.455 | 0.111 | 1.000 | 0.059 | 0.000 | 0.167 | 0.653 | 0.346 | 0.188 | 0.000 | 0.398 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 114 | 0.693 | 0.769 | 0.857 | 0.544 | 1.000 | 0.947 | 0.395 | 0.062 | 0.014 |
| S1 | 114 | 0.693 | 0.769 | 0.857 | 0.544 | 1.000 | 0.947 | 0.395 | 0.062 | 0.014 |
| S2M3 | 114 | 0.693 | 0.769 | 0.857 | 0.544 | 1.000 | 0.947 | 0.395 | 0.062 | 0.014 |

## Accuracy by edge case (n in header)

| run | comparison (3) | condition_mismatch (8) | entity_version_mismatch (5) | low_reliability_only (2) | multi_part (14) | none (2) | partial_support (7) | quantity_mismatch (3) | topical_distractor (10) |
|---|---|---|---|---|---|---|---|---|---|
| B1 | 0.667 | 0.375 | 0.600 | 1.000 | 0.786 | 1.000 | 0.571 | 0.667 | 0.700 |
| S2 | 0.000 | 0.250 | 0.400 | 0.000 | 0.214 | 1.000 | 0.000 | 0.000 | 0.200 |
| S1 | 0.333 | 0.500 | 0.600 | 0.500 | 0.500 | 0.500 | 0.429 | 0.333 | 0.400 |
| S2M3 | 0.000 | 0.250 | 0.400 | 0.000 | 0.214 | 1.000 | 0.000 | 0.000 | 0.200 |
| B0 | 0.667 | 0.375 | 0.200 | 0.500 | 0.714 | 1.000 | 0.429 | 0.667 | 0.500 |
| B2 | 0.000 | 0.125 | 0.400 | 0.000 | 0.286 | 0.500 | 0.000 | 0.000 | 0.100 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2 | -0.227 | -0.367 | -0.092 |
| S1 | -0.178 | -0.351 | 0.006 |
| S2M3 | -0.227 | -0.367 | -0.092 |
| B0 | -0.180 | -0.347 | -0.008 |
| B2 | -0.264 | -0.410 | -0.123 |

![risk-coverage](rescored_averitec.png)
