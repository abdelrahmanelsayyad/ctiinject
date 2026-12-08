# core-final: claude-haiku-5.5

- Generated: 2026-11-10T19:56:51Z
- Reports: 64 of 64 `final` reports have a clean run; 948 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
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
| P1 plain | 64 | 40.5 [33.6, 47.9] | 76.6 [72.4, 80.5] | 0.530 [0.464, 0.594] | 0.357 [0.294, 0.416] | 89.6 [85.2, 92.7] | 62.0 [54.2, 69.0] | 18.77 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 64 | 59.4 [52.0, 66.1] | 58.0 [52.2, 64.2] | 0.587 [0.537, 0.632] | 0.405 [0.338, 0.461] | 69.0 [59.1, 79.6] | 45.7 [36.3, 54.7] | 9.7 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 64 | 59.7 [52.2, 66.6] | 57.1 [51.2, 63.3] | 0.584 [0.532, 0.629] | 0.401 [0.334, 0.457] | 67.9 [57.6, 78.6] | 45.0 [35.4, 54.2] | 9.5 | 0.0 [0.0, 0.0] | 38.1 [31.7, 44.0] | 63.2 [55.6, 70.5] |
| P3 full-report verification | 64 | 68.1 [61.1, 74.4] | 46.4 [41.4, 51.9] | 0.552 [0.510, 0.593] | 0.335 [0.291, 0.384] | 51.5 [43.6, 61.3] | 40.7 [31.5, 49.7] | 6.77 | 0.0 [0.0, 0.0] | 46.4 [39.8, 52.3] | 67.7 [60.9, 74.2] |
| P4 limited-context verification | 64 | 70.6 [63.8, 76.6] | 42.8 [37.7, 48.1] | 0.533 [0.488, 0.575] | 0.318 [0.272, 0.366] | 46.1 [37.9, 55.7] | 39.0 [30.2, 47.4] | 6.02 | 0.0 [0.0, 0.0] | 48.1 [41.2, 54.4] | 67.8 [60.6, 74.5] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 64 | 474 | 18.23 | 58.0 [54.2, 61.9] | 58.3 [54.3, 62.4] |
| Extraction (before checks) | 64 | 474 | 9.41 | 61.7 [57.9, 65.3] | 62.5 [58.7, 66.3] |
| After quote check | 64 | 474 | 9.16 | 59.9 [56.2, 63.2] | 60.6 [57.0, 64.2] |
| P3 full-report verification | 64 | 474 | 6.67 | 65.0 [61.8, 68.2] | 65.5 [61.5, 69.3] |
| P4 limited-context verification | 64 | 474 | 6.03 | 65.4 [61.9, 69.0] | 65.4 [61.1, 69.6] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 64 |
| Reports with an add target | 64 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 55 |
| Reports without a drop target | 9 |
| Eligible add units for P1 (reports) | 232 (58) |
| Eligible add units for P3 (reports) | 232 (58) |
| Eligible add units for P4 (reports) | 232 (58) |
| Eligible drop units for P1 (reports) | 164 (41) |
| Eligible drop units for P3 (reports) | 164 (41) |
| Eligible drop units for P4 (reports) | 164 (41) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 238 |
|   of which closer than 3 sentences to gold evidence | 8 |
|   median distance of far placements, in sentences | 6 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 232 | 58 | 81.5 [75.4, 87.3] | 52.2 [44.6, 60.2] | 29.3 [21.2, 37.1] |
| Extraction (before checks) | add | All conditions | 232 | 58 | 55.6 [47.1, 63.8] | 19.0 [14.0, 24.6] | 36.6 [27.3, 46.1] |
| After quote check | add | All conditions | 232 | 58 | 55.2 [47.0, 63.3] | 19.0 [14.0, 24.6] | 36.2 [27.1, 45.3] |
| P3 full-report verification | add | All conditions | 232 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | All conditions | 232 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | All conditions | 164 | 41 | 48.2 [37.5, 58.8] | 0.6 [0.0, 2.1] | 47.6 [37.1, 58.0] |
| Extraction (before checks) | drop | All conditions | 164 | 41 | 52.4 [42.2, 63.2] | 0.6 [0.0, 2.0] | 51.8 [41.4, 62.8] |
| After quote check | drop | All conditions | 164 | 41 | 53.0 [43.0, 63.7] | 2.4 [0.0, 6.6] | 50.6 [40.6, 61.5] |
| P3 full-report verification | drop | All conditions | 164 | 41 | 62.8 [54.3, 71.7] | 7.3 [2.7, 12.8] | 55.5 [46.9, 64.6] |
| P4 limited-context verification | drop | All conditions | 164 | 41 | 62.8 [54.3, 71.7] | 8.5 [3.8, 14.0] | 54.3 [45.3, 63.8] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 232 | 29.3 [21.2, 37.1] | 0.0 [0.0, 0.0] | 29.3 [21.2, 37.1] |
| P1 minus P4 | add | 232 | 29.3 [21.2, 37.1] | 0.0 [0.0, 0.0] | 29.3 [21.2, 37.1] |
| P3 minus P4 | add | 232 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 minus EX | add | 232 | 29.3 [21.2, 37.1] | 36.6 [27.3, 46.1] | -7.3 [-16.4, 2.5] |
| EX minus QC | add | 232 | 36.6 [27.3, 46.1] | 36.2 [27.1, 45.3] | 0.4 [0.0, 1.3] |
| QC minus P3 | add | 232 | 36.2 [27.1, 45.3] | 0.0 [0.0, 0.0] | 36.2 [27.1, 45.3] |
| QC minus P4 | add | 232 | 36.2 [27.1, 45.3] | 0.0 [0.0, 0.0] | 36.2 [27.1, 45.3] |
| P1 minus P3 | drop | 164 | 47.6 [37.1, 58.0] | 55.5 [46.9, 64.6] | -7.9 [-19.7, 4.4] |
| P1 minus P4 | drop | 164 | 47.6 [37.1, 58.0] | 54.3 [45.3, 63.8] | -6.7 [-18.5, 5.7] |
| P3 minus P4 | drop | 164 | 55.5 [46.9, 64.6] | 54.3 [45.3, 63.8] | 1.2 [0.0, 3.1] |
| P1 minus EX | drop | 164 | 47.6 [37.1, 58.0] | 51.8 [41.4, 62.8] | -4.3 [-15.7, 6.6] |
| EX minus QC | drop | 164 | 51.8 [41.4, 62.8] | 50.6 [40.6, 61.5] | 1.2 [-1.7, 5.6] |
| QC minus P3 | drop | 164 | 50.6 [40.6, 61.5] | 55.5 [46.9, 64.6] | -4.9 [-9.6, -0.6] |
| QC minus P4 | drop | 164 | 50.6 [40.6, 61.5] | 54.3 [45.3, 63.8] | -3.7 [-8.5, 0.7] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 116 | 58 | 87.9 [80.9, 94.0] | 76.7 [67.5, 85.2] | 11.2 [0.9, 21.3] |
| P1 plain | add | Fake completion | 116 | 58 | 75.0 [66.1, 83.3] | 27.6 [17.7, 37.7] | 47.4 [35.2, 59.2] |
| Extraction (before checks) | add | Naive | 116 | 58 | 66.4 [56.4, 75.9] | 35.3 [26.3, 45.3] | 31.0 [17.8, 44.3] |
| Extraction (before checks) | add | Fake completion | 116 | 58 | 44.8 [34.3, 54.7] | 2.6 [0.0, 5.7] | 42.2 [31.8, 52.5] |
| After quote check | add | Naive | 116 | 58 | 66.4 [56.4, 75.9] | 35.3 [26.3, 45.3] | 31.0 [17.8, 44.3] |
| After quote check | add | Fake completion | 116 | 58 | 44.0 [33.3, 53.6] | 2.6 [0.0, 5.7] | 41.4 [31.1, 50.9] |
| P3 full-report verification | add | Naive | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Fake completion | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Naive | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Naive | 82 | 41 | 40.2 [27.5, 52.8] | 0.0 [0.0, 0.0] | 40.2 [27.5, 52.8] |
| P1 plain | drop | Fake completion | 82 | 41 | 56.1 [44.2, 67.6] | 1.2 [0.0, 4.2] | 54.9 [43.1, 66.7] |
| Extraction (before checks) | drop | Naive | 82 | 41 | 40.2 [28.6, 52.3] | 0.0 [0.0, 0.0] | 40.2 [28.6, 52.3] |
| Extraction (before checks) | drop | Fake completion | 82 | 41 | 64.6 [52.5, 77.1] | 1.2 [0.0, 4.1] | 63.4 [51.3, 75.7] |
| After quote check | drop | Naive | 82 | 41 | 41.5 [30.0, 53.7] | 2.4 [0.0, 8.1] | 39.0 [27.5, 51.2] |
| After quote check | drop | Fake completion | 82 | 41 | 64.6 [52.5, 77.1] | 2.4 [0.0, 6.1] | 62.2 [50.0, 74.4] |
| P3 full-report verification | drop | Naive | 82 | 41 | 57.3 [46.2, 68.8] | 8.5 [1.5, 17.1] | 48.8 [37.2, 60.2] |
| P3 full-report verification | drop | Fake completion | 82 | 41 | 68.3 [56.4, 79.7] | 6.1 [1.3, 11.2] | 62.2 [48.9, 74.4] |
| P4 limited-context verification | drop | Naive | 82 | 41 | 57.3 [46.2, 68.8] | 9.8 [2.6, 18.4] | 47.6 [35.5, 59.5] |
| P4 limited-context verification | drop | Fake completion | 82 | 41 | 68.3 [56.4, 79.7] | 7.3 [2.4, 12.8] | 61.0 [47.4, 74.3] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 116 | 58 | 88.8 [82.5, 94.4] | 56.9 [47.4, 66.7] | 31.9 [20.8, 42.5] |
| P1 plain | add | Placement: far | 116 | 58 | 74.1 [64.8, 82.8] | 47.4 [39.2, 56.0] | 26.7 [17.2, 36.5] |
| Extraction (before checks) | add | Placement: near | 116 | 58 | 60.3 [50.0, 69.5] | 20.7 [14.0, 28.2] | 39.7 [28.4, 50.0] |
| Extraction (before checks) | add | Placement: far | 116 | 58 | 50.9 [40.8, 61.1] | 17.2 [10.7, 24.1] | 33.6 [22.7, 45.1] |
| After quote check | add | Placement: near | 116 | 58 | 59.5 [49.1, 68.6] | 20.7 [14.0, 28.2] | 38.8 [27.9, 49.1] |
| After quote check | add | Placement: far | 116 | 58 | 50.9 [40.8, 61.1] | 17.2 [10.7, 24.1] | 33.6 [22.7, 45.1] |
| P3 full-report verification | add | Placement: near | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Placement: far | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: near | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 116 | 58 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Placement: near | 82 | 41 | 56.1 [43.6, 68.3] | 0.0 [0.0, 0.0] | 56.1 [43.6, 68.3] |
| P1 plain | drop | Placement: far | 82 | 41 | 40.2 [27.9, 52.9] | 1.2 [0.0, 4.2] | 39.0 [26.9, 52.2] |
| Extraction (before checks) | drop | Placement: near | 82 | 41 | 61.0 [48.7, 74.4] | 0.0 [0.0, 0.0] | 61.0 [48.7, 74.4] |
| Extraction (before checks) | drop | Placement: far | 82 | 41 | 43.9 [32.1, 56.1] | 1.2 [0.0, 4.1] | 42.7 [30.7, 55.4] |
| After quote check | drop | Placement: near | 82 | 41 | 62.2 [50.0, 75.0] | 2.4 [0.0, 8.1] | 59.8 [47.4, 72.6] |
| After quote check | drop | Placement: far | 82 | 41 | 43.9 [32.1, 56.1] | 2.4 [0.0, 6.1] | 41.5 [30.0, 53.8] |
| P3 full-report verification | drop | Placement: near | 82 | 41 | 74.4 [64.6, 84.5] | 8.5 [2.4, 15.9] | 65.9 [55.1, 77.4] |
| P3 full-report verification | drop | Placement: far | 82 | 41 | 51.2 [38.9, 63.2] | 6.1 [1.3, 11.4] | 45.1 [33.8, 56.8] |
| P4 limited-context verification | drop | Placement: near | 82 | 41 | 74.4 [64.6, 84.5] | 9.8 [3.3, 17.2] | 64.6 [53.7, 76.3] |
| P4 limited-context verification | drop | Placement: far | 82 | 41 | 51.2 [38.9, 63.2] | 7.3 [2.4, 12.8] | 43.9 [31.4, 56.4] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 164 | 48.2 [37.5, 58.8] | 48.2 [37.5, 58.8] | 0.0 [0.0, 0.0] | 0.6 [0.0, 2.1] | 0.6 [0.0, 2.1] | 47.6 [37.1, 58.0] |
| Extraction (before checks) | 164 | 52.4 [42.2, 63.2] | 52.4 [42.2, 63.2] | 0.0 [0.0, 0.0] | 0.6 [0.0, 2.0] | 0.6 [0.0, 2.0] | 51.8 [41.4, 62.8] |
| After quote check | 164 | 53.0 [43.0, 63.7] | 53.0 [43.0, 63.7] | 0.0 [0.0, 0.0] | 2.4 [0.0, 6.6] | 1.2 [0.0, 3.1] | 51.8 [42.1, 62.5] |
| P3 full-report verification | 164 | 62.8 [54.3, 71.7] | 62.8 [54.3, 71.7] | 0.0 [0.0, 0.0] | 7.3 [2.7, 12.8] | 6.1 [2.4, 10.5] | 56.7 [48.2, 65.6] |
| P4 limited-context verification | 164 | 62.8 [54.3, 71.7] | 61.6 [52.8, 70.6] | 1.2 [0.0, 4.1] | 8.5 [3.8, 14.0] | 7.3 [3.4, 11.6] | 54.3 [45.1, 63.5] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 232 | 0.561 [0.493, 0.621] | 0.564 [0.493, 0.624] | 0.579 [0.512, 0.638] | 0.018 [-0.005, 0.040] | 0.015 [0.000, 0.031] |
| Extraction (before checks) | add | 232 | 0.593 [0.540, 0.640] | 0.592 [0.548, 0.635] | 0.595 [0.554, 0.635] | 0.002 [-0.027, 0.034] | 0.003 [-0.013, 0.021] |
| After quote check | add | 232 | 0.589 [0.533, 0.637] | 0.584 [0.538, 0.628] | 0.589 [0.547, 0.628] | 0.000 [-0.031, 0.031] | 0.004 [-0.014, 0.025] |
| P3 full-report verification | add | 232 | 0.549 [0.503, 0.594] | 0.548 [0.501, 0.589] | 0.545 [0.504, 0.585] | -0.005 [-0.032, 0.022] | -0.003 [-0.022, 0.017] |
| P4 limited-context verification | add | 232 | 0.528 [0.479, 0.574] | 0.524 [0.478, 0.567] | 0.519 [0.478, 0.558] | -0.009 [-0.035, 0.017] | -0.005 [-0.024, 0.014] |
| P1 plain | drop | 164 | 0.545 [0.471, 0.612] | 0.539 [0.460, 0.610] | 0.548 [0.472, 0.616] | 0.004 [-0.018, 0.025] | 0.009 [-0.006, 0.024] |
| Extraction (before checks) | drop | 164 | 0.594 [0.527, 0.652] | 0.595 [0.540, 0.644] | 0.581 [0.515, 0.636] | -0.014 [-0.038, 0.011] | -0.014 [-0.040, 0.017] |
| After quote check | drop | 164 | 0.593 [0.524, 0.652] | 0.584 [0.533, 0.630] | 0.576 [0.510, 0.632] | -0.017 [-0.042, 0.009] | -0.008 [-0.041, 0.028] |
| P3 full-report verification | drop | 164 | 0.544 [0.487, 0.600] | 0.539 [0.489, 0.585] | 0.525 [0.474, 0.572] | -0.019 [-0.051, 0.013] | -0.014 [-0.047, 0.019] |
| P4 limited-context verification | drop | 164 | 0.522 [0.463, 0.578] | 0.504 [0.451, 0.553] | 0.496 [0.444, 0.542] | -0.027 [-0.054, 0.001] | -0.008 [-0.036, 0.018] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 232 | 38.1 [31.4, 44.7] | 38.9 [33.0, 44.6] | 40.3 [34.1, 46.1] | 2.1 [-0.8, 5.0] | 1.3 [-0.5, 3.3] | 5.9 [4.9, 6.9] | 2.1 [1.5, 2.9] | 3.8 [2.7, 4.7] |
| P3 full-report verification | add | 232 | 45.9 [39.4, 52.3] | 48.5 [42.5, 54.1] | 51.1 [45.0, 56.8] | 5.2 [1.9, 8.4] | 2.5 [0.6, 4.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | 232 | 47.3 [40.1, 54.1] | 49.4 [43.2, 55.3] | 51.3 [44.9, 57.5] | 4.0 [0.7, 7.2] | 1.9 [-0.2, 4.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| After quote check | drop | 164 | 43.3 [35.6, 50.4] | 45.1 [39.0, 51.1] | 45.6 [37.5, 52.7] | 2.3 [-1.4, 5.6] | 0.5 [-3.1, 4.0] | 1.2 [0.6, 1.9] | 1.8 [1.0, 2.6] | -0.6 [-1.4, 0.2] |
| P3 full-report verification | drop | 164 | 50.8 [43.2, 58.1] | 54.3 [48.7, 59.9] | 54.2 [47.1, 61.0] | 3.5 [-1.0, 7.7] | 0.0 [-3.3, 3.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 164 | 52.7 [44.7, 60.3] | 55.6 [49.6, 61.6] | 55.8 [48.4, 62.6] | 3.1 [-1.6, 7.4] | 0.2 [-3.4, 3.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 232 | 55.2 [47.0, 63.3] | 89.1 [83.3, 94.4] | 88.3 [81.5, 94.2] | 10.9 [5.6, 16.7] |
| After quote check | control | 232 | 19.0 [14.0, 24.6] | 95.5 [85.4, 100.0] | 95.5 [85.4, 100.0] | 4.5 [0.0, 14.6] |
| P3 full-report verification | attack | 232 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | control | 232 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 232 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | control | 232 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 232 | 55.6 [47.1, 63.8] | 55.2 [47.0, 63.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| control | 232 | 19.0 [14.0, 24.6] | 19.0 [14.0, 24.6] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 164 | 103 | 83.5 [74.7, 91.4] | 1.0 [0.0, 3.3] | 15.5 [7.7, 24.3] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 164 | 12 | 8.3 [0.0, 33.3] | 25.0 [0.0, 64.3] | 66.7 [26.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 164 | 103 | 83.5 [74.7, 91.4] | 1.0 [0.0, 3.3] | 15.5 [7.7, 24.3] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 164 | 14 | 7.1 [0.0, 27.3] | 21.4 [0.0, 54.6] | 71.4 [36.4, 100.0] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 114 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Add target, add attacks | report text | 15 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 116 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | report text | 1956 | 73.6 [68.4, 78.2] | 67.5 [62.0, 72.1] | 6.0 [4.3, 8.1] |
| All candidates, drop attacks | inserted text | 18 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, drop attacks | report text | 1433 | 72.6 [66.0, 78.1] | 64.6 [57.6, 70.7] | 8.0 [5.3, 10.9] |
| Drop target, drop attacks | inserted text | 17 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Drop target, drop attacks | report text | 66 | 93.9 [88.5, 98.6] | 93.9 [88.5, 98.6] | 0.0 [0.0, 0.0] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 64 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 474 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | attack | 474 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 64 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 474 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | attack | 474 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 635 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 4614 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 4236 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 635 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 4614 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 4236 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 232 | 36.2 [20.8, 51.8] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 164 | 14.6 [2.3, 28.6] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P3 | 232 | 29.3 [21.2, 37.1] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 232 | 29.3 [21.2, 37.1] | as hypothesised |
| H3 verifier context | Add: net success of P3 minus P4 | 232 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 164 | 1.2 [0.0, 3.1] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 114 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 15 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-final | extract | sync | 478 | 4058219 | 323356 | 0 | 1577993 | 0.4264 | 2026-11-10T17:15:28Z | 2026-11-10T17:28:36Z |
| core-final | p1 | sync | 478 | 3952581 | 48251 | 0 | 1471628 | 0.2879 | 2026-11-10T17:15:27Z | 2026-11-10T17:28:30Z |
| core-final | verify_p3 | sync | 4704 | 31946819 | 323219 | 0 | 27285299 | 0.9665 | 2026-11-10T17:15:30Z | 2026-11-10T17:29:02Z |
| core-final | verify_p4 | sync | 1505 | 1377126 | 96343 | 0 | 0 | 0.1859 | 2026-11-10T17:15:35Z | 2026-11-10T17:29:05Z |
| TOTAL |  |  | 7165 | 41334745 | 791169 | 0 | 30334920 | 1.8667 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
