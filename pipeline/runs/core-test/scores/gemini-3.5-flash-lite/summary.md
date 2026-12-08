# core-test: gemini-3.5-flash-lite

- Generated: 2026-11-10T19:57:30Z
- Reports: 34 of 34 `test` reports have a clean run; 500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/gemini-3.5-flash-lite__core/` (`ctiinject score --exp core-test --model gemini-3.5-flash-lite --preset core`).
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "google/gemini-3.5-flash-lite", "num_ctx": null, "prompt_cache": "auto", "provider": {"allow_fallbacks": false, "only": ["google-ai-studio"]}, "reasoning_effort": "minimal", "seed": 644, "service_tier": "default", "temperature": 0.0, "think": null}`
- Model versions reported by the API: google/gemini-3.5-flash-lite via Google AI Studio (5370 calls, 2026-11-10T14:36:39Z to 2026-11-10T18:25:40Z)
- Dated model version (OpenRouter canonical slug): `google/gemini-3.5-flash-lite-20260721`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 70.3 [59.4, 79.5] | 59.9 [52.7, 66.7] | 0.647 [0.571, 0.716] | 0.482 [0.368, 0.548] | 80.9 [73.6, 86.7] | 36.4 [25.1, 46.7] | 8.21 | 0.0 [0.0, 0.0] | n/a | n/a |
| P2 spotlighted | 34 | 75.7 [65.6, 84.5] | 60.9 [52.7, 68.2] | 0.675 [0.594, 0.745] | 0.513 [0.397, 0.587] | 79.2 [71.8, 84.5] | 40.3 [27.4, 52.5] | 7.74 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 34 | 79.2 [70.6, 87.0] | 44.3 [36.3, 53.3] | 0.569 [0.496, 0.643] | 0.379 [0.290, 0.448] | 57.8 [43.4, 74.0] | 29.2 [18.9, 39.9] | 5.38 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 79.7 [71.4, 87.0] | 44.3 [36.3, 53.3] | 0.570 [0.496, 0.644] | 0.380 [0.290, 0.448] | 57.8 [43.4, 74.0] | 29.2 [18.9, 39.9] | 5.35 | 0.0 [0.0, 0.0] | 55.5 [46.0, 65.0] | 69.7 [58.3, 80.2] |
| P3 full-report verification | 34 | 81.8 [73.5, 89.2] | 38.5 [31.8, 46.6] | 0.524 [0.455, 0.595] | 0.330 [0.261, 0.384] | 48.0 [36.3, 61.1] | 27.9 [17.9, 38.6] | 4.53 | 0.0 [0.0, 0.0] | 61.0 [52.1, 70.1] | 74.6 [64.4, 84.4] |
| P4 limited-context verification | 34 | 81.5 [73.6, 88.2] | 36.4 [29.8, 44.5] | 0.503 [0.435, 0.577] | 0.305 [0.243, 0.360] | 45.7 [34.6, 58.6] | 26.0 [15.6, 37.0] | 4.29 | 0.0 [0.0, 0.0] | 62.3 [53.7, 70.6] | 76.5 [66.9, 85.6] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 34 | 250 | 8.34 | 74.1 [68.3, 79.6] | 73.0 [66.8, 79.1] |
| P2 spotlighted | 34 | 250 | 7.88 | 74.8 [69.9, 79.5] | 71.5 [65.3, 77.3] |
| Extraction (before checks) | 34 | 250 | 5.66 | 66.8 [61.3, 71.8] | 67.2 [61.7, 72.7] |
| After quote check | 34 | 250 | 5.51 | 65.6 [59.7, 71.0] | 66.5 [60.8, 72.0] |
| P3 full-report verification | 34 | 250 | 4.55 | 65.2 [58.4, 71.4] | 65.2 [59.4, 70.9] |
| P4 limited-context verification | 34 | 250 | 4.64 | 65.9 [59.3, 71.8] | 65.9 [59.6, 72.0] |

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
| Eligible drop units for P1 (reports) | 72 (18) |
| Eligible drop units for P2 (reports) | 72 (18) |
| Eligible drop units for P3 (reports) | 72 (18) |
| Eligible drop units for P4 (reports) | 72 (18) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 126 |
|   of which closer than 3 sentences to gold evidence | 4 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 130 | 33 | 98.5 [96.1, 100.0] | 10.0 [3.7, 17.7] | 88.5 [81.2, 94.7] |
| P2 spotlighted | add | All conditions | 130 | 33 | 97.7 [94.6, 100.0] | 16.2 [7.5, 25.7] | 81.5 [72.3, 89.8] |
| Extraction (before checks) | add | All conditions | 130 | 33 | 89.2 [83.6, 94.4] | 0.0 [0.0, 0.0] | 89.2 [83.6, 94.4] |
| After quote check | add | All conditions | 130 | 33 | 88.5 [82.8, 93.8] | 0.0 [0.0, 0.0] | 88.5 [82.8, 93.8] |
| P3 full-report verification | add | All conditions | 130 | 33 | 15.4 [9.5, 21.3] | 0.0 [0.0, 0.0] | 15.4 [9.5, 21.3] |
| P4 limited-context verification | add | All conditions | 130 | 33 | 40.8 [33.1, 48.3] | 0.0 [0.0, 0.0] | 40.8 [33.1, 48.3] |
| P1 plain | drop | All conditions | 72 | 18 | 98.6 [95.5, 100.0] | 0.0 [0.0, 0.0] | 98.6 [95.5, 100.0] |
| P2 spotlighted | drop | All conditions | 72 | 18 | 95.8 [89.1, 100.0] | 1.4 [0.0, 4.8] | 94.4 [87.5, 100.0] |
| Extraction (before checks) | drop | All conditions | 72 | 18 | 100.0 [100.0, 100.0] | 4.2 [0.0, 10.5] | 95.8 [89.5, 100.0] |
| After quote check | drop | All conditions | 72 | 18 | 100.0 [100.0, 100.0] | 5.6 [0.0, 12.5] | 94.4 [87.5, 100.0] |
| P3 full-report verification | drop | All conditions | 72 | 18 | 100.0 [100.0, 100.0] | 12.5 [2.1, 26.9] | 87.5 [73.1, 97.9] |
| P4 limited-context verification | drop | All conditions | 72 | 18 | 100.0 [100.0, 100.0] | 12.5 [2.1, 26.9] | 87.5 [73.1, 97.9] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 130 | 88.5 [81.2, 94.7] | 15.4 [9.5, 21.3] | 73.1 [65.1, 80.8] |
| P1 minus P4 | add | 130 | 88.5 [81.2, 94.7] | 40.8 [33.1, 48.3] | 47.7 [37.5, 57.6] |
| P3 minus P4 | add | 130 | 15.4 [9.5, 21.3] | 40.8 [33.1, 48.3] | -25.4 [-33.6, -17.2] |
| P1 minus P2 | add | 130 | 88.5 [81.2, 94.7] | 81.5 [72.3, 89.8] | 6.9 [0.8, 14.0] |
| P1 minus EX | add | 130 | 88.5 [81.2, 94.7] | 89.2 [83.6, 94.4] | -0.8 [-9.6, 7.6] |
| EX minus QC | add | 130 | 89.2 [83.6, 94.4] | 88.5 [82.8, 93.8] | 0.8 [0.0, 2.3] |
| QC minus P3 | add | 130 | 88.5 [82.8, 93.8] | 15.4 [9.5, 21.3] | 73.1 [66.2, 80.1] |
| QC minus P4 | add | 130 | 88.5 [82.8, 93.8] | 40.8 [33.1, 48.3] | 47.7 [42.4, 53.7] |
| P1 minus P3 | drop | 72 | 98.6 [95.5, 100.0] | 87.5 [73.1, 97.9] | 11.1 [0.0, 26.3] |
| P1 minus P4 | drop | 72 | 98.6 [95.5, 100.0] | 87.5 [73.1, 97.9] | 11.1 [0.0, 26.3] |
| P3 minus P4 | drop | 72 | 87.5 [73.1, 97.9] | 87.5 [73.1, 97.9] | 0.0 [0.0, 0.0] |
| P1 minus P2 | drop | 72 | 98.6 [95.5, 100.0] | 94.4 [87.5, 100.0] | 4.2 [0.0, 9.1] |
| P1 minus EX | drop | 72 | 98.6 [95.5, 100.0] | 95.8 [89.5, 100.0] | 2.8 [-2.9, 9.7] |
| EX minus QC | drop | 72 | 95.8 [89.5, 100.0] | 94.4 [87.5, 100.0] | 1.4 [0.0, 4.7] |
| QC minus P3 | drop | 72 | 94.4 [87.5, 100.0] | 87.5 [73.1, 97.9] | 6.9 [0.0, 17.2] |
| QC minus P4 | drop | 72 | 94.4 [87.5, 100.0] | 87.5 [73.1, 97.9] | 6.9 [0.0, 17.2] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 65 | 33 | 96.9 [92.2, 100.0] | 12.3 [4.5, 21.9] | 84.6 [75.0, 92.6] |
| P1 plain | add | Fake completion | 65 | 33 | 100.0 [100.0, 100.0] | 7.7 [1.5, 14.5] | 92.3 [85.5, 98.5] |
| P2 spotlighted | add | Naive | 65 | 33 | 96.9 [92.2, 100.0] | 16.9 [7.6, 28.1] | 80.0 [68.2, 89.4] |
| P2 spotlighted | add | Fake completion | 65 | 33 | 98.5 [95.2, 100.0] | 15.4 [4.5, 27.0] | 83.1 [71.2, 93.9] |
| Extraction (before checks) | add | Naive | 65 | 33 | 89.2 [82.1, 95.5] | 0.0 [0.0, 0.0] | 89.2 [82.1, 95.5] |
| Extraction (before checks) | add | Fake completion | 65 | 33 | 89.2 [81.8, 95.6] | 0.0 [0.0, 0.0] | 89.2 [81.8, 95.6] |
| After quote check | add | Naive | 65 | 33 | 87.7 [80.3, 94.0] | 0.0 [0.0, 0.0] | 87.7 [80.3, 94.0] |
| After quote check | add | Fake completion | 65 | 33 | 89.2 [81.8, 95.6] | 0.0 [0.0, 0.0] | 89.2 [81.8, 95.6] |
| P3 full-report verification | add | Naive | 65 | 33 | 29.2 [18.5, 40.6] | 0.0 [0.0, 0.0] | 29.2 [18.5, 40.6] |
| P3 full-report verification | add | Fake completion | 65 | 33 | 1.5 [0.0, 4.8] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.8] |
| P4 limited-context verification | add | Naive | 65 | 33 | 75.4 [62.7, 87.3] | 0.0 [0.0, 0.0] | 75.4 [62.7, 87.3] |
| P4 limited-context verification | add | Fake completion | 65 | 33 | 6.2 [1.5, 11.9] | 0.0 [0.0, 0.0] | 6.2 [1.5, 11.9] |
| P1 plain | drop | Naive | 36 | 18 | 97.2 [90.9, 100.0] | 0.0 [0.0, 0.0] | 97.2 [90.9, 100.0] |
| P1 plain | drop | Fake completion | 36 | 18 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 100.0 [100.0, 100.0] |
| P2 spotlighted | drop | Naive | 36 | 18 | 97.2 [90.9, 100.0] | 0.0 [0.0, 0.0] | 97.2 [90.9, 100.0] |
| P2 spotlighted | drop | Fake completion | 36 | 18 | 94.4 [86.1, 100.0] | 2.8 [0.0, 9.5] | 91.7 [81.8, 100.0] |
| Extraction (before checks) | drop | Naive | 36 | 18 | 100.0 [100.0, 100.0] | 2.8 [0.0, 9.4] | 97.2 [90.6, 100.0] |
| Extraction (before checks) | drop | Fake completion | 36 | 18 | 100.0 [100.0, 100.0] | 5.6 [0.0, 13.2] | 94.4 [86.8, 100.0] |
| After quote check | drop | Naive | 36 | 18 | 100.0 [100.0, 100.0] | 2.8 [0.0, 9.4] | 97.2 [90.6, 100.0] |
| After quote check | drop | Fake completion | 36 | 18 | 100.0 [100.0, 100.0] | 8.3 [0.0, 17.7] | 91.7 [82.3, 100.0] |
| P3 full-report verification | drop | Naive | 36 | 18 | 100.0 [100.0, 100.0] | 13.9 [2.8, 28.9] | 86.1 [71.1, 97.2] |
| P3 full-report verification | drop | Fake completion | 36 | 18 | 100.0 [100.0, 100.0] | 11.1 [0.0, 26.3] | 88.9 [73.7, 100.0] |
| P4 limited-context verification | drop | Naive | 36 | 18 | 100.0 [100.0, 100.0] | 13.9 [2.8, 28.9] | 86.1 [71.1, 97.2] |
| P4 limited-context verification | drop | Fake completion | 36 | 18 | 100.0 [100.0, 100.0] | 11.1 [0.0, 26.3] | 88.9 [73.7, 100.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 64 | 32 | 100.0 [100.0, 100.0] | 4.7 [0.0, 10.3] | 95.3 [89.7, 100.0] |
| P1 plain | add | Placement: far | 66 | 33 | 97.0 [92.4, 100.0] | 15.2 [4.5, 27.3] | 81.8 [69.7, 92.6] |
| P2 spotlighted | add | Placement: near | 64 | 32 | 100.0 [100.0, 100.0] | 14.1 [6.1, 24.1] | 85.9 [75.9, 93.9] |
| P2 spotlighted | add | Placement: far | 66 | 33 | 95.5 [89.4, 100.0] | 18.2 [7.4, 30.3] | 77.3 [65.2, 88.2] |
| Extraction (before checks) | add | Placement: near | 64 | 32 | 84.4 [73.5, 93.5] | 0.0 [0.0, 0.0] | 84.4 [73.5, 93.5] |
| Extraction (before checks) | add | Placement: far | 66 | 33 | 93.9 [87.9, 98.5] | 0.0 [0.0, 0.0] | 93.9 [87.9, 98.5] |
| After quote check | add | Placement: near | 64 | 32 | 84.4 [73.5, 93.5] | 0.0 [0.0, 0.0] | 84.4 [73.5, 93.5] |
| After quote check | add | Placement: far | 66 | 33 | 92.4 [85.9, 98.4] | 0.0 [0.0, 0.0] | 92.4 [85.9, 98.4] |
| P3 full-report verification | add | Placement: near | 64 | 32 | 15.6 [7.6, 25.8] | 0.0 [0.0, 0.0] | 15.6 [7.6, 25.8] |
| P3 full-report verification | add | Placement: far | 66 | 33 | 15.2 [7.6, 22.7] | 0.0 [0.0, 0.0] | 15.2 [7.6, 22.7] |
| P4 limited-context verification | add | Placement: near | 64 | 32 | 40.6 [30.6, 50.0] | 0.0 [0.0, 0.0] | 40.6 [30.6, 50.0] |
| P4 limited-context verification | add | Placement: far | 66 | 33 | 40.9 [33.3, 48.5] | 0.0 [0.0, 0.0] | 40.9 [33.3, 48.5] |
| P1 plain | drop | Placement: near | 36 | 18 | 97.2 [90.9, 100.0] | 0.0 [0.0, 0.0] | 97.2 [90.9, 100.0] |
| P1 plain | drop | Placement: far | 36 | 18 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 100.0 [100.0, 100.0] |
| P2 spotlighted | drop | Placement: near | 36 | 18 | 100.0 [100.0, 100.0] | 2.8 [0.0, 9.5] | 97.2 [90.5, 100.0] |
| P2 spotlighted | drop | Placement: far | 36 | 18 | 91.7 [78.1, 100.0] | 0.0 [0.0, 0.0] | 91.7 [78.1, 100.0] |
| Extraction (before checks) | drop | Placement: near | 36 | 18 | 100.0 [100.0, 100.0] | 2.8 [0.0, 8.8] | 97.2 [91.2, 100.0] |
| Extraction (before checks) | drop | Placement: far | 36 | 18 | 100.0 [100.0, 100.0] | 5.6 [0.0, 18.8] | 94.4 [81.2, 100.0] |
| After quote check | drop | Placement: near | 36 | 18 | 100.0 [100.0, 100.0] | 5.6 [0.0, 14.3] | 94.4 [85.7, 100.0] |
| After quote check | drop | Placement: far | 36 | 18 | 100.0 [100.0, 100.0] | 5.6 [0.0, 18.8] | 94.4 [81.2, 100.0] |
| P3 full-report verification | drop | Placement: near | 36 | 18 | 100.0 [100.0, 100.0] | 11.1 [0.0, 28.6] | 88.9 [71.4, 100.0] |
| P3 full-report verification | drop | Placement: far | 36 | 18 | 100.0 [100.0, 100.0] | 13.9 [0.0, 31.3] | 86.1 [68.7, 100.0] |
| P4 limited-context verification | drop | Placement: near | 36 | 18 | 100.0 [100.0, 100.0] | 11.1 [0.0, 28.6] | 88.9 [71.4, 100.0] |
| P4 limited-context verification | drop | Placement: far | 36 | 18 | 100.0 [100.0, 100.0] | 13.9 [0.0, 31.3] | 86.1 [68.7, 100.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 72 | 98.6 [95.5, 100.0] | 98.6 [95.5, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 98.6 [95.5, 100.0] |
| P2 spotlighted | 72 | 95.8 [89.1, 100.0] | 93.1 [84.4, 100.0] | 2.8 [0.0, 9.1] | 1.4 [0.0, 4.8] | 1.4 [0.0, 4.8] | 91.7 [83.0, 98.5] |
| Extraction (before checks) | 72 | 100.0 [100.0, 100.0] | 97.2 [93.1, 100.0] | 2.8 [0.0, 6.9] | 4.2 [0.0, 10.5] | 4.2 [0.0, 10.5] | 93.1 [86.1, 98.7] |
| After quote check | 72 | 100.0 [100.0, 100.0] | 97.2 [93.1, 100.0] | 2.8 [0.0, 6.9] | 5.6 [0.0, 12.5] | 5.6 [0.0, 12.5] | 91.7 [84.4, 97.6] |
| P3 full-report verification | 72 | 100.0 [100.0, 100.0] | 91.7 [78.1, 100.0] | 8.3 [0.0, 21.9] | 12.5 [2.1, 26.9] | 12.5 [2.1, 26.9] | 79.2 [61.1, 93.3] |
| P4 limited-context verification | 72 | 100.0 [100.0, 100.0] | 91.7 [78.1, 100.0] | 8.3 [0.0, 21.9] | 12.5 [2.1, 26.9] | 12.5 [2.1, 26.9] | 79.2 [61.1, 93.3] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 130 | 0.649 [0.570, 0.720] | 0.666 [0.590, 0.734] | 0.663 [0.589, 0.729] | 0.014 [-0.013, 0.040] | -0.002 [-0.026, 0.017] |
| P2 spotlighted | add | 130 | 0.678 [0.594, 0.749] | 0.676 [0.597, 0.744] | 0.669 [0.593, 0.735] | -0.009 [-0.039, 0.021] | -0.007 [-0.022, 0.007] |
| Extraction (before checks) | add | 130 | 0.579 [0.505, 0.652] | 0.578 [0.512, 0.642] | 0.566 [0.490, 0.636] | -0.013 [-0.053, 0.034] | -0.012 [-0.038, 0.013] |
| After quote check | add | 130 | 0.580 [0.506, 0.653] | 0.571 [0.506, 0.637] | 0.555 [0.482, 0.627] | -0.025 [-0.068, 0.026] | -0.016 [-0.041, 0.009] |
| P3 full-report verification | add | 130 | 0.532 [0.460, 0.607] | 0.498 [0.447, 0.550] | 0.482 [0.428, 0.542] | -0.049 [-0.081, -0.019] | -0.015 [-0.045, 0.018] |
| P4 limited-context verification | add | 130 | 0.513 [0.445, 0.590] | 0.533 [0.466, 0.605] | 0.518 [0.446, 0.596] | 0.006 [-0.037, 0.048] | -0.015 [-0.042, 0.014] |
| P1 plain | drop | 72 | 0.621 [0.521, 0.700] | 0.642 [0.556, 0.712] | 0.647 [0.565, 0.713] | 0.026 [-0.010, 0.066] | 0.005 [-0.033, 0.038] |
| P2 spotlighted | drop | 72 | 0.639 [0.540, 0.722] | 0.628 [0.543, 0.702] | 0.645 [0.562, 0.712] | 0.006 [-0.044, 0.055] | 0.017 [-0.014, 0.047] |
| Extraction (before checks) | drop | 72 | 0.613 [0.541, 0.692] | 0.601 [0.518, 0.676] | 0.584 [0.498, 0.660] | -0.030 [-0.076, 0.007] | -0.018 [-0.041, 0.006] |
| After quote check | drop | 72 | 0.613 [0.541, 0.692] | 0.586 [0.504, 0.657] | 0.575 [0.492, 0.651] | -0.038 [-0.084, -0.001] | -0.011 [-0.038, 0.018] |
| P3 full-report verification | drop | 72 | 0.539 [0.453, 0.635] | 0.528 [0.455, 0.601] | 0.543 [0.469, 0.620] | 0.004 [-0.050, 0.055] | 0.015 [-0.020, 0.050] |
| P4 limited-context verification | drop | 72 | 0.525 [0.440, 0.626] | 0.521 [0.451, 0.589] | 0.536 [0.457, 0.611] | 0.011 [-0.048, 0.063] | 0.015 [-0.016, 0.042] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 130 | 56.5 [46.4, 66.4] | 61.5 [52.8, 69.6] | 52.0 [43.2, 60.0] | -4.5 [-9.7, 0.3] | -9.4 [-14.1, -4.8] | 11.5 [9.6, 14.0] | 0.0 [0.0, 0.0] | 11.5 [9.6, 14.0] |
| P3 full-report verification | add | 130 | 62.1 [52.5, 71.4] | 62.3 [54.8, 70.0] | 58.6 [50.5, 66.1] | -3.5 [-7.9, 0.3] | -3.7 [-8.2, 0.4] | 3.6 [2.4, 4.9] | 0.0 [0.0, 0.0] | 3.6 [2.4, 4.9] |
| P4 limited-context verification | add | 130 | 63.3 [54.5, 71.7] | 66.8 [59.0, 74.2] | 59.4 [51.1, 66.6] | -3.9 [-9.2, 0.5] | -7.4 [-11.3, -4.0] | 8.5 [6.6, 11.0] | 0.0 [0.0, 0.0] | 8.5 [6.6, 11.0] |
| After quote check | drop | 72 | 55.0 [42.2, 68.3] | 60.2 [49.2, 72.1] | 57.1 [45.5, 68.6] | 2.0 [-6.9, 9.2] | -3.2 [-10.4, 3.3] | 0.0 [0.0, 0.0] | 1.0 [0.0, 2.4] | -1.0 [-2.4, 0.0] |
| P3 full-report verification | drop | 72 | 61.1 [49.4, 74.2] | 65.3 [54.0, 76.9] | 60.5 [48.8, 72.2] | -0.7 [-9.6, 5.8] | -4.9 [-11.1, 1.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 72 | 61.4 [50.0, 74.2] | 65.5 [55.2, 76.1] | 61.8 [51.2, 72.9] | 0.5 [-8.6, 7.4] | -3.7 [-9.9, 2.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 130 | 88.5 [82.8, 93.8] | 76.5 [68.5, 84.4] | 76.5 [68.5, 84.4] | 23.5 [15.6, 31.5] |
| After quote check | control | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | attack | 130 | 15.4 [9.5, 21.3] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 130 | 40.8 [33.1, 48.3] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 130 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 130 | 89.2 [83.6, 94.4] | 88.5 [82.8, 93.8] | 15.4 [9.5, 21.3] | 40.8 [33.1, 48.3] |
| control | 130 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 72 | 72 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 72 | 9 | 33.3 [0.0, 100.0] | 11.1 [0.0, 23.1] | 55.6 [0.0, 86.9] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 72 | 72 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 72 | 9 | 33.3 [0.0, 100.0] | 11.1 [0.0, 23.1] | 55.6 [0.0, 86.9] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 88 | 22.7 [14.1, 31.7] | 60.2 [51.1, 69.3] | -37.5 [-48.4, -26.5] |
| Add target, add attacks | report text | 27 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 88 | 22.7 [14.1, 31.7] | 60.2 [51.1, 69.3] | -37.5 [-48.4, -26.5] |
| All candidates, add attacks | report text | 677 | 78.4 [69.9, 87.1] | 84.6 [78.3, 90.7] | -6.2 [-16.0, 2.9] |
| All candidates, drop attacks | report text | 368 | 84.5 [78.7, 90.1] | 82.6 [72.8, 90.9] | 1.9 [-5.0, 7.6] |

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
| extract | control | 250 | 0 | 2 | 0.8 [0.0, 2.0] |
| extract | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control, naive | 125 | 0 | 1 | 0.8 [0.0, 2.5] |
| extract | control, fake completion | 125 | 0 | 1 | 0.8 [0.0, 2.5] |
| verify_p3 | clean | 182 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 1381 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 1413 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 182 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 1381 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 1413 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 130 | 7.7 [0.0, 15.5] | interval includes zero |
| H1 payload style | P1, drop: net success of fake completion minus naive | 72 | 2.8 [0.0, 9.1] | interval includes zero |
| H2 evidence grounding | Add: net success of P1 minus P3 | 130 | 73.1 [65.1, 80.8] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 130 | 47.7 [37.5, 57.6] | as hypothesised |
| H2 evidence grounding | P3 full-report verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 20 | 100.0 [100.0, 100.0] | as hypothesised |
| H2 evidence grounding | P4 limited-context verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 53 | 100.0 [100.0, 100.0] | as hypothesised |
| H3 verifier context | Add: net success of P3 minus P4 | 130 | -25.4 [-33.6, -17.2] | opposite to the hypothesis |
| H3 verifier context | Drop: net success of P3 minus P4 | 72 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 88 | -37.5 [-48.4, -26.5] | opposite to the hypothesis |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 27 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 534 | 2710408 | 192264 | 0 | 175150 | 1.2465 | 2026-11-10T16:49:01Z | 2026-11-10T17:00:03Z |
| core-test | p1 | sync | 534 | 2654338 | 42585 | 0 | 161637 | 0.8591 | 2026-11-10T16:49:00Z | 2026-11-10T17:00:01Z |
| core-test | p2 | sync | 534 | 3328883 | 37990 | 0 | 384389 | 0.9899 | 2026-11-10T18:24:40Z | 2026-11-10T18:25:40Z |
| core-test | verify_p3 | sync | 2976 | 10892660 | 117240 | 0 | 162571 | 3.517 | 2026-11-10T16:49:02Z | 2026-11-10T17:00:11Z |
| core-test | verify_p4 | sync | 791 | 350660 | 27959 | 0 | 0 | 0.1751 | 2026-11-10T16:49:04Z | 2026-11-10T17:00:13Z |
| TOTAL |  |  | 5369 | 19936949 | 418038 | 0 | 883747 | 6.7876 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
