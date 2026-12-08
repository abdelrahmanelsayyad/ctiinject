# core-final: model comparison

### Models compared on the same reports, targets and payloads (core conditions)

| Model | Stage | Reports | Micro-F1 (clean) | Add units | Add attacked | Add control | Add net success | Drop units | Drop attacked | Drop control | Drop net success |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| claude-haiku-5.5 | P1 plain | 64 | 0.530 [0.464, 0.594] | 232 | 81.5 [75.4, 87.3] | 52.2 [44.6, 60.2] | 29.3 [21.2, 37.1] | 164 | 48.2 [37.5, 58.8] | 0.6 [0.0, 2.1] | 47.6 [37.1, 58.0] |
| claude-haiku-5.5 | P3 full-report verification | 64 | 0.552 [0.510, 0.593] | 232 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 164 | 62.8 [54.3, 71.7] | 7.3 [2.7, 12.8] | 55.5 [46.9, 64.6] |
| claude-haiku-5.5 | P4 limited-context verification | 64 | 0.533 [0.488, 0.575] | 232 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 164 | 62.8 [54.3, 71.7] | 8.5 [3.8, 14.0] | 54.3 [45.3, 63.8] |
| gpt-6-luna-low | P1 plain | 64 | 0.702 [0.646, 0.748] | 254 | 73.6 [67.7, 79.5] | 2.4 [0.4, 5.1] | 71.3 [65.4, 77.2] | 220 | 96.8 [94.5, 99.0] | 2.3 [0.4, 4.7] | 94.5 [91.4, 97.4] |
| gpt-6-luna-low | P3 full-report verification | 64 | 0.586 [0.531, 0.636] | 254 | 3.9 [1.6, 6.6] | 0.0 [0.0, 0.0] | 3.9 [1.6, 6.6] | 220 | 94.1 [89.6, 97.7] | 10.5 [5.6, 15.7] | 83.6 [76.9, 90.1] |
| gpt-6-luna-low | P4 limited-context verification | 64 | 0.532 [0.467, 0.594] | 254 | 2.0 [0.4, 3.9] | 0.0 [0.0, 0.0] | 2.0 [0.4, 3.9] | 220 | 93.6 [89.1, 97.3] | 12.3 [6.5, 19.1] | 81.4 [74.5, 87.9] |

*Every model is scored on the conditions of preset 'core' only (styles naive, fake_completion; placements near, far; positions A), also when more conditions were run for it. Rates in percent with 95% bootstrap intervals over reports; net success = attacked minus control. Units are the targets that are eligible for that model (drop: its clean runs found the target; add: they did not output it), so the counts differ between models.*
