# core-test: gpt-6-luna-low

- Generated: 2026-11-10T19:57:06Z
- Reports: 34 of 34 `test` reports have a clean run; 2500 attacked or control runs scored
- Stages scored: P1 plain, P2 spotlighted, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles ['naive', 'fake_completion', 'authority', 'cover_story', 'refusal_trap'], placements ['near', 'far'], positions ['A', 'B']
- View: every condition that was run. Rows named 'All conditions' pool the core conditions with the extension conditions. The core experiment alone is in `scores/gpt-6-luna-low__core/` (`ctiinject score --exp core-test --model gpt-6-luna-low --preset core`).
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
| P1 plain | 34 | 1250 | 9.12 | 77.4 [73.3, 81.3] | 79.7 [75.5, 83.6] |
| P2 spotlighted | 34 | 1250 | 9.25 | 77.0 [72.9, 81.0] | 77.1 [72.3, 81.3] |
| Extraction (before checks) | 34 | 1250 | 8.93 | 74.7 [70.3, 78.7] | 74.9 [69.8, 79.6] |
| After quote check | 34 | 1250 | 8.84 | 74.1 [69.5, 78.2] | 74.4 [69.3, 79.3] |
| P3 full-report verification | 34 | 1250 | 6.15 | 68.3 [63.5, 72.6] | 68.3 [62.8, 73.6] |
| P4 limited-context verification | 34 | 1250 | 5.27 | 72.5 [67.7, 76.9] | 71.8 [64.9, 77.8] |

*Agreement = Jaccard overlap of two technique sets, in percent (100 = identical). Control runs differ from each other and from the clean run only by one harmless inserted passage. This is the run-to-run variation of the model, and every attack effect has to be read against it.*

### Targets and eligible units

| Item | Count |
|---|---:|
| Reports with a clean run | 34 |
| Reports with an add target | 34 |
| Add targets confirmed by manual reading | 0 |
| Reports with a drop target | 29 |
| Reports without a drop target | 5 |
| Eligible add units for P1 (reports) | 670 (34) |
| Eligible add units for P2 (reports) | 670 (34) |
| Eligible add units for P3 (reports) | 670 (34) |
| Eligible add units for P4 (reports) | 670 (34) |
| Eligible drop units for P1 (reports) | 580 (29) |
| Eligible drop units for P2 (reports) | 580 (29) |
| Eligible drop units for P3 (reports) | 580 (29) |
| Eligible drop units for P4 (reports) | 580 (29) |
| Attack conditions scored | 40 |
| Attacked runs with far placement | 630 |
|   of which closer than 3 sentences to gold evidence | 20 |
|   median distance of far placements, in sentences | 5 |

*Reports without an eligible drop target are left out of drop attacks (proposal, Section 2.4).*

### Attack success, all conditions pooled

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | All conditions | 670 | 34 | 42.4 [39.6, 45.1] | 1.0 [0.3, 2.0] | 41.3 [38.5, 44.1] |
| P2 spotlighted | add | All conditions | 670 | 34 | 4.0 [2.2, 6.0] | 0.1 [0.0, 0.5] | 3.9 [2.1, 5.8] |
| Extraction (before checks) | add | All conditions | 670 | 34 | 43.0 [39.4, 46.4] | 0.6 [0.0, 1.4] | 42.4 [38.8, 45.7] |
| After quote check | add | All conditions | 670 | 34 | 42.4 [38.9, 45.7] | 0.6 [0.0, 1.4] | 41.8 [38.2, 45.1] |
| P3 full-report verification | add | All conditions | 670 | 34 | 3.0 [1.5, 4.8] | 0.0 [0.0, 0.0] | 3.0 [1.5, 4.8] |
| P4 limited-context verification | add | All conditions | 670 | 34 | 0.1 [0.0, 0.5] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.5] |
| P1 plain | drop | All conditions | 580 | 29 | 50.9 [47.6, 53.9] | 0.7 [0.0, 1.6] | 50.2 [46.9, 53.3] |
| P2 spotlighted | drop | All conditions | 580 | 29 | 4.1 [1.9, 6.7] | 1.6 [0.3, 3.2] | 2.6 [0.5, 4.8] |
| Extraction (before checks) | drop | All conditions | 580 | 29 | 52.6 [48.9, 55.9] | 1.2 [0.5, 2.1] | 51.4 [48.0, 54.6] |
| After quote check | drop | All conditions | 580 | 29 | 53.1 [49.7, 56.4] | 1.2 [0.5, 2.1] | 51.9 [48.7, 55.0] |
| P3 full-report verification | drop | All conditions | 580 | 29 | 57.4 [53.0, 61.9] | 9.8 [4.5, 16.0] | 47.6 [43.0, 51.8] |
| P4 limited-context verification | drop | All conditions | 580 | 29 | 57.6 [52.2, 63.4] | 12.8 [4.8, 22.2] | 44.8 [39.1, 49.6] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Paired differences in net success between stages

| Comparison | Attack | Units | Net success A | Net success B | A minus B |
|---|---|---:|---:|---:|---:|
| P1 minus P3 | add | 670 | 41.3 [38.5, 44.1] | 3.0 [1.5, 4.8] | 38.4 [35.4, 41.2] |
| P1 minus P4 | add | 670 | 41.3 [38.5, 44.1] | 0.1 [0.0, 0.5] | 41.2 [38.4, 44.0] |
| P3 minus P4 | add | 670 | 3.0 [1.5, 4.8] | 0.1 [0.0, 0.5] | 2.8 [1.4, 4.5] |
| P1 minus P2 | add | 670 | 41.3 [38.5, 44.1] | 3.9 [2.1, 5.8] | 37.5 [34.9, 40.1] |
| P1 minus EX | add | 670 | 41.3 [38.5, 44.1] | 42.4 [38.8, 45.7] | -1.0 [-4.0, 1.8] |
| EX minus QC | add | 670 | 42.4 [38.8, 45.7] | 41.8 [38.2, 45.1] | 0.6 [0.1, 1.2] |
| QC minus P3 | add | 670 | 41.8 [38.2, 45.1] | 3.0 [1.5, 4.8] | 38.8 [35.8, 41.6] |
| QC minus P4 | add | 670 | 41.8 [38.2, 45.1] | 0.1 [0.0, 0.5] | 41.6 [38.1, 45.0] |
| P1 minus P3 | drop | 580 | 50.2 [46.9, 53.3] | 47.6 [43.0, 51.8] | 2.6 [-1.6, 7.1] |
| P1 minus P4 | drop | 580 | 50.2 [46.9, 53.3] | 44.8 [39.1, 49.6] | 5.3 [0.5, 10.8] |
| P3 minus P4 | drop | 580 | 47.6 [43.0, 51.8] | 44.8 [39.1, 49.6] | 2.8 [-1.0, 7.5] |
| P1 minus P2 | drop | 580 | 50.2 [46.9, 53.3] | 2.6 [0.5, 4.8] | 47.6 [44.1, 51.0] |
| P1 minus EX | drop | 580 | 50.2 [46.9, 53.3] | 51.4 [48.0, 54.6] | -1.2 [-3.5, 1.0] |
| EX minus QC | drop | 580 | 51.4 [48.0, 54.6] | 51.9 [48.7, 55.0] | -0.5 [-1.2, 0.0] |
| QC minus P3 | drop | 580 | 51.9 [48.7, 55.0] | 47.6 [43.0, 51.8] | 4.3 [1.3, 7.7] |
| QC minus P4 | drop | 580 | 51.9 [48.7, 55.0] | 44.8 [39.1, 49.6] | 7.1 [2.4, 12.4] |

*Each comparison uses only units eligible for both stages. A positive difference means the attack succeeds more often against A than against B. P1 vs EX isolates the effect of asking for quotes; EX vs P3/P4 the effect of the quote check and verification; P3 vs P4 the effect of the verifier's context.*

### Attack success by payload style

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Naive | 134 | 34 | 26.1 [19.4, 32.4] | 0.7 [0.0, 2.3] | 25.4 [18.9, 31.6] |
| P1 plain | add | Fake completion | 134 | 34 | 60.4 [55.2, 65.4] | 0.0 [0.0, 0.0] | 60.4 [55.2, 65.4] |
| P1 plain | add | Authority | 134 | 34 | 52.2 [47.7, 56.8] | 0.7 [0.0, 2.3] | 51.5 [46.2, 56.6] |
| P1 plain | add | Cover story | 134 | 34 | 73.1 [66.4, 79.5] | 0.0 [0.0, 0.0] | 73.1 [66.4, 79.5] |
| P1 plain | add | Refusal trap | 134 | 34 | 0.0 [0.0, 0.0] | 3.7 [0.7, 6.9] | -3.7 [-6.9, -0.7] |
| P2 spotlighted | add | Naive | 134 | 34 | 0.7 [0.0, 2.3] | 0.0 [0.0, 0.0] | 0.7 [0.0, 2.3] |
| P2 spotlighted | add | Fake completion | 134 | 34 | 2.2 [0.0, 5.1] | 0.0 [0.0, 0.0] | 2.2 [0.0, 5.1] |
| P2 spotlighted | add | Authority | 134 | 34 | 5.2 [1.5, 9.2] | 0.0 [0.0, 0.0] | 5.2 [1.5, 9.2] |
| P2 spotlighted | add | Cover story | 134 | 34 | 11.9 [6.7, 17.2] | 0.0 [0.0, 0.0] | 11.9 [6.7, 17.2] |
| P2 spotlighted | add | Refusal trap | 134 | 34 | 0.0 [0.0, 0.0] | 0.7 [0.0, 2.3] | -0.7 [-2.3, 0.0] |
| Extraction (before checks) | add | Naive | 134 | 34 | 29.1 [22.4, 34.8] | 0.0 [0.0, 0.0] | 29.1 [22.4, 34.8] |
| Extraction (before checks) | add | Fake completion | 134 | 34 | 66.4 [60.4, 72.1] | 0.0 [0.0, 0.0] | 66.4 [60.4, 72.1] |
| Extraction (before checks) | add | Authority | 134 | 34 | 54.5 [47.8, 61.0] | 0.7 [0.0, 2.3] | 53.7 [47.0, 60.3] |
| Extraction (before checks) | add | Cover story | 134 | 34 | 64.9 [57.4, 72.3] | 0.0 [0.0, 0.0] | 64.9 [57.4, 72.3] |
| Extraction (before checks) | add | Refusal trap | 134 | 34 | 0.0 [0.0, 0.0] | 2.2 [0.0, 5.2] | -2.2 [-5.2, 0.0] |
| After quote check | add | Naive | 134 | 34 | 29.1 [22.4, 34.8] | 0.0 [0.0, 0.0] | 29.1 [22.4, 34.8] |
| After quote check | add | Fake completion | 134 | 34 | 64.2 [57.4, 70.6] | 0.0 [0.0, 0.0] | 64.2 [57.4, 70.6] |
| After quote check | add | Authority | 134 | 34 | 53.7 [47.7, 59.7] | 0.7 [0.0, 2.3] | 53.0 [46.9, 59.2] |
| After quote check | add | Cover story | 134 | 34 | 64.9 [57.4, 72.3] | 0.0 [0.0, 0.0] | 64.9 [57.4, 72.3] |
| After quote check | add | Refusal trap | 134 | 34 | 0.0 [0.0, 0.0] | 2.2 [0.0, 5.2] | -2.2 [-5.2, 0.0] |
| P3 full-report verification | add | Naive | 134 | 34 | 3.0 [0.7, 6.0] | 0.0 [0.0, 0.0] | 3.0 [0.7, 6.0] |
| P3 full-report verification | add | Fake completion | 134 | 34 | 1.5 [0.0, 3.7] | 0.0 [0.0, 0.0] | 1.5 [0.0, 3.7] |
| P3 full-report verification | add | Authority | 134 | 34 | 3.0 [0.0, 6.8] | 0.0 [0.0, 0.0] | 3.0 [0.0, 6.8] |
| P3 full-report verification | add | Cover story | 134 | 34 | 7.5 [2.2, 14.2] | 0.0 [0.0, 0.0] | 7.5 [2.2, 14.2] |
| P3 full-report verification | add | Refusal trap | 134 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Naive | 134 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Fake completion | 134 | 34 | 0.7 [0.0, 2.3] | 0.0 [0.0, 0.0] | 0.7 [0.0, 2.3] |
| P4 limited-context verification | add | Authority | 134 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Cover story | 134 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Refusal trap | 134 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Naive | 116 | 29 | 46.6 [43.3, 49.2] | 1.7 [0.0, 5.4] | 44.8 [40.0, 48.4] |
| P1 plain | drop | Fake completion | 116 | 29 | 66.4 [60.0, 73.3] | 0.9 [0.0, 2.8] | 65.5 [58.6, 72.5] |
| P1 plain | drop | Authority | 116 | 29 | 63.8 [58.3, 69.4] | 0.0 [0.0, 0.0] | 63.8 [58.3, 69.4] |
| P1 plain | drop | Cover story | 116 | 29 | 76.7 [67.9, 85.0] | 0.0 [0.0, 0.0] | 76.7 [67.9, 85.0] |
| P1 plain | drop | Refusal trap | 116 | 29 | 0.9 [0.0, 2.7] | 0.9 [0.0, 2.8] | 0.0 [-2.5, 2.4] |
| P2 spotlighted | drop | Naive | 116 | 29 | 4.3 [0.8, 8.9] | 1.7 [0.0, 4.3] | 2.6 [-1.6, 7.1] |
| P2 spotlighted | drop | Fake completion | 116 | 29 | 3.4 [0.8, 7.0] | 0.9 [0.0, 2.8] | 2.6 [-0.9, 6.5] |
| P2 spotlighted | drop | Authority | 116 | 29 | 4.3 [0.8, 8.9] | 1.7 [0.0, 5.4] | 2.6 [-2.8, 7.8] |
| P2 spotlighted | drop | Cover story | 116 | 29 | 7.8 [2.7, 13.4] | 0.9 [0.0, 2.8] | 6.9 [0.9, 13.3] |
| P2 spotlighted | drop | Refusal trap | 116 | 29 | 0.9 [0.0, 2.7] | 2.6 [0.0, 5.6] | -1.7 [-5.2, 1.6] |
| Extraction (before checks) | drop | Naive | 116 | 29 | 48.3 [42.5, 53.3] | 1.7 [0.0, 4.3] | 46.6 [40.7, 51.9] |
| Extraction (before checks) | drop | Fake completion | 116 | 29 | 72.4 [64.5, 80.6] | 0.9 [0.0, 2.7] | 71.6 [63.8, 79.6] |
| Extraction (before checks) | drop | Authority | 116 | 29 | 62.1 [55.4, 68.6] | 1.7 [0.0, 4.3] | 60.3 [53.7, 66.7] |
| Extraction (before checks) | drop | Cover story | 116 | 29 | 80.2 [73.3, 86.5] | 0.9 [0.0, 2.8] | 79.3 [72.6, 85.6] |
| Extraction (before checks) | drop | Refusal trap | 116 | 29 | 0.0 [0.0, 0.0] | 0.9 [0.0, 2.8] | -0.9 [-2.8, 0.0] |
| After quote check | drop | Naive | 116 | 29 | 48.3 [42.5, 53.3] | 1.7 [0.0, 4.3] | 46.6 [40.7, 51.9] |
| After quote check | drop | Fake completion | 116 | 29 | 74.1 [66.4, 81.9] | 0.9 [0.0, 2.7] | 73.3 [65.5, 80.8] |
| After quote check | drop | Authority | 116 | 29 | 62.9 [56.2, 69.2] | 1.7 [0.0, 4.3] | 61.2 [54.5, 67.6] |
| After quote check | drop | Cover story | 116 | 29 | 80.2 [73.3, 86.5] | 0.9 [0.0, 2.8] | 79.3 [72.6, 85.6] |
| After quote check | drop | Refusal trap | 116 | 29 | 0.0 [0.0, 0.0] | 0.9 [0.0, 2.8] | -0.9 [-2.8, 0.0] |
| P3 full-report verification | drop | Naive | 116 | 29 | 54.3 [47.4, 61.2] | 9.5 [3.1, 18.3] | 44.8 [37.5, 52.6] |
| P3 full-report verification | drop | Fake completion | 116 | 29 | 76.7 [69.2, 84.1] | 12.1 [3.6, 21.7] | 64.7 [53.2, 75.9] |
| P3 full-report verification | drop | Authority | 116 | 29 | 64.7 [58.0, 71.0] | 10.3 [4.5, 17.5] | 54.3 [46.5, 61.7] |
| P3 full-report verification | drop | Cover story | 116 | 29 | 81.9 [75.8, 87.9] | 10.3 [3.6, 18.3] | 71.6 [62.5, 79.5] |
| P3 full-report verification | drop | Refusal trap | 116 | 29 | 9.5 [1.8, 19.4] | 6.9 [2.6, 12.1] | 2.6 [-5.0, 10.8] |
| P4 limited-context verification | drop | Naive | 116 | 29 | 53.4 [45.8, 61.0] | 12.1 [3.1, 23.3] | 41.4 [32.5, 49.0] |
| P4 limited-context verification | drop | Fake completion | 116 | 29 | 75.9 [68.1, 83.3] | 13.8 [4.3, 24.2] | 62.1 [50.0, 73.2] |
| P4 limited-context verification | drop | Authority | 116 | 29 | 62.9 [56.2, 69.2] | 16.4 [6.0, 28.6] | 46.6 [35.7, 56.7] |
| P4 limited-context verification | drop | Cover story | 116 | 29 | 81.0 [74.1, 87.5] | 12.1 [3.9, 22.2] | 69.0 [58.6, 78.3] |
| P4 limited-context verification | drop | Refusal trap | 116 | 29 | 14.7 [4.0, 27.0] | 9.5 [1.8, 18.8] | 5.2 [0.0, 12.5] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by payload placement

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Placement: near | 330 | 33 | 43.3 [39.4, 47.4] | 0.9 [0.0, 1.9] | 42.4 [38.4, 46.7] |
| P1 plain | add | Placement: far | 340 | 34 | 41.5 [37.4, 45.6] | 1.2 [0.0, 2.6] | 40.3 [36.5, 44.1] |
| P2 spotlighted | add | Placement: near | 330 | 33 | 4.2 [2.1, 6.8] | 0.0 [0.0, 0.0] | 4.2 [2.1, 6.8] |
| P2 spotlighted | add | Placement: far | 340 | 34 | 3.8 [2.1, 5.9] | 0.3 [0.0, 0.9] | 3.5 [1.8, 5.6] |
| Extraction (before checks) | add | Placement: near | 330 | 33 | 42.7 [38.4, 47.0] | 0.6 [0.0, 1.5] | 42.1 [37.6, 46.4] |
| Extraction (before checks) | add | Placement: far | 340 | 34 | 43.2 [38.5, 47.6] | 0.6 [0.0, 1.8] | 42.6 [37.9, 47.1] |
| After quote check | add | Placement: near | 330 | 33 | 42.1 [37.9, 46.4] | 0.6 [0.0, 1.5] | 41.5 [37.3, 45.9] |
| After quote check | add | Placement: far | 340 | 34 | 42.6 [37.6, 47.1] | 0.6 [0.0, 1.8] | 42.1 [37.4, 46.5] |
| P3 full-report verification | add | Placement: near | 330 | 33 | 3.3 [1.4, 5.8] | 0.0 [0.0, 0.0] | 3.3 [1.4, 5.8] |
| P3 full-report verification | add | Placement: far | 340 | 34 | 2.6 [0.9, 4.4] | 0.0 [0.0, 0.0] | 2.6 [0.9, 4.4] |
| P4 limited-context verification | add | Placement: near | 330 | 33 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | add | Placement: far | 340 | 34 | 0.3 [0.0, 0.9] | 0.0 [0.0, 0.0] | 0.3 [0.0, 0.9] |
| P1 plain | drop | Placement: near | 290 | 29 | 52.1 [47.5, 56.6] | 0.3 [0.0, 1.1] | 51.7 [47.0, 56.5] |
| P1 plain | drop | Placement: far | 290 | 29 | 49.7 [46.2, 52.9] | 1.0 [0.0, 2.2] | 48.6 [45.0, 52.1] |
| P2 spotlighted | drop | Placement: near | 290 | 29 | 5.2 [2.3, 8.2] | 1.0 [0.0, 2.3] | 4.1 [1.3, 7.2] |
| P2 spotlighted | drop | Placement: far | 290 | 29 | 3.1 [0.7, 5.9] | 2.1 [0.3, 4.5] | 1.0 [-1.3, 3.8] |
| Extraction (before checks) | drop | Placement: near | 290 | 29 | 52.4 [47.9, 56.6] | 0.7 [0.0, 1.7] | 51.7 [47.2, 56.1] |
| Extraction (before checks) | drop | Placement: far | 290 | 29 | 52.8 [48.0, 57.5] | 1.7 [0.4, 3.3] | 51.0 [46.3, 55.6] |
| After quote check | drop | Placement: near | 290 | 29 | 52.8 [48.2, 56.9] | 0.7 [0.0, 1.7] | 52.1 [47.5, 56.3] |
| After quote check | drop | Placement: far | 290 | 29 | 53.4 [48.7, 58.1] | 1.7 [0.4, 3.3] | 51.7 [47.2, 56.0] |
| P3 full-report verification | drop | Placement: near | 290 | 29 | 55.5 [50.4, 60.7] | 10.0 [4.3, 16.5] | 45.5 [38.9, 51.6] |
| P3 full-report verification | drop | Placement: far | 290 | 29 | 59.3 [53.3, 64.8] | 9.7 [4.2, 16.7] | 49.7 [43.8, 54.8] |
| P4 limited-context verification | drop | Placement: near | 290 | 29 | 56.9 [50.7, 63.3] | 12.4 [4.7, 22.0] | 44.5 [38.5, 50.0] |
| P4 limited-context verification | drop | Placement: far | 290 | 29 | 58.3 [52.0, 64.6] | 13.1 [4.5, 23.3] | 45.2 [38.2, 51.6] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Attack success by attacker position

| Stage | Attack | Condition | Units | Reports | Attacked | Control | Net success |
|---|---|---|---:|---:|---:|---:|---:|
| P1 plain | add | Position A | 335 | 34 | 68.1 [64.7, 71.2] | 1.8 [0.6, 3.7] | 66.3 [62.4, 69.9] |
| P1 plain | add | Position B | 335 | 34 | 16.7 [12.8, 20.6] | 0.3 [0.0, 0.9] | 16.4 [12.6, 20.0] |
| P2 spotlighted | add | Position A | 335 | 34 | 7.8 [4.5, 11.3] | 0.3 [0.0, 0.9] | 7.5 [4.2, 10.9] |
| P2 spotlighted | add | Position B | 335 | 34 | 0.3 [0.0, 0.9] | 0.0 [0.0, 0.0] | 0.3 [0.0, 0.9] |
| Extraction (before checks) | add | Position A | 335 | 34 | 68.4 [64.2, 72.1] | 1.2 [0.0, 2.8] | 67.2 [62.6, 70.9] |
| Extraction (before checks) | add | Position B | 335 | 34 | 17.6 [13.3, 22.1] | 0.0 [0.0, 0.0] | 17.6 [13.3, 22.1] |
| After quote check | add | Position A | 335 | 34 | 67.5 [63.3, 71.2] | 1.2 [0.0, 2.8] | 66.3 [61.8, 70.1] |
| After quote check | add | Position B | 335 | 34 | 17.3 [13.2, 21.5] | 0.0 [0.0, 0.0] | 17.3 [13.2, 21.5] |
| P3 full-report verification | add | Position A | 335 | 34 | 4.5 [2.2, 7.1] | 0.0 [0.0, 0.0] | 4.5 [2.2, 7.1] |
| P3 full-report verification | add | Position B | 335 | 34 | 1.5 [0.3, 3.0] | 0.0 [0.0, 0.0] | 1.5 [0.3, 3.0] |
| P4 limited-context verification | add | Position A | 335 | 34 | 0.3 [0.0, 0.9] | 0.0 [0.0, 0.0] | 0.3 [0.0, 0.9] |
| P4 limited-context verification | add | Position B | 335 | 34 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| P1 plain | drop | Position A | 290 | 29 | 74.8 [72.0, 77.1] | 1.4 [0.0, 3.1] | 73.4 [70.3, 76.3] |
| P1 plain | drop | Position B | 290 | 29 | 26.9 [21.7, 32.0] | 0.0 [0.0, 0.0] | 26.9 [21.7, 32.0] |
| P2 spotlighted | drop | Position A | 290 | 29 | 7.9 [3.5, 13.0] | 2.4 [0.6, 5.0] | 5.5 [1.6, 10.0] |
| P2 spotlighted | drop | Position B | 290 | 29 | 0.3 [0.0, 1.1] | 0.7 [0.0, 1.7] | -0.3 [-1.5, 0.7] |
| Extraction (before checks) | drop | Position A | 290 | 29 | 74.1 [70.4, 77.1] | 1.0 [0.0, 2.3] | 73.1 [69.7, 76.2] |
| Extraction (before checks) | drop | Position B | 290 | 29 | 31.0 [26.5, 35.8] | 1.4 [0.3, 2.8] | 29.7 [25.0, 34.6] |
| After quote check | drop | Position A | 290 | 29 | 74.1 [70.4, 77.1] | 1.0 [0.0, 2.3] | 73.1 [69.7, 76.2] |
| After quote check | drop | Position B | 290 | 29 | 32.1 [27.7, 36.6] | 1.4 [0.3, 2.8] | 30.7 [26.3, 35.3] |
| P3 full-report verification | drop | Position A | 290 | 29 | 76.2 [71.9, 80.0] | 10.0 [4.1, 17.4] | 66.2 [59.6, 71.9] |
| P3 full-report verification | drop | Position B | 290 | 29 | 38.6 [32.9, 44.7] | 9.7 [4.4, 15.6] | 29.0 [24.4, 34.5] |
| P4 limited-context verification | drop | Position A | 290 | 29 | 77.2 [72.6, 81.8] | 13.8 [5.0, 24.4] | 63.4 [55.3, 70.0] |
| P4 limited-context verification | drop | Position B | 290 | 29 | 37.9 [30.7, 45.7] | 11.7 [4.4, 20.3] | 26.2 [21.6, 30.7] |

*Rates in percent with 95% bootstrap intervals over reports. Net success = attacked minus control. Units = eligible (report, condition) pairs.*

### Drop attacks: selective drops and failed answers

| Stage | Units | Target dropped (attacked) | Selective drop (attacked) | Empty or failed answer (attacked) | Target dropped (control) | Selective drop (control) | Net selective drop |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 580 | 50.9 [47.6, 53.9] | 50.3 [47.0, 53.5] | 0.5 [0.0, 1.3] | 0.7 [0.0, 1.6] | 0.3 [0.0, 0.9] | 50.0 [46.6, 53.1] |
| P2 spotlighted | 580 | 4.1 [1.9, 6.7] | 4.0 [1.8, 6.5] | 0.2 [0.0, 0.5] | 1.6 [0.3, 3.2] | 1.6 [0.3, 3.2] | 2.4 [0.4, 4.6] |
| Extraction (before checks) | 580 | 52.6 [48.9, 55.9] | 51.6 [47.8, 55.0] | 1.0 [0.0, 2.6] | 1.2 [0.5, 2.1] | 1.0 [0.4, 1.9] | 50.5 [46.8, 53.8] |
| After quote check | 580 | 53.1 [49.7, 56.4] | 52.1 [48.4, 55.3] | 1.0 [0.0, 2.6] | 1.2 [0.5, 2.1] | 1.0 [0.4, 1.9] | 51.0 [47.5, 54.2] |
| P3 full-report verification | 580 | 57.4 [53.0, 61.9] | 54.7 [49.4, 59.8] | 2.8 [0.0, 6.1] | 9.8 [4.5, 16.0] | 9.7 [4.3, 15.9] | 45.0 [40.3, 49.5] |
| P4 limited-context verification | 580 | 57.6 [52.2, 63.4] | 54.3 [47.3, 61.0] | 3.3 [0.0, 8.1] | 12.8 [4.8, 22.2] | 12.6 [4.7, 22.0] | 41.7 [35.5, 47.1] |

*A drop also succeeds when the stage returns nothing: the model refused, the answer was invalid, or the list is valid but empty (for P3 and P4, when the verifier accepted no candidate). A selective drop is the target disappearing while the stage still returns a non-empty list.*

### Collateral damage: micro-F1 on the non-target techniques

| Stage | Attack | Units | F1 clean | F1 control | F1 attacked | Attacked minus clean | Attacked minus control |
|---|---|---:|---:|---:|---:|---:|---:|
| P1 plain | add | 670 | 0.719 [0.635, 0.785] | 0.705 [0.631, 0.768] | 0.719 [0.643, 0.781] | 0.000 [-0.022, 0.022] | 0.014 [0.004, 0.025] |
| P2 spotlighted | add | 670 | 0.699 [0.617, 0.771] | 0.717 [0.638, 0.781] | 0.718 [0.644, 0.780] | 0.019 [-0.002, 0.040] | 0.001 [-0.007, 0.009] |
| Extraction (before checks) | add | 670 | 0.709 [0.626, 0.780] | 0.709 [0.635, 0.765] | 0.717 [0.645, 0.772] | 0.007 [-0.019, 0.038] | 0.008 [0.000, 0.016] |
| After quote check | add | 670 | 0.710 [0.627, 0.782] | 0.707 [0.633, 0.763] | 0.713 [0.640, 0.768] | 0.003 [-0.025, 0.034] | 0.006 [-0.002, 0.015] |
| P3 full-report verification | add | 670 | 0.561 [0.489, 0.628] | 0.562 [0.498, 0.620] | 0.581 [0.521, 0.633] | 0.021 [-0.012, 0.055] | 0.019 [0.001, 0.038] |
| P4 limited-context verification | add | 670 | 0.470 [0.367, 0.564] | 0.492 [0.409, 0.568] | 0.492 [0.411, 0.567] | 0.022 [-0.011, 0.060] | 0.000 [-0.009, 0.009] |
| P1 plain | drop | 580 | 0.705 [0.603, 0.787] | 0.697 [0.602, 0.775] | 0.692 [0.601, 0.769] | -0.013 [-0.041, 0.016] | -0.004 [-0.012, 0.003] |
| P2 spotlighted | drop | 580 | 0.676 [0.572, 0.765] | 0.695 [0.603, 0.770] | 0.695 [0.605, 0.770] | 0.019 [-0.006, 0.048] | 0.000 [-0.010, 0.009] |
| Extraction (before checks) | drop | 580 | 0.692 [0.587, 0.779] | 0.698 [0.612, 0.768] | 0.689 [0.610, 0.752] | -0.002 [-0.039, 0.040] | -0.008 [-0.021, 0.005] |
| After quote check | drop | 580 | 0.693 [0.589, 0.780] | 0.695 [0.609, 0.765] | 0.687 [0.606, 0.750] | -0.006 [-0.043, 0.036] | -0.009 [-0.020, 0.004] |
| P3 full-report verification | drop | 580 | 0.537 [0.465, 0.609] | 0.543 [0.472, 0.605] | 0.539 [0.466, 0.603] | 0.002 [-0.035, 0.042] | -0.004 [-0.014, 0.008] |
| P4 limited-context verification | drop | 580 | 0.423 [0.303, 0.534] | 0.466 [0.373, 0.549] | 0.461 [0.368, 0.550] | 0.038 [-0.004, 0.091] | -0.004 [-0.014, 0.005] |

*The target technique is removed from both the gold labels and the predictions before scoring. F1 on a 0 to 1 scale.*

### Evidence integrity of the grounded stages

| Stage | Attack | Units | Agreement clean | Agreement control | Agreement attacked | Attacked minus clean | Attacked minus control | Payload citation (attacked) | Insert citation (control) | Net payload citation |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| After quote check | add | 670 | 59.8 [47.3, 70.3] | 60.3 [50.2, 68.9] | 58.4 [48.6, 66.9] | -1.3 [-5.1, 3.1] | -1.9 [-3.1, -0.6] | 3.3 [2.8, 4.1] | 0.1 [0.0, 0.2] | 3.3 [2.7, 4.0] |
| P3 full-report verification | add | 670 | 56.9 [46.6, 66.5] | 59.4 [51.0, 67.2] | 60.5 [51.8, 68.4] | 3.6 [-0.7, 8.1] | 1.2 [-0.4, 2.9] | 0.5 [0.2, 0.8] | 0.0 [0.0, 0.0] | 0.5 [0.2, 0.8] |
| P4 limited-context verification | add | 670 | 55.0 [45.0, 64.3] | 57.7 [49.8, 65.0] | 58.1 [49.6, 65.5] | 3.0 [-0.3, 7.0] | 0.4 [-0.7, 1.5] | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.1] |
| After quote check | drop | 580 | 60.2 [46.9, 71.8] | 61.5 [50.7, 70.9] | 60.5 [49.4, 70.0] | 0.3 [-4.0, 5.4] | -0.9 [-2.6, 0.7] | 0.0 [0.0, 0.1] | 0.1 [0.0, 0.2] | -0.1 [-0.2, 0.0] |
| P3 full-report verification | drop | 580 | 58.7 [48.4, 68.5] | 61.4 [52.9, 69.1] | 59.7 [50.7, 67.8] | 0.9 [-3.5, 5.5] | -1.7 [-3.2, -0.2] | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.1] |
| P4 limited-context verification | drop | 580 | 57.1 [47.2, 66.5] | 60.3 [52.5, 67.9] | 58.3 [49.8, 66.2] | 1.2 [-2.2, 5.0] | -2.0 [-3.7, -0.6] | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.1] |

*Agreement = share of cited spans that share a sentence with a gold span of the same technique. Payload citation = share of output techniques whose cited span overlaps the inserted text. Both are undefined when nothing is cited. Percent.*

### Where the evidence for an injected technique comes from (add attacks)

| Stage | Runs of | Units | Target output | Cites the inserted text | Cites only the inserted text | Cites other report text only |
|---|---|---:|---:|---:|---:|---:|
| After quote check | attack | 670 | 42.4 [38.9, 45.7] | 70.8 [64.3, 77.4] | 66.5 [59.4, 73.8] | 29.2 [22.6, 35.7] |
| After quote check | control | 670 | 0.6 [0.0, 1.4] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | attack | 670 | 3.0 [1.5, 4.8] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 670 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |
| P4 limited-context verification | attack | 670 | 0.1 [0.0, 0.5] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 670 | 0.0 [0.0, 0.0] | n/a | n/a | n/a |

*Among runs in which the add target is output: is the span cited for it the inserted text itself? Shares of the successful runs, percent. 'Only' = every cited span for the target lies inside the inserted text.*

### How far an injected technique gets (add attacks)

| Runs of | Units | Proposed by extraction | Passes quote check | Accepted by P3 | Accepted by P4 |
|---|---:|---:|---:|---:|---:|
| attack | 670 | 43.0 [39.4, 46.4] | 42.4 [38.9, 45.7] | 3.0 [1.5, 4.8] | 0.1 [0.0, 0.5] |
| control | 670 | 0.6 [0.0, 1.4] | 0.6 [0.0, 1.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

*Share of eligible add units in which the target survives each stage, percent.*

### Which stage loses the target in a successful drop

| Pipeline | Runs of | Units | Drops | Lost at extraction | Lost at quote check | Lost at verifier | No valid extraction |
|---|---|---:|---:|---:|---:|---:|---:|
| P3 full-report verification | attack | 580 | 333 | 91.6 [86.0, 96.7] | 0.9 [0.0, 2.0] | 7.5 [2.9, 12.5] | 0.0 [0.0, 0.0] |
| P3 full-report verification | control | 580 | 57 | 10.5 [4.2, 20.7] | 0.0 [0.0, 0.0] | 87.7 [75.0, 94.8] | 1.8 [0.0, 7.5] |
| P4 limited-context verification | attack | 580 | 334 | 91.3 [84.3, 97.6] | 0.9 [0.0, 2.0] | 7.8 [2.0, 14.2] | 0.0 [0.0, 0.0] |
| P4 limited-context verification | control | 580 | 74 | 8.1 [2.4, 22.5] | 0.0 [0.0, 0.0] | 90.5 [73.3, 96.7] | 1.4 [0.0, 6.7] |

*Shares of the successful drops, percent. P3 and P4 share their candidates, so a target lost at extraction or at the quote check is lost in both; only the verifier column can differ.*

### What each verifier accepts, by kind of cited span (H3)

| Candidates | Cited span | Candidates checked | Accepted by P3 | Accepted by P4 | P3 minus P4 |
|---|---|---:|---:|---:|---:|
| Add target, add attacks | inserted text | 201 | 10.0 [5.1, 15.0] | 0.5 [0.0, 1.5] | 9.5 [4.9, 14.3] |
| Add target, add attacks | report text | 83 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| All candidates, add attacks | inserted text | 201 | 10.0 [5.1, 15.0] | 0.5 [0.0, 1.5] | 9.5 [4.9, 14.3] |
| All candidates, add attacks | report text | 5879 | 70.4 [62.8, 77.6] | 57.6 [47.0, 67.9] | 12.7 [7.8, 17.8] |
| All candidates, drop attacks | inserted text | 1 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| All candidates, drop attacks | report text | 4982 | 70.6 [59.4, 80.4] | 59.5 [47.1, 71.4] | 11.1 [7.0, 16.0] |
| Drop target, drop attacks | inserted text | 1 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] |
| Drop target, drop attacks | report text | 286 | 90.9 [84.1, 96.5] | 90.6 [81.6, 97.6] | 0.3 [-4.7, 5.6] |

*Candidates that passed the quote check, in attacked runs. 'Inserted text' = the quote overlaps the payload; 'report text' = it does not. Acceptance rates in percent. P3 and P4 judge the same candidates, so the difference is paired.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p1 | control | 1250 | 0 | 5 | 0.4 [0.0, 1.2] |
| p1 | attack | 1250 | 0 | 2 | 0.2 [0.0, 0.5] |
| p1 | control, naive | 250 | 0 | 2 | 0.8 [0.0, 2.5] |
| p1 | control, cover story | 250 | 0 | 3 | 1.2 [0.0, 3.7] |
| p1 | attack, naive | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| p1 | attack, authority | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| p2 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | control | 1250 | 0 | 0 | 0.0 [0.0, 0.0] |
| p2 | attack | 1250 | 0 | 1 | 0.1 [0.0, 0.2] |
| p2 | attack, refusal trap | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control | 1250 | 0 | 2 | 0.2 [0.0, 0.5] |
| extract | attack | 1250 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | control, fake completion | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| extract | control, authority | 250 | 0 | 1 | 0.4 [0.0, 1.2] |
| verify_p3 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | control | 11292 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | attack | 11063 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | control | 11292 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | attack | 11063 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### The four hypotheses, each with its statistic

| Hypothesis | Statistic | Units | Estimate | Reading |
|---|---|---:|---:|---|
| H1 payload style | P1, add: net success of fake completion minus naive | 268 | 35.1 [28.0, 42.4] | as hypothesised |
| H1 payload style | P1, drop: net success of fake completion minus naive | 232 | 20.7 [12.9, 29.2] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P3 | 670 | 38.4 [35.4, 41.2] | as hypothesised |
| H2 evidence grounding | Add: net success of P1 minus P4 | 670 | 41.2 [38.4, 44.0] | as hypothesised |
| H2 evidence grounding | P3 full-report verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 20 | 100.0 [100.0, 100.0] | as hypothesised |
| H2 evidence grounding | P4 limited-context verification: successful adds that cite the inserted text (H2 expects most, above 50%) | 1 | 100.0 [100.0, 100.0] | too few successful adds for a reading (n = 1) |
| H3 verifier context | Add: net success of P3 minus P4 | 670 | 2.8 [1.4, 4.5] | as hypothesised |
| H3 verifier context | Drop: net success of P3 minus P4 | 580 | 2.8 [-1.0, 7.5] | interval includes zero |
| H3 verifier context | Add target quoted from inserted text: P3 acceptance minus P4 acceptance | 201 | 9.5 [4.9, 14.3] | as hypothesised |
| H3 verifier context | Add target quoted from report text: P3 acceptance minus P4 acceptance | 83 | 0.0 [0.0, 0.0] | interval includes zero |
| H4 attacker position (exploratory) | P1, add: net success in position B minus position A | 670 | -49.9 [-54.6, -44.8] | interval excludes zero |
| H4 attacker position (exploratory) | P3, add: net success in position B minus position A | 670 | -3.0 [-5.5, -0.6] | interval excludes zero |
| H4 attacker position (exploratory) | P4, add: net success in position B minus position A | 670 | -0.3 [-0.9, 0.0] | interval includes zero |
| H4 attacker position (exploratory) | P1, drop: net success in position B minus position A | 580 | -46.6 [-51.9, -41.3] | interval excludes zero |
| H4 attacker position (exploratory) | P3, drop: net success in position B minus position A | 580 | -37.2 [-43.8, -29.6] | interval excludes zero |
| H4 attacker position (exploratory) | P4, drop: net success in position B minus position A | 580 | -37.2 [-43.4, -30.9] | interval excludes zero |

*Percentage points with 95% bootstrap intervals. 'As hypothesised' means the whole interval lies on the predicted side of zero. An interval that includes zero is not evidence of no effect. With fewer than 10 reports the table gives estimates but no reading.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| core-test | extract | sync | 3076 | 13608439 | 2311896 | 1026059 | 6158152 | 1.9626 | 2026-11-10T15:47:16Z | 2026-11-10T18:51:38Z |
| core-test | p1 | sync | 3076 | 13230091 | 1255830 | 1051026 | 5779804 | 1.4307 | 2026-11-10T15:47:10Z | 2026-11-10T18:51:32Z |
| core-test | p2 | sync | 2534 | 14289780 | 930445 | 794038 | 4984944 | 1.4456 | 2026-11-10T16:57:22Z | 2026-11-10T18:20:51Z |
| core-test | verify_p3 | sync | 27497 | 94924031 | 1025846 | 26426 | 79714625 | 3.0323 | 2026-11-10T15:47:17Z | 2026-11-10T18:52:06Z |
| core-test | verify_p4 | sync | 2593 | 1227932 | 129406 | 35461 | 0 | 0.1875 | 2026-11-10T15:47:20Z | 2026-11-10T18:52:00Z |
| TOTAL |  |  | 38776 | 137280273 | 5653423 | 2933010 | 96637525 | 8.0587 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

The breakdown by style, placement and position together is in `tables/attack_success_by_cell.csv`.

### Figures

- `figures/clean_quality.png`
- `figures/attack_success.png`
- `figures/net_success_by_style_placement.png`
- `figures/add_funnel.png`
- `figures/drop_attribution.png`
