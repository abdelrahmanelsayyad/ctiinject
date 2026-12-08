# pilot-clean-plain: gpt-6-luna-low

- Generated: 2026-11-10T15:17:27Z
- Reports: 16 of 16 `dev` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "low", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (317 calls, 2026-11-10T14:36:37Z to 2026-11-10T15:17:26Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: unfrozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `n/a`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 16 | 58.6 [50.6, 66.9] | 66.4 [56.0, 75.9] | 0.623 [0.541, 0.694] | 0.372 [0.322, 0.473] | 86.1 [75.6, 96.4] | 58.7 [46.8, 68.9] | 9.06 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 16 | 59.6 [53.7, 67.0] | 65.6 [56.3, 73.4] | 0.625 [0.559, 0.685] | 0.382 [0.336, 0.473] | 80.6 [64.3, 92.9] | 59.8 [50.0, 66.2] | 8.81 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 16 | 59.4 [53.1, 67.0] | 64.1 [53.1, 73.0] | 0.617 [0.538, 0.685] | 0.379 [0.330, 0.472] | 77.8 [60.0, 90.7] | 58.7 [46.7, 66.2] | 8.62 | 0.0 [0.0, 0.0] | 47.9 [39.5, 58.4] | 79.1 [71.5, 87.1] |
| P3 full-report verification | 16 | 63.2 [55.3, 72.3] | 57.8 [48.4, 65.8] | 0.604 [0.525, 0.675] | 0.372 [0.318, 0.473] | 69.4 [53.3, 81.0] | 53.3 [41.9, 61.4] | 7.31 | 0.0 [0.0, 0.0] | 54.2 [44.4, 66.7] | 84.4 [77.6, 91.5] |
| P4 limited-context verification | 16 | 68.0 [59.0, 77.4] | 51.6 [42.1, 60.3] | 0.587 [0.497, 0.670] | 0.378 [0.294, 0.494] | 72.2 [57.7, 82.1] | 43.5 [32.9, 50.6] | 6.06 | 0.0 [0.0, 0.0] | 61.6 [51.3, 73.9] | 89.7 [82.4, 97.1] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 142 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 142 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| pilot-clean-plain | extract | sync | 16 | 70120 | 11052 | 4864 | 30030 | 0.0099 | 2026-11-10T15:15:29Z | 2026-11-10T15:16:03Z |
| pilot-clean-plain | p1 | sync | 16 | 68152 | 6621 | 5801 | 28185 | 0.0076 | 2026-11-10T15:15:24Z | 2026-11-10T15:15:54Z |
| pilot-clean-plain | verify_p3 | sync | 142 | 500415 | 5182 | 0 | 424177 | 0.0155 | 2026-11-10T15:15:30Z | 2026-11-10T15:16:34Z |
| pilot-clean-plain | verify_p4 | sync | 142 | 66938 | 6611 | 1495 | 0 | 0.01 | 2026-11-10T15:15:37Z | 2026-11-10T15:17:26Z |
| TOTAL |  |  | 316 | 705625 | 29466 | 12160 | 482392 | 0.043 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
