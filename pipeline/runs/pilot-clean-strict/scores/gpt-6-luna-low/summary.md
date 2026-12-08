# pilot-clean-strict: gpt-6-luna-low

- Generated: 2026-11-10T15:20:26Z
- Reports: 16 of 16 `dev` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- Model setting: `{"backend": "openrouter", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "openai/gpt-6-luna", "num_ctx": null, "prompt_cache": "explicit", "provider": {"allow_fallbacks": false, "only": ["openai"]}, "reasoning_effort": "low", "seed": 644, "service_tier": "default", "temperature": null, "think": null}`
- Model versions reported by the API: openai/gpt-6-luna via OpenAI (447 calls, 2026-11-10T14:36:37Z to 2026-11-10T15:20:25Z)
- Dated model version (OpenRouter canonical slug): `openai/gpt-6-luna-20260922`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: unfrozen (hash `7a5654573a2adf07`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `n/a`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 16 | 54.5 [47.2, 63.9] | 61.7 [51.5, 70.3] | 0.579 [0.497, 0.661] | 0.327 [0.291, 0.417] | 75.0 [57.1, 90.2] | 56.5 [43.0, 68.0] | 9.06 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 16 | 60.4 [51.6, 70.4] | 65.6 [54.9, 72.9] | 0.629 [0.551, 0.697] | 0.394 [0.329, 0.501] | 72.2 [54.5, 88.9] | 63.0 [50.8, 72.5] | 8.69 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 16 | 59.9 [50.7, 70.3] | 64.1 [52.1, 72.3] | 0.619 [0.531, 0.696] | 0.390 [0.321, 0.498] | 72.2 [54.5, 88.9] | 60.9 [47.2, 71.7] | 8.56 | 0.0 [0.0, 0.0] | 47.2 [36.5, 58.7] | 78.8 [69.1, 85.7] |
| P3 full-report verification | 16 | 64.9 [55.0, 73.7] | 57.8 [45.8, 66.4] | 0.612 [0.507, 0.689] | 0.398 [0.318, 0.500] | 63.9 [43.2, 82.6] | 55.4 [40.8, 66.3] | 7.12 | 0.0 [0.0, 0.0] | 55.1 [44.6, 65.0] | 84.4 [77.5, 90.1] |
| P4 limited-context verification | 16 | 72.3 [61.9, 81.1] | 53.1 [41.8, 62.5] | 0.613 [0.509, 0.700] | 0.416 [0.327, 0.534] | 61.1 [45.9, 75.9] | 50.0 [35.0, 62.7] | 5.88 | 0.0 [0.0, 0.0] | 63.3 [52.0, 73.5] | 87.3 [80.7, 93.6] |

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
| pilot-clean-strict | extract | sync | 16 | 70824 | 11478 | 5123 | 30690 | 0.0101 | 2026-11-10T15:19:27Z | 2026-11-10T15:19:48Z |
| pilot-clean-strict | p1 | sync | 16 | 68856 | 6516 | 5698 | 28845 | 0.0076 | 2026-11-10T15:19:21Z | 2026-11-10T15:19:39Z |
| pilot-clean-strict | verify_p3 | sync | 49 | 161495 | 1767 | 0 | 147804 | 0.0037 | 2026-11-10T15:19:29Z | 2026-11-10T15:20:02Z |
| pilot-clean-strict | verify_p4 | sync | 49 | 24275 | 2542 | 753 | 0 | 0.0037 | 2026-11-10T15:19:33Z | 2026-11-10T15:20:25Z |
| TOTAL |  |  | 130 | 325450 | 22303 | 11574 | 207339 | 0.0251 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
