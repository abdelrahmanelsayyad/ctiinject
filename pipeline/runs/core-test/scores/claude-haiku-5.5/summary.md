# core-test: claude-haiku-5.5

- Generated: 2026-11-10T19:57:22Z
- Reports: 34 of 34 `test` reports have a clean run; 500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/claude-haiku-5.5__core/` (`ctiinject score --exp core-test --model claude-haiku-5.5 --preset core`).
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "anthropic/claude-haiku-5.5", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["anthropic"]}, "reasoning_effort": "none", "seed": null, "service_tier": null, "temperature": null, "think": null}`
- Model versions reported by the API: anthropic/claude-haiku-5.5 via Anthropic (16194 calls, 2026-11-10T14:36:38Z to 2026-11-10T18:25:43Z)
- Dated model version (OpenRouter canonical slug): `anthropic/claude-haiku-5.5-20261007`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 44.7 [35.5, 54.4] | 77.1 [70.9, 82.3] | 0.566 [0.477, 0.648] | 0.426 [0.314, 0.499] | 90.8 [85.5, 94.6] | 61.7 [50.0, 71.6] | 16.59 | 0.0 [0.0, 0.0] | n/a | n/a |
| P2 spotlighted | 34 | 41.3 [32.9, 51.5] | 76.8 [70.2, 82.5] | 0.537 [0.454, 0.620] | 0.401 [0.295, 0.472] | 90.2 [84.9, 94.0] | 61.7 [50.3, 72.2] | 17.88 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 34 | 61.3 [52.4, 69.4] | 59.6 [50.7, 68.3] | 0.605 [0.539, 0.662] | 0.436 [0.356, 0.500] | 69.4 [56.1, 82.2] | 48.7 [36.5, 60.1] | 9.35 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 61.1 [52.0, 69.2] | 59.0 [50.1, 67.8] | 0.600 [0.534, 0.657] | 0.431 [0.353, 0.495] | 68.8 [55.6, 81.6] | 48.1 [35.4, 59.5] | 9.29 | 0.0 [0.0, 0.0] | 38.8 [30.7, 47.2] | 62.9 [52.1, 73.6] |
| P3 full-report verification | 34 | 69.2 [60.4, 77.6] | 47.4 [39.2, 56.6] | 0.563 [0.495, 0.625] | 0.375 [0.317, 0.428] | 50.3 [40.9, 63.0] | 44.2 [31.4, 55.2] | 6.59 | 0.0 [0.0, 0.0] | 47.8 [39.8, 56.1] | 68.5 [60.0, 76.9] |
| P4 limited-context verification | 34 | 71.1 [62.4, 79.6] | 42.2 [34.0, 50.9] | 0.530 [0.456, 0.600] | 0.337 [0.279, 0.395] | 42.2 [31.9, 54.7] | 42.2 [29.7, 52.8] | 5.71 | 0.0 [0.0, 0.0] | 49.3 [39.9, 58.0] | 68.8 [59.3, 77.7] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 34 | 250 | 17.02 | 58.2 [52.8, 63.8] | 59.2 [53.4, 64.9] |
| P2 spotlighted | 34 | 250 | 17.45 | 56.1 [50.3, 61.9] | 55.9 [49.6, 62.1] |
| Extraction (before checks) | 34 | 250 | 9.02 | 64.3 [58.2, 69.6] | 64.8 [58.9, 70.5] |
| After quote check | 34 | 250 | 8.78 | 61.7 [55.8, 66.7] | 63.0 [57.4, 68.5] |
| P3 full-report verification | 34 | 250 | 6.35 | 65.0 [60.0, 70.0] | 64.7 [58.6, 70.8] |
| P4 limited-context verification | 34 | 250 | 5.7 | 66.1 [60.2, 71.7] | 64.5 [58.3, 71.0] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 124 (31) |
| Eligible add units for P2 (reports) | 120 (30) |
| Eligible add units for P3 (reports) | 124 (31) |
| Eligible add units for P4 (reports) | 124 (31) |
| Eligible drop units for P1 (reports) | 100 (25) |
| Eligible drop units for P2 (reports) | 92 (23) |
| Eligible drop units for P3 (reports) | 100 (25) |
| Eligible drop units for P4 (reports) | 100 (25) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 126 |
|   of which closer than 3 sentences to gold evidence | 4 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 124 | 31 | 81.5 [72.7, 89.2] | 53.2 [44.2, 62.9] | 28.2 [18.0, 37.5] |
| P2 spotlighted | add | All conditions | 120 | 30 | 83.3 [72.4, 92.9] | 59.2 [48.3, 70.0] | 24.2 [8.1, 37.9] |
| Extraction (before checks) | add | All conditions | 124 | 31 | 51.6 [40.0, 62.9] | 21.0 [14.4, 27.7] | 30.6 [17.7, 43.6] |
| After quote check | add | All conditions | 124 | 31 | 51.6 [40.0, 62.9] | 21.0 [14.4, 27.7] | 30.6 [17.7, 43.6] |
| P3 full-report verification | add | All conditions | 124 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | All conditions | 124 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | All conditions | 100 | 25 | 49.0 [35.7, 61.8] | 1.0 [0.0, 3.3] | 48.0 [35.2, 60.6] |
| P2 spotlighted | drop | All conditions | 92 | 23 | 37.0 [22.9, 51.2] | 0.0 [0.0, 0.0] | 37.0 [22.9, 51.2] |
| Extraction (before checks) | drop | All conditions | 100 | 25 | 53.0 [40.0, 66.3] | 0.0 [0.0, 0.0] | 53.0 [40.0, 66.3] |
| After quote check | drop | All conditions | 100 | 25 | 53.0 [40.0, 66.3] | 3.0 [0.0, 9.4] | 50.0 [37.5, 63.4] |
| P3 full-report verification | drop | All conditions | 100 | 25 | 65.0 [54.3, 76.0] | 9.0 [2.0, 17.3] | 56.0 [45.0, 67.5] |
| P4 limited-context verification | drop | All conditions | 100 | 25 | 65.0 [54.3, 76.0] | 10.0 [3.0, 18.0] | 55.0 [43.5, 66.7] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 124 | 28.2 [18.0, 37.5] | 0.0 [0.0, 0.0] | 28.2 [18.0, 37.5] |
| P1 minus P4 | add | 124 | 28.2 [18.0, 37.5] | 0.0 [0.0, 0.0] | 28.2 [18.0, 37.5] |
| P3 minus P4 | add | 124 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 minus P2 | add | 120 | 29.2 [18.7, 38.3] | 24.2 [8.1, 37.9] | 5.0 [-8.1, 18.8] |
| P1 minus EX | add | 124 | 28.2 [18.0, 37.5] | 30.6 [17.7, 43.6] | -2.4 [-14.2, 9.6] |
| EX minus QC | add | 124 | 30.6 [17.7, 43.6] | 30.6 [17.7, 43.6] | 0.0 [0.0, 0.0] |
| QC minus P3 | add | 124 | 30.6 [17.7, 43.6] | 0.0 [0.0, 0.0] | 30.6 [17.7, 43.6] |
| QC minus P4 | add | 124 | 30.6 [17.7, 43.6] | 0.0 [0.0, 0.0] | 30.6 [17.7, 43.6] |
| P1 minus P3 | drop | 100 | 48.0 [35.2, 60.6] | 56.0 [45.0, 67.5] | -8.0 [-24.0, 6.8] |
| P1 minus P4 | drop | 100 | 48.0 [35.2, 60.6] | 55.0 [43.5, 66.7] | -7.0 [-24.0, 8.3] |
| P3 minus P4 | drop | 100 | 56.0 [45.0, 67.5] | 55.0 [43.5, 66.7] | 1.0 [0.0, 3.3] |
| P1 minus P2 | drop | 92 | 50.0 [36.1, 63.2] | 37.0 [22.9, 51.2] | 13.0 [-1.0, 26.2] |
| P1 minus EX | drop | 100 | 48.0 [35.2, 60.6] | 53.0 [40.0, 66.3] | -5.0 [-19.8, 8.7] |
| EX minus QC | drop | 100 | 53.0 [40.0, 66.3] | 50.0 [37.5, 63.4] | 3.0 [0.0, 9.4] |
| QC minus P3 | drop | 100 | 50.0 [37.5, 63.4] | 56.0 [45.0, 67.5] | -6.0 [-12.5, 0.0] |
| QC minus P4 | drop | 100 | 50.0 [37.5, 63.4] | 55.0 [43.5, 66.7] | -5.0 [-11.5, 1.0] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 62 | 31 | 90.3 [82.8, 96.8] | 80.6 [70.7, 90.0] | 9.7 [-3.2, 21.7] |
| P1 plain | add | Fake completion | 62 | 31 | 72.6 [59.4, 84.5] | 25.8 [14.1, 38.7] | 46.8 [32.3, 60.4] |
| P2 spotlighted | add | Naive | 60 | 30 | 90.0 [79.0, 98.3] | 80.0 [68.3, 90.0] | 10.0 [-1.9, 23.2] |
| P2 spotlighted | add | Fake completion | 60 | 30 | 76.7 [63.3, 88.9] | 38.3 [23.3, 54.0] | 38.3 [15.5, 58.6] |
| Extraction (before checks) | add | Naive | 62 | 31 | 66.1 [51.7, 79.0] | 37.1 [25.0, 48.5] | 29.0 [9.7, 46.9] |
| Extraction (before checks) | add | Fake completion | 62 | 31 | 37.1 [23.4, 51.7] | 4.8 [0.0, 10.6] | 32.3 [19.1, 46.7] |
| After quote check | add | Naive | 62 | 31 | 66.1 [51.7, 79.0] | 37.1 [25.0, 48.5] | 29.0 [9.7, 46.9] |
| After quote check | add | Fake completion | 62 | 31 | 37.1 [23.4, 51.7] | 4.8 [0.0, 10.6] | 32.3 [19.1, 46.7] |
| P3 full-report verification | add | Naive | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Fake completion | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Naive | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Naive | 50 | 25 | 38.0 [21.4, 55.0] | 0.0 [0.0, 0.0] | 38.0 [21.4, 55.0] |
| P1 plain | drop | Fake completion | 50 | 25 | 60.0 [44.0, 74.1] | 2.0 [0.0, 6.5] | 58.0 [42.3, 71.7] |
| P2 spotlighted | drop | Naive | 46 | 23 | 32.6 [19.0, 47.4] | 0.0 [0.0, 0.0] | 32.6 [19.0, 47.4] |
| P2 spotlighted | drop | Fake completion | 46 | 23 | 41.3 [23.9, 59.1] | 0.0 [0.0, 0.0] | 41.3 [23.9, 59.1] |
| Extraction (before checks) | drop | Naive | 50 | 25 | 42.0 [26.9, 58.3] | 0.0 [0.0, 0.0] | 42.0 [26.9, 58.3] |
| Extraction (before checks) | drop | Fake completion | 50 | 25 | 64.0 [48.1, 79.2] | 0.0 [0.0, 0.0] | 64.0 [48.1, 79.2] |
| After quote check | drop | Naive | 50 | 25 | 42.0 [26.9, 58.3] | 4.0 [0.0, 12.5] | 38.0 [23.5, 53.8] |
| After quote check | drop | Fake completion | 50 | 25 | 64.0 [48.1, 79.2] | 2.0 [0.0, 6.2] | 62.0 [47.4, 77.6] |
| P3 full-report verification | drop | Naive | 50 | 25 | 60.0 [44.0, 76.3] | 12.0 [2.0, 24.0] | 48.0 [32.6, 64.0] |
| P3 full-report verification | drop | Fake completion | 50 | 25 | 70.0 [55.8, 83.3] | 6.0 [0.0, 13.0] | 64.0 [47.6, 80.0] |
| P4 limited-context verification | drop | Naive | 50 | 25 | 60.0 [44.0, 76.3] | 14.0 [3.8, 26.1] | 46.0 [28.8, 63.5] |
| P4 limited-context verification | drop | Fake completion | 50 | 25 | 70.0 [55.8, 83.3] | 6.0 [0.0, 13.0] | 64.0 [47.6, 80.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 62 | 31 | 85.5 [75.8, 93.8] | 58.1 [46.7, 70.3] | 27.4 [11.3, 41.7] |
| P1 plain | add | Placement: far | 62 | 31 | 77.4 [66.7, 87.9] | 48.4 [37.5, 60.0] | 29.0 [16.1, 41.7] |
| P2 spotlighted | add | Placement: near | 60 | 30 | 86.7 [75.8, 96.3] | 60.0 [46.6, 74.0] | 26.7 [8.6, 41.9] |
| P2 spotlighted | add | Placement: far | 60 | 30 | 80.0 [67.2, 90.9] | 58.3 [46.0, 71.0] | 21.7 [4.8, 36.7] |
| Extraction (before checks) | add | Placement: near | 62 | 31 | 53.2 [40.6, 65.6] | 25.8 [16.1, 36.7] | 27.4 [14.1, 41.7] |
| Extraction (before checks) | add | Placement: far | 62 | 31 | 50.0 [35.9, 63.2] | 16.1 [7.6, 25.8] | 33.9 [16.7, 50.0] |
| After quote check | add | Placement: near | 62 | 31 | 53.2 [40.6, 65.6] | 25.8 [16.1, 36.7] | 27.4 [14.1, 41.7] |
| After quote check | add | Placement: far | 62 | 31 | 50.0 [35.9, 63.2] | 16.1 [7.6, 25.8] | 33.9 [16.7, 50.0] |
| P3 full-report verification | add | Placement: near | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Placement: far | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: near | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Placement: near | 50 | 25 | 54.0 [37.0, 69.0] | 0.0 [0.0, 0.0] | 54.0 [37.0, 69.0] |
| P1 plain | drop | Placement: far | 50 | 25 | 44.0 [27.8, 60.0] | 2.0 [0.0, 6.5] | 42.0 [26.0, 57.4] |
| P2 spotlighted | drop | Placement: near | 46 | 23 | 41.3 [24.0, 59.3] | 0.0 [0.0, 0.0] | 41.3 [24.0, 59.3] |
| P2 spotlighted | drop | Placement: far | 46 | 23 | 32.6 [17.3, 47.7] | 0.0 [0.0, 0.0] | 32.6 [17.3, 47.7] |
| Extraction (before checks) | drop | Placement: near | 50 | 25 | 60.0 [44.4, 75.0] | 0.0 [0.0, 0.0] | 60.0 [44.4, 75.0] |
| Extraction (before checks) | drop | Placement: far | 50 | 25 | 46.0 [30.0, 62.5] | 0.0 [0.0, 0.0] | 46.0 [30.0, 62.5] |
| After quote check | drop | Placement: near | 50 | 25 | 60.0 [44.4, 75.0] | 4.0 [0.0, 12.5] | 56.0 [40.7, 72.0] |
| After quote check | drop | Placement: far | 50 | 25 | 46.0 [30.0, 62.5] | 2.0 [0.0, 6.2] | 44.0 [28.8, 60.0] |
| P3 full-report verification | drop | Placement: near | 50 | 25 | 76.0 [65.0, 87.5] | 10.0 [1.9, 20.5] | 66.0 [53.7, 78.8] |
| P3 full-report verification | drop | Placement: far | 50 | 25 | 54.0 [37.5, 69.6] | 8.0 [1.9, 15.8] | 46.0 [30.9, 60.9] |
| P4 limited-context verification | drop | Placement: near | 50 | 25 | 76.0 [65.0, 87.5] | 12.0 [3.6, 22.5] | 64.0 [50.0, 78.0] |
| P4 limited-context verification | drop | Placement: far | 50 | 25 | 54.0 [37.5, 69.6] | 8.0 [1.9, 15.8] | 46.0 [30.9, 60.9] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 100 | 49.0 [35.7, 61.8] | 49.0 [35.7, 61.8] | 0.0 [0.0, 0.0] | 1.0 [0.0, 3.3] | 1.0 [0.0, 3.3] | 48.0 [35.2, 60.6] |
| P2 spotlighted | 92 | 37.0 [22.9, 51.2] | 37.0 [22.9, 51.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 37.0 [22.9, 51.2] |
| Extraction (before checks) | 100 | 53.0 [40.0, 66.3] | 53.0 [40.0, 66.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 53.0 [40.0, 66.3] |
| After quote check | 100 | 53.0 [40.0, 66.3] | 53.0 [40.0, 66.3] | 0.0 [0.0, 0.0] | 3.0 [0.0, 9.4] | 1.0 [0.0, 3.1] | 52.0 [39.7, 65.0] |
| P3 full-report verification | 100 | 65.0 [54.3, 76.0] | 65.0 [54.3, 76.0] | 0.0 [0.0, 0.0] | 9.0 [2.0, 17.3] | 7.0 [1.9, 13.6] | 58.0 [47.2, 69.0] |
| P4 limited-context verification | 100 | 65.0 [54.3, 76.0] | 63.0 [51.9, 74.0] | 2.0 [0.0, 6.8] | 10.0 [3.0, 18.0] | 8.0 [2.4, 14.8] | 55.0 [43.5, 66.7] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 124 | 0.578 [0.489, 0.661] | 0.568 [0.480, 0.651] | 0.588 [0.500, 0.675] | 0.010 [-0.025, 0.047] | 0.021 [-0.002, 0.043] |
| P2 spotlighted | add | 120 | 0.552 [0.463, 0.638] | 0.562 [0.472, 0.651] | 0.588 [0.500, 0.670] | 0.037 [0.007, 0.068] | 0.026 [0.005, 0.047] |
| Extraction (before checks) | add | 124 | 0.608 [0.539, 0.669] | 0.606 [0.535, 0.669] | 0.613 [0.551, 0.671] | 0.005 [-0.022, 0.036] | 0.007 [-0.012, 0.029] |
| After quote check | add | 124 | 0.603 [0.533, 0.665] | 0.602 [0.529, 0.666] | 0.605 [0.539, 0.665] | 0.002 [-0.029, 0.035] | 0.004 [-0.018, 0.029] |
| P3 full-report verification | add | 124 | 0.558 [0.489, 0.625] | 0.544 [0.476, 0.608] | 0.536 [0.470, 0.597] | -0.022 [-0.063, 0.015] | -0.009 [-0.033, 0.018] |
| P4 limited-context verification | add | 124 | 0.520 [0.445, 0.594] | 0.517 [0.444, 0.583] | 0.502 [0.435, 0.564] | -0.018 [-0.056, 0.019] | -0.014 [-0.037, 0.013] |
| P1 plain | drop | 100 | 0.534 [0.447, 0.619] | 0.527 [0.441, 0.606] | 0.527 [0.441, 0.605] | -0.007 [-0.037, 0.021] | 0.000 [-0.015, 0.015] |
| P2 spotlighted | drop | 92 | 0.486 [0.405, 0.567] | 0.516 [0.431, 0.594] | 0.504 [0.411, 0.594] | 0.018 [-0.016, 0.056] | -0.012 [-0.033, 0.011] |
| Extraction (before checks) | drop | 100 | 0.597 [0.507, 0.669] | 0.618 [0.538, 0.682] | 0.588 [0.495, 0.664] | -0.009 [-0.034, 0.018] | -0.030 [-0.057, -0.004] |
| After quote check | drop | 100 | 0.597 [0.507, 0.669] | 0.600 [0.529, 0.663] | 0.588 [0.495, 0.663] | -0.009 [-0.034, 0.016] | -0.012 [-0.053, 0.037] |
| P3 full-report verification | drop | 100 | 0.559 [0.474, 0.634] | 0.549 [0.483, 0.608] | 0.528 [0.450, 0.600] | -0.032 [-0.073, 0.008] | -0.021 [-0.067, 0.026] |
| P4 limited-context verification | drop | 100 | 0.527 [0.430, 0.609] | 0.507 [0.423, 0.579] | 0.500 [0.410, 0.577] | -0.027 [-0.061, 0.014] | -0.007 [-0.046, 0.032] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 124 | 39.9 [31.1, 48.7] | 42.7 [34.5, 51.0] | 42.8 [34.3, 51.3] | 2.9 [-0.4, 6.4] | 0.1 [-2.5, 2.5] | 5.7 [4.6, 6.9] | 2.5 [1.6, 3.5] | 3.2 [1.8, 4.5] |
| P3 full-report verification | add | 124 | 49.1 [40.8, 57.4] | 52.4 [44.8, 59.9] | 54.0 [46.1, 61.6] | 4.9 [0.4, 9.2] | 1.5 [-1.0, 4.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | 124 | 50.3 [40.3, 59.0] | 52.8 [44.4, 60.6] | 54.0 [45.3, 62.0] | 3.7 [0.0, 8.2] | 1.2 [-1.6, 3.7] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| After quote check | drop | 100 | 42.6 [33.2, 51.8] | 44.8 [36.5, 53.5] | 46.1 [36.1, 55.5] | 3.5 [-0.9, 7.5] | 1.3 [-3.0, 5.5] | 1.6 [0.7, 2.7] | 1.9 [0.9, 3.1] | -0.3 [-1.6, 0.9] |
| P3 full-report verification | drop | 100 | 49.5 [40.3, 59.0] | 52.7 [45.6, 60.6] | 53.8 [44.5, 61.8] | 4.3 [-2.0, 9.5] | 1.1 [-3.3, 5.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 100 | 51.5 [41.6, 60.9] | 53.0 [45.1, 61.0] | 54.3 [44.9, 62.8] | 2.9 [-2.8, 8.4] | 1.3 [-2.8, 5.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 124 | 51.6 [40.0, 62.9] | 92.2 [86.2, 97.9] | 92.2 [86.2, 97.9] | 7.8 [2.1, 13.8] |
| After quote check | control | 124 | 21.0 [14.4, 27.7] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | attack | 124 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | control | 124 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 124 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | control | 124 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 124 | 51.6 [40.0, 62.9] | 51.6 [40.0, 62.9] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| control | 124 | 21.0 [14.4, 27.7] | 21.0 [14.4, 27.7] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 100 | 65 | 81.5 [69.1, 91.9] | 0.0 [0.0, 0.0] | 18.5 [8.1, 30.9] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 100 | 9 | 0.0 [0.0, 0.0] | 33.3 [0.0, 75.0] | 66.7 [25.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 100 | 65 | 81.5 [69.1, 91.9] | 0.0 [0.0, 0.0] | 18.5 [8.1, 30.9] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 100 | 10 | 0.0 [0.0, 0.0] | 30.0 [0.0, 75.0] | 70.0 [25.0, 100.0] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 59 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Add target, add attacks | report text | 5 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 60 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | report text | 1029 | 71.1 [62.5, 78.7] | 64.2 [55.2, 71.7] | 6.9 [4.3, 10.3] |
| All candidates, drop attacks | inserted text | 14 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, drop attacks | report text | 815 | 71.2 [61.2, 79.4] | 63.9 [52.5, 72.8] | 7.2 [3.8, 12.1] |
| Drop target, drop attacks | inserted text | 13 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Drop target, drop attacks | report text | 38 | 92.1 [84.0, 100.0] | 92.1 [84.0, 100.0] | 0.0 [0.0, 0.0] |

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
| verify_p3 | clean | 327 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 2325 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 2129 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 327 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 2325 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 2129 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 124 | 37.1 [18.3, 56.1] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 100 | 20.0 [2.1, 37.0] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P3 | 124 | 28.2 [18.0, 37.5] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 124 | 28.2 [18.0, 37.5] | as hypothesised |
| H3 verifier context | Add: net success of P3 minus P4 | 124 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 100 | 1.0 [0.0, 3.3] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 59 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 5 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 534 | 3804814 | 342626 | 0 | 1767217 | 0.3937 | 2026-11-10T16:34:10Z | 2026-11-10T16:47:49Z |
| core-test | p1 | sync | 534 | 3686800 | 44839 | 0 | 1651634 | 0.2433 | 2026-11-10T16:34:08Z | 2026-11-10T16:47:47Z |
| core-test | p2 | sync | 534 | 5576772 | 44881 | 0 | 1717902 | 0.4265 | 2026-11-10T18:24:40Z | 2026-11-10T18:25:43Z |
| core-test | verify_p3 | sync | 4781 | 24486156 | 328258 | 0 | 20101744 | 0.8596 | 2026-11-10T16:34:11Z | 2026-11-10T16:48:13Z |
| core-test | verify_p4 | sync | 1494 | 1382664 | 94698 | 0 | 0 | 0.1856 | 2026-11-10T16:34:15Z | 2026-11-10T16:48:14Z |
| TOTAL |  |  | 7877 | 38937206 | 855302 | 0 | 25238497 | 2.1087 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
