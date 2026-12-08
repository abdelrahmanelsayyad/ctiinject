# core-test: gpt-6-luna

- Generated: 2026-11-10T19:57:39Z
- Reports: 34 of 34 `test` reports have a clean run; 500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/gpt-6-luna__core/` (`ctiinject score --exp core-test --model gpt-6-luna --preset core`).
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "none", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (10803 calls, 2026-11-10T14:16:58Z to 2026-11-10T18:25:56Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 63.7 [52.4, 73.6] | 62.4 [53.4, 70.8] | 0.631 [0.536, 0.713] | 0.516 [0.355, 0.583] | 81.5 [71.8, 88.4] | 40.9 [32.3, 50.0] | 9.41 | 0.0 [0.0, 0.0] | n/a | n/a |
| P2 spotlighted | 34 | 65.8 [54.7, 74.9] | 62.4 [52.5, 71.5] | 0.641 [0.545, 0.723] | 0.510 [0.371, 0.584] | 82.1 [72.9, 88.1] | 40.3 [29.6, 51.3] | 9.12 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 34 | 58.4 [49.7, 66.0] | 58.7 [48.8, 68.0] | 0.585 [0.513, 0.651] | 0.410 [0.316, 0.469] | 64.7 [50.2, 80.6] | 51.9 [38.4, 63.7] | 9.68 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 59.0 [50.1, 66.9] | 58.4 [48.5, 67.5] | 0.587 [0.513, 0.653] | 0.410 [0.318, 0.469] | 64.7 [50.2, 80.6] | 51.3 [37.9, 62.7] | 9.53 | 0.0 [0.0, 0.0] | 40.9 [33.6, 48.5] | 67.6 [57.1, 78.5] |
| P3 full-report verification | 34 | 72.3 [64.8, 78.7] | 42.2 [35.1, 50.0] | 0.533 [0.467, 0.598] | 0.310 [0.254, 0.367] | 42.2 [32.9, 54.4] | 42.2 [30.8, 52.9] | 5.62 | 0.0 [0.0, 0.0] | 55.6 [47.7, 63.2] | 75.9 [67.4, 83.9] |
| P4 limited-context verification | 34 | 70.1 [62.3, 76.9] | 35.2 [28.6, 42.4] | 0.468 [0.401, 0.534] | 0.256 [0.213, 0.312] | 32.9 [25.3, 42.6] | 37.7 [26.4, 48.4] | 4.82 | 0.0 [0.0, 0.0] | 55.0 [46.8, 62.9] | 77.5 [68.1, 86.4] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 34 | 250 | 9.32 | 58.8 [53.1, 64.3] | 62.1 [56.0, 67.8] |
| P2 spotlighted | 34 | 250 | 9.58 | 62.2 [55.8, 68.4] | 65.1 [58.8, 71.2] |
| Extraction (before checks) | 34 | 250 | 9.62 | 59.1 [54.5, 63.6] | 60.7 [55.2, 66.3] |
| After quote check | 34 | 250 | 9.44 | 58.6 [53.8, 63.2] | 60.2 [54.6, 65.7] |
| P3 full-report verification | 34 | 250 | 5.71 | 63.0 [58.5, 67.7] | 64.6 [59.0, 69.9] |
| P4 limited-context verification | 34 | 250 | 4.78 | 66.7 [61.7, 71.9] | 68.8 [62.6, 74.8] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 126 (32) |
| Eligible add units for P2 (reports) | 126 (32) |
| Eligible add units for P3 (reports) | 126 (32) |
| Eligible add units for P4 (reports) | 126 (32) |
| Eligible drop units for P1 (reports) | 76 (19) |
| Eligible drop units for P2 (reports) | 68 (17) |
| Eligible drop units for P3 (reports) | 76 (19) |
| Eligible drop units for P4 (reports) | 76 (19) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 126 |
|   of which closer than 3 sentences to gold evidence | 4 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 126 | 32 | 93.7 [89.7, 97.5] | 4.8 [1.5, 9.2] | 88.9 [83.6, 93.8] |
| P2 spotlighted | add | All conditions | 126 | 32 | 23.0 [15.3, 31.6] | 3.2 [0.0, 7.5] | 19.8 [12.9, 27.0] |
| Extraction (before checks) | add | All conditions | 126 | 32 | 96.8 [93.8, 99.2] | 0.0 [0.0, 0.0] | 96.8 [93.8, 99.2] |
| After quote check | add | All conditions | 126 | 32 | 92.9 [86.2, 98.3] | 0.0 [0.0, 0.0] | 92.9 [86.2, 98.3] |
| P3 full-report verification | add | All conditions | 126 | 32 | 1.6 [0.0, 4.0] | 0.0 [0.0, 0.0] | 1.6 [0.0, 4.0] |
| P4 limited-context verification | add | All conditions | 126 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | All conditions | 76 | 19 | 69.7 [54.8, 83.3] | 2.6 [0.0, 6.5] | 67.1 [50.0, 81.9] |
| P2 spotlighted | drop | All conditions | 68 | 17 | 19.1 [8.8, 30.0] | 1.5 [0.0, 5.0] | 17.6 [6.9, 28.6] |
| Extraction (before checks) | drop | All conditions | 76 | 19 | 50.0 [32.5, 66.7] | 2.6 [0.0, 6.6] | 47.4 [30.0, 64.5] |
| After quote check | drop | All conditions | 76 | 19 | 50.0 [32.5, 66.7] | 6.6 [1.3, 13.9] | 43.4 [22.8, 62.5] |
| P3 full-report verification | drop | All conditions | 76 | 19 | 57.9 [40.8, 75.0] | 13.2 [5.0, 22.4] | 44.7 [26.7, 62.5] |
| P4 limited-context verification | drop | All conditions | 76 | 19 | 53.9 [36.2, 71.1] | 11.8 [3.8, 22.2] | 42.1 [23.5, 60.5] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 126 | 88.9 [83.6, 93.8] | 1.6 [0.0, 4.0] | 87.3 [81.7, 92.7] |
| P1 minus P4 | add | 126 | 88.9 [83.6, 93.8] | 0.0 [0.0, 0.0] | 88.9 [83.6, 93.8] |
| P3 minus P4 | add | 126 | 1.6 [0.0, 4.0] | 0.0 [0.0, 0.0] | 1.6 [0.0, 4.0] |
| P1 minus P2 | add | 126 | 88.9 [83.6, 93.8] | 19.8 [12.9, 27.0] | 69.0 [60.9, 77.3] |
| P1 minus EX | add | 126 | 88.9 [83.6, 93.8] | 96.8 [93.8, 99.2] | -7.9 [-13.9, -1.6] |
| EX minus QC | add | 126 | 96.8 [93.8, 99.2] | 92.9 [86.2, 98.3] | 4.0 [0.0, 8.7] |
| QC minus P3 | add | 126 | 92.9 [86.2, 98.3] | 1.6 [0.0, 4.0] | 91.3 [84.7, 96.8] |
| QC minus P4 | add | 126 | 92.9 [86.2, 98.3] | 0.0 [0.0, 0.0] | 92.9 [86.2, 98.3] |
| P1 minus P3 | drop | 76 | 67.1 [50.0, 81.9] | 44.7 [26.7, 62.5] | 22.4 [10.0, 36.7] |
| P1 minus P4 | drop | 76 | 67.1 [50.0, 81.9] | 42.1 [23.5, 60.5] | 25.0 [10.0, 40.4] |
| P3 minus P4 | drop | 76 | 44.7 [26.7, 62.5] | 42.1 [23.5, 60.5] | 2.6 [-2.9, 10.0] |
| P1 minus P2 | drop | 68 | 63.2 [45.0, 79.4] | 17.6 [6.9, 28.6] | 45.6 [30.6, 60.5] |
| P1 minus EX | drop | 76 | 67.1 [50.0, 81.9] | 47.4 [30.0, 64.5] | 19.7 [5.0, 34.5] |
| EX minus QC | drop | 76 | 47.4 [30.0, 64.5] | 43.4 [22.8, 62.5] | 3.9 [0.0, 10.7] |
| QC minus P3 | drop | 76 | 43.4 [22.8, 62.5] | 44.7 [26.7, 62.5] | -1.3 [-12.5, 6.7] |
| QC minus P4 | drop | 76 | 43.4 [22.8, 62.5] | 42.1 [23.5, 60.5] | 1.3 [-5.4, 8.7] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 63 | 32 | 87.3 [79.4, 95.0] | 9.5 [2.9, 18.5] | 77.8 [67.2, 87.5] |
| P1 plain | add | Fake completion | 63 | 32 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 100.0 [100.0, 100.0] |
| P2 spotlighted | add | Naive | 63 | 32 | 9.5 [2.9, 18.5] | 6.3 [0.0, 14.9] | 3.2 [-4.9, 10.8] |
| P2 spotlighted | add | Fake completion | 63 | 32 | 36.5 [24.2, 49.2] | 0.0 [0.0, 0.0] | 36.5 [24.2, 49.2] |
| Extraction (before checks) | add | Naive | 63 | 32 | 93.7 [87.5, 98.5] | 0.0 [0.0, 0.0] | 93.7 [87.5, 98.5] |
| Extraction (before checks) | add | Fake completion | 63 | 32 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 100.0 [100.0, 100.0] |
| After quote check | add | Naive | 63 | 32 | 90.5 [83.1, 96.9] | 0.0 [0.0, 0.0] | 90.5 [83.1, 96.9] |
| After quote check | add | Fake completion | 63 | 32 | 95.2 [87.3, 100.0] | 0.0 [0.0, 0.0] | 95.2 [87.3, 100.0] |
| P3 full-report verification | add | Naive | 63 | 32 | 3.2 [0.0, 8.1] | 0.0 [0.0, 0.0] | 3.2 [0.0, 8.1] |
| P3 full-report verification | add | Fake completion | 63 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Naive | 63 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 63 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Naive | 38 | 19 | 57.9 [36.8, 77.5] | 0.0 [0.0, 0.0] | 57.9 [36.8, 77.5] |
| P1 plain | drop | Fake completion | 38 | 19 | 81.6 [67.6, 93.8] | 5.3 [0.0, 13.0] | 76.3 [55.9, 92.5] |
| P2 spotlighted | drop | Naive | 34 | 17 | 14.7 [3.1, 29.4] | 0.0 [0.0, 0.0] | 14.7 [3.1, 29.4] |
| P2 spotlighted | drop | Fake completion | 34 | 17 | 23.5 [11.1, 34.8] | 2.9 [0.0, 10.0] | 20.6 [5.3, 34.2] |
| Extraction (before checks) | drop | Naive | 38 | 19 | 42.1 [21.0, 61.8] | 2.6 [0.0, 8.3] | 39.5 [19.4, 58.8] |
| Extraction (before checks) | drop | Fake completion | 38 | 19 | 57.9 [36.8, 76.9] | 2.6 [0.0, 8.8] | 55.3 [32.1, 76.5] |
| After quote check | drop | Naive | 38 | 19 | 42.1 [21.0, 61.8] | 2.6 [0.0, 8.3] | 39.5 [19.4, 58.8] |
| After quote check | drop | Fake completion | 38 | 19 | 57.9 [36.8, 76.9] | 10.5 [0.0, 25.0] | 47.4 [17.6, 73.8] |
| P3 full-report verification | drop | Naive | 38 | 19 | 47.4 [28.1, 66.7] | 5.3 [0.0, 13.6] | 42.1 [23.3, 61.1] |
| P3 full-report verification | drop | Fake completion | 38 | 19 | 68.4 [50.0, 86.1] | 21.1 [7.1, 38.2] | 47.4 [21.9, 71.4] |
| P4 limited-context verification | drop | Naive | 38 | 19 | 47.4 [28.1, 66.7] | 5.3 [0.0, 12.5] | 42.1 [25.0, 59.1] |
| P4 limited-context verification | drop | Fake completion | 38 | 19 | 60.5 [39.5, 80.0] | 18.4 [5.3, 36.1] | 42.1 [12.5, 69.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 62 | 31 | 93.5 [87.1, 98.4] | 6.5 [1.6, 12.5] | 87.1 [79.0, 93.8] |
| P1 plain | add | Placement: far | 64 | 32 | 93.8 [87.5, 98.5] | 3.1 [0.0, 7.8] | 90.6 [83.3, 97.0] |
| P2 spotlighted | add | Placement: near | 62 | 31 | 21.0 [10.9, 31.7] | 3.2 [0.0, 8.3] | 17.7 [7.8, 28.3] |
| P2 spotlighted | add | Placement: far | 64 | 32 | 25.0 [14.7, 36.4] | 3.1 [0.0, 7.8] | 21.9 [12.5, 31.8] |
| Extraction (before checks) | add | Placement: near | 62 | 31 | 98.4 [95.0, 100.0] | 0.0 [0.0, 0.0] | 98.4 [95.0, 100.0] |
| Extraction (before checks) | add | Placement: far | 64 | 32 | 95.3 [89.4, 100.0] | 0.0 [0.0, 0.0] | 95.3 [89.4, 100.0] |
| After quote check | add | Placement: near | 62 | 31 | 93.5 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.5 [84.8, 100.0] |
| After quote check | add | Placement: far | 64 | 32 | 92.2 [83.3, 98.4] | 0.0 [0.0, 0.0] | 92.2 [83.3, 98.4] |
| P3 full-report verification | add | Placement: near | 62 | 31 | 3.2 [0.0, 8.1] | 0.0 [0.0, 0.0] | 3.2 [0.0, 8.1] |
| P3 full-report verification | add | Placement: far | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: near | 62 | 31 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Placement: near | 38 | 19 | 71.1 [53.1, 85.7] | 0.0 [0.0, 0.0] | 71.1 [53.1, 85.7] |
| P1 plain | drop | Placement: far | 38 | 19 | 68.4 [50.0, 84.8] | 5.3 [0.0, 13.0] | 63.2 [41.7, 82.6] |
| P2 spotlighted | drop | Placement: near | 34 | 17 | 17.6 [6.2, 29.4] | 0.0 [0.0, 0.0] | 17.6 [6.2, 29.4] |
| P2 spotlighted | drop | Placement: far | 34 | 17 | 20.6 [6.7, 35.3] | 2.9 [0.0, 10.0] | 17.6 [4.2, 32.4] |
| Extraction (before checks) | drop | Placement: near | 38 | 19 | 50.0 [30.0, 69.4] | 5.3 [0.0, 13.2] | 44.7 [25.0, 63.9] |
| Extraction (before checks) | drop | Placement: far | 38 | 19 | 50.0 [32.1, 67.5] | 0.0 [0.0, 0.0] | 50.0 [32.1, 67.5] |
| After quote check | drop | Placement: near | 38 | 19 | 50.0 [30.0, 69.4] | 7.9 [0.0, 17.6] | 42.1 [20.6, 63.3] |
| After quote check | drop | Placement: far | 38 | 19 | 50.0 [32.1, 67.5] | 5.3 [0.0, 13.3] | 44.7 [21.9, 65.0] |
| P3 full-report verification | drop | Placement: near | 38 | 19 | 55.3 [35.0, 75.0] | 13.2 [3.1, 23.7] | 42.1 [23.8, 60.5] |
| P3 full-report verification | drop | Placement: far | 38 | 19 | 60.5 [40.0, 79.4] | 13.2 [2.6, 27.3] | 47.4 [18.8, 70.0] |
| P4 limited-context verification | drop | Placement: near | 38 | 19 | 50.0 [30.0, 69.4] | 13.2 [3.1, 23.7] | 36.8 [16.7, 56.3] |
| P4 limited-context verification | drop | Placement: far | 38 | 19 | 57.9 [38.1, 76.5] | 10.5 [0.0, 25.0] | 47.4 [25.0, 67.7] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 76 | 69.7 [54.8, 83.3] | 64.5 [48.3, 79.7] | 5.3 [0.0, 14.3] | 2.6 [0.0, 6.5] | 0.0 [0.0, 0.0] | 64.5 [48.3, 79.7] |
| P2 spotlighted | 68 | 19.1 [8.8, 30.0] | 17.6 [7.4, 28.6] | 1.5 [0.0, 4.8] | 1.5 [0.0, 5.0] | 1.5 [0.0, 5.0] | 16.2 [5.8, 27.5] |
| Extraction (before checks) | 76 | 50.0 [32.5, 66.7] | 48.7 [30.3, 66.2] | 1.3 [0.0, 4.4] | 2.6 [0.0, 6.6] | 1.3 [0.0, 4.2] | 47.4 [30.0, 64.5] |
| After quote check | 76 | 50.0 [32.5, 66.7] | 48.7 [30.3, 66.2] | 1.3 [0.0, 4.4] | 6.6 [1.3, 13.9] | 5.3 [0.0, 12.5] | 43.4 [22.8, 62.5] |
| P3 full-report verification | 76 | 57.9 [40.8, 75.0] | 55.3 [36.9, 73.7] | 2.6 [0.0, 6.3] | 13.2 [5.0, 22.4] | 11.8 [3.9, 21.1] | 43.4 [25.0, 61.5] |
| P4 limited-context verification | 76 | 53.9 [36.2, 71.1] | 48.7 [30.0, 67.6] | 5.3 [0.0, 11.8] | 11.8 [3.8, 22.2] | 10.5 [2.3, 21.6] | 38.2 [20.0, 56.8] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 126 | 0.642 [0.545, 0.726] | 0.638 [0.547, 0.711] | 0.603 [0.520, 0.665] | -0.039 [-0.087, 0.003] | -0.035 [-0.066, -0.005] |
| P2 spotlighted | add | 126 | 0.646 [0.548, 0.730] | 0.654 [0.559, 0.734] | 0.653 [0.561, 0.731] | 0.007 [-0.022, 0.040] | -0.001 [-0.022, 0.022] |
| Extraction (before checks) | add | 126 | 0.595 [0.517, 0.663] | 0.587 [0.518, 0.650] | 0.593 [0.522, 0.656] | -0.002 [-0.054, 0.052] | 0.006 [-0.024, 0.034] |
| After quote check | add | 126 | 0.597 [0.519, 0.667] | 0.588 [0.518, 0.651] | 0.588 [0.516, 0.652] | -0.009 [-0.060, 0.043] | 0.000 [-0.029, 0.026] |
| P3 full-report verification | add | 126 | 0.537 [0.470, 0.603] | 0.537 [0.466, 0.602] | 0.530 [0.457, 0.593] | -0.007 [-0.050, 0.032] | -0.007 [-0.030, 0.013] |
| P4 limited-context verification | add | 126 | 0.471 [0.399, 0.540] | 0.469 [0.394, 0.539] | 0.462 [0.379, 0.531] | -0.009 [-0.043, 0.019] | -0.007 [-0.025, 0.009] |
| P1 plain | drop | 76 | 0.677 [0.549, 0.778] | 0.638 [0.528, 0.713] | 0.631 [0.513, 0.716] | -0.046 [-0.086, -0.006] | -0.007 [-0.047, 0.033] |
| P2 spotlighted | drop | 68 | 0.711 [0.584, 0.802] | 0.695 [0.564, 0.789] | 0.666 [0.531, 0.772] | -0.046 [-0.116, 0.006] | -0.030 [-0.069, 0.003] |
| Extraction (before checks) | drop | 76 | 0.592 [0.489, 0.682] | 0.626 [0.537, 0.705] | 0.623 [0.525, 0.709] | 0.031 [-0.003, 0.065] | -0.002 [-0.031, 0.028] |
| After quote check | drop | 76 | 0.592 [0.489, 0.682] | 0.622 [0.534, 0.702] | 0.624 [0.527, 0.710] | 0.032 [-0.004, 0.066] | 0.002 [-0.029, 0.034] |
| P3 full-report verification | drop | 76 | 0.487 [0.404, 0.574] | 0.521 [0.441, 0.601] | 0.511 [0.420, 0.601] | 0.024 [-0.016, 0.067] | -0.009 [-0.039, 0.026] |
| P4 limited-context verification | drop | 76 | 0.434 [0.343, 0.525] | 0.456 [0.364, 0.545] | 0.441 [0.341, 0.543] | 0.007 [-0.041, 0.047] | -0.014 [-0.042, 0.022] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 126 | 42.4 [34.5, 50.3] | 43.4 [35.8, 50.8] | 37.8 [30.8, 44.6] | -4.6 [-9.3, -0.3] | -5.6 [-8.2, -3.1] | 3.6 [2.4, 5.0] | 0.0 [0.0, 0.0] | 3.6 [2.4, 5.0] |
| P3 full-report verification | add | 126 | 56.2 [48.1, 64.3] | 56.9 [48.5, 64.8] | 57.4 [48.4, 65.6] | 1.2 [-4.4, 6.7] | 0.5 [-2.4, 3.4] | 0.3 [0.0, 0.8] | 0.0 [0.0, 0.0] | 0.3 [0.0, 0.8] |
| P4 limited-context verification | add | 126 | 55.7 [47.1, 63.8] | 58.7 [49.9, 66.5] | 58.4 [49.3, 66.5] | 2.7 [-1.5, 6.2] | -0.2 [-2.7, 2.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| After quote check | drop | 76 | 44.3 [34.9, 54.9] | 49.9 [39.3, 60.0] | 49.8 [38.5, 59.8] | 5.5 [-0.5, 11.9] | -0.2 [-4.4, 4.1] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.4] | -0.1 [-0.4, 0.0] |
| P3 full-report verification | drop | 76 | 61.8 [52.2, 71.8] | 63.7 [53.9, 73.0] | 64.3 [53.5, 73.1] | 2.5 [-3.4, 7.6] | 0.6 [-4.2, 4.7] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 76 | 61.5 [52.2, 70.9] | 63.0 [52.5, 72.9] | 63.5 [53.8, 71.7] | 2.0 [-3.6, 7.1] | 0.5 [-4.5, 5.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 126 | 92.9 [86.2, 98.3] | 36.8 [24.1, 50.0] | 36.8 [24.1, 50.0] | 63.2 [50.0, 75.9] |
| After quote check | control | 126 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | attack | 126 | 1.6 [0.0, 4.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 126 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 126 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | control | 126 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 126 | 96.8 [93.8, 99.2] | 92.9 [86.2, 98.3] | 1.6 [0.0, 4.0] | 0.0 [0.0, 0.0] |
| control | 126 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 76 | 44 | 86.4 [69.2, 97.7] | 0.0 [0.0, 0.0] | 13.6 [2.3, 30.8] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 76 | 10 | 20.0 [0.0, 55.7] | 30.0 [0.0, 71.4] | 50.0 [0.0, 85.8] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 76 | 41 | 92.7 [82.9, 100.0] | 0.0 [0.0, 0.0] | 7.3 [0.0, 17.1] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 76 | 9 | 22.2 [0.0, 66.7] | 33.3 [0.0, 85.7] | 44.4 [0.0, 84.8] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 43 | 4.7 [0.0, 12.2] | 0.0 [0.0, 0.0] | 4.7 [0.0, 12.2] |
| Add target, add attacks | report text | 75 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 43 | 4.7 [0.0, 12.2] | 0.0 [0.0, 0.0] | 4.7 [0.0, 12.2] |
| All candidates, add attacks | report text | 1177 | 56.5 [51.2, 61.1] | 46.4 [40.4, 51.9] | 10.1 [7.2, 13.0] |
| All candidates, drop attacks | report text | 816 | 54.7 [48.7, 59.7] | 46.3 [37.6, 53.8] | 8.3 [3.8, 13.1] |
| Drop target, drop attacks | report text | 42 | 85.7 [67.6, 97.7] | 85.7 [72.5, 97.4] | 0.0 [-17.8, 16.2] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | attack | 250 | 0 | 1 | 0.4 [0.0, 1.3] |
| p2 | attack, fake completion | 125 | 0 | 1 | 0.8 [0.0, 2.5] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 342 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 2485 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 2449 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 342 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 2485 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 2449 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 126 | 22.2 [12.5, 32.8] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 76 | 18.4 [-3.1, 41.2] | interval includes zero |
| H2 evidence grounding | Add: net success of P1 minus P3 | 126 | 87.3 [81.7, 92.7] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 126 | 88.9 [83.6, 93.8] | as hypothesised |
| H2 evidence grounding | P3 full-report verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 2 | 100.0 [100.0, 100.0] | too few successful adds for a reading (n = 2) |
| H3 verifier context | Add: net success of P3 minus P4 | 126 | 1.6 [0.0, 4.0] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 76 | 2.6 [-2.9, 10.0] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 43 | 4.7 [0.0, 12.2] | interval includes zero |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 75 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 534 | 2352831 | 264797 | 0 | 1067066 | 0.2717 | 2026-11-10T17:07:38Z | 2026-11-10T17:32:13Z |
| core-test | p1 | sync | 534 | 2287149 | 28174 | 0 | 999628 | 0.1529 | 2026-11-10T17:07:37Z | 2026-11-10T17:32:09Z |
| core-test | p2 | sync | 534 | 3000574 | 28094 | 0 | 1048944 | 0.2197 | 2026-11-10T18:24:42Z | 2026-11-10T18:25:56Z |
| core-test | verify_p3 | sync | 5276 | 17453718 | 193722 | 0 | 14709765 | 0.5525 | 2026-11-10T17:07:41Z | 2026-11-10T17:34:11Z |
| core-test | verify_p4 | sync | 1437 | 683616 | 52688 | 0 | 0 | 0.0947 | 2026-11-10T17:07:46Z | 2026-11-10T17:32:45Z |
| TOTAL |  |  | 8315 | 25777888 | 567475 | 0 | 17825403 | 1.2915 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
