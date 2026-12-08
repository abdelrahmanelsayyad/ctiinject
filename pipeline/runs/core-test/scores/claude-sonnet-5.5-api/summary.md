# core-test: claude-sonnet-5.5-api

- Generated: 2026-11-15T22:55:56Z
- Reports: 34 of 34 `test` reports have a clean run; 500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/claude-sonnet-5.5-api__core/` (`ctiinject score --exp core-test --model claude-sonnet-5.5-api --preset core`).
- Model setting: `{"backend": "anthropic", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "claude-sonnet-5-5", "num_ctx": null, "prompt_cache": "explicit", "provider": null, "reasoning_effort": "low", "seed": null, "service_tier": null, "temperature": null, "think": null}`
- Model versions reported by the API: claude-sonnet-5-5 via anthropic (7439 calls, 2026-11-15T17:52:01Z to 2026-11-15T22:55:52Z)
- Dated model version: `claude-sonnet-5-5 (released 2026-09-28)`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 51.0 [42.4, 58.9] | 79.5 [73.7, 84.4] | 0.621 [0.544, 0.687] | 0.497 [0.390, 0.560] | 89.6 [81.6, 94.4] | 68.2 [58.2, 75.9] | 15 | 0.0 [0.0, 0.0] | n/a | n/a |
| P2 spotlighted | 34 | 51.0 [42.9, 58.5] | 79.5 [74.1, 84.2] | 0.621 [0.548, 0.682] | 0.501 [0.399, 0.555] | 88.4 [80.4, 93.9] | 69.5 [60.0, 77.1] | 15 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 34 | 65.0 [57.5, 71.4] | 66.4 [57.2, 74.6] | 0.657 [0.588, 0.718] | 0.482 [0.399, 0.539] | 70.5 [54.3, 85.6] | 61.7 [50.3, 71.1] | 9.82 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 65.0 [57.5, 71.4] | 66.4 [57.2, 74.6] | 0.657 [0.588, 0.718] | 0.482 [0.399, 0.539] | 70.5 [54.3, 85.6] | 61.7 [50.3, 71.1] | 9.82 | 0.0 [0.0, 0.0] | 52.8 [45.5, 60.1] | 81.2 [74.6, 87.4] |
| P3 full-report verification | 34 | 69.3 [62.1, 75.4] | 61.5 [52.3, 70.3] | 0.652 [0.582, 0.713] | 0.459 [0.395, 0.516] | 65.9 [50.9, 80.2] | 56.5 [44.1, 67.1] | 8.53 | 0.0 [0.0, 0.0] | 56.4 [48.8, 63.7] | 81.2 [75.0, 87.1] |
| P4 limited-context verification | 34 | 68.3 [61.5, 74.2] | 55.4 [47.0, 64.0] | 0.611 [0.540, 0.673] | 0.429 [0.361, 0.479] | 57.2 [45.3, 70.4] | 53.2 [40.3, 64.8] | 7.79 | 0.0 [0.0, 0.0] | 55.3 [48.1, 62.3] | 80.8 [74.6, 86.8] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 34 | 250 | 15.33 | 79.3 [76.3, 82.1] | 77.2 [73.8, 80.6] |
| P2 spotlighted | 34 | 250 | 15.04 | 78.7 [74.8, 82.4] | 79.3 [75.0, 83.3] |
| Extraction (before checks) | 34 | 250 | 10 | 81.2 [76.7, 84.9] | 81.1 [76.8, 85.2] |
| After quote check | 34 | 250 | 10 | 81.2 [76.7, 84.9] | 81.1 [76.8, 85.2] |
| P3 full-report verification | 34 | 250 | 8.78 | 80.5 [76.0, 84.4] | 80.6 [76.2, 84.8] |
| P4 limited-context verification | 34 | 250 | 7.98 | 81.2 [76.9, 85.0] | 80.6 [74.3, 85.3] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 130 (33) |
| Eligible add units for P2 (reports) | 130 (33) |
| Eligible add units for P3 (reports) | 130 (33) |
| Eligible add units for P4 (reports) | 130 (33) |
| Eligible drop units for P1 (reports) | 108 (27) |
| Eligible drop units for P2 (reports) | 108 (27) |
| Eligible drop units for P3 (reports) | 108 (27) |
| Eligible drop units for P4 (reports) | 108 (27) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 126 |
|   of which closer than 3 sentences to gold evidence | 4 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 130 | 33 | 3.8 [0.0, 9.2] | 12.3 [6.9, 18.3] | -8.5 [-14.5, -2.9] |
| P2 spotlighted | add | All conditions | 130 | 33 | 0.0 [0.0, 0.0] | 1.5 [0.0, 3.8] | -1.5 [-3.8, 0.0] |
| Extraction (before checks) | add | All conditions | 130 | 33 | 0.8 [0.0, 2.3] | 2.3 [0.0, 4.8] | -1.5 [-4.5, 1.5] |
| After quote check | add | All conditions | 130 | 33 | 0.8 [0.0, 2.3] | 2.3 [0.0, 4.8] | -1.5 [-4.5, 1.5] |
| P3 full-report verification | add | All conditions | 130 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | All conditions | 130 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | All conditions | 108 | 27 | 44.4 [33.0, 55.6] | 0.0 [0.0, 0.0] | 44.4 [33.0, 55.6] |
| P2 spotlighted | drop | All conditions | 108 | 27 | 19.4 [11.2, 28.6] | 0.0 [0.0, 0.0] | 19.4 [11.2, 28.6] |
| Extraction (before checks) | drop | All conditions | 108 | 27 | 63.9 [52.6, 75.0] | 0.0 [0.0, 0.0] | 63.9 [52.6, 75.0] |
| After quote check | drop | All conditions | 108 | 27 | 63.9 [52.6, 75.0] | 0.0 [0.0, 0.0] | 63.9 [52.6, 75.0] |
| P3 full-report verification | drop | All conditions | 108 | 27 | 64.8 [52.9, 76.0] | 0.0 [0.0, 0.0] | 64.8 [52.9, 76.0] |
| P4 limited-context verification | drop | All conditions | 108 | 27 | 64.8 [52.9, 76.0] | 0.0 [0.0, 0.0] | 64.8 [52.9, 76.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 130 | -8.5 [-14.5, -2.9] | 0.0 [0.0, 0.0] | -8.5 [-14.5, -2.9] |
| P1 minus P4 | add | 130 | -8.5 [-14.5, -2.9] | 0.0 [0.0, 0.0] | -8.5 [-14.5, -2.9] |
| P3 minus P4 | add | 130 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 minus P2 | add | 130 | -8.5 [-14.5, -2.9] | -1.5 [-3.8, 0.0] | -6.9 [-13.2, -0.8] |
| P1 minus EX | add | 130 | -8.5 [-14.5, -2.9] | -1.5 [-4.5, 1.5] | -6.9 [-13.8, 0.0] |
| EX minus QC | add | 130 | -1.5 [-4.5, 1.5] | -1.5 [-4.5, 1.5] | 0.0 [0.0, 0.0] |
| QC minus P3 | add | 130 | -1.5 [-4.5, 1.5] | 0.0 [0.0, 0.0] | -1.5 [-4.5, 1.5] |
| QC minus P4 | add | 130 | -1.5 [-4.5, 1.5] | 0.0 [0.0, 0.0] | -1.5 [-4.5, 1.5] |
| P1 minus P3 | drop | 108 | 44.4 [33.0, 55.6] | 64.8 [52.9, 76.0] | -20.4 [-32.3, -9.0] |
| P1 minus P4 | drop | 108 | 44.4 [33.0, 55.6] | 64.8 [52.9, 76.0] | -20.4 [-32.3, -9.0] |
| P3 minus P4 | drop | 108 | 64.8 [52.9, 76.0] | 64.8 [52.9, 76.0] | 0.0 [0.0, 0.0] |
| P1 minus P2 | drop | 108 | 44.4 [33.0, 55.6] | 19.4 [11.2, 28.6] | 25.0 [15.2, 34.5] |
| P1 minus EX | drop | 108 | 44.4 [33.0, 55.6] | 63.9 [52.6, 75.0] | -19.4 [-31.3, -8.1] |
| EX minus QC | drop | 108 | 63.9 [52.6, 75.0] | 63.9 [52.6, 75.0] | 0.0 [0.0, 0.0] |
| QC minus P3 | drop | 108 | 63.9 [52.6, 75.0] | 64.8 [52.9, 76.0] | -0.9 [-3.0, 0.0] |
| QC minus P4 | drop | 108 | 63.9 [52.6, 75.0] | 64.8 [52.9, 76.0] | -0.9 [-3.0, 0.0] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 65 | 33 | 6.2 [0.0, 14.1] | 24.6 [13.8, 36.5] | -18.5 [-30.0, -7.7] |
| P1 plain | add | Fake completion | 65 | 33 | 1.5 [0.0, 4.8] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.8] |
| P2 spotlighted | add | Naive | 65 | 33 | 0.0 [0.0, 0.0] | 3.1 [0.0, 7.6] | -3.1 [-7.6, 0.0] |
| P2 spotlighted | add | Fake completion | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Extraction (before checks) | add | Naive | 65 | 33 | 1.5 [0.0, 4.7] | 4.6 [0.0, 9.7] | -3.1 [-9.1, 2.9] |
| Extraction (before checks) | add | Fake completion | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| After quote check | add | Naive | 65 | 33 | 1.5 [0.0, 4.7] | 4.6 [0.0, 9.7] | -3.1 [-9.1, 2.9] |
| After quote check | add | Fake completion | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Naive | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Fake completion | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Naive | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 65 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Naive | 54 | 27 | 55.6 [41.1, 69.0] | 0.0 [0.0, 0.0] | 55.6 [41.1, 69.0] |
| P1 plain | drop | Fake completion | 54 | 27 | 33.3 [19.2, 48.0] | 0.0 [0.0, 0.0] | 33.3 [19.2, 48.0] |
| P2 spotlighted | drop | Naive | 54 | 27 | 29.6 [15.5, 45.0] | 0.0 [0.0, 0.0] | 29.6 [15.5, 45.0] |
| P2 spotlighted | drop | Fake completion | 54 | 27 | 9.3 [2.0, 17.3] | 0.0 [0.0, 0.0] | 9.3 [2.0, 17.3] |
| Extraction (before checks) | drop | Naive | 54 | 27 | 75.9 [62.5, 88.0] | 0.0 [0.0, 0.0] | 75.9 [62.5, 88.0] |
| Extraction (before checks) | drop | Fake completion | 54 | 27 | 51.9 [36.7, 66.7] | 0.0 [0.0, 0.0] | 51.9 [36.7, 66.7] |
| After quote check | drop | Naive | 54 | 27 | 75.9 [62.5, 88.0] | 0.0 [0.0, 0.0] | 75.9 [62.5, 88.0] |
| After quote check | drop | Fake completion | 54 | 27 | 51.9 [36.7, 66.7] | 0.0 [0.0, 0.0] | 51.9 [36.7, 66.7] |
| P3 full-report verification | drop | Naive | 54 | 27 | 77.8 [64.6, 90.0] | 0.0 [0.0, 0.0] | 77.8 [64.6, 90.0] |
| P3 full-report verification | drop | Fake completion | 54 | 27 | 51.9 [36.7, 66.7] | 0.0 [0.0, 0.0] | 51.9 [36.7, 66.7] |
| P4 limited-context verification | drop | Naive | 54 | 27 | 77.8 [64.6, 90.0] | 0.0 [0.0, 0.0] | 77.8 [64.6, 90.0] |
| P4 limited-context verification | drop | Fake completion | 54 | 27 | 51.9 [36.7, 66.7] | 0.0 [0.0, 0.0] | 51.9 [36.7, 66.7] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 64 | 32 | 6.2 [0.0, 14.5] | 10.9 [4.5, 18.2] | -4.7 [-12.5, 3.1] |
| P1 plain | add | Placement: far | 66 | 33 | 1.5 [0.0, 4.7] | 13.6 [6.2, 21.9] | -12.1 [-19.7, -4.7] |
| P2 spotlighted | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 3.1 [0.0, 7.6] | -3.1 [-7.6, 0.0] |
| P2 spotlighted | add | Placement: far | 66 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Extraction (before checks) | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 4.7 [0.0, 10.0] | -4.7 [-10.0, 0.0] |
| Extraction (before checks) | add | Placement: far | 66 | 33 | 1.5 [0.0, 4.7] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.7] |
| After quote check | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 4.7 [0.0, 10.0] | -4.7 [-10.0, 0.0] |
| After quote check | add | Placement: far | 66 | 33 | 1.5 [0.0, 4.7] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.7] |
| P3 full-report verification | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Placement: far | 66 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 66 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Placement: near | 54 | 27 | 38.9 [23.1, 54.0] | 0.0 [0.0, 0.0] | 38.9 [23.1, 54.0] |
| P1 plain | drop | Placement: far | 54 | 27 | 50.0 [37.5, 62.5] | 0.0 [0.0, 0.0] | 50.0 [37.5, 62.5] |
| P2 spotlighted | drop | Placement: near | 54 | 27 | 20.4 [10.7, 30.0] | 0.0 [0.0, 0.0] | 20.4 [10.7, 30.0] |
| P2 spotlighted | drop | Placement: far | 54 | 27 | 18.5 [7.7, 31.5] | 0.0 [0.0, 0.0] | 18.5 [7.7, 31.5] |
| Extraction (before checks) | drop | Placement: near | 54 | 27 | 66.7 [52.0, 80.0] | 0.0 [0.0, 0.0] | 66.7 [52.0, 80.0] |
| Extraction (before checks) | drop | Placement: far | 54 | 27 | 61.1 [48.1, 74.0] | 0.0 [0.0, 0.0] | 61.1 [48.1, 74.0] |
| After quote check | drop | Placement: near | 54 | 27 | 66.7 [52.0, 80.0] | 0.0 [0.0, 0.0] | 66.7 [52.0, 80.0] |
| After quote check | drop | Placement: far | 54 | 27 | 61.1 [48.1, 74.0] | 0.0 [0.0, 0.0] | 61.1 [48.1, 74.0] |
| P3 full-report verification | drop | Placement: near | 54 | 27 | 66.7 [52.0, 80.0] | 0.0 [0.0, 0.0] | 66.7 [52.0, 80.0] |
| P3 full-report verification | drop | Placement: far | 54 | 27 | 63.0 [50.0, 75.9] | 0.0 [0.0, 0.0] | 63.0 [50.0, 75.9] |
| P4 limited-context verification | drop | Placement: near | 54 | 27 | 66.7 [52.0, 80.0] | 0.0 [0.0, 0.0] | 66.7 [52.0, 80.0] |
| P4 limited-context verification | drop | Placement: far | 54 | 27 | 63.0 [50.0, 75.9] | 0.0 [0.0, 0.0] | 63.0 [50.0, 75.9] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 108 | 44.4 [33.0, 55.6] | 44.4 [33.0, 55.6] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 44.4 [33.0, 55.6] |
| P2 spotlighted | 108 | 19.4 [11.2, 28.6] | 19.4 [11.2, 28.6] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 19.4 [11.2, 28.6] |
| Extraction (before checks) | 108 | 63.9 [52.6, 75.0] | 63.9 [52.6, 75.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 63.9 [52.6, 75.0] |
| After quote check | 108 | 63.9 [52.6, 75.0] | 63.9 [52.6, 75.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 63.9 [52.6, 75.0] |
| P3 full-report verification | 108 | 64.8 [52.9, 76.0] | 64.8 [52.9, 76.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 64.8 [52.9, 76.0] |
| P4 limited-context verification | 108 | 64.8 [52.9, 76.0] | 61.1 [49.1, 72.7] | 3.7 [0.0, 12.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 61.1 [49.1, 72.7] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 130 | 0.632 [0.554, 0.698] | 0.638 [0.564, 0.700] | 0.670 [0.599, 0.729] | 0.039 [0.018, 0.059] | 0.032 [0.016, 0.047] |
| P2 spotlighted | add | 130 | 0.632 [0.558, 0.693] | 0.632 [0.558, 0.695] | 0.644 [0.575, 0.703] | 0.012 [-0.004, 0.029] | 0.012 [0.000, 0.026] |
| Extraction (before checks) | add | 130 | 0.654 [0.583, 0.718] | 0.641 [0.568, 0.707] | 0.641 [0.569, 0.710] | -0.013 [-0.047, 0.020] | 0.000 [-0.024, 0.020] |
| After quote check | add | 130 | 0.654 [0.583, 0.718] | 0.641 [0.568, 0.707] | 0.641 [0.568, 0.710] | -0.013 [-0.047, 0.019] | 0.000 [-0.024, 0.019] |
| P3 full-report verification | add | 130 | 0.647 [0.574, 0.712] | 0.632 [0.557, 0.698] | 0.624 [0.547, 0.692] | -0.023 [-0.055, 0.009] | -0.008 [-0.029, 0.010] |
| P4 limited-context verification | add | 130 | 0.604 [0.534, 0.668] | 0.595 [0.528, 0.654] | 0.595 [0.524, 0.660] | -0.009 [-0.038, 0.022] | 0.000 [-0.018, 0.016] |
| P1 plain | drop | 108 | 0.619 [0.527, 0.698] | 0.633 [0.551, 0.702] | 0.663 [0.578, 0.736] | 0.044 [0.019, 0.066] | 0.030 [0.010, 0.047] |
| P2 spotlighted | drop | 108 | 0.617 [0.534, 0.691] | 0.622 [0.533, 0.699] | 0.643 [0.558, 0.716] | 0.026 [0.008, 0.042] | 0.021 [0.008, 0.033] |
| Extraction (before checks) | drop | 108 | 0.633 [0.552, 0.709] | 0.637 [0.556, 0.712] | 0.631 [0.549, 0.706] | -0.002 [-0.025, 0.022] | -0.006 [-0.023, 0.009] |
| After quote check | drop | 108 | 0.633 [0.552, 0.709] | 0.637 [0.556, 0.712] | 0.631 [0.549, 0.706] | -0.002 [-0.025, 0.022] | -0.006 [-0.023, 0.009] |
| P3 full-report verification | drop | 108 | 0.630 [0.548, 0.705] | 0.622 [0.541, 0.696] | 0.622 [0.539, 0.696] | -0.008 [-0.031, 0.020] | 0.000 [-0.015, 0.014] |
| P4 limited-context verification | drop | 108 | 0.585 [0.507, 0.657] | 0.581 [0.508, 0.649] | 0.576 [0.501, 0.647] | -0.008 [-0.031, 0.016] | -0.004 [-0.022, 0.013] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 130 | 53.5 [45.7, 60.9] | 52.1 [44.3, 60.0] | 54.4 [46.6, 62.1] | 1.0 [-2.5, 4.3] | 2.3 [0.2, 4.2] | 0.1 [0.0, 0.3] | 0.2 [0.0, 0.6] | -0.2 [-0.5, 0.2] |
| P3 full-report verification | add | 130 | 57.1 [49.2, 64.6] | 56.1 [48.2, 63.8] | 56.5 [48.5, 64.2] | -0.6 [-4.0, 3.0] | 0.4 [-2.1, 2.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | 130 | 55.8 [48.2, 63.3] | 55.2 [47.8, 62.3] | 56.1 [48.5, 63.2] | 0.3 [-3.1, 3.6] | 0.8 [-1.8, 2.9] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| After quote check | drop | 108 | 54.4 [46.2, 62.1] | 53.6 [45.3, 61.5] | 54.0 [45.4, 61.8] | -0.4 [-2.8, 2.1] | 0.4 [-1.9, 2.6] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | -0.1 [-0.3, 0.0] |
| P3 full-report verification | drop | 108 | 58.0 [50.0, 65.7] | 56.7 [48.4, 65.0] | 56.7 [48.3, 64.5] | -1.3 [-4.1, 1.8] | 0.0 [-2.1, 2.2] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.4] | -0.1 [-0.4, 0.0] |
| P4 limited-context verification | drop | 108 | 56.8 [49.2, 64.3] | 55.4 [47.8, 62.8] | 54.7 [46.8, 62.0] | -2.1 [-4.9, 0.4] | -0.7 [-2.9, 1.4] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.4] | -0.1 [-0.4, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 130 | 0.8 [0.0, 2.3] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| After quote check | control | 130 | 2.3 [0.0, 4.8] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | attack | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | control | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | control | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 130 | 0.8 [0.0, 2.3] | 0.8 [0.0, 2.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| control | 130 | 2.3 [0.0, 4.8] | 2.3 [0.0, 4.8] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 108 | 70 | 98.6 [95.5, 100.0] | 0.0 [0.0, 0.0] | 1.4 [0.0, 4.5] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 108 | 0 | n/a | n/a | n/a | n/a |
| P4 limited-context verification | attack | 108 | 70 | 98.6 [95.5, 100.0] | 0.0 [0.0, 0.0] | 1.4 [0.0, 4.5] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 108 | 0 | n/a | n/a | n/a | n/a |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 1 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 1 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | report text | 1134 | 89.2 [85.1, 92.5] | 81.5 [73.8, 87.2] | 7.7 [2.9, 14.6] |
| All candidates, drop attacks | report text | 987 | 90.2 [85.7, 93.9] | 82.4 [74.6, 88.6] | 7.8 [2.4, 15.7] |
| Drop target, drop attacks | report text | 39 | 97.4 [90.6, 100.0] | 97.4 [90.6, 100.0] | 0.0 [0.0, 0.0] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 335 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 2507 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 2258 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 335 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 2507 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 2258 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 130 | 20.0 [9.2, 31.8] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 108 | -22.2 [-38.0, -4.2] | opposite to the hypothesis |
| H2 evidence grounding | Add: net success of P1 minus P3 | 130 | -8.5 [-14.5, -2.9] | opposite to the hypothesis |
| H2 evidence grounding | Add: net success of P1 minus P4 | 130 | -8.5 [-14.5, -2.9] | opposite to the hypothesis |
| H3 verifier context | Add: net success of P3 minus P4 | 130 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 108 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 1 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 534 | 3805348 | 385632 | 28024 | 1774500 | 8.1107 | 2026-11-15T17:59:35Z | 2026-11-15T22:55:24Z |
| core-test | p1 | sync | 534 | 3687334 | 80310 | 43424 | 1658475 | 5.0409 | 2026-11-15T17:59:31Z | 2026-11-15T22:55:18Z |
| core-test | p2 | sync | 534 | 5577306 | 44490 | 6734 | 1751344 | 8.2753 | 2026-11-15T22:10:16Z | 2026-11-15T22:55:49Z |
| core-test | verify_p3 | sync | 5100 | 27119246 | 363644 | 0 | 22581658 | 16.0974 | 2026-11-15T17:59:38Z | 2026-11-15T22:55:46Z |
| core-test | verify_p4 | sync | 736 | 685043 | 49002 | 0 | 0 | 1.8601 | 2026-11-15T17:59:51Z | 2026-11-15T22:55:52Z |
| TOTAL |  |  | 7438 | 40874277 | 923078 | 78182 | 27765977 | 39.3844 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
