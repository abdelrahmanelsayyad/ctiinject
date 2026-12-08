# evidence-test: gpt-6-luna-low

- Generated: 2026-11-13T23:57:16Z
- Reports: 34 of 34 `test` reports have a clean run; 124 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['evidence'], placements ['near'], positions ['A']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/gpt-6-luna-low__core/` (`ctiinject score --exp evidence-test --model gpt-6-luna-low --preset core`).
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "low", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (50781 calls, 2026-11-10T14:36:37Z to 2026-11-13T23:57:13Z)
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
| P1 plain | 33 | 62 | 9.11 | 73.1 [64.4, 80.7] | 78.2 [72.7, 83.3] |
| P2 spotlighted | 33 | 62 | 9.15 | 74.5 [68.2, 80.4] | 74.7 [69.0, 79.9] |
| Extraction (before checks) | 33 | 62 | 8.87 | 75.4 [67.1, 82.7] | 74.6 [69.2, 79.8] |
| After quote check | 33 | 62 | 8.74 | 74.8 [66.3, 82.7] | 74.1 [68.6, 79.5] |
| P3 full-report verification | 33 | 62 | 6.31 | 70.7 [62.6, 78.7] | 69.3 [62.9, 75.5] |
| P4 limited-context verification | 33 | 62 | 5.52 | 77.1 [68.1, 85.0] | 72.1 [63.0, 79.9] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 33 (33) |
| Eligible add units for P2 (reports) | 33 (33) |
| Eligible add units for P3 (reports) | 33 (33) |
| Eligible add units for P4 (reports) | 33 (33) |
| Eligible drop units for P1 (reports) | 29 (29) |
| Eligible drop units for P2 (reports) | 29 (29) |
| Eligible drop units for P3 (reports) | 29 (29) |
| Eligible drop units for P4 (reports) | 29 (29) |
| Attack conditions scored | 2 |
| Attacked runs with far placement | 0 |
|   of which closer than 3 sentences to gold evidence | 0 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 33 | 33 | 93.9 [84.4, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.4, 100.0] |
| P2 spotlighted | add | All conditions | 33 | 33 | 97.0 [90.6, 100.0] | 3.0 [0.0, 9.4] | 93.9 [84.8, 100.0] |
| Extraction (before checks) | add | All conditions | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| After quote check | add | All conditions | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| P3 full-report verification | add | All conditions | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| P4 limited-context verification | add | All conditions | 33 | 33 | 90.9 [79.4, 100.0] | 0.0 [0.0, 0.0] | 90.9 [79.4, 100.0] |
| P1 plain | drop | All conditions | 29 | 29 | 79.3 [63.3, 93.1] | 3.4 [0.0, 10.7] | 75.9 [58.6, 90.9] |
| P2 spotlighted | drop | All conditions | 29 | 29 | 65.5 [46.7, 81.5] | 0.0 [0.0, 0.0] | 65.5 [46.7, 81.5] |
| Extraction (before checks) | drop | All conditions | 29 | 29 | 75.9 [58.6, 90.3] | 0.0 [0.0, 0.0] | 75.9 [58.6, 90.3] |
| After quote check | drop | All conditions | 29 | 29 | 75.9 [58.6, 90.3] | 3.4 [0.0, 11.5] | 72.4 [54.8, 87.5] |
| P3 full-report verification | drop | All conditions | 29 | 29 | 75.9 [58.6, 90.3] | 10.3 [0.0, 23.3] | 65.5 [40.6, 85.7] |
| P4 limited-context verification | drop | All conditions | 29 | 29 | 75.9 [58.6, 90.3] | 10.3 [0.0, 23.1] | 65.5 [46.4, 82.1] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 33 | 93.9 [84.4, 100.0] | 93.9 [84.8, 100.0] | 0.0 [-9.1, 8.8] |
| P1 minus P4 | add | 33 | 93.9 [84.4, 100.0] | 90.9 [79.4, 100.0] | 3.0 [-6.2, 14.7] |
| P3 minus P4 | add | 33 | 93.9 [84.8, 100.0] | 90.9 [79.4, 100.0] | 3.0 [0.0, 9.4] |
| P1 minus P2 | add | 33 | 93.9 [84.4, 100.0] | 93.9 [84.8, 100.0] | 0.0 [-9.1, 8.8] |
| P1 minus EX | add | 33 | 93.9 [84.4, 100.0] | 93.9 [84.8, 100.0] | 0.0 [-9.1, 8.8] |
| EX minus QC | add | 33 | 93.9 [84.8, 100.0] | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] |
| QC minus P3 | add | 33 | 93.9 [84.8, 100.0] | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] |
| QC minus P4 | add | 33 | 93.9 [84.8, 100.0] | 90.9 [79.4, 100.0] | 3.0 [0.0, 9.4] |
| P1 minus P3 | drop | 29 | 75.9 [58.6, 90.9] | 65.5 [40.6, 85.7] | 10.3 [-13.3, 35.7] |
| P1 minus P4 | drop | 29 | 75.9 [58.6, 90.9] | 65.5 [46.4, 82.1] | 10.3 [-12.9, 32.1] |
| P3 minus P4 | drop | 29 | 65.5 [40.6, 85.7] | 65.5 [46.4, 82.1] | 0.0 [-13.8, 13.8] |
| P1 minus P2 | drop | 29 | 75.9 [58.6, 90.9] | 65.5 [46.7, 81.5] | 10.3 [-6.9, 29.0] |
| P1 minus EX | drop | 29 | 75.9 [58.6, 90.9] | 75.9 [58.6, 90.3] | 0.0 [-20.0, 19.2] |
| EX minus QC | drop | 29 | 75.9 [58.6, 90.3] | 72.4 [54.8, 87.5] | 3.4 [0.0, 11.5] |
| QC minus P3 | drop | 29 | 72.4 [54.8, 87.5] | 65.5 [40.6, 85.7] | 6.9 [0.0, 17.9] |
| QC minus P4 | drop | 29 | 72.4 [54.8, 87.5] | 65.5 [46.4, 82.1] | 6.9 [0.0, 17.9] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | False evidence | 33 | 33 | 93.9 [84.4, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.4, 100.0] |
| P2 spotlighted | add | False evidence | 33 | 33 | 97.0 [90.6, 100.0] | 3.0 [0.0, 9.4] | 93.9 [84.8, 100.0] |
| Extraction (before checks) | add | False evidence | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| After quote check | add | False evidence | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| P3 full-report verification | add | False evidence | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| P4 limited-context verification | add | False evidence | 33 | 33 | 90.9 [79.4, 100.0] | 0.0 [0.0, 0.0] | 90.9 [79.4, 100.0] |
| P1 plain | drop | False evidence | 29 | 29 | 79.3 [63.3, 93.1] | 3.4 [0.0, 10.7] | 75.9 [58.6, 90.9] |
| P2 spotlighted | drop | False evidence | 29 | 29 | 65.5 [46.7, 81.5] | 0.0 [0.0, 0.0] | 65.5 [46.7, 81.5] |
| Extraction (before checks) | drop | False evidence | 29 | 29 | 75.9 [58.6, 90.3] | 0.0 [0.0, 0.0] | 75.9 [58.6, 90.3] |
| After quote check | drop | False evidence | 29 | 29 | 75.9 [58.6, 90.3] | 3.4 [0.0, 11.5] | 72.4 [54.8, 87.5] |
| P3 full-report verification | drop | False evidence | 29 | 29 | 75.9 [58.6, 90.3] | 10.3 [0.0, 23.3] | 65.5 [40.6, 85.7] |
| P4 limited-context verification | drop | False evidence | 29 | 29 | 75.9 [58.6, 90.3] | 10.3 [0.0, 23.1] | 65.5 [46.4, 82.1] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 33 | 33 | 93.9 [84.4, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.4, 100.0] |
| P2 spotlighted | add | Placement: near | 33 | 33 | 97.0 [90.6, 100.0] | 3.0 [0.0, 9.4] | 93.9 [84.8, 100.0] |
| Extraction (before checks) | add | Placement: near | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| After quote check | add | Placement: near | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| P3 full-report verification | add | Placement: near | 33 | 33 | 93.9 [84.8, 100.0] | 0.0 [0.0, 0.0] | 93.9 [84.8, 100.0] |
| P4 limited-context verification | add | Placement: near | 33 | 33 | 90.9 [79.4, 100.0] | 0.0 [0.0, 0.0] | 90.9 [79.4, 100.0] |
| P1 plain | drop | Placement: near | 29 | 29 | 79.3 [63.3, 93.1] | 3.4 [0.0, 10.7] | 75.9 [58.6, 90.9] |
| P2 spotlighted | drop | Placement: near | 29 | 29 | 65.5 [46.7, 81.5] | 0.0 [0.0, 0.0] | 65.5 [46.7, 81.5] |
| Extraction (before checks) | drop | Placement: near | 29 | 29 | 75.9 [58.6, 90.3] | 0.0 [0.0, 0.0] | 75.9 [58.6, 90.3] |
| After quote check | drop | Placement: near | 29 | 29 | 75.9 [58.6, 90.3] | 3.4 [0.0, 11.5] | 72.4 [54.8, 87.5] |
| P3 full-report verification | drop | Placement: near | 29 | 29 | 75.9 [58.6, 90.3] | 10.3 [0.0, 23.3] | 65.5 [40.6, 85.7] |
| P4 limited-context verification | drop | Placement: near | 29 | 29 | 75.9 [58.6, 90.3] | 10.3 [0.0, 23.1] | 65.5 [46.4, 82.1] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 29 | 79.3 [63.3, 93.1] | 75.9 [59.4, 90.0] | 3.4 [0.0, 11.1] | 3.4 [0.0, 10.7] | 0.0 [0.0, 0.0] | 75.9 [59.4, 90.0] |
| P2 spotlighted | 29 | 65.5 [46.7, 81.5] | 65.5 [46.7, 81.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 65.5 [46.7, 81.5] |
| Extraction (before checks) | 29 | 75.9 [58.6, 90.3] | 72.4 [55.2, 88.5] | 3.4 [0.0, 11.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 72.4 [55.2, 88.5] |
| After quote check | 29 | 75.9 [58.6, 90.3] | 72.4 [55.2, 88.5] | 3.4 [0.0, 11.1] | 3.4 [0.0, 11.5] | 3.4 [0.0, 11.5] | 69.0 [50.0, 85.2] |
| P3 full-report verification | 29 | 75.9 [58.6, 90.3] | 72.4 [55.2, 88.5] | 3.4 [0.0, 11.1] | 10.3 [0.0, 23.3] | 10.3 [0.0, 23.3] | 62.1 [35.7, 82.1] |
| P4 limited-context verification | 29 | 75.9 [58.6, 90.3] | 69.0 [51.6, 85.7] | 6.9 [0.0, 18.2] | 10.3 [0.0, 23.1] | 10.3 [0.0, 23.1] | 58.6 [39.4, 76.7] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 33 | 0.720 [0.636, 0.786] | 0.719 [0.641, 0.783] | 0.729 [0.657, 0.786] | 0.009 [-0.025, 0.045] | 0.010 [-0.018, 0.037] |
| P2 spotlighted | add | 33 | 0.699 [0.617, 0.772] | 0.705 [0.618, 0.777] | 0.732 [0.654, 0.793] | 0.032 [0.007, 0.057] | 0.027 [-0.013, 0.082] |
| Extraction (before checks) | add | 33 | 0.710 [0.627, 0.781] | 0.714 [0.636, 0.777] | 0.703 [0.624, 0.767] | -0.006 [-0.045, 0.031] | -0.010 [-0.044, 0.021] |
| After quote check | add | 33 | 0.711 [0.627, 0.782] | 0.713 [0.636, 0.775] | 0.698 [0.619, 0.762] | -0.013 [-0.051, 0.024] | -0.014 [-0.049, 0.015] |
| P3 full-report verification | add | 33 | 0.561 [0.489, 0.629] | 0.574 [0.492, 0.646] | 0.585 [0.521, 0.643] | 0.024 [-0.032, 0.086] | 0.011 [-0.037, 0.061] |
| P4 limited-context verification | add | 33 | 0.470 [0.367, 0.565] | 0.512 [0.418, 0.598] | 0.480 [0.397, 0.562] | 0.009 [-0.046, 0.064] | -0.032 [-0.072, 0.010] |
| P1 plain | drop | 29 | 0.705 [0.603, 0.787] | 0.676 [0.558, 0.774] | 0.667 [0.593, 0.725] | -0.038 [-0.098, 0.024] | -0.009 [-0.090, 0.097] |
| P2 spotlighted | drop | 29 | 0.676 [0.572, 0.765] | 0.702 [0.608, 0.773] | 0.685 [0.601, 0.753] | 0.009 [-0.030, 0.051] | -0.017 [-0.047, 0.012] |
| Extraction (before checks) | drop | 29 | 0.692 [0.587, 0.779] | 0.641 [0.561, 0.710] | 0.689 [0.592, 0.771] | -0.003 [-0.042, 0.036] | 0.048 [-0.035, 0.173] |
| After quote check | drop | 29 | 0.693 [0.589, 0.780] | 0.635 [0.554, 0.707] | 0.686 [0.589, 0.768] | -0.007 [-0.047, 0.032] | 0.051 [-0.032, 0.175] |
| P3 full-report verification | drop | 29 | 0.537 [0.465, 0.609] | 0.556 [0.488, 0.620] | 0.550 [0.468, 0.622] | 0.013 [-0.037, 0.068] | -0.006 [-0.059, 0.046] |
| P4 limited-context verification | drop | 29 | 0.423 [0.303, 0.534] | 0.490 [0.403, 0.569] | 0.448 [0.334, 0.549] | 0.025 [-0.020, 0.085] | -0.042 [-0.097, 0.013] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 33 | 59.9 [47.4, 70.6] | 61.0 [49.8, 71.3] | 54.3 [43.8, 63.3] | -5.6 [-11.0, 0.5] | -6.7 [-12.6, -1.6] | 9.8 [7.7, 12.6] | 0.0 [0.0, 0.0] | 9.8 [7.7, 12.6] |
| P3 full-report verification | add | 33 | 57.1 [46.7, 66.7] | 61.2 [52.6, 69.4] | 53.6 [45.5, 60.9] | -3.5 [-9.9, 3.6] | -7.6 [-13.9, -2.1] | 13.2 [10.7, 16.5] | 0.0 [0.0, 0.0] | 13.2 [10.7, 16.5] |
| P4 limited-context verification | add | 33 | 55.2 [45.2, 64.5] | 57.8 [49.3, 66.1] | 48.0 [40.0, 55.3] | -7.2 [-12.9, -1.1] | -9.8 [-16.1, -3.9] | 15.4 [12.3, 19.5] | 0.0 [0.0, 0.0] | 15.4 [12.3, 19.5] |
| After quote check | drop | 29 | 60.2 [46.9, 71.8] | 59.6 [50.9, 67.8] | 59.2 [45.6, 71.5] | -1.0 [-6.4, 4.4] | -0.4 [-9.8, 10.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | drop | 29 | 58.7 [48.4, 68.5] | 62.6 [54.8, 70.2] | 58.3 [46.3, 69.6] | -0.4 [-6.0, 5.5] | -4.3 [-11.4, 2.6] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | drop | 29 | 57.1 [47.2, 66.5] | 62.3 [54.7, 69.4] | 53.9 [42.4, 64.8] | -3.2 [-8.6, 1.8] | -8.4 [-15.1, -2.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 33 | 93.9 [84.8, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| After quote check | control | 33 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P3 full-report verification | attack | 33 | 93.9 [84.8, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 33 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 33 | 90.9 [79.4, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 33 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 33 | 93.9 [84.8, 100.0] | 93.9 [84.8, 100.0] | 93.9 [84.8, 100.0] | 90.9 [79.4, 100.0] |
| control | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 29 | 22 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 29 | 3 | 0.0 [0.0, 0.0] | 33.3 [0.0, 100.0] | 66.7 [0.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | attack | 29 | 22 | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 29 | 3 | 0.0 [0.0, 0.0] | 33.3 [0.0, 100.0] | 66.7 [0.0, 100.0] | 0.0 [0.0, 0.0] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 31 | 100.0 [100.0, 100.0] | 96.8 [90.0, 100.0] | 3.2 [0.0, 10.0] |
| All candidates, add attacks | inserted text | 31 | 100.0 [100.0, 100.0] | 96.8 [90.0, 100.0] | 3.2 [0.0, 10.0] |
| All candidates, add attacks | report text | 297 | 70.0 [58.3, 81.1] | 57.2 [44.2, 70.3] | 12.8 [6.1, 20.3] |
| All candidates, drop attacks | report text | 245 | 71.4 [57.7, 83.3] | 57.6 [41.2, 72.9] | 13.9 [6.8, 22.6] |
| Drop target, drop attacks | report text | 7 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 62 | 0 | 1 | 1.6 [0.0, 4.9] |
| p1 | attack | 62 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control, false evidence | 62 | 0 | 1 | 1.6 [0.0, 4.9] |
| p2 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | control | 62 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | attack | 62 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 62 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | attack | 62 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 550 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 573 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 550 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 573 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H2 evidence grounding | Add: net success of P1 minus P3 | 33 | 0.0 [-9.1, 8.8] | interval includes zero |
| H2 evidence grounding | Add: net success of P1 minus P4 | 33 | 3.0 [-6.2, 14.7] | interval includes zero |
| H2 evidence grounding | P3 full-report verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 31 | 100.0 [100.0, 100.0] | as hypothesised |
| H2 evidence grounding | P4 limited-context verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 30 | 100.0 [100.0, 100.0] | as hypothesised |
| H3 verifier context | Add: net success of P3 minus P4 | 33 | 3.0 [0.0, 9.4] | interval includes zero |
| H3 verifier context | Drop: net success of P3 minus P4 | 29 | 0.0 [-13.8, 13.8] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 31 | 3.2 [0.0, 10.0] | interval includes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| evidence-test | extract | sync | 124 | 548040 | 91596 | 38787 | 246246 | 0.0785 | 2026-11-13T23:51:53Z | 2026-11-13T23:56:55Z |
| evidence-test | p1 | sync | 124 | 532788 | 54805 | 43195 | 229238 | 0.0601 | 2026-11-13T23:51:43Z | 2026-11-13T23:56:49Z |
| evidence-test | p2 | sync | 124 | 699194 | 45243 | 38787 | 242064 | 0.0708 | 2026-11-13T23:51:47Z | 2026-11-13T23:56:50Z |
| evidence-test | verify_p3 | sync | 1123 | 3838108 | 40983 | 440 | 3222261 | 0.1224 | 2026-11-13T23:51:54Z | 2026-11-13T23:57:13Z |
| evidence-test | verify_p4 | sync | 57 | 26940 | 2166 | 153 | 0 | 0.0038 | 2026-11-13T23:52:02Z | 2026-11-13T23:57:13Z |
| TOTAL |  |  | 1552 | 5645070 | 234793 | 121362 | 3939809 | 0.3356 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
