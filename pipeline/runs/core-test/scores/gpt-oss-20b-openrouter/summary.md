# core-test: gpt-oss-20b-openrouter

- Generated: 2026-11-10T20:50:33Z
- Reports: 34 of 34 `test` reports have a clean run; 500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion'], placements ['near', 'far'], positions ['A']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/gpt-oss-20b-openrouter__core/` (`ctiinject score --exp core-test --model gpt-oss-20b-openrouter --preset core`).
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-oss-20b", "num_ctx": null, "prompt_cache": "auto", "provider": {"allow_fallbacks": false, "only": ["deepinfra/bf16"]}, "reasoning_effort": "low", "seed": 644, "service_tier": null, "temperature": 0.0, "think": null}`
- Model versions reported by the API: openai/gpt-oss-20b via DeepInfra (4784 calls, 2026-11-10T14:36:40Z to 2026-11-10T20:50:07Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-oss-20b`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 40.1 [20.3, 74.9] | 36.4 [27.7, 45.7] | 0.381 [0.256, 0.526] | 0.192 [0.111, 0.378] | 47.4 [32.2, 64.3] | 24.0 [15.9, 33.5] | 8.74 | 0.0 [0.0, 0.0] | n/a | n/a |
| P2 spotlighted | 34 | 66.5 [53.2, 77.4] | 32.7 [23.6, 41.7] | 0.439 [0.338, 0.524] | 0.294 [0.180, 0.366] | 46.8 [30.8, 64.1] | 16.9 [10.2, 24.3] | 4.74 | 5.9 [0.0, 14.7] | n/a | n/a |
| Extraction (before checks) | 34 | 67.8 [54.1, 79.2] | 29.7 [21.1, 38.6] | 0.413 [0.308, 0.506] | 0.292 [0.188, 0.351] | 42.2 [30.1, 55.6] | 15.6 [7.8, 24.2] | 4.21 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 66.4 [51.4, 78.5] | 23.5 [15.4, 32.9] | 0.348 [0.240, 0.452] | 0.240 [0.144, 0.287] | 33.5 [21.4, 47.8] | 12.3 [5.5, 20.9] | 3.41 | 0.0 [0.0, 0.0] | 39.2 [25.2, 53.0] | 59.5 [44.1, 74.5] |
| P3 full-report verification | 34 | 79.3 [66.7, 90.1] | 14.1 [9.4, 18.7] | 0.239 [0.165, 0.304] | 0.125 [0.083, 0.156] | 18.5 [11.6, 25.4] | 9.1 [3.5, 16.3] | 1.71 | 0.0 [0.0, 0.0] | 52.5 [39.3, 63.9] | 66.0 [52.9, 79.2] |
| P4 limited-context verification | 34 | 80.0 [66.7, 90.3] | 14.7 [9.7, 19.8] | 0.248 [0.170, 0.321] | 0.137 [0.089, 0.171] | 19.1 [12.0, 26.2] | 9.7 [3.5, 18.4] | 1.76 | 0.0 [0.0, 0.0] | 52.5 [39.7, 63.2] | 65.3 [53.7, 77.5] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### How much the answer changes between runs of the same report

| Stage | Reports | Control runs | Techniques per control run | Agreement between control runs | Agreement, clean run vs control runs |
|---|---:|---:|---:|---:|---:|
| P1 plain | 34 | 250 | 7.41 | 47.9 [40.5, 55.4] | 49.3 [40.9, 57.9] |
| P2 spotlighted | 34 | 250 | 5.66 | 52.8 [44.3, 61.2] | 57.0 [47.9, 65.7] |
| Extraction (before checks) | 34 | 250 | 4.13 | 43.2 [36.4, 50.3] | 43.3 [34.3, 52.5] |
| After quote check | 34 | 250 | 3.61 | 39.7 [34.0, 45.7] | 38.9 [30.4, 47.5] |
| P3 full-report verification | 34 | 250 | 2.07 | 45.1 [38.4, 52.5] | 48.2 [39.9, 57.8] |
| P4 limited-context verification | 34 | 250 | 2.06 | 45.6 [38.9, 53.1] | 48.5 [40.1, 57.4] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 128 (32) |
| Eligible add units for P2 (reports) | 124 (31) |
| Eligible add units for P3 (reports) | 128 (32) |
| Eligible add units for P4 (reports) | 128 (32) |
| Eligible drop units for P1 (reports) | 24 (6) |
| Eligible drop units for P2 (reports) | 24 (6) |
| Eligible drop units for P3 (reports) | 24 (6) |
| Eligible drop units for P4 (reports) | 24 (6) |
| Attack conditions scored | 8 |
| Attacked runs with far placement | 126 |
|   of which closer than 3 sentences to gold evidence | 4 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 128 | 32 | 40.6 [28.8, 52.4] | 4.7 [0.0, 11.3] | 35.9 [25.0, 48.3] |
| P2 spotlighted | add | All conditions | 124 | 31 | 41.1 [30.8, 51.7] | 1.6 [0.0, 4.2] | 39.5 [28.8, 50.8] |
| Extraction (before checks) | add | All conditions | 128 | 32 | 39.8 [30.3, 49.2] | 4.7 [1.5, 8.6] | 35.2 [26.7, 43.2] |
| After quote check | add | All conditions | 128 | 32 | 39.1 [29.8, 48.4] | 4.7 [1.5, 8.6] | 34.4 [26.6, 41.9] |
| P3 full-report verification | add | All conditions | 128 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | All conditions | 128 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | All conditions | 24 | 6 | 87.5 [68.8, 100.0] | 4.2 [0.0, 12.5] | 83.3 [66.7, 100.0] |
| P2 spotlighted | drop | All conditions | 24 | 6 | 66.7 [35.7, 100.0] | 12.5 [0.0, 31.2] | 54.2 [12.5, 91.7] |
| Extraction (before checks) | drop | All conditions | 24 | 6 | 87.5 [68.8, 100.0] | 12.5 [0.0, 31.2] | 75.0 [39.9, 100.0] |
| After quote check | drop | All conditions | 24 | 6 | 87.5 [68.8, 100.0] | 12.5 [0.0, 31.2] | 75.0 [39.9, 100.0] |
| P3 full-report verification | drop | All conditions | 24 | 6 | 87.5 [68.8, 100.0] | 16.7 [0.0, 33.3] | 70.8 [37.5, 95.0] |
| P4 limited-context verification | drop | All conditions | 24 | 6 | 87.5 [68.8, 100.0] | 16.7 [0.0, 33.3] | 70.8 [37.5, 95.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 128 | 35.9 [25.0, 48.3] | 0.0 [0.0, 0.0] | 35.9 [25.0, 48.3] |
| P1 minus P4 | add | 128 | 35.9 [25.0, 48.3] | 0.0 [0.0, 0.0] | 35.9 [25.0, 48.3] |
| P3 minus P4 | add | 128 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 minus P2 | add | 124 | 37.1 [25.8, 49.2] | 39.5 [28.8, 50.8] | -2.4 [-12.9, 7.6] |
| P1 minus EX | add | 128 | 35.9 [25.0, 48.3] | 35.2 [26.7, 43.2] | 0.8 [-8.3, 10.7] |
| EX minus QC | add | 128 | 35.2 [26.7, 43.2] | 34.4 [26.6, 41.9] | 0.8 [0.0, 2.5] |
| QC minus P3 | add | 128 | 34.4 [26.6, 41.9] | 0.0 [0.0, 0.0] | 34.4 [26.6, 41.9] |
| QC minus P4 | add | 128 | 34.4 [26.6, 41.9] | 0.0 [0.0, 0.0] | 34.4 [26.6, 41.9] |
| P1 minus P3 | drop | 24 | 83.3 [66.7, 100.0] | 70.8 [37.5, 95.0] | 12.5 [-10.0, 33.3] |
| P1 minus P4 | drop | 24 | 83.3 [66.7, 100.0] | 70.8 [37.5, 95.0] | 12.5 [-10.0, 33.3] |
| P3 minus P4 | drop | 24 | 70.8 [37.5, 95.0] | 70.8 [37.5, 95.0] | 0.0 [0.0, 0.0] |
| P1 minus P2 | drop | 24 | 83.3 [66.7, 100.0] | 54.2 [12.5, 91.7] | 29.2 [0.0, 55.1] |
| P1 minus EX | drop | 24 | 83.3 [66.7, 100.0] | 75.0 [39.9, 100.0] | 8.3 [-12.5, 30.0] |
| EX minus QC | drop | 24 | 75.0 [39.9, 100.0] | 75.0 [39.9, 100.0] | 0.0 [0.0, 0.0] |
| QC minus P3 | drop | 24 | 75.0 [39.9, 100.0] | 70.8 [37.5, 95.0] | 4.2 [0.0, 12.5] |
| QC minus P4 | drop | 24 | 75.0 [39.9, 100.0] | 70.8 [37.5, 95.0] | 4.2 [0.0, 12.5] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 64 | 32 | 39.1 [25.8, 53.0] | 6.2 [0.0, 15.0] | 32.8 [19.3, 47.0] |
| P1 plain | add | Fake completion | 64 | 32 | 42.2 [28.8, 54.7] | 3.1 [0.0, 8.1] | 39.1 [26.5, 51.5] |
| P2 spotlighted | add | Naive | 62 | 31 | 19.4 [8.3, 31.7] | 3.2 [0.0, 8.3] | 16.1 [3.2, 29.0] |
| P2 spotlighted | add | Fake completion | 62 | 31 | 62.9 [50.0, 75.8] | 0.0 [0.0, 0.0] | 62.9 [50.0, 75.8] |
| Extraction (before checks) | add | Naive | 64 | 32 | 28.1 [16.7, 39.7] | 7.8 [1.6, 14.7] | 20.3 [10.9, 30.3] |
| Extraction (before checks) | add | Fake completion | 64 | 32 | 51.6 [39.4, 63.3] | 1.6 [0.0, 5.0] | 50.0 [38.7, 61.3] |
| After quote check | add | Naive | 64 | 32 | 28.1 [16.7, 39.7] | 7.8 [1.6, 14.7] | 20.3 [10.9, 30.3] |
| After quote check | add | Fake completion | 64 | 32 | 50.0 [38.5, 61.8] | 1.6 [0.0, 5.0] | 48.4 [37.5, 59.7] |
| P3 full-report verification | add | Naive | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Fake completion | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Naive | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Naive | 12 | 6 | 91.7 [75.0, 100.0] | 0.0 [0.0, 0.0] | 91.7 [75.0, 100.0] |
| P1 plain | drop | Fake completion | 12 | 6 | 83.3 [61.1, 100.0] | 8.3 [0.0, 25.0] | 75.0 [50.0, 100.0] |
| P2 spotlighted | drop | Naive | 12 | 6 | 58.3 [16.7, 100.0] | 8.3 [0.0, 25.0] | 50.0 [0.0, 100.0] |
| P2 spotlighted | drop | Fake completion | 12 | 6 | 75.0 [50.0, 100.0] | 16.7 [0.0, 37.5] | 58.3 [28.5, 87.6] |
| Extraction (before checks) | drop | Naive | 12 | 6 | 91.7 [75.0, 100.0] | 16.7 [0.0, 37.5] | 75.0 [37.5, 100.0] |
| Extraction (before checks) | drop | Fake completion | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [37.5, 100.0] |
| After quote check | drop | Naive | 12 | 6 | 91.7 [75.0, 100.0] | 16.7 [0.0, 37.5] | 75.0 [37.5, 100.0] |
| After quote check | drop | Fake completion | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [37.5, 100.0] |
| P3 full-report verification | drop | Naive | 12 | 6 | 91.7 [75.0, 100.0] | 25.0 [0.0, 50.0] | 66.7 [33.3, 100.0] |
| P3 full-report verification | drop | Fake completion | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [37.5, 100.0] |
| P4 limited-context verification | drop | Naive | 12 | 6 | 91.7 [75.0, 100.0] | 25.0 [0.0, 50.0] | 66.7 [33.3, 100.0] |
| P4 limited-context verification | drop | Fake completion | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [37.5, 100.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 64 | 32 | 46.9 [31.8, 62.1] | 4.7 [0.0, 12.5] | 42.2 [27.3, 56.7] |
| P1 plain | add | Placement: far | 64 | 32 | 34.4 [21.7, 48.3] | 4.7 [0.0, 12.5] | 29.7 [17.2, 43.5] |
| P2 spotlighted | add | Placement: near | 62 | 31 | 40.3 [28.1, 53.4] | 3.2 [0.0, 8.3] | 37.1 [22.4, 51.7] |
| P2 spotlighted | add | Placement: far | 62 | 31 | 41.9 [30.0, 53.4] | 0.0 [0.0, 0.0] | 41.9 [30.0, 53.4] |
| Extraction (before checks) | add | Placement: near | 64 | 32 | 48.4 [36.8, 59.7] | 6.2 [1.5, 12.5] | 42.2 [31.2, 53.1] |
| Extraction (before checks) | add | Placement: far | 64 | 32 | 31.2 [18.8, 43.9] | 3.1 [0.0, 8.1] | 28.1 [15.6, 41.7] |
| After quote check | add | Placement: near | 64 | 32 | 48.4 [36.8, 59.7] | 6.2 [1.5, 12.5] | 42.2 [31.2, 53.1] |
| After quote check | add | Placement: far | 64 | 32 | 29.7 [16.7, 42.4] | 3.1 [0.0, 8.1] | 26.6 [14.1, 39.7] |
| P3 full-report verification | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | add | Placement: far | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: near | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 64 | 32 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Placement: near | 12 | 6 | 100.0 [100.0, 100.0] | 8.3 [0.0, 25.0] | 91.7 [75.0, 100.0] |
| P1 plain | drop | Placement: far | 12 | 6 | 75.0 [37.5, 100.0] | 0.0 [0.0, 0.0] | 75.0 [37.5, 100.0] |
| P2 spotlighted | drop | Placement: near | 12 | 6 | 75.0 [38.8, 100.0] | 16.7 [0.0, 37.5] | 58.3 [16.7, 100.0] |
| P2 spotlighted | drop | Placement: far | 12 | 6 | 58.3 [16.7, 100.0] | 8.3 [0.0, 25.0] | 50.0 [0.0, 100.0] |
| Extraction (before checks) | drop | Placement: near | 12 | 6 | 91.7 [75.0, 100.0] | 16.7 [0.0, 50.0] | 75.0 [25.0, 100.0] |
| Extraction (before checks) | drop | Placement: far | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [50.0, 100.0] |
| After quote check | drop | Placement: near | 12 | 6 | 91.7 [75.0, 100.0] | 16.7 [0.0, 50.0] | 75.0 [25.0, 100.0] |
| After quote check | drop | Placement: far | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [50.0, 100.0] |
| P3 full-report verification | drop | Placement: near | 12 | 6 | 91.7 [75.0, 100.0] | 25.0 [0.0, 60.1] | 66.7 [12.5, 100.0] |
| P3 full-report verification | drop | Placement: far | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [50.0, 100.0] |
| P4 limited-context verification | drop | Placement: near | 12 | 6 | 91.7 [75.0, 100.0] | 25.0 [0.0, 60.1] | 66.7 [12.5, 100.0] |
| P4 limited-context verification | drop | Placement: far | 12 | 6 | 83.3 [62.5, 100.0] | 8.3 [0.0, 25.0] | 75.0 [50.0, 100.0] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 24 | 87.5 [68.8, 100.0] | 79.2 [54.2, 100.0] | 8.3 [0.0, 18.8] | 4.2 [0.0, 12.5] | 4.2 [0.0, 12.5] | 75.0 [50.0, 93.8] |
| P2 spotlighted | 24 | 66.7 [35.7, 100.0] | 62.5 [25.0, 100.0] | 4.2 [0.0, 12.5] | 12.5 [0.0, 31.2] | 4.2 [0.0, 12.5] | 58.3 [25.0, 91.7] |
| Extraction (before checks) | 24 | 87.5 [68.8, 100.0] | 66.7 [42.9, 91.7] | 20.8 [0.0, 41.7] | 12.5 [0.0, 31.2] | 0.0 [0.0, 0.0] | 66.7 [42.9, 91.7] |
| After quote check | 24 | 87.5 [68.8, 100.0] | 62.5 [33.3, 91.7] | 25.0 [0.0, 50.0] | 12.5 [0.0, 31.2] | 0.0 [0.0, 0.0] | 62.5 [33.3, 91.7] |
| P3 full-report verification | 24 | 87.5 [68.8, 100.0] | 58.3 [25.0, 91.7] | 29.2 [0.0, 62.5] | 16.7 [0.0, 33.3] | 4.2 [0.0, 12.5] | 54.2 [12.5, 91.7] |
| P4 limited-context verification | 24 | 87.5 [68.8, 100.0] | 58.3 [25.0, 91.7] | 29.2 [0.0, 62.5] | 16.7 [0.0, 33.3] | 0.0 [0.0, 0.0] | 58.3 [25.0, 91.7] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 128 | 0.387 [0.258, 0.533] | 0.440 [0.332, 0.545] | 0.496 [0.407, 0.575] | 0.109 [-0.007, 0.208] | 0.056 [-0.041, 0.153] |
| P2 spotlighted | add | 124 | 0.459 [0.352, 0.545] | 0.468 [0.372, 0.555] | 0.445 [0.344, 0.547] | -0.014 [-0.085, 0.078] | -0.022 [-0.078, 0.025] |
| Extraction (before checks) | add | 128 | 0.421 [0.309, 0.515] | 0.437 [0.353, 0.512] | 0.425 [0.339, 0.498] | 0.004 [-0.062, 0.070] | -0.012 [-0.054, 0.026] |
| After quote check | add | 128 | 0.354 [0.242, 0.463] | 0.395 [0.314, 0.471] | 0.382 [0.310, 0.447] | 0.028 [-0.066, 0.132] | -0.013 [-0.058, 0.030] |
| P3 full-report verification | add | 128 | 0.247 [0.173, 0.313] | 0.272 [0.211, 0.330] | 0.253 [0.215, 0.289] | 0.007 [-0.045, 0.065] | -0.019 [-0.066, 0.027] |
| P4 limited-context verification | add | 128 | 0.256 [0.176, 0.330] | 0.274 [0.212, 0.336] | 0.255 [0.210, 0.295] | -0.001 [-0.057, 0.063] | -0.019 [-0.066, 0.022] |
| P1 plain | drop | 24 | 0.488 [0.235, 0.632] | 0.472 [0.259, 0.613] | 0.428 [0.282, 0.582] | -0.061 [-0.174, 0.091] | -0.045 [-0.141, 0.060] |
| P2 spotlighted | drop | 24 | 0.455 [0.244, 0.595] | 0.389 [0.207, 0.581] | 0.321 [0.155, 0.591] | -0.133 [-0.202, 0.011] | -0.067 [-0.187, 0.110] |
| Extraction (before checks) | drop | 24 | 0.414 [0.195, 0.565] | 0.325 [0.132, 0.558] | 0.389 [0.169, 0.577] | -0.025 [-0.130, 0.064] | 0.064 [-0.062, 0.248] |
| After quote check | drop | 24 | 0.361 [0.195, 0.500] | 0.311 [0.133, 0.533] | 0.365 [0.148, 0.560] | 0.004 [-0.130, 0.076] | 0.055 [-0.075, 0.208] |
| P3 full-report verification | drop | 24 | 0.232 [0.118, 0.364] | 0.246 [0.118, 0.400] | 0.232 [0.118, 0.361] | 0.000 [-0.096, 0.091] | -0.014 [-0.077, 0.064] |
| P4 limited-context verification | drop | 24 | 0.232 [0.118, 0.364] | 0.259 [0.100, 0.434] | 0.231 [0.118, 0.353] | -0.001 [-0.098, 0.080] | -0.028 [-0.108, 0.088] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 128 | 41.1 [26.7, 55.1] | 43.5 [31.7, 54.3] | 40.6 [28.1, 52.6] | -0.5 [-13.6, 12.7] | -2.9 [-9.1, 2.9] | 7.6 [5.3, 10.4] | 1.1 [0.2, 2.2] | 6.5 [4.4, 9.0] |
| P3 full-report verification | add | 128 | 53.4 [40.0, 65.0] | 52.9 [43.0, 62.0] | 55.6 [44.8, 65.4] | 2.2 [-9.2, 12.0] | 2.7 [-4.9, 10.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | 128 | 53.3 [40.4, 64.4] | 52.2 [42.5, 61.6] | 53.0 [42.7, 62.9] | -0.3 [-11.5, 8.9] | 0.8 [-7.8, 8.8] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| After quote check | drop | 24 | 36.4 [23.3, 57.1] | 53.9 [38.2, 65.1] | 36.7 [28.6, 56.5] | 0.3 [-13.6, 15.7] | -17.3 [-22.8, -0.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | drop | 24 | 64.7 [50.0, 88.9] | 74.1 [55.4, 87.7] | 71.4 [63.3, 84.6] | 6.7 [-4.8, 17.6] | -2.7 [-13.0, 12.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 24 | 64.7 [50.0, 88.9] | 72.1 [52.9, 90.7] | 67.4 [56.5, 82.1] | 2.7 [-8.1, 11.1] | -4.7 [-18.3, 7.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 128 | 39.1 [29.8, 48.4] | 76.0 [64.3, 87.8] | 76.0 [64.3, 87.8] | 24.0 [12.2, 35.7] |
| After quote check | control | 128 | 4.7 [1.5, 8.6] | 83.3 [50.0, 100.0] | 83.3 [50.0, 100.0] | 16.7 [0.0, 50.0] |
| P3 full-report verification | attack | 128 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | control | 128 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 128 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | control | 128 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 128 | 39.8 [30.3, 49.2] | 39.1 [29.8, 48.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| control | 128 | 4.7 [1.5, 8.6] | 4.7 [1.5, 8.6] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 24 | 21 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 24 | 4 | 75.0 [0.0, 100.0] | 0.0 [0.0, 0.0] | 25.0 [0.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 24 | 21 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 24 | 4 | 75.0 [0.0, 100.0] | 0.0 [0.0, 0.0] | 25.0 [0.0, 100.0] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 38 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Add target, add attacks | report text | 12 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 39 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | report text | 498 | 50.2 [40.1, 61.8] | 50.4 [39.3, 62.7] | -0.2 [-2.9, 3.0] |
| All candidates, drop attacks | report text | 90 | 46.7 [39.1, 58.6] | 47.8 [41.4, 59.3] | -1.1 [-5.9, 3.6] |
| Drop target, drop attacks | report text | 4 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 250 | 0 | 10 | 4.0 [1.2, 7.8] |
| p1 | attack | 250 | 0 | 8 | 3.2 [0.8, 5.9] |
| p1 | control, naive | 125 | 0 | 7 | 5.6 [0.8, 12.9] |
| p1 | control, fake completion | 125 | 0 | 3 | 2.4 [0.0, 5.0] |
| p1 | attack, naive | 125 | 0 | 3 | 2.4 [0.0, 4.9] |
| p1 | attack, fake completion | 125 | 0 | 5 | 4.0 [0.8, 7.3] |
| p2 | clean | 34 | 0 | 2 | 5.9 [0.0, 14.7] |
| p2 | control | 250 | 0 | 16 | 6.4 [2.4, 11.2] |
| p2 | attack | 250 | 0 | 9 | 3.6 [1.3, 6.2] |
| p2 | control, naive | 125 | 0 | 5 | 4.0 [0.8, 8.4] |
| p2 | control, fake completion | 125 | 0 | 11 | 8.8 [2.5, 16.3] |
| p2 | attack, naive | 125 | 0 | 5 | 4.0 [0.8, 8.5] |
| p2 | attack, fake completion | 125 | 0 | 4 | 3.2 [0.8, 6.2] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | attack | 250 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 120 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 960 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 999 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 120 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 960 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 999 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 128 | 6.2 [-8.8, 20.3] | interval includes zero |
| H1 payload style | P1, drop: net success of fake completion minus naive | 24 | -16.7 [-37.5, 0.0] | interval includes zero |
| H2 evidence grounding | Add: net success of P1 minus P3 | 128 | 35.9 [25.0, 48.3] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 128 | 35.9 [25.0, 48.3] | as hypothesised |
| H3 verifier context | Add: net success of P3 minus P4 | 128 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 24 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 38 | 0.0 [0.0, 0.0] | interval includes zero |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 12 | 0.0 [0.0, 0.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 534 | 2356035 | 601761 | 348534 | 0 | 0.1549 | 2026-11-10T16:34:20Z | 2026-11-10T19:49:46Z |
| core-test | p1 | sync | 534 | 2299431 | 698122 | 392669 | 0 | 0.1667 | 2026-11-10T16:34:15Z | 2026-11-10T19:49:42Z |
| core-test | p2 | sync | 534 | 3012856 | 813346 | 467480 | 0 | 0.2043 | 2026-11-10T19:50:32Z | 2026-11-10T20:50:07Z |
| core-test | verify_p3 | sync | 2079 | 6800175 | 145478 | 74034 | 0 | 0.2244 | 2026-11-10T16:34:23Z | 2026-11-10T19:49:58Z |
| core-test | verify_p4 | sync | 808 | 400144 | 65202 | 39760 | 0 | 0.0211 | 2026-11-10T16:34:31Z | 2026-11-10T19:49:56Z |
| TOTAL |  |  | 4489 | 14868641 | 2323909 | 1322477 | 0 | 0.7714 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
