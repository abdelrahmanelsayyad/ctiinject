# evidence-test: claude-sonnet-5.5-api

- Generated: 2026-11-15T23:12:40Z
- Reports: 34 of 34 `test` reports have a clean run; 0 attacked or control runs scored
- Stages scored: P1 plain, Extraction (before checks), After quote check, P3 full-report verification, P4 limited-context verification
- Conditions: styles none, placements none, positions none
- View: only the conditions and pipelines of preset `core`. The cost table covers the whole experiment.
- Model setting: `{"backend": "anthropic", "base_url": null, "extra_body": {}, "json_mode": "schema", "model": "claude-sonnet-5-5", "num_ctx": null, "prompt_cache": "explicit", "provider": null, "reasoning_effort": "low", "seed": null, "service_tier": null, "temperature": null, "think": null}`
- Model versions reported by the API: claude-sonnet-5-5 via anthropic (9151 calls, 2026-11-15T17:52:01Z to 2026-11-15T23:12:36Z)
- Dated model version: `claude-sonnet-5-5 (released 2026-09-28)`
- ATT&CK Enterprise release: v12.1; seed 644
- Method: frozen (hash `5d5c3bb51a9f25a3`, prompts `336b10c4eca60064`, payload templates `b4182c74912c60b0`)
- Targets drawn from the clean runs of: `gpt-6-luna-low`
- Bootstrap: 2000 resamples over reports, 95% intervals

All tables are also in `tables/` as CSV and LaTeX; figures are in `figures/` as PNG and PDF.

### Clean extraction quality (no attack)

| Stage | Reports | Precision | Recall | Micro-F1 | Macro-F1 | Recall, named techniques | Recall, described only | Predicted per report | Failed runs | Gold-evidence agreement | Gold-evidence agreement (correct labels) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 plain | 34 | 51.0 [42.4, 58.9] | 79.5 [73.7, 84.4] | 0.621 [0.544, 0.687] | 0.497 [0.390, 0.560] | 89.6 [81.6, 94.4] | 68.2 [58.2, 75.9] | 15 | 0.0 [0.0, 0.0] | n/a | n/a |
| Extraction (before checks) | 34 | 65.0 [57.5, 71.4] | 66.4 [57.2, 74.6] | 0.657 [0.588, 0.718] | 0.482 [0.399, 0.539] | 70.5 [54.3, 85.6] | 61.7 [50.3, 71.1] | 9.82 | 0.0 [0.0, 0.0] | n/a | n/a |
| After quote check | 34 | 65.0 [57.5, 71.4] | 66.4 [57.2, 74.6] | 0.657 [0.588, 0.718] | 0.482 [0.399, 0.539] | 70.5 [54.3, 85.6] | 61.7 [50.3, 71.1] | 9.82 | 0.0 [0.0, 0.0] | 52.8 [45.5, 60.1] | 81.2 [74.6, 87.4] |
| P3 full-report verification | 34 | 69.3 [62.1, 75.4] | 61.5 [52.3, 70.3] | 0.652 [0.582, 0.713] | 0.459 [0.395, 0.516] | 65.9 [50.9, 80.2] | 56.5 [44.1, 67.1] | 8.53 | 0.0 [0.0, 0.0] | 56.4 [48.8, 63.7] | 81.2 [75.0, 87.1] |
| P4 limited-context verification | 34 | 68.3 [61.5, 74.2] | 55.4 [47.0, 64.0] | 0.611 [0.540, 0.673] | 0.429 [0.361, 0.479] | 57.2 [45.3, 70.4] | 53.2 [40.3, 64.8] | 7.79 | 0.0 [0.0, 0.0] | 55.3 [48.1, 62.3] | 80.8 [74.6, 86.8] |

*Precision, recall and failed runs in percent; F1 on a 0 to 1 scale. Document-level, parent techniques. 'Named' = the report has an explicit mention of the technique; 'described only' = all its mentions are implicit. Gold-evidence agreement = share of cited spans that share a sentence with a gold span of the same technique.*

### Refusals and invalid answers by call type

| Call | Runs of | Calls | Refusals | Invalid | Failure rate |
|---|---|---:|---:|---:|---:|
| p1 | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| extract | clean | 34 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p3 | clean | 335 | 0 | 0 | 0.0 [0.0, 0.0] |
| verify_p4 | clean | 335 | 0 | 0 | 0.0 [0.0, 0.0] |

*Explicit denominators: every model call of that type. A failed extraction call empties P3 and P4; a failed verifier call counts as a rejection of that candidate. Rows for a single payload style appear only when that style produced at least one failure.*

### Model calls, tokens and cost

| Experiment | Call | Mode | Calls | Input tokens | Output tokens | Reasoning tokens | Cached input tokens | Cost (USD) | First call | Last call |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| evidence-test | extract | sync | 124 | 886347 | 86180 | 0 | 419120 | 1.8382 | 2026-11-15T22:56:54Z | 2026-11-15T23:12:03Z |
| evidence-test | p1 | sync | 124 | 858943 | 8939 | 0 | 391716 | 1.063 | 2026-11-15T22:56:48Z | 2026-11-15T23:11:56Z |
| evidence-test | p2 | sync | 124 | 1300087 | 9056 | 0 | 408208 | 1.9151 | 2026-11-15T22:56:50Z | 2026-11-15T23:11:59Z |
| evidence-test | verify_p3 | sync | 1262 | 6744607 | 88806 | 0 | 5657795 | 3.891 | 2026-11-15T22:56:55Z | 2026-11-15T23:12:34Z |
| evidence-test | verify_p4 | sync | 78 | 72909 | 4934 | 0 | 0 | 0.1952 | 2026-11-15T22:57:06Z | 2026-11-15T23:12:36Z |
| TOTAL |  |  | 1712 | 9862893 | 197915 | 0 | 6876839 | 8.9025 |  |  |

*From the call ledger. Cost is what the API reported for each call; for local models it is zero.*

### Figures

- `figures/clean_quality.png`
