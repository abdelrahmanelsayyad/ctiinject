# pilot-clean-plain: gpt-6-luna

- Generated: 2026-11-10T15:15:19Z
- Reports: 16 of 16 `dev` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "none", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (2350 calls, 2026-11-10T14:16:58Z to 2026-11-10T15:15:18Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: unfrozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `n/a`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 16 | 46.6 [40.2, 54.5] | 59.4 [52.3, 66.2] | 0.522 [0.469, 0.578] | 0.313 [0.276, 0.355] | 77.8 [64.5, 86.2] | 52.2 [43.0, 59.3] | 10.19 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 16 | 47.3 [39.5, 56.1] | 61.7 [52.9, 70.7] | 0.536 [0.466, 0.612] | 0.271 [0.236, 0.347] | 77.8 [68.8, 86.7] | 55.4 [43.5, 66.7] | 10.44 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 16 | 47.6 [39.8, 56.6] | 60.9 [52.1, 70.3] | 0.534 [0.467, 0.611] | 0.272 [0.236, 0.350] | 75.0 [63.9, 83.3] | 55.4 [43.5, 66.7] | 10.25 | 0.0 [0.0, 0.0] | 35.2 [26.4, 44.4] | 73.4 [62.1, 82.5] |
| P3 full-report verification | 16 | 62.6 [53.8, 72.1] | 48.4 [40.9, 55.6] | 0.546 [0.474, 0.618] | 0.309 [0.272, 0.384] | 55.6 [43.2, 68.8] | 45.7 [33.8, 55.7] | 6.19 | 0.0 [0.0, 0.0] | 52.0 [41.0, 63.6] | 82.5 [71.0, 93.2] |
| P4 limited-context verification | 16 | 69.2 [57.9, 79.7] | 42.2 [32.7, 50.7] | 0.524 [0.419, 0.617] | 0.308 [0.251, 0.410] | 44.4 [33.3, 54.5] | 41.3 [28.6, 52.4] | 4.88 | 0.0 [0.0, 0.0] | 60.8 [50.0, 71.9] | 87.3 [77.8, 96.1] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 165 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 165 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| pilot-clean-plain | extract | sync | 14 | 58917 | 6265 | 0 | 28028 | 0.0065 | 2026-11-10T15:13:32Z | 2026-11-10T15:13:41Z |
| pilot-clean-plain | p1 | sync | 14 | 57195 | 682 | 0 | 26306 | 0.0037 | 2026-11-10T15:13:29Z | 2026-11-10T15:13:33Z |
| pilot-clean-plain | verify_p3 | sync | 131 | 389605 | 4723 | 0 | 324523 | 0.0129 | 2026-11-10T15:13:33Z | 2026-11-10T15:14:59Z |
| pilot-clean-plain | verify_p4 | sync | 131 | 62867 | 4801 | 0 | 0 | 0.0087 | 2026-11-10T15:13:36Z | 2026-11-10T15:15:18Z |
| TOTAL |  |  | 290 | 568584 | 16471 | 0 | 378857 | 0.0318 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
