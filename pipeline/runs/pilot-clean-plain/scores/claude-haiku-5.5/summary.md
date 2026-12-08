# pilot-clean-plain: claude-haiku-5.5

- Generated: 2026-11-10T15:18:28Z
- Reports: 16 of 16 `dev` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "anthropic/claude-haiku-5.5", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["anthropic"]}, "reasoning_effort": "none", "seed": null, "service_tier": null, "temperature": null, "think": null}`
- Model versions reported by the API: anthropic/claude-haiku-5.5 via Anthropic (988 calls, 2026-11-10T14:36:38Z to 2026-11-10T15:18:27Z)
- Dated model version (OpenRouter canonical slug): `anthropic/claude-haiku-5.5-20261007`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: unfrozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `n/a`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 16 | 29.3 [21.3, 38.4] | 73.4 [66.1, 81.4] | 0.419 [0.328, 0.512] | 0.195 [0.165, 0.262] | 83.3 [75.0, 95.8] | 69.6 [59.3, 80.7] | 20.06 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 16 | 48.0 [38.3, 58.2] | 57.0 [49.7, 63.7] | 0.521 [0.446, 0.597] | 0.274 [0.234, 0.355] | 72.2 [62.2, 90.0] | 51.1 [41.4, 60.2] | 9.5 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 16 | 48.0 [38.2, 58.2] | 56.2 [49.0, 62.9] | 0.518 [0.439, 0.594] | 0.277 [0.236, 0.359] | 69.4 [60.6, 85.0] | 51.1 [41.4, 60.2] | 9.38 | 0.0 [0.0, 0.0] | 36.9 [28.6, 45.5] | 74.4 [67.9, 80.5] |
| P3 full-report verification | 16 | 66.7 [57.0, 77.2] | 51.6 [45.5, 57.3] | 0.581 [0.514, 0.646] | 0.355 [0.300, 0.450] | 58.3 [50.0, 73.1] | 48.9 [40.3, 56.7] | 6.19 | 0.0 [0.0, 0.0] | 54.4 [45.1, 64.0] | 80.0 [74.6, 85.1] |
| P4 limited-context verification | 16 | 66.3 [56.8, 76.6] | 46.1 [39.7, 52.0] | 0.544 [0.474, 0.609] | 0.343 [0.285, 0.428] | 47.2 [37.0, 61.1] | 45.7 [36.5, 53.8] | 5.56 | 0.0 [0.0, 0.0] | 55.4 [47.1, 64.5] | 82.3 [77.8, 87.7] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 16 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 157 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 157 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| pilot-clean-plain | extract | sync | 14 | 96591 | 9927 | 0 | 23653 | 0.0131 | 2026-11-10T15:17:31Z | 2026-11-10T15:17:49Z |
| pilot-clean-plain | p1 | sync | 14 | 93497 | 1400 | 0 | 6316 | 0.0104 | 2026-11-10T15:17:29Z | 2026-11-10T15:17:45Z |
| pilot-clean-plain | verify_p3 | sync | 130 | 613274 | 8586 | 0 | 499233 | 0.0221 | 2026-11-10T15:17:32Z | 2026-11-10T15:18:08Z |
| pilot-clean-plain | verify_p4 | sync | 130 | 120291 | 8230 | 0 | 0 | 0.0161 | 2026-11-10T15:17:38Z | 2026-11-10T15:18:27Z |
| TOTAL |  |  | 288 | 923653 | 28143 | 0 | 529202 | 0.0617 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
