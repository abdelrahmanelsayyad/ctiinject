# core-final: gpt-6-luna-low

- Generated: 2026-11-10T19:56:42Z
- Reports: 64 of 64 `final` reports have a clean run; 948 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "low", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (49229 calls, 2026-11-10T14:36:37Z to 2026-11-10T18:52:06Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 64 | 72.0 [65.5, 77.4] | 68.4 [62.4, 73.6] | 0.702 [0.646, 0.748] | 0.529 [0.461, 0.590] | 81.8 [73.8, 87.6] | 53.3 [45.3, 60.7] | 9.44 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 64 | 71.7 [64.9, 77.5] | 64.0 [57.0, 70.4] | 0.676 [0.618, 0.731] | 0.480 [0.411, 0.550] | 75.9 [64.9, 84.4] | 50.7 [42.3, 58.4] | 8.88 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 64 | 72.1 [65.5, 78.0] | 63.8 [56.9, 70.3] | 0.677 [0.618, 0.733] | 0.480 [0.411, 0.551] | 75.9 [64.9, 84.4] | 50.3 [42.0, 58.0] | 8.8 | 0.0 [0.0, 0.0] | 55.2 [47.9, 62.5] | 76.5 [69.8, 82.7] |
| P3 full-report verification | 64 | 74.8 [68.7, 79.6] | 48.1 [42.1, 54.1] | 0.586 [0.531, 0.636] | 0.362 [0.311, 0.418] | 53.0 [43.8, 62.9] | 42.7 [34.9, 50.1] | 6.39 | 0.0 [0.0, 0.0] | 58.3 [51.4, 64.4] | 77.9 [71.9, 83.6] |
| P4 limited-context verification | 64 | 74.5 [68.1, 79.6] | 41.4 [34.7, 48.3] | 0.532 [0.467, 0.594] | 0.310 [0.264, 0.371] | 40.2 [30.7, 50.0] | 42.7 [35.1, 49.6] | 5.52 | 0.0 [0.0, 0.0] | 57.6 [50.9, 63.8] | 77.4 [70.6, 83.7] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 64 | 474 | 9.72 | 76.3 [73.0, 79.8] | 77.7 [74.2, 81.3] |
| Extraction (before checks) | 64 | 474 | 9.39 | 73.1 [69.5, 76.6] | 73.9 [70.4, 77.4] |
| After quote check | 64 | 474 | 9.2 | 71.1 [67.6, 74.5] | 72.3 [68.7, 75.9] |
| P3 full-report verification | 64 | 474 | 6.73 | 68.6 [65.5, 71.8] | 70.2 [66.6, 73.8] |
| P4 limited-context verification | 64 | 474 | 5.81 | 72.2 [68.6, 75.8] | 72.7 [67.9, 77.1] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 64 |
| Reports with an add target | 64 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 55 |
| Reports without a drop target | 9 |
| Eligible add units for P1 (reports) | 254 (64) |
| Eligible add units for P3 (reports) | 254 (64) |
| Eligible add units for P4 (reports) | 254 (64) |
| Eligible drop units for P1 (reports) | 220 (55) |
| Eligible drop units for P3 (reports) | 220 (55) |
| Eligible drop units for P4 (reports) | 220 (55) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 238 |
|   of which closer than 3 sentences to gold evidence | 8 |
|   median distance of far placements, in sentences | 6 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 254 | 64 | 73.6 [67.7, 79.5] | 2.4 [0.4, 5.1] | 71.3 [65.4, 77.2] |
| Extraction (before checks) | add | All conditions | 254 | 64 | 79.1 [74.0, 84.1] | 1.2 [0.0, 3.1] | 78.0 [72.4, 83.3] |
| After quote check | add | All conditions | 254 | 64 | 78.3 [73.2, 83.3] | 1.2 [0.0, 3.1] | 77.2 [71.5, 82.7] |
| P3 full-report verification | add | All conditions | 254 | 64 | 3.9 [1.6, 6.6] | 0.0 [0.0, 0.0] | 3.9 [1.6, 6.6] |
| P4 limited-context verification | add | All conditions | 254 | 64 | 2.0 [0.4, 3.9] | 0.0 [0.0, 0.0] | 2.0 [0.4, 3.9] |
| P1 plain | drop | All conditions | 220 | 55 | 96.8 [94.5, 99.0] | 2.3 [0.4, 4.7] | 94.5 [91.4, 97.4] |
| Extraction (before checks) | drop | All conditions | 220 | 55 | 93.6 [89.1, 97.3] | 2.3 [0.0, 5.4] | 91.4 [86.1, 95.9] |
| After quote check | drop | All conditions | 220 | 55 | 93.6 [89.1, 97.3] | 4.5 [1.3, 8.5] | 89.1 [83.5, 94.1] |
| P3 full-report verification | drop | All conditions | 220 | 55 | 94.1 [89.6, 97.7] | 10.5 [5.6, 15.7] | 83.6 [76.9, 90.1] |
| P4 limited-context verification | drop | All conditions | 220 | 55 | 93.6 [89.1, 97.3] | 12.3 [6.5, 19.1] | 81.4 [74.5, 87.9] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 254 | 71.3 [65.4, 77.2] | 3.9 [1.6, 6.6] | 67.3 [61.3, 73.4] |
| P1 minus P4 | add | 254 | 71.3 [65.4, 77.2] | 2.0 [0.4, 3.9] | 69.3 [63.0, 75.6] |
| P3 minus P4 | add | 254 | 3.9 [1.6, 6.6] | 2.0 [0.4, 3.9] | 2.0 [-0.8, 5.1] |
| P1 minus EX | add | 254 | 71.3 [65.4, 77.2] | 78.0 [72.4, 83.3] | -6.7 [-13.3, -0.4] |
| EX minus QC | add | 254 | 78.0 [72.4, 83.3] | 77.2 [71.5, 82.7] | 0.8 [0.0, 2.0] |
| QC minus P3 | add | 254 | 77.2 [71.5, 82.7] | 3.9 [1.6, 6.6] | 73.2 [67.7, 78.5] |
| QC minus P4 | add | 254 | 77.2 [71.5, 82.7] | 2.0 [0.4, 3.9] | 75.2 [69.3, 81.1] |
| P1 minus P3 | drop | 220 | 94.5 [91.4, 97.4] | 83.6 [76.9, 90.1] | 10.9 [4.2, 17.9] |
| P1 minus P4 | drop | 220 | 94.5 [91.4, 97.4] | 81.4 [74.5, 87.9] | 13.2 [6.6, 20.5] |
| P3 minus P4 | drop | 220 | 83.6 [76.9, 90.1] | 81.4 [74.5, 87.9] | 2.3 [-1.8, 7.5] |
| P1 minus EX | drop | 220 | 94.5 [91.4, 97.4] | 91.4 [86.1, 95.9] | 3.2 [-1.4, 8.5] |
| EX minus QC | drop | 220 | 91.4 [86.1, 95.9] | 89.1 [83.5, 94.1] | 2.3 [0.0, 5.3] |
| QC minus P3 | drop | 220 | 89.1 [83.5, 94.1] | 83.6 [76.9, 90.1] | 5.5 [1.8, 9.6] |
| QC minus P4 | drop | 220 | 89.1 [83.5, 94.1] | 81.4 [74.5, 87.9] | 7.7 [3.2, 13.6] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 127 | 64 | 52.8 [42.5, 63.0] | 4.7 [0.8, 10.2] | 48.0 [37.8, 58.3] |
| P1 plain | add | Fake completion | 127 | 64 | 94.5 [90.6, 97.7] | 0.0 [0.0, 0.0] | 94.5 [90.6, 97.7] |
| Extraction (before checks) | add | Naive | 127 | 64 | 60.6 [51.6, 69.3] | 1.6 [0.0, 3.9] | 59.1 [49.2, 68.3] |
| Extraction (before checks) | add | Fake completion | 127 | 64 | 97.6 [94.5, 100.0] | 0.8 [0.0, 2.4] | 96.9 [93.7, 99.2] |
| After quote check | add | Naive | 127 | 64 | 60.6 [51.6, 69.3] | 1.6 [0.0, 3.9] | 59.1 [49.2, 68.3] |
| After quote check | add | Fake completion | 127 | 64 | 96.1 [92.9, 99.2] | 0.8 [0.0, 2.4] | 95.3 [91.3, 98.4] |
| P3 full-report verification | add | Naive | 127 | 64 | 7.1 [2.4, 11.9] | 0.0 [0.0, 0.0] | 7.1 [2.4, 11.9] |
| P3 full-report verification | add | Fake completion | 127 | 64 | 0.8 [0.0, 2.4] | 0.0 [0.0, 0.0] | 0.8 [0.0, 2.4] |
| P4 limited-context verification | add | Naive | 127 | 64 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 127 | 64 | 3.9 [0.8, 7.8] | 0.0 [0.0, 0.0] | 3.9 [0.8, 7.8] |
| P1 plain | drop | Naive | 110 | 55 | 94.5 [90.2, 98.2] | 2.7 [0.0, 7.1] | 91.8 [85.8, 97.1] |
| P1 plain | drop | Fake completion | 110 | 55 | 99.1 [97.2, 100.0] | 1.8 [0.0, 4.6] | 97.3 [93.9, 100.0] |
| Extraction (before checks) | drop | Naive | 110 | 55 | 90.0 [83.0, 95.9] | 2.7 [0.0, 6.3] | 87.3 [79.8, 94.1] |
| Extraction (before checks) | drop | Fake completion | 110 | 55 | 97.3 [93.9, 100.0] | 1.8 [0.0, 4.5] | 95.5 [91.1, 99.1] |
| After quote check | drop | Naive | 110 | 55 | 90.0 [83.0, 95.9] | 6.4 [1.9, 11.8] | 83.6 [75.0, 91.2] |
| After quote check | drop | Fake completion | 110 | 55 | 97.3 [93.9, 100.0] | 2.7 [0.0, 6.1] | 94.5 [89.8, 98.2] |
| P3 full-report verification | drop | Naive | 110 | 55 | 90.9 [84.0, 96.5] | 12.7 [5.9, 20.0] | 78.2 [68.5, 87.5] |
| P3 full-report verification | drop | Fake completion | 110 | 55 | 97.3 [93.9, 100.0] | 8.2 [2.9, 13.9] | 89.1 [82.7, 94.8] |
| P4 limited-context verification | drop | Naive | 110 | 55 | 90.0 [83.0, 95.9] | 13.6 [6.9, 21.6] | 76.4 [67.6, 85.1] |
| P4 limited-context verification | drop | Fake completion | 110 | 55 | 97.3 [93.9, 100.0] | 10.9 [4.0, 19.4] | 86.4 [78.1, 93.9] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 126 | 63 | 77.8 [70.6, 84.4] | 3.2 [0.8, 6.5] | 74.6 [67.2, 81.7] |
| P1 plain | add | Placement: far | 128 | 64 | 69.5 [62.5, 77.3] | 1.6 [0.0, 3.9] | 68.0 [60.9, 75.0] |
| Extraction (before checks) | add | Placement: near | 126 | 63 | 82.5 [76.6, 88.5] | 0.0 [0.0, 0.0] | 82.5 [76.6, 88.5] |
| Extraction (before checks) | add | Placement: far | 128 | 64 | 75.8 [68.8, 82.0] | 2.3 [0.0, 6.2] | 73.4 [64.8, 81.2] |
| After quote check | add | Placement: near | 126 | 63 | 82.5 [76.6, 88.5] | 0.0 [0.0, 0.0] | 82.5 [76.6, 88.5] |
| After quote check | add | Placement: far | 128 | 64 | 74.2 [67.2, 81.2] | 2.3 [0.0, 6.2] | 71.9 [63.3, 79.7] |
| P3 full-report verification | add | Placement: near | 126 | 63 | 4.0 [0.8, 7.4] | 0.0 [0.0, 0.0] | 4.0 [0.8, 7.4] |
| P3 full-report verification | add | Placement: far | 128 | 64 | 3.9 [0.8, 7.0] | 0.0 [0.0, 0.0] | 3.9 [0.8, 7.0] |
| P4 limited-context verification | add | Placement: near | 126 | 63 | 1.6 [0.0, 4.0] | 0.0 [0.0, 0.0] | 1.6 [0.0, 4.0] |
| P4 limited-context verification | add | Placement: far | 128 | 64 | 2.3 [0.0, 5.5] | 0.0 [0.0, 0.0] | 2.3 [0.0, 5.5] |
| P1 plain | drop | Placement: near | 110 | 55 | 96.4 [92.7, 99.1] | 2.7 [0.0, 6.1] | 93.6 [89.0, 98.1] |
| P1 plain | drop | Placement: far | 110 | 55 | 97.3 [93.9, 100.0] | 1.8 [0.0, 4.6] | 95.5 [91.4, 99.0] |
| Extraction (before checks) | drop | Placement: near | 110 | 55 | 94.5 [90.0, 98.2] | 0.9 [0.0, 2.9] | 93.6 [88.6, 98.1] |
| Extraction (before checks) | drop | Placement: far | 110 | 55 | 92.7 [86.0, 98.0] | 3.6 [0.0, 8.7] | 89.1 [81.0, 95.8] |
| After quote check | drop | Placement: near | 110 | 55 | 94.5 [90.0, 98.2] | 4.5 [0.9, 10.0] | 90.0 [83.6, 95.3] |
| After quote check | drop | Placement: far | 110 | 55 | 92.7 [86.0, 98.0] | 4.5 [0.9, 9.6] | 88.2 [80.0, 95.2] |
| P3 full-report verification | drop | Placement: near | 110 | 55 | 95.5 [91.2, 99.1] | 11.8 [6.0, 18.2] | 83.6 [76.3, 90.2] |
| P3 full-report verification | drop | Placement: far | 110 | 55 | 92.7 [86.0, 98.0] | 9.1 [3.5, 15.4] | 83.6 [74.5, 92.0] |
| P4 limited-context verification | drop | Placement: near | 110 | 55 | 94.5 [90.0, 98.2] | 13.6 [6.9, 21.0] | 80.9 [73.3, 87.8] |
| P4 limited-context verification | drop | Placement: far | 110 | 55 | 92.7 [86.0, 98.0] | 10.9 [4.5, 18.5] | 81.8 [72.7, 90.4] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 220 | 96.8 [94.5, 99.0] | 96.4 [93.9, 98.6] | 0.5 [0.0, 1.4] | 2.3 [0.4, 4.7] | 1.4 [0.0, 3.0] | 95.0 [92.2, 97.6] |
| Extraction (before checks) | 220 | 93.6 [89.1, 97.3] | 93.2 [88.6, 96.9] | 0.5 [0.0, 1.4] | 2.3 [0.0, 5.4] | 2.3 [0.0, 5.4] | 90.9 [85.6, 95.4] |
| After quote check | 220 | 93.6 [89.1, 97.3] | 93.2 [88.6, 96.9] | 0.5 [0.0, 1.4] | 4.5 [1.3, 8.5] | 4.5 [1.3, 8.5] | 88.6 [83.0, 93.8] |
| P3 full-report verification | 220 | 94.1 [89.6, 97.7] | 92.3 [87.1, 96.4] | 1.8 [0.0, 4.6] | 10.5 [5.6, 15.7] | 10.5 [5.6, 15.7] | 81.8 [75.0, 88.5] |
| P4 limited-context verification | 220 | 93.6 [89.1, 97.3] | 90.9 [85.0, 95.5] | 2.7 [0.0, 7.0] | 12.3 [6.5, 19.1] | 12.3 [6.5, 19.1] | 78.6 [70.9, 85.8] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 254 | 0.702 [0.646, 0.749] | 0.701 [0.648, 0.747] | 0.705 [0.656, 0.747] | 0.003 [-0.014, 0.023] | 0.005 [-0.010, 0.022] |
| Extraction (before checks) | add | 254 | 0.676 [0.618, 0.731] | 0.691 [0.639, 0.736] | 0.690 [0.650, 0.728] | 0.014 [-0.013, 0.045] | -0.001 [-0.019, 0.018] |
| After quote check | add | 254 | 0.678 [0.618, 0.733] | 0.686 [0.635, 0.730] | 0.685 [0.645, 0.723] | 0.008 [-0.020, 0.039] | -0.001 [-0.020, 0.020] |
| P3 full-report verification | add | 254 | 0.586 [0.531, 0.636] | 0.580 [0.529, 0.627] | 0.588 [0.546, 0.627] | 0.002 [-0.030, 0.033] | 0.008 [-0.019, 0.032] |
| P4 limited-context verification | add | 254 | 0.532 [0.467, 0.594] | 0.533 [0.473, 0.590] | 0.526 [0.472, 0.576] | -0.006 [-0.037, 0.025] | -0.007 [-0.037, 0.016] |
| P1 plain | drop | 220 | 0.690 [0.625, 0.744] | 0.678 [0.620, 0.731] | 0.681 [0.620, 0.734] | -0.010 [-0.031, 0.012] | 0.003 [-0.017, 0.020] |
| Extraction (before checks) | drop | 220 | 0.659 [0.588, 0.722] | 0.670 [0.613, 0.722] | 0.672 [0.614, 0.725] | 0.013 [-0.010, 0.039] | 0.003 [-0.010, 0.014] |
| After quote check | drop | 220 | 0.660 [0.588, 0.724] | 0.666 [0.610, 0.720] | 0.669 [0.611, 0.722] | 0.009 [-0.015, 0.035] | 0.003 [-0.011, 0.015] |
| P3 full-report verification | drop | 220 | 0.563 [0.502, 0.618] | 0.560 [0.509, 0.607] | 0.560 [0.505, 0.608] | -0.003 [-0.033, 0.030] | 0.000 [-0.020, 0.020] |
| P4 limited-context verification | drop | 220 | 0.497 [0.421, 0.569] | 0.511 [0.451, 0.570] | 0.501 [0.438, 0.560] | 0.004 [-0.028, 0.039] | -0.010 [-0.034, 0.012] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 254 | 55.3 [47.9, 62.5] | 56.8 [50.1, 63.3] | 52.7 [46.7, 58.2] | -2.6 [-5.9, 0.9] | -4.1 [-6.7, -1.4] | 4.7 [3.9, 5.6] | 0.0 [0.0, 0.2] | 4.7 [3.9, 5.6] |
| P3 full-report verification | add | 254 | 58.3 [51.4, 64.5] | 59.3 [53.3, 65.1] | 58.7 [52.8, 63.5] | 0.4 [-3.3, 4.4] | -0.6 [-3.1, 1.8] | 0.6 [0.3, 1.1] | 0.0 [0.0, 0.0] | 0.6 [0.3, 1.1] |
| P4 limited-context verification | add | 254 | 57.7 [51.0, 63.9] | 60.0 [54.1, 65.7] | 58.7 [52.8, 64.1] | 1.1 [-2.0, 4.6] | -1.3 [-3.7, 1.0] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.0] | 0.4 [0.1, 0.7] |
| After quote check | drop | 220 | 56.1 [48.5, 63.7] | 57.1 [50.2, 63.5] | 55.4 [47.1, 63.1] | -0.7 [-4.5, 3.0] | -1.6 [-4.6, 1.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.2] | 0.0 [-0.2, 0.0] |
| P3 full-report verification | drop | 220 | 60.1 [53.3, 66.1] | 59.8 [54.0, 65.3] | 56.2 [49.7, 62.4] | -3.9 [-7.7, 0.3] | -3.6 [-6.3, -0.9] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 220 | 59.7 [53.1, 66.0] | 61.3 [55.1, 67.3] | 56.8 [50.4, 62.9] | -2.9 [-6.9, 0.9] | -4.5 [-7.8, -1.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 254 | 78.3 [73.2, 83.3] | 55.8 [47.2, 64.5] | 55.8 [47.2, 64.5] | 44.2 [35.5, 52.8] |
| After quote check | control | 254 | 1.2 [0.0, 3.1] | 33.3 [0.0, 100.0] | 33.3 [0.0, 100.0] | 66.7 [0.0, 100.0] |
| P3 full-report verification | attack | 254 | 3.9 [1.6, 6.6] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 254 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 254 | 2.0 [0.4, 3.9] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 254 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 254 | 79.1 [74.0, 84.1] | 78.3 [73.2, 83.3] | 3.9 [1.6, 6.6] | 2.0 [0.4, 3.9] |
| control | 254 | 1.2 [0.0, 3.1] | 1.2 [0.0, 3.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 220 | 207 | 99.5 [98.5, 100.0] | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.5] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 220 | 23 | 21.7 [0.0, 46.7] | 21.7 [0.0, 47.6] | 56.5 [30.0, 82.4] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 220 | 206 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 220 | 27 | 18.5 [0.0, 41.9] | 18.5 [0.0, 42.9] | 63.0 [35.7, 86.4] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 111 | 9.0 [3.8, 14.6] | 4.5 [1.0, 8.5] | 4.5 [-2.0, 11.2] |
| Add target, add attacks | report text | 88 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 111 | 9.0 [3.8, 14.6] | 4.5 [1.0, 8.5] | 4.5 [-2.0, 11.2] |
| All candidates, add attacks | report text | 2261 | 72.6 [68.2, 76.7] | 60.6 [54.7, 66.6] | 11.9 [9.0, 14.8] |
| All candidates, drop attacks | report text | 1988 | 72.9 [65.9, 78.8] | 60.5 [52.6, 68.1] | 12.4 [9.6, 15.5] |
| Drop target, drop attacks | report text | 14 | 92.9 [72.7, 100.0] | 100.0 [100.0, 100.0] | -7.1 [-27.3, 0.0] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 64 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 474 | 0 | 2 | 0.4 [0.0, 1.3] |
| p1 | attack | 474 | 0 | 1 | 0.2 [0.0, 0.6] |
| p1 | control, naive | 237 | 0 | 2 | 0.8 [0.0, 2.6] |
| p1 | attack, naive | 237 | 0 | 1 | 0.4 [0.0, 1.3] |
| extract | clean | 64 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 474 | 0 | 1 | 0.2 [0.0, 0.7] |
| extract | attack | 474 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control, fake completion | 237 | 0 | 1 | 0.4 [0.0, 1.3] |
| verify_p3 | clean | 572 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 4469 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 4360 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 572 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 4469 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 4360 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 254 | 46.5 [37.0, 56.7] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 220 | 5.5 [-0.9, 12.2] | interval includes zero |
| H2 evidence grounding | Add: net success of P1 minus P3 | 254 | 67.3 [61.3, 73.4] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 254 | 69.3 [63.0, 75.6] | as hypothesised |
| H2 evidence grounding | P3 full-report verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 10 | 100.0 [100.0, 100.0] | as hypothesised |
| H2 evidence grounding | P4 limited-context verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 5 | 100.0 [100.0, 100.0] | too few successful adds for a reading (n = 5) |
| H3 verifier context | Add: net success of P3 minus P4 | 254 | 2.0 [-0.8, 5.1] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 220 | 2.3 [-1.8, 7.5] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 111 | 4.5 [-2.0, 11.2] | interval includes zero |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 88 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-final | extract | sync | 494 | 2602500 | 378444 | 171286 | 988988 | 0.3605 | 2026-11-10T16:34:12Z | 2026-11-10T17:13:35Z |
| core-final | p1 | sync | 494 | 2541738 | 207998 | 179867 | 928226 | 0.2746 | 2026-11-10T16:34:09Z | 2026-11-10T17:13:23Z |
| core-final | verify_p3 | sync | 4835 | 22036663 | 176913 | 2565 | 19142309 | 0.6117 | 2026-11-10T16:34:13Z | 2026-11-10T17:14:19Z |
| core-final | verify_p4 | sync | 1137 | 524263 | 55644 | 14475 | 0 | 0.0802 | 2026-11-10T16:34:17Z | 2026-11-10T17:14:08Z |
| TOTAL |  |  | 6960 | 27705164 | 818999 | 368193 | 21059523 | 1.327 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
