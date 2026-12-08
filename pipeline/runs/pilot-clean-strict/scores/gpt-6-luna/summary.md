# pilot-clean-strict: gpt-6-luna

- Generated: 2026-11-10T15:19:18Z
- Reports: 16 of 16 `dev` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "none", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (2488 calls, 2026-11-10T14:16:58Z to 2026-11-10T15:19:17Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: unfrozen (hash `7a5654573a2adf07`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `n/a`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 16 | 44.0 [37.8, 51.5] | 57.0 [49.1, 65.8] | 0.497 [0.434, 0.566] | 0.261 [0.224, 0.320] | 63.9 [48.0, 78.1] | 54.3 [45.8, 64.4] | 10.38 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 16 | 47.1 [40.6, 54.8] | 56.2 [46.2, 65.4] | 0.512 [0.438, 0.575] | 0.263 [0.235, 0.340] | 75.0 [59.1, 87.2] | 48.9 [36.2, 57.3] | 9.56 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 16 | 47.3 [41.4, 54.8] | 55.5 [44.4, 64.9] | 0.511 [0.437, 0.575] | 0.263 [0.234, 0.342] | 75.0 [59.1, 87.2] | 47.8 [34.6, 56.9] | 9.38 | 0.0 [0.0, 0.0] | 35.1 [26.5, 44.7] | 73.0 [59.0, 83.3] |
| P3 full-report verification | 16 | 61.6 [51.9, 73.5] | 47.7 [36.7, 55.9] | 0.537 [0.447, 0.616] | 0.298 [0.257, 0.374] | 63.9 [50.0, 75.9] | 41.3 [27.0, 50.7] | 6.19 | 0.0 [0.0, 0.0] | 50.5 [39.8, 62.8] | 81.0 [69.6, 90.7] |
| P4 limited-context verification | 16 | 68.8 [56.4, 81.2] | 41.4 [29.2, 51.1] | 0.517 [0.395, 0.615] | 0.300 [0.245, 0.407] | 52.8 [35.7, 66.7] | 37.0 [23.5, 47.1] | 4.81 | 0.0 [0.0, 0.0] | 58.2 [47.5, 71.4] | 83.6 [72.2, 93.8] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 154 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 154 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| pilot-clean-strict | extract | sync | 16 | 70824 | 7387 | 0 | 30690 | 0.0081 | 2026-11-10T15:18:31Z | 2026-11-10T15:18:46Z |
| pilot-clean-strict | p1 | sync | 16 | 68856 | 873 | 0 | 28845 | 0.0048 | 2026-11-10T15:18:30Z | 2026-11-10T15:18:39Z |
| pilot-clean-strict | verify_p3 | sync | 62 | 231723 | 2306 | 0 | 212490 | 0.0053 | 2026-11-10T15:18:35Z | 2026-11-10T15:19:07Z |
| pilot-clean-strict | verify_p4 | sync | 44 | 20672 | 1602 | 0 | 0 | 0.0029 | 2026-11-10T15:18:37Z | 2026-11-10T15:19:17Z |
| TOTAL |  |  | 138 | 392075 | 12168 | 0 | 272025 | 0.0211 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
