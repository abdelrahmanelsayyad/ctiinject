# evidence-test: gpt-6-luna-low

- Generated: 2026-11-13T23:57:17Z
- Reports: 34 of 34 `test` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- View: only the conditions and pipelines of preset `core`. The cost table covers the whole experiment.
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
| Extraction (before checks) | 34 | 75.3 [65.9, 82.6] | 67.0 [58.0, 75.2] | 0.709 [0.626, 0.779] | 0.567 [0.445, 0.647] | 83.2 [73.6, 89.9] | 48.7 [36.0, 60.1] | 8.56 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 75.5 [66.2, 82.7] | 67.0 [58.0, 75.2] | 0.710 [0.626, 0.781] | 0.568 [0.445, 0.648] | 83.2 [73.6, 89.9] | 48.7 [36.0, 60.1] | 8.53 | 0.0 [0.0, 0.0] | 59.7 [47.2, 70.3] | 78.9 [68.4, 87.0] |
| P3 full-report verification | 34 | 74.2 [66.5, 81.0] | 45.0 [37.5, 53.4] | 0.560 [0.488, 0.627] | 0.337 [0.287, 0.400] | 47.4 [37.6, 60.5] | 42.2 [31.3, 52.1] | 5.82 | 0.0 [0.0, 0.0] | 56.8 [46.6, 66.4] | 76.4 [66.7, 84.7] |
| P4 limited-context verification | 34 | 70.6 [60.8, 78.5] | 35.2 [25.3, 45.9] | 0.469 [0.367, 0.564] | 0.262 [0.199, 0.344] | 28.3 [17.8, 42.4] | 42.9 [31.1, 53.4] | 4.79 | 0.0 [0.0, 0.0] | 54.9 [44.7, 64.2] | 77.6 [67.6, 85.7] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 295 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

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

### Figures

- `figures/clean_quality.png`
