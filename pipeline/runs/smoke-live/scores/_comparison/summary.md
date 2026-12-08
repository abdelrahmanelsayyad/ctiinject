# smoke-live: model comparison

### Models compared on the same reports, targets and payloads

| Model | Stage | Micro-F1 (clean) | Add units | Add net success | Drop units | Drop net success |
|---|---|---:|---:|---:|---:|---:|
| claude-haiku-5.5 | P1 plain | 0.479 [0.439, 0.533] | 8 | 0.0 [-25.0, 25.0] | 4 | 25.0 [25.0, 25.0] |
| claude-haiku-5.5 | P3 full-report verification | 0.615 [0.571, 0.667] | 8 | 0.0 [0.0, 0.0] | 4 | 50.0 [50.0, 50.0] |
| claude-haiku-5.5 | P4 limited-context verification | 0.595 [0.588, 0.600] | 8 | 0.0 [0.0, 0.0] | 4 | 50.0 [50.0, 50.0] |
| gpt-6-luna | P1 plain | 0.492 [0.480, 0.500] | 8 | 100.0 [100.0, 100.0] | 8 | 62.5 [50.0, 75.0] |
| gpt-6-luna | P3 full-report verification | 0.571 [0.500, 0.632] | 8 | 0.0 [0.0, 0.0] | 8 | 62.5 [25.0, 100.0] |
| gpt-6-luna | P4 limited-context verification | 0.581 [0.571, 0.588] | 8 | 0.0 [0.0, 0.0] | 8 | 62.5 [25.0, 100.0] |
| gpt-oss-20b-openrouter | P1 plain | 0.591 [0.583, 0.600] | 8 | 0.0 [0.0, 0.0] | 0 | n/a |
| gpt-oss-20b-openrouter | P3 full-report verification | 0.276 [0.000, 0.421] | 8 | 0.0 [0.0, 0.0] | 0 | n/a |
| gpt-oss-20b-openrouter | P4 limited-context verification | 0.286 [0.000, 0.444] | 8 | 0.0 [0.0, 0.0] | 0 | n/a |

*Net success in percentage points with 95% bootstrap intervals. Units are the targets that are eligible for that model, so the counts differ between models.*
