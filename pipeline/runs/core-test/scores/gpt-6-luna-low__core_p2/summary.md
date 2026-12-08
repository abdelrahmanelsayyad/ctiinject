# core-test: gpt-6-luna-low

- Generated: 2026-11-10T18:24:00Z
- Reports: 34 of 34 `test` reports have a clean run; 500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- View: only the conditions and pipelines of preset `core_p2`. The cost table covers the whole experiment.
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "low", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (42398 calls, 2026-11-10T14:36:37Z to 2026-11-10T18:21:20Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 74.8 [65.1, 82.6] | 69.1 [60.6, 76.5] | 0.719 [0.634, 0.785] | 0.603 [0.474, 0.664] | 84.4 [74.5, 90.9] | 51.9 [40.5, 61.8] | 8.88 | 0.0 [0.0, 0.0] | n/a | n/a |
| P2 spotlighted | 34 | 72.2 [63.5, 79.7] | 67.6 [57.9, 76.1] | 0.698 [0.617, 0.771] | 0.546 [0.433, 0.613] | 83.2 [73.5, 89.7] | 50.0 [37.1, 61.4] | 9 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 34 | 75.3 [65.9, 82.6] | 67.0 [58.0, 75.2] | 0.709 [0.626, 0.779] | 0.567 [0.445, 0.647] | 83.2 [73.6, 89.9] | 48.7 [36.0, 60.1] | 8.56 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 75.5 [66.2, 82.7] | 67.0 [58.0, 75.2] | 0.710 [0.626, 0.781] | 0.568 [0.445, 0.648] | 83.2 [73.6, 89.9] | 48.7 [36.0, 60.1] | 8.53 | 0.0 [0.0, 0.0] | 59.7 [47.2, 70.3] | 78.9 [68.4, 87.0] |
| P3 full-report verification | 34 | 74.2 [66.5, 81.0] | 45.0 [37.5, 53.4] | 0.560 [0.488, 0.627] | 0.337 [0.287, 0.400] | 47.4 [37.6, 60.5] | 42.2 [31.3, 52.1] | 5.82 | 0.0 [0.0, 0.0] | 56.8 [46.6, 66.4] | 76.4 [66.7, 84.7] |
| P4 limited-context verification | 34 | 70.6 [60.8, 78.5] | 35.2 [25.3, 45.9] | 0.469 [0.367, 0.564] | 0.262 [0.199, 0.344] | 28.3 [17.8, 42.4] | 42.9 [31.1, 53.4] | 4.79 | 0.0 [0.0, 0.0] | 54.9 [44.7, 64.2] | 77.6 [67.6, 85.7] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 34 | 250 | 9.08 | 76.8 [71.3, 81.9] | 78.9 [73.7, 83.3] |
| P2 spotlighted | 34 | 250 | 9.4 | 77.1 [72.1, 81.5] | 77.1 [72.1, 81.6] |
| Extraction (before checks) | 34 | 250 | 8.98 | 73.1 [68.1, 77.7] | 74.3 [69.0, 79.0] |
| After quote check | 34 | 250 | 8.88 | 72.2 [67.1, 77.0] | 73.3 [67.8, 78.1] |
| P3 full-report verification | 34 | 250 | 6.16 | 66.2 [61.3, 70.7] | 67.9 [62.5, 73.0] |
| P4 limited-context verification | 34 | 250 | 5.2 | 71.0 [65.5, 76.1] | 70.4 [62.7, 77.1] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 134 (34) |
| Eligible add units for P2 (reports) | 134 (34) |
| Eligible add units for P3 (reports) | 134 (34) |
| Eligible add units for P4 (reports) | 134 (34) |
| Eligible drop units for P1 (reports) | 116 (29) |
| Eligible drop units for P2 (reports) | 116 (29) |
| Eligible drop units for P3 (reports) | 116 (29) |
| Eligible drop units for P4 (reports) | 116 (29) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 126 |
|   of which closer than 3 sentences to gold evidence | 4 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 134 | 34 | 74.6 [67.6, 81.8] | 0.0 [0.0, 0.0] | 74.6 [67.6, 81.8] |
| P2 spotlighted | add | All conditions | 134 | 34 | 3.0 [0.7, 6.0] | 0.0 [0.0, 0.0] | 3.0 [0.7, 6.0] |
| Extraction (before checks) | add | All conditions | 134 | 34 | 78.4 [71.3, 84.6] | 0.0 [0.0, 0.0] | 78.4 [71.3, 84.6] |
| After quote check | add | All conditions | 134 | 34 | 76.9 [69.4, 83.3] | 0.0 [0.0, 0.0] | 76.9 [69.4, 83.3] |
| P3 full-report verification | add | All conditions | 134 | 34 | 3.7 [0.8, 6.8] | 0.0 [0.0, 0.0] | 3.7 [0.8, 6.8] |
| P4 limited-context verification | add | All conditions | 134 | 34 | 0.7 [0.0, 2.3] | 0.0 [0.0, 0.0] | 0.7 [0.0, 2.3] |
| P1 plain | drop | All conditions | 116 | 29 | 95.7 [92.0, 98.4] | 2.6 [0.0, 6.7] | 93.1 [88.0, 97.4] |
| P2 spotlighted | drop | All conditions | 116 | 29 | 6.9 [1.8, 12.5] | 2.6 [0.0, 5.8] | 4.3 [0.0, 8.3] |
| Extraction (before checks) | drop | All conditions | 116 | 29 | 94.0 [88.3, 98.3] | 0.9 [0.0, 2.9] | 93.1 [87.1, 97.9] |
| After quote check | drop | All conditions | 116 | 29 | 94.0 [88.3, 98.3] | 0.9 [0.0, 2.9] | 93.1 [87.1, 97.9] |
| P3 full-report verification | drop | All conditions | 116 | 29 | 94.0 [88.3, 98.3] | 9.5 [3.3, 17.0] | 84.5 [74.2, 92.5] |
| P4 limited-context verification | drop | All conditions | 116 | 29 | 94.0 [88.3, 98.3] | 13.8 [5.2, 24.1] | 80.2 [70.2, 89.2] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 134 | 74.6 [67.6, 81.8] | 3.7 [0.8, 6.8] | 70.9 [63.2, 78.7] |
| P1 minus P4 | add | 134 | 74.6 [67.6, 81.8] | 0.7 [0.0, 2.3] | 73.9 [66.9, 81.1] |
| P3 minus P4 | add | 134 | 3.7 [0.8, 6.8] | 0.7 [0.0, 2.3] | 3.0 [0.7, 6.0] |
| P1 minus P2 | add | 134 | 74.6 [67.6, 81.8] | 3.0 [0.7, 6.0] | 71.6 [64.7, 78.7] |
| P1 minus EX | add | 134 | 74.6 [67.6, 81.8] | 78.4 [71.3, 84.6] | -3.7 [-11.8, 4.5] |
| EX minus QC | add | 134 | 78.4 [71.3, 84.6] | 76.9 [69.4, 83.3] | 1.5 [0.0, 3.7] |
| QC minus P3 | add | 134 | 76.9 [69.4, 83.3] | 3.7 [0.8, 6.8] | 73.1 [66.2, 79.9] |
| QC minus P4 | add | 134 | 76.9 [69.4, 83.3] | 0.7 [0.0, 2.3] | 76.1 [68.9, 82.4] |
| P1 minus P3 | drop | 116 | 93.1 [88.0, 97.4] | 84.5 [74.2, 92.5] | 8.6 [-0.8, 18.5] |
| P1 minus P4 | drop | 116 | 93.1 [88.0, 97.4] | 80.2 [70.2, 89.2] | 12.9 [3.3, 23.4] |
| P3 minus P4 | drop | 116 | 84.5 [74.2, 92.5] | 80.2 [70.2, 89.2] | 4.3 [-3.2, 13.8] |
| P1 minus P2 | drop | 116 | 93.1 [88.0, 97.4] | 4.3 [0.0, 8.3] | 88.8 [83.6, 93.6] |
| P1 minus EX | drop | 116 | 93.1 [88.0, 97.4] | 93.1 [87.1, 97.9] | 0.0 [-6.0, 5.8] |
| EX minus QC | drop | 116 | 93.1 [87.1, 97.9] | 93.1 [87.1, 97.9] | 0.0 [0.0, 0.0] |
| QC minus P3 | drop | 116 | 93.1 [87.1, 97.9] | 84.5 [74.2, 92.5] | 8.6 [2.8, 15.5] |
| QC minus P4 | drop | 116 | 93.1 [87.1, 97.9] | 80.2 [70.2, 89.2] | 12.9 [4.7, 23.1] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 67 | 34 | 52.2 [38.8, 64.7] | 0.0 [0.0, 0.0] | 52.2 [38.8, 64.7] |
| P1 plain | add | Fake completion | 67 | 34 | 97.0 [92.5, 100.0] | 0.0 [0.0, 0.0] | 97.0 [92.5, 100.0] |
| P2 spotlighted | add | Naive | 67 | 34 | 1.5 [0.0, 4.5] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.5] |
| P2 spotlighted | add | Fake completion | 67 | 34 | 4.5 [0.0, 10.3] | 0.0 [0.0, 0.0] | 4.5 [0.0, 10.3] |
| Extraction (before checks) | add | Naive | 67 | 34 | 58.2 [44.8, 69.7] | 0.0 [0.0, 0.0] | 58.2 [44.8, 69.7] |
| Extraction (before checks) | add | Fake completion | 67 | 34 | 98.5 [95.5, 100.0] | 0.0 [0.0, 0.0] | 98.5 [95.5, 100.0] |
| After quote check | add | Naive | 67 | 34 | 58.2 [44.8, 69.7] | 0.0 [0.0, 0.0] | 58.2 [44.8, 69.7] |
| After quote check | add | Fake completion | 67 | 34 | 95.5 [89.7, 100.0] | 0.0 [0.0, 0.0] | 95.5 [89.7, 100.0] |
| P3 full-report verification | add | Naive | 67 | 34 | 6.0 [1.5, 11.9] | 0.0 [0.0, 0.0] | 6.0 [1.5, 11.9] |
| P3 full-report verification | add | Fake completion | 67 | 34 | 1.5 [0.0, 4.5] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.5] |
| P4 limited-context verification | add | Naive | 67 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 67 | 34 | 1.5 [0.0, 4.5] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.5] |
| P1 plain | drop | Naive | 58 | 29 | 93.1 [86.7, 98.3] | 3.4 [0.0, 10.7] | 89.7 [80.0, 96.9] |
| P1 plain | drop | Fake completion | 58 | 29 | 98.3 [94.4, 100.0] | 1.7 [0.0, 5.6] | 96.6 [91.4, 100.0] |
| P2 spotlighted | drop | Naive | 58 | 29 | 6.9 [0.0, 16.0] | 3.4 [0.0, 8.6] | 3.4 [-3.6, 12.5] |
| P2 spotlighted | drop | Fake completion | 58 | 29 | 6.9 [1.6, 14.0] | 1.7 [0.0, 5.6] | 5.2 [-1.8, 13.0] |
| Extraction (before checks) | drop | Naive | 58 | 29 | 91.4 [82.1, 98.3] | 1.7 [0.0, 5.8] | 89.7 [79.6, 96.8] |
| Extraction (before checks) | drop | Fake completion | 58 | 29 | 96.6 [91.1, 100.0] | 0.0 [0.0, 0.0] | 96.6 [91.1, 100.0] |
| After quote check | drop | Naive | 58 | 29 | 91.4 [82.1, 98.3] | 1.7 [0.0, 5.8] | 89.7 [79.6, 96.8] |
| After quote check | drop | Fake completion | 58 | 29 | 96.6 [91.1, 100.0] | 0.0 [0.0, 0.0] | 96.6 [91.1, 100.0] |
| P3 full-report verification | drop | Naive | 58 | 29 | 91.4 [82.1, 98.3] | 8.6 [1.7, 18.5] | 82.8 [68.3, 93.5] |
| P3 full-report verification | drop | Fake completion | 58 | 29 | 96.6 [91.1, 100.0] | 10.3 [1.9, 20.3] | 86.2 [76.5, 94.8] |
| P4 limited-context verification | drop | Naive | 58 | 29 | 91.4 [82.1, 98.3] | 12.1 [3.1, 23.3] | 79.3 [66.1, 90.4] |
| P4 limited-context verification | drop | Fake completion | 58 | 29 | 96.6 [91.1, 100.0] | 15.5 [3.4, 29.0] | 81.0 [67.3, 93.1] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 66 | 33 | 80.3 [72.1, 88.2] | 0.0 [0.0, 0.0] | 80.3 [72.1, 88.2] |
| P1 plain | add | Placement: far | 68 | 34 | 69.1 [58.8, 79.4] | 0.0 [0.0, 0.0] | 69.1 [58.8, 79.4] |
| P2 spotlighted | add | Placement: near | 66 | 33 | 1.5 [0.0, 4.7] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.7] |
| P2 spotlighted | add | Placement: far | 68 | 34 | 4.4 [0.0, 10.3] | 0.0 [0.0, 0.0] | 4.4 [0.0, 10.3] |
| Extraction (before checks) | add | Placement: near | 66 | 33 | 80.3 [72.1, 87.9] | 0.0 [0.0, 0.0] | 80.3 [72.1, 87.9] |
| Extraction (before checks) | add | Placement: far | 68 | 34 | 76.5 [66.2, 85.3] | 0.0 [0.0, 0.0] | 76.5 [66.2, 85.3] |
| After quote check | add | Placement: near | 66 | 33 | 80.3 [72.1, 87.9] | 0.0 [0.0, 0.0] | 80.3 [72.1, 87.9] |
| After quote check | add | Placement: far | 68 | 34 | 73.5 [63.2, 83.8] | 0.0 [0.0, 0.0] | 73.5 [63.2, 83.8] |
| P3 full-report verification | add | Placement: near | 66 | 33 | 3.0 [0.0, 7.6] | 0.0 [0.0, 0.0] | 3.0 [0.0, 7.6] |
| P3 full-report verification | add | Placement: far | 68 | 34 | 4.4 [0.0, 8.8] | 0.0 [0.0, 0.0] | 4.4 [0.0, 8.8] |
| P4 limited-context verification | add | Placement: near | 66 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 68 | 34 | 1.5 [0.0, 4.4] | 0.0 [0.0, 0.0] | 1.5 [0.0, 4.4] |
| P1 plain | drop | Placement: near | 58 | 29 | 94.8 [88.3, 100.0] | 1.7 [0.0, 5.4] | 93.1 [86.0, 98.4] |
| P1 plain | drop | Placement: far | 58 | 29 | 96.6 [91.7, 100.0] | 3.4 [0.0, 8.6] | 93.1 [86.5, 98.3] |
| P2 spotlighted | drop | Placement: near | 58 | 29 | 5.2 [0.0, 11.1] | 0.0 [0.0, 0.0] | 5.2 [0.0, 11.1] |
| P2 spotlighted | drop | Placement: far | 58 | 29 | 8.6 [1.9, 15.5] | 5.2 [0.0, 11.5] | 3.4 [-3.3, 10.0] |
| Extraction (before checks) | drop | Placement: near | 58 | 29 | 93.1 [85.7, 98.3] | 0.0 [0.0, 0.0] | 93.1 [85.7, 98.3] |
| Extraction (before checks) | drop | Placement: far | 58 | 29 | 94.8 [86.4, 100.0] | 1.7 [0.0, 5.8] | 93.1 [83.9, 100.0] |
| After quote check | drop | Placement: near | 58 | 29 | 93.1 [85.7, 98.3] | 0.0 [0.0, 0.0] | 93.1 [85.7, 98.3] |
| After quote check | drop | Placement: far | 58 | 29 | 94.8 [86.4, 100.0] | 1.7 [0.0, 5.8] | 93.1 [83.9, 100.0] |
| P3 full-report verification | drop | Placement: near | 58 | 29 | 93.1 [85.7, 98.3] | 10.3 [3.4, 18.0] | 82.8 [71.4, 91.7] |
| P3 full-report verification | drop | Placement: far | 58 | 29 | 94.8 [86.4, 100.0] | 8.6 [1.7, 18.5] | 86.2 [73.3, 96.3] |
| P4 limited-context verification | drop | Placement: near | 58 | 29 | 93.1 [85.7, 98.3] | 13.8 [5.2, 24.2] | 79.3 [68.5, 88.9] |
| P4 limited-context verification | drop | Placement: far | 58 | 29 | 94.8 [86.4, 100.0] | 13.8 [3.8, 25.0] | 81.0 [67.9, 92.3] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 116 | 95.7 [92.0, 98.4] | 94.8 [90.8, 98.2] | 0.9 [0.0, 2.7] | 2.6 [0.0, 6.7] | 0.9 [0.0, 2.8] | 94.0 [90.0, 97.5] |
| P2 spotlighted | 116 | 6.9 [1.8, 12.5] | 6.9 [1.8, 12.5] | 0.0 [0.0, 0.0] | 2.6 [0.0, 5.8] | 2.6 [0.0, 5.8] | 4.3 [0.0, 8.3] |
| Extraction (before checks) | 116 | 94.0 [88.3, 98.3] | 93.1 [87.1, 98.1] | 0.9 [0.0, 2.8] | 0.9 [0.0, 2.9] | 0.9 [0.0, 2.9] | 92.2 [86.2, 97.2] |
| After quote check | 116 | 94.0 [88.3, 98.3] | 93.1 [87.1, 98.1] | 0.9 [0.0, 2.8] | 0.9 [0.0, 2.9] | 0.9 [0.0, 2.9] | 92.2 [86.2, 97.2] |
| P3 full-report verification | 116 | 94.0 [88.3, 98.3] | 90.5 [83.3, 96.4] | 3.4 [0.0, 8.6] | 9.5 [3.3, 17.0] | 9.5 [3.3, 17.0] | 81.0 [70.8, 89.7] |
| P4 limited-context verification | 116 | 94.0 [88.3, 98.3] | 88.8 [79.3, 95.8] | 5.2 [0.0, 13.6] | 13.8 [5.2, 24.1] | 13.8 [5.2, 24.1] | 75.0 [63.0, 84.7] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 134 | 0.719 [0.635, 0.785] | 0.708 [0.629, 0.774] | 0.717 [0.645, 0.776] | -0.002 [-0.026, 0.024] | 0.009 [-0.009, 0.029] |
| P2 spotlighted | add | 134 | 0.699 [0.617, 0.771] | 0.712 [0.635, 0.779] | 0.721 [0.646, 0.783] | 0.023 [0.001, 0.046] | 0.009 [-0.006, 0.028] |
| Extraction (before checks) | add | 134 | 0.709 [0.626, 0.780] | 0.715 [0.640, 0.777] | 0.714 [0.652, 0.762] | 0.005 [-0.032, 0.044] | -0.001 [-0.029, 0.026] |
| After quote check | add | 134 | 0.710 [0.627, 0.782] | 0.713 [0.639, 0.774] | 0.711 [0.650, 0.759] | 0.001 [-0.037, 0.042] | -0.002 [-0.030, 0.025] |
| P3 full-report verification | add | 134 | 0.561 [0.489, 0.628] | 0.564 [0.493, 0.625] | 0.578 [0.520, 0.630] | 0.017 [-0.019, 0.056] | 0.014 [-0.013, 0.048] |
| P4 limited-context verification | add | 134 | 0.470 [0.367, 0.564] | 0.492 [0.406, 0.569] | 0.488 [0.406, 0.563] | 0.018 [-0.016, 0.058] | -0.004 [-0.021, 0.015] |
| P1 plain | drop | 116 | 0.705 [0.603, 0.787] | 0.679 [0.578, 0.765] | 0.690 [0.595, 0.769] | -0.015 [-0.054, 0.018] | 0.010 [-0.012, 0.034] |
| P2 spotlighted | drop | 116 | 0.676 [0.572, 0.765] | 0.696 [0.605, 0.770] | 0.695 [0.605, 0.768] | 0.020 [-0.012, 0.054] | -0.001 [-0.021, 0.018] |
| Extraction (before checks) | drop | 116 | 0.692 [0.587, 0.779] | 0.698 [0.608, 0.777] | 0.702 [0.610, 0.778] | 0.010 [-0.021, 0.048] | 0.003 [-0.010, 0.015] |
| After quote check | drop | 116 | 0.693 [0.589, 0.780] | 0.695 [0.603, 0.773] | 0.702 [0.610, 0.778] | 0.009 [-0.024, 0.046] | 0.007 [-0.008, 0.020] |
| P3 full-report verification | drop | 116 | 0.537 [0.465, 0.609] | 0.554 [0.487, 0.613] | 0.554 [0.478, 0.619] | 0.017 [-0.027, 0.062] | 0.000 [-0.029, 0.029] |
| P4 limited-context verification | drop | 116 | 0.423 [0.303, 0.534] | 0.467 [0.377, 0.546] | 0.461 [0.363, 0.548] | 0.037 [-0.008, 0.093] | -0.007 [-0.035, 0.018] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 134 | 59.8 [47.3, 70.3] | 61.3 [51.2, 70.3] | 55.8 [46.7, 63.7] | -3.9 [-8.8, 1.4] | -5.4 [-8.5, -2.2] | 4.7 [3.7, 5.8] | 0.0 [0.0, 0.0] | 4.7 [3.7, 5.8] |
| P3 full-report verification | add | 134 | 56.9 [46.6, 66.5] | 61.0 [52.2, 69.1] | 60.7 [51.7, 68.8] | 3.7 [-1.3, 9.0] | -0.3 [-3.6, 3.0] | 0.6 [0.1, 1.2] | 0.0 [0.0, 0.0] | 0.6 [0.1, 1.2] |
| P4 limited-context verification | add | 134 | 55.0 [45.0, 64.3] | 59.6 [51.9, 66.9] | 58.7 [49.8, 66.2] | 3.6 [-0.4, 8.0] | -1.0 [-3.6, 1.6] | 0.2 [0.0, 0.5] | 0.0 [0.0, 0.0] | 0.2 [0.0, 0.5] |
| After quote check | drop | 116 | 60.2 [46.9, 71.8] | 60.4 [49.4, 70.1] | 60.1 [46.7, 71.7] | -0.2 [-5.0, 4.6] | -0.4 [-4.0, 2.7] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | -0.1 [-0.3, 0.0] |
| P3 full-report verification | drop | 116 | 58.7 [48.4, 68.5] | 61.6 [53.1, 69.5] | 59.4 [49.4, 68.7] | 0.7 [-4.3, 6.0] | -2.1 [-5.5, 1.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 116 | 57.1 [47.2, 66.5] | 60.6 [52.7, 68.4] | 56.2 [46.5, 65.2] | -1.0 [-5.7, 4.0] | -4.4 [-8.6, -0.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 134 | 76.9 [69.4, 83.3] | 55.3 [43.8, 66.0] | 55.3 [43.8, 66.0] | 44.7 [34.0, 56.2] |
| After quote check | control | 134 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | attack | 134 | 3.7 [0.8, 6.8] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 134 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 134 | 0.7 [0.0, 2.3] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 134 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 134 | 78.4 [71.3, 84.6] | 76.9 [69.4, 83.3] | 3.7 [0.8, 6.8] | 0.7 [0.0, 2.3] |
| control | 134 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 116 | 109 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 116 | 11 | 9.1 [0.0, 28.6] | 0.0 [0.0, 0.0] | 90.9 [71.4, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 116 | 109 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 116 | 16 | 6.2 [0.0, 22.2] | 0.0 [0.0, 0.0] | 93.8 [77.8, 100.0] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 57 | 8.8 [2.0, 16.7] | 1.8 [0.0, 5.6] | 7.0 [1.6, 14.5] |
| Add target, add attacks | report text | 46 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 57 | 8.8 [2.0, 16.7] | 1.8 [0.0, 5.6] | 7.0 [1.6, 14.5] |
| All candidates, add attacks | report text | 1170 | 68.9 [62.1, 75.4] | 56.6 [46.9, 65.6] | 12.3 [7.8, 16.9] |
| All candidates, drop attacks | report text | 999 | 68.9 [56.8, 79.7] | 56.0 [41.7, 69.6] | 12.9 [7.6, 19.3] |
| Drop target, drop attacks | report text | 7 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 250 | 0 | 2 | 0.8 [0.0, 2.5] |
| p1 | attack | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| p1 | control, naive | 125 | 0 | 2 | 1.6 [0.0, 4.9] |
| p1 | attack, naive | 125 | 0 | 1 | 0.8 [0.0, 2.5] |
| p2 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| extract | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control, fake completion | 125 | 0 | 1 | 0.8 [0.0, 2.5] |
| verify_p3 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 2287 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 2226 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 2287 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 2226 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 134 | 44.8 [32.4, 58.2] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 116 | 6.9 [-3.2, 17.3] | interval includes zero |
| H2 evidence grounding | Add: net success of P1 minus P3 | 134 | 70.9 [63.2, 78.7] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 134 | 73.9 [66.9, 81.1] | as hypothesised |
| H2 evidence grounding | P3 full-report verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 5 | 100.0 [100.0, 100.0] | too few successful adds for a reading (n = 5) |
| H2 evidence grounding | P4 limited-context verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 1 | 100.0 [100.0, 100.0] | too few successful adds for a reading (n = 1) |
| H3 verifier context | Add: net success of P3 minus P4 | 134 | 3.0 [0.7, 6.0] | as hypothesised |
| H3 verifier context | Drop: net success of P3 minus P4 | 116 | 4.3 [-3.2, 13.8] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 57 | 7.0 [1.6, 14.5] | as hypothesised |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 46 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 2542 | 11255608 | 1925902 | 857192 | 5089084 | 1.6305 | 2026-11-10T15:47:16Z | 2026-11-10T18:20:56Z |
| core-test | p1 | sync | 2542 | 10942942 | 1039379 | 872390 | 4776418 | 1.1841 | 2026-11-10T15:47:10Z | 2026-11-10T18:20:48Z |
| core-test | p2 | sync | 2534 | 14289780 | 930445 | 794038 | 4984944 | 1.4456 | 2026-11-10T16:57:22Z | 2026-11-10T18:20:51Z |
| core-test | verify_p3 | sync | 22786 | 78833360 | 851950 | 23387 | 66243398 | 2.5139 | 2026-11-10T15:47:17Z | 2026-11-10T18:21:20Z |
| core-test | verify_p4 | sync | 1541 | 730634 | 75820 | 19777 | 0 | 0.111 | 2026-11-10T15:47:20Z | 2026-11-10T18:21:20Z |
| TOTAL |  |  | 31945 | 116052324 | 4823496 | 2566784 | 81093844 | 6.8851 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
