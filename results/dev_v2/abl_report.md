# Results on data/dev_v2.jsonl (100 claims)

## Outcome

| run | n | errors | accuracy | macro_f1 | recall_Supported | recall_Refuted | recall_Conflicting | recall_NEE | nee_precision | false_verdict_rate | conflicting_f1 | aurc | sel_acc@80 | rfrr | cost_usd | sec_per_claim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 100 | 0 | 0.490 | 0.444 | 0.643 | 0.643 | 0.091 | 0.500 | 0.306 | 0.500 | 0.154 | 0.394 | 0.537 | 0.110 | 6.220 | 3.648 |
| S2-no-bundle_read | 100 | 0 | 0.510 | 0.469 | 0.607 | 0.571 | 0.091 | 0.727 | 0.340 | 0.273 | 0.154 | 0.381 | 0.525 | 0.160 | 5.830 | 2.129 |
| S2-no-nee_conf | 100 | 0 | 0.490 | 0.444 | 0.643 | 0.643 | 0.091 | 0.500 | 0.306 | 0.500 | 0.154 | 0.469 | 0.537 | 0.110 | 6.220 | 2.156 |
| S2-no-reliability | 100 | 0 | 0.590 | 0.511 | 0.893 | 0.857 | 0.136 | 0.318 | 0.467 | 0.682 | 0.222 | 0.283 | 0.625 | 0.070 | 6.220 | 2.139 |
| S2-no-tiebreak | 100 | 0 | 0.490 | 0.444 | 0.643 | 0.643 | 0.091 | 0.500 | 0.306 | 0.500 | 0.154 | 0.394 | 0.537 | 0.110 | 6.220 | 2.160 |

## Trajectory (vs. annotated passage relations)

| run | relation_pairs | relation_accuracy | relation_recall_supports | relation_recall_refutes | relation_recall_not_applicable | relation_recall_irrelevant | tier_accuracy | tier_from_registry | decomp_fallback_rate | quantity_decided |
|---|---|---|---|---|---|---|---|---|---|---|
| S2 | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.058 |
| S2-no-bundle_read | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.059 |
| S2-no-nee_conf | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.058 |
| S2-no-reliability | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.058 |
| S2-no-tiebreak | 349 | 0.106 | 0.000 | 0.000 | 0.000 | 0.860 | 0.000 | 0.450 | 0.060 | 0.058 |

## Accuracy by edge case (n in header)

| run | none (100) |
|---|---|
| S2 | 0.490 |
| S2-no-bundle_read | 0.510 |
| S2-no-nee_conf | 0.490 |
| S2-no-reliability | 0.590 |
| S2-no-tiebreak | 0.490 |

## Macro-F1 difference vs S2 (paired bootstrap, 95% CI)

| run | diff | ci_low | ci_high |
|---|---|---|---|
| S2-no-bundle_read | 0.026 | -0.022 | 0.075 |
| S2-no-nee_conf | 0.000 | 0.000 | 0.000 |
| S2-no-reliability | 0.067 | -0.002 | 0.143 |
| S2-no-tiebreak | 0.000 | 0.000 | 0.000 |

![risk-coverage](abl_report.png)
