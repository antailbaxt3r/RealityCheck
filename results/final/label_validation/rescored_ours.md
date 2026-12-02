# Results on results/final/label_validation/fresh_ours.jsonl (32 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 32 | 0 | 0.750 | 0.547 | 0.857 | 0.929 | 0.000 | 0.455 | 1.000 | 0.545 | 0.000 | 0.146 | 0.808 | 0.375 | 0.371 | 5.088 |
| S2 | 32 | 0 | 0.688 | 0.492 | 0.286 | 0.714 | 0.000 | 0.909 | 0.667 | 0.091 | 0.000 | 0.136 | 0.808 | 0.531 | 2.034 | 27.287 |
| S1 | 32 | 0 | 0.625 | 0.485 | 0.429 | 0.786 | 0.000 | 0.545 | 0.857 | 0.364 | 0.000 | 0.168 | 0.692 | 0.406 | 2.034 | 2.933 |
| S2M3 | 32 | 0 | 0.688 | 0.492 | 0.286 | 0.714 | 0.000 | 0.909 | 0.667 | 0.091 | 0.000 | 0.213 | 0.808 | 0.531 | 2.034 | 3.074 |
| B0 | 32 | 0 | 0.531 | 0.352 | 0.714 | 0.786 | 0.000 | 0.091 | 0.500 | 0.909 | 0.000 | 0.345 | 0.615 | 0.031 | 0.329 | 5.669 |
| B2 | 32 | 0 | 0.531 | 0.395 | 0.286 | 0.500 | 0.000 | 0.727 | 0.471 | 0.182 | 0.000 | 0.273 | 0.654 | 0.438 | 0.000 | 0.398 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 114 | 0.693 | 0.769 | 0.857 | 0.544 | 1.000 | 0.947 | 0.395 | 0.062 | 0.014 |
| S1 | 114 | 0.693 | 0.769 | 0.857 | 0.544 | 1.000 | 0.947 | 0.395 | 0.062 | 0.014 |
| S2M3 | 114 | 0.693 | 0.769 | 0.857 | 0.544 | 1.000 | 0.947 | 0.395 | 0.062 | 0.014 |

## Accuracy by edge case (n in header)

| run | comparison (3) | condition_mismatch (8) | entity_version_mismatch (5) | low_reliability_only (2) | multi_part (14) | none (2) | partial_support (7) | quantity_mismatch (3) | topical_distractor (10) |
|---|---|---|---|---|---|---|---|---|---|
| B1 | 0.667 | 0.750 | 0.800 | 0.000 | 0.571 | 0.500 | 0.429 | 1.000 | 0.600 |
| S2 | 0.333 | 0.750 | 1.000 | 1.000 | 0.714 | 0.500 | 0.714 | 0.333 | 0.800 |
| S1 | 1.000 | 0.625 | 0.800 | 0.500 | 0.571 | 0.500 | 0.571 | 0.667 | 0.400 |
| S2M3 | 0.333 | 0.750 | 1.000 | 1.000 | 0.714 | 0.500 | 0.714 | 0.333 | 0.800 |
| B0 | 0.667 | 0.375 | 0.600 | 0.500 | 0.571 | 0.500 | 0.429 | 0.667 | 0.500 |
| B2 | 0.333 | 0.500 | 0.800 | 1.000 | 0.643 | 0.500 | 0.429 | 0.333 | 0.500 |

## Macro-F1 difference vs B1 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2 | -0.055 | -0.224 | 0.125 |
| S1 | -0.062 | -0.194 | 0.071 |
| S2M3 | -0.055 | -0.224 | 0.125 |
| B0 | -0.195 | -0.327 | -0.022 |
| B2 | -0.152 | -0.336 | 0.027 |

![risk-coverage](rescored_ours.png)
