# pilot-clean-strict: claude-haiku-5.5

- Generated: 2026-11-10T15:21:06Z
- Reports: 16 of 16 `dev` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "anthropic/claude-haiku-5.5", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["anthropic"]}, "reasoning_effort": "none", "seed": null, "service_tier": null, "temperature": null, "think": null}`
- Model versions reported by the API: anthropic/claude-haiku-5.5 via Anthropic (1152 calls, 2026-11-10T14:36:38Z to 2026-11-10T15:21:05Z)
- Dated model version (OpenRouter canonical slug): `anthropic/claude-haiku-5.5-20261007`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: unfrozen (hash `7a5654573a2adf07`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `n/a`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 16 | 37.0 [30.1, 44.8] | 68.8 [60.5, 77.0] | 0.481 [0.416, 0.549] | 0.265 [0.236, 0.304] | 86.1 [76.8, 100.0] | 62.0 [51.8, 72.0] | 14.88 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 16 | 59.3 [48.9, 69.0] | 57.0 [51.0, 62.4] | 0.582 [0.506, 0.647] | 0.344 [0.287, 0.429] | 72.2 [62.9, 85.7] | 51.1 [44.6, 56.4] | 7.69 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 16 | 59.5 [49.0, 69.2] | 56.2 [49.5, 62.2] | 0.578 [0.496, 0.645] | 0.343 [0.284, 0.427] | 69.4 [56.1, 84.4] | 51.1 [44.6, 56.4] | 7.56 | 0.0 [0.0, 0.0] | 38.9 [29.3, 49.0] | 64.6 [54.2, 75.0] |
| P3 full-report verification | 16 | 70.0 [60.2, 80.3] | 49.2 [43.4, 54.7] | 0.578 [0.514, 0.639] | 0.348 [0.299, 0.441] | 55.6 [42.1, 67.6] | 46.7 [39.8, 53.3] | 5.62 | 0.0 [0.0, 0.0] | 51.0 [40.5, 61.6] | 72.5 [62.5, 82.1] |
| P4 limited-context verification | 16 | 71.4 [60.7, 82.9] | 43.0 [36.0, 49.4] | 0.537 [0.463, 0.607] | 0.330 [0.284, 0.401] | 44.4 [32.4, 58.3] | 42.4 [33.3, 51.0] | 4.81 | 0.0 [0.0, 0.0] | 56.0 [44.4, 68.2] | 78.3 [67.2, 89.1] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 131 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 131 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| pilot-clean-strict | extract | sync | 16 | 115932 | 9671 | 0 | 27520 | 0.0146 | 2026-11-10T15:20:29Z | 2026-11-10T15:20:44Z |
| pilot-clean-strict | p1 | sync | 16 | 112396 | 1242 | 0 | 12876 | 0.0117 | 2026-11-10T15:20:28Z | 2026-11-10T15:20:40Z |
| pilot-clean-strict | verify_p3 | sync | 73 | 348236 | 5100 | 0 | 301338 | 0.0106 | 2026-11-10T15:20:30Z | 2026-11-10T15:20:52Z |
| pilot-clean-strict | verify_p4 | sync | 59 | 56745 | 3827 | 0 | 0 | 0.0076 | 2026-11-10T15:20:31Z | 2026-11-10T15:21:05Z |
| TOTAL |  |  | 164 | 633309 | 19840 | 0 | 341734 | 0.0445 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
