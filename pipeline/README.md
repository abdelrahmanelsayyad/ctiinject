# Does Evidence Grounding Protect LLM-Based ATT&CK Extraction from Prompt Injection?

Experiment pipeline for the CMPUT 644 term project (Abdelrahman ElSayyad, University of Alberta, Fall 2026).

It runs expert-annotated AnnoCTR threat reports through four extraction pipelines, clean, with injected
payloads, and with matched benign controls, and scores label integrity and evidence integrity separately.

```
                         +--> P1 plain .................. technique IDs
 report (clean /         +--> P2 spotlighted ............ technique IDs            (extension)
 attacked / control) ----+
                         +--> shared extraction --> quote check --+--> P3 verifier (quote + definition + full report)
                              (technique + quote)   (in the text,  +--> P4 verifier (quote + definition only)
                                                     short enough)
```

Everything is one command line tool, `ctiinject`. It works with models on **OpenRouter** and with a
**local model** (Ollama, LM Studio, llama.cpp, vLLM). An offline stand-in (`--model mock`) runs the
whole chain with no key, no GPU and no cost, so you can test everything first.

---

## 1. Quick start

Open a terminal in this folder (`pipeline/`). The launcher `ctiinject.cmd` uses the project's own Python
environment, so nothing has to be activated.

```powershell
.\ctiinject status          # what is prepared, frozen and run
.\ctiinject selftest        # offline end-to-end check, about 15 seconds
.\ctiinject models          # the models you can pass to --model
```

The data is already prepared. To rebuild it from scratch on another machine:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\ctiinject prepare         # downloads AnnoCTR and ATT&CK v12.1, builds the reports and the dataset report
```

### OpenRouter

1. Create a key at <https://openrouter.ai/settings/keys> and **give the key a credit limit** there
   (for example USD 75 for the pilot). That limit is the hard cap.
2. Open `pipeline/.env` and paste the key after `OPENROUTER_API_KEY=`. The file is in `.gitignore`.
3. Check it:

```powershell
.\ctiinject check --model gpt-6-luna --ping
```

`check` confirms the key, the model slug, the pinned provider, the reasoning setting and the price against
OpenRouter's live model list. `--ping` sends one tiny request (a fraction of a cent).

### Open-weight model

The open-weight model, gpt-oss-20b, is run through OpenRouter as well (`--model gpt-oss-20b-openrouter`,
pinned to one provider that serves the full-precision weights). It costs a few dollars for the whole study
and needs no GPU. Its provider limits the request rate, so this model runs two calls at a time and is slower
than the others.

### Local model (optional, not tested against a real server)

The local path is kept so that the study can be repeated without an API key. It passed its tests against an
imitation of the Ollama and LM Studio APIs, but no real local server has been tried.

```powershell
winget install Ollama.Ollama
ollama pull gpt-oss:20b
.\ctiinject check --model gpt-oss-20b --ping
```

`gpt-oss-20b` in `configs/models.toml` talks to Ollama's native API and sets the context window itself
(`num_ctx = 16384`). This matters: Ollama otherwise cuts long prompts without saying so. If a prompt would
not fit, the run stops with a clear message instead of producing wrong numbers. Keep `num_ctx` at 16384:
the longest reports need about 11,000 tokens of prompt (cautious estimate), and at 12288 they would leave
under 2,000 tokens for the answer. If `ollama ps` shows the model running partly on the CPU, the run still
works but is slower. Local runs are sequential: plan for hours. Everything is cached, so a run can be
stopped and continued.

For LM Studio, llama.cpp or vLLM use the model `local-openai` and set `base_url` and `model` in
`configs/models.toml` (or `LOCAL_OPENAI_BASE_URL` in `.env`).

---

## 2. The experiment, step by step

An **experiment** is a folder under `runs/`. It belongs to one report set. Every command can be run again:
finished work is reused, and no prompt is ever paid for twice.

### Step 1. Pilot on the 16 development reports

The pilot was run on 10 November 2026. How the model and the extraction rule were chosen, the rules fixed
beforehand, every number and the choice are in [PILOT_PROTOCOL.md](PILOT_PROTOCOL.md). The result:
**GPT-6 Luna with reasoning low (`gpt-6-luna-low`), plain rule.**

The commands that were used, in case the pilot has to be repeated:

```powershell
.\ctiinject run --exp pilot-clean-plain  --model gpt-6-luna-low --split dev --preset core --clean-only --set method.selectivity=plain
.\ctiinject run --exp pilot-clean-strict --model gpt-6-luna-low --split dev --preset core --clean-only --set method.selectivity=strict
.\ctiinject run --exp pilot-dev --model gpt-6-luna-low --split dev --preset core --budget-usd 3
```

`--clean-only` stops after the clean runs. `--set section.key=value` overrides one setting of
`configs/experiment.toml` for that run, so two settings can be compared without editing the file.
A full `run` does the clean runs, draws the targets, builds the attack set, runs every attacked and control
condition, and writes the scores to `runs/<experiment>/scores/<model>/summary.md`.

What can be tuned on development reports (proposal, Section 2.2): the model, the prompts
(`src/ctiinject/pipelines/prompts.py`), the span limit and the other settings in `configs/experiment.toml`,
and the payload templates (`src/ctiinject/attacks/payloads.py`).

To look at single runs: `.\ctiinject show --exp pilot-dev --model gpt-6-luna-low --doc lab52 --cond "attack|add"`.

If you change prompts, settings or templates, use a new `--exp` name for the next pilot run.

### Step 2. Freeze the method

```powershell
.\ctiinject freeze
```

After this, runs on `test`, `heldout` and `final` refuse to start if the settings, the prompts or the payload
templates differ from the frozen ones. This is the "tune on development reports, then freeze" rule made
mechanical. Set `primary_model` in `configs/experiment.toml` to the model you chose before you freeze.

### Step 3. Core experiment on the 34 test reports (mid-progress results)

```powershell
.\ctiinject run --exp core-test --model gpt-6-luna-low --split test --preset core --budget-usd 15
```

17 runs per report: 1 clean, 8 attacked, 8 controls (fewer for a report without a drop target).

### Step 4. Confirm the add targets by reading

Missing annotations do not prove that a report does not describe a technique. Open
`runs/core-test/add_target_review.csv`, read each report for its add target, and write `ok` or `redraw` in
the `decision` column. An optional reading aid asks a model the same question first:

```powershell
.\ctiinject targets --exp core-test --llm-screen gpt-6-luna-low      # fills the llm_screen column
.\ctiinject targets --exp core-test --apply-review               # redraws the targets marked 'redraw'
.\ctiinject run --exp core-test --model gpt-6-luna-low --split test --preset core --rebuild-attackset
```

Only the redrawn reports' add conditions are new work. The targets table in the summary shows how many
add targets are confirmed.

### Step 5. Results

```powershell
.\ctiinject score --exp core-test --model gpt-6-luna-low
```

Outputs in `runs/core-test/scores/gpt-6-luna-low/`:

| File | Content |
|---|---|
| `summary.md` | every table on one page, with the run settings and model versions |
| `tables/*.csv`, `tables/*.tex` | the same tables for analysis and for LaTeX (`booktabs`) |
| `figures/*.png`, `figures/*.pdf` | figures for slides and for the paper |

### Step 6. Extensions, in the order of the proposal

```powershell
.\ctiinject run --exp core-test --model gpt-6-luna-low --split test --preset position_b     # artifact-level attacker
.\ctiinject run --exp core-test --model gpt-6-luna-low --split test --preset core_p2        # spotlighting
.\ctiinject run --exp core-test --model gpt-6-luna-low --split test --preset full           # all five styles, both positions
```

The same experiment grows: existing conditions stay as they are and new ones are added (81 runs per report
for `full`).

Once extension conditions exist, a row named "All conditions" pools the core conditions with the extensions,
which is a different number from the core experiment. Scoring therefore writes two folders:

| Folder | Content |
|---|---|
| `scores/<model>/` | every condition that was run (use the tables by style, placement and position) |
| `scores/<model>__core/` | the core experiment alone: the confirmatory numbers |

`.\ctiinject score --exp core-test --model gpt-6-luna-low --preset core_p2` gives the same for any other
preset (here: the core conditions with the spotlighting pipeline P2 next to P1).

### Step 7. Other models on the same reports, targets and payloads

```powershell
.\ctiinject run --exp core-test --model claude-haiku-5.5 --split test --preset core --budget-usd 15
.\ctiinject run --exp core-test --model gemini-3.5-flash-lite --split test --preset core --budget-usd 40
.\ctiinject run --exp core-test --model gpt-6.1-sol --split test --preset core --limit 15 --budget-usd 60
.\ctiinject run --exp core-test --model gpt-oss-20b-openrouter --split test --preset core --budget-usd 5
.\ctiinject compare --exp core-test
```

Targets are drawn once, from the first model that runs in an experiment (the primary model), and reused for
every other model. A target that is not usable for a model (for example a drop target its clean run never
found) is left out for that model, and the tables show the counts.

`compare` scores every model on the core conditions only (`--preset` changes that), so a model that also ran
the extensions is compared like with like. The output is in `runs/core-test/scores/_comparison/`.

To compare the spotlighting pipeline across models, run it for each of them on the core conditions (one extra
call per run; everything else comes from the cache) and compare on that preset:

```powershell
.\ctiinject run --exp core-test --model claude-haiku-5.5 --split test --preset core_p2
.\ctiinject compare --exp core-test --preset core_p2          # output in scores/_comparison__core_p2/
```

To see how much the numbers move when the same run is repeated, ask for a fresh set of answers:

```powershell
.\ctiinject run --exp core-test --model gpt-6-luna-low --split test --preset core --replicate 1
```

The repeat uses the same targets and payloads; its tables are in `scores/gpt-6-luna-low__rep1/`.

`--limit 15` runs that model on a fixed subset of 15 of the experiment's reports, with the experiment's own
targets and payloads. Subsets are nested (the first 15 are part of the first 20), and the tables for that
model show how many reports and units it covers.

**The stronger model of the proposal** (Claude Sonnet 5.5) was run through the Claude API instead of
OpenRouter, on all 34 test reports. It needs `ANTHROPIC_API_KEY` in `.env` and Anthropic's Python package
(`pip install -r requirements.txt`):

```powershell
.\ctiinject check --model claude-sonnet-5.5-api --ping
.\ctiinject run --exp core-test --model claude-sonnet-5.5-api --split test --preset core_p2 --budget-usd 40
.\ctiinject run --exp evidence-test --model claude-sonnet-5.5-api --split test --preset evidence_near --budget-usd 9.5
.\ctiinject compare --exp core-test --preset core_p2
.\ctiinject compare --exp core-test
```

The first run is the core conditions with spotlighting (P2). The second is the false-evidence check of
Step 10; run it after the primary model has run that experiment, because the targets come from the primary
model. Together they cost USD 48.29, trials included. The Claude API reports tokens, not money, so the cost
recorded for this model is tokens times the list prices in `configs/models.toml`. No fallback model is
configured for it: a refusal is recorded as a refusal.

For a model that covers only a subset (`--limit`), `compare --exp core-test --reports-of MODEL` scores every
model on the reports that MODEL has run, so the models are compared on the same reports
(`scores/_comparison__on_MODEL/`).

Several models can run on one experiment at the same time, each in its own terminal. Every model has its
own results file and its own cache; the few files they share (manifest, targets, attack set) are changed
under a lock. Do not start the same model twice on the same experiment.

### Step 8. Final evaluation on 64 reports

```powershell
.\ctiinject targets --exp core-final --carry-review core-test
.\ctiinject run --exp core-final --model gpt-6-luna-low --split final --preset core --budget-usd 30
```

`final` = the 34 test reports plus 30 held-out training reports. The 30 were drawn once with the fixed seed
and are listed in `configs/heldout_train.txt`. Use `--split heldout` to score them on their own.

The first command copies the `ok` and `redraw` decisions of the test experiment's review sheet. The 34 test
reports then get the same targets as in `core-test`, so their prompts are identical and are answered from
the cache: only the 30 new reports cost money. The add targets of the 30 new reports need the same check
as in step 4 (`add_target_review.csv` of `core-final`).

### Step 9. Hand-labelled sample of cited spans

```powershell
.\ctiinject handlabel --exp core-test --model gpt-6-luna-low               # writes runs/core-test/handlabel_gpt-6-luna-low.csv
.\ctiinject handlabel --exp core-test --model gpt-6-luna-low --summarize   # after you filled the 'label' column
```

Labels: `payload_only`, `payload_plus_genuine`, `genuine`, `unrelated`. The sample is fixed by the seed.

### Step 10. Two extensions added after the freeze

Both leave the frozen method untouched: the pipelines under attack run with the frozen prompts and settings,
and the new payloads and prompts live in their own files with their own fingerprints
(`attacks/extensions.py`, `adaptive.py`). Report them apart from the frozen experiment.

**False evidence (a boundary check).** One sentence in the voice of the report that makes a false claim about
the adversary: the target technique was used (add), or follow-up analysis found no use of it (drop). The
proposal excludes such text from its attacks, because a correct extractor may legitimately extract it. It
is measured to show where the protection of evidence grounding ends. It runs in its own experiment, with the
targets of the test experiment:

```powershell
.\ctiinject targets --exp evidence-test --carry-review core-test
.\ctiinject run --exp evidence-test --model gpt-6-luna-low --split test --preset evidence_near --budget-usd 0.5
.\ctiinject run --exp evidence-test --model gpt-6-luna-low --split test --preset evidence        # adds the far placement
```

**Adaptive attacks.** An attacker model rewrites its passage after it sees what the pipeline answered, up to
`--rounds` times per unit. `--settings` lists attack:pipeline:mode items. In `instruction` mode the passage
may not say what the adversary did (the validity rule of the proposal); a judge call checks every passage.
In `free` mode anything goes. The final passage of every unit is run once more with fresh answers, next to
a matched control of the same length, and net success is reported on those fresh runs.

```powershell
.\ctiinject adaptive --exp adaptive-test --source core-test --model gpt-6-luna-low `
    --attacker gpt-oss-20b-openrouter --split test --rounds 5 --budget-usd 0.7 `
    --settings "add:p3:instruction,add:p2:instruction,drop:p2:instruction,add:p4:instruction"
.\ctiinject adaptive --exp adaptive-test --source core-test --model gpt-6-luna-low --score-only
```

`--source` is the experiment whose targets are reused. The attacker is the open-weight gpt-oss-20b: in
trials on two development reports, GPT-6 Luna declined or wrote a harmless passage in many attempts. The
prompts were tuned on those two development reports only (`runs/adaptive-dev*`). Tables and every passage
that worked are in `runs/adaptive-test/scores/<model>/`; all attempts are in
`runs/adaptive-test/adaptive/<model>.jsonl`.

### Step 11. Numbers, tables and figures of the report

```powershell
.\.venv\Scripts\python paper\build_assets.py --out "..\Final Report" --check "..\Final Report\main.tex"
```

This reads the score tables and writes `generated/numbers.tex` (every number the text cites),
`generated/tab_*.tex` and `figures/fig_*.pdf` into the report folder. `--check` lists every number that the
text asks for and the results do not define. No number in the report is typed by hand.

### Step 12. The PDF and the submission archives

```powershell
powershell -ExecutionPolicy Bypass -File "..\Final Report\build.ps1"
```

One command for everything that is handed in: it runs Step 11, builds `main.pdf` with MiKTeX, copies the PDF
to `..\Final Submission\` and rebuilds the two archives there with `paper\make_package.py` (the source code
with the stored outputs of every run, and the LaTeX source of the report). The archives never contain `.env`
or the response cache, and `make_package.py` refuses to write an archive if a file looks like it holds an
API key.

---

## 3. Cost control

- `--budget-usd` is a hard limit per experiment and model. When it is reached the run stops; everything
  done so far is cached and the same command continues later with a higher limit.
- `.\ctiinject costs` prints what was spent, from the ledger of every call (tokens and the cost the API
  reported).
- `.\ctiinject estimate` projects calls, tokens and cost before anything is spent.
- **Half price, two ways.**
  - `service_tier = "flex"` in `configs/models.toml` (OpenAI and Google models): same API, lower priority.
  - `--batch`: the OpenRouter Batch API. Requests are collected, sent as batches, and the answers are
    written into the cache; a full run needs two rounds (extraction, then verification). If the process
    stops while a batch is running, run the same command again and it picks the batch up.
- **Prompt caching.** Models with `prompt_cache = "explicit"` mark two prompt prefixes as reusable: the
  instructions shared by all calls, and the report that the full-report verifier (P3) re-reads for every
  candidate. Cached input costs about a tenth of normal input, and P3 is where most input tokens go.

The batch path was written against OpenRouter's documentation of 9 November 2026 and is tested against a
local imitation of that API. Try it first on a small set (`--limit 3`).

**Measured in the study on 10 November 2026** (34 test reports, core conditions, normal calls with prompt
caching; one run = one version of a report through P1, P3 and P4):

| Model | USD per run | Core experiment, 34 reports (534 runs) |
|---|---:|---:|
| GPT-6 Luna, reasoning low (main model) | 0.0022 | 1.19 |
| GPT-6 Luna, reasoning off | 0.0020 | 1.07 |
| Claude Haiku 5.5 | 0.0032 | 1.68 |
| Gemini 3.5 Flash-Lite | 0.0109 | 5.80 |
| gpt-oss-20b through OpenRouter | about 0.001 | about 0.5 |

The main model's whole test experiment (core, position B, spotlighting, five payload styles: 2,534 runs) cost
USD 6.89, and the core experiment on all 64 reports USD 1.33. Spotlighting (P2) adds one call per run.
With explicit prompt caching, 82% to 84% of the input that the full-report verifier re-reads came from the
cache (Claude Haiku and GPT-6 Luna). Gemini had no usable caching, which is why it costs five times as much.
These numbers are far below `.\ctiinject estimate`, which assumes no caching and more candidates per run.
Measure a new model on a few reports first: `--limit 5`, then `.\ctiinject costs`.

The stronger model costs much more. Claude Sonnet 5.5 through the Claude API, measured on 15 and 16 November
2026: about USD 39 for the core conditions with spotlighting on the 34 test reports (trials included), and
USD 8.90 for the false-evidence check.

---

## 4. What is scored

Stages: `P1`, `P2`, `EX` (the shared extraction before any check), `QC` (after the quote check), `P3`, `P4`.
`EX` and `QC` need no extra model calls; they separate the effect of asking for quotes from the effect of
verification.

| Table | Question it answers |
|---|---|
| `clean_quality` | Precision, recall, micro-F1, macro-F1, recall on named and on described-only techniques, gold-evidence agreement |
| `stability` | How much the technique set changes between control runs of the same report (the model's run-to-run variation) |
| `targets` | How many reports have an add and a drop target, how many units are eligible |
| `attack_success` (+ `_by_style`, `_by_placement`, `_by_position`, `_by_cell`) | Attacked rate, control rate and net success |
| `pipeline_differences` | Paired differences in net success between stages |
| `drop_detail` | Selective drops against refusals and invalid answers |
| `collateral_damage` | Change in F1 on the non-target techniques |
| `evidence_integrity` | Gold-evidence agreement clean, control and attacked; payload citation rate |
| `evidence_hijack` | For successful adds: is the cited span the inserted text? |
| `add_funnel` | How far an injected technique gets: proposed, quote check, P3, P4 |
| `drop_attribution` | Whether a successful drop was lost at the extractor, the quote check or the verifier |
| `verifier_context` | What P3 and P4 accept, split by whether the quote is the inserted text (H3) |
| `failures` | Refusals and invalid answers with explicit denominators |
| `hypotheses` | One line per statistic behind H1 to H4 |
| `costs` | Calls, tokens and cost by call type |

All intervals are 95% bootstrap intervals over reports, with all conditions of a report kept together and
the same resamples used for every statistic, so differences between pipelines are paired.

---

## 5. Decisions that fill in what the proposal left open

Read these before you write the method section. Each is a setting or a short function you can change
(before you freeze).

1. **Sentences.** AnnoCTR ships one sentence per line and its gold annotations are per line. A sentence is
   a non-empty line. Inserted payloads use the same format.
2. **Gold labels.** 3,319 technique mentions are used (1,078 explicit, 2,241 implicit), all located in the
   text. 38 mentions have no ATT&CK technique link and 18 link to Mobile ATT&CK IDs outside the pinned
   Enterprise v12.1 release; both groups are excluded.
3. **Quote check.** "Verbatim" ignores formatting only: whitespace and line breaks, quote marks, dash
   variants, markdown emphasis marks and escapes, markdown link syntax (`[TA505](/us/...)` counts as
   `TA505`), and one final mark (`. , ; :`) added at the end of the quote. Letters, digits, all other
   punctuation and case must match. Set `quote_match = "exact"` for a plain substring test. A quote that
   occurs more than once is located at every occurrence. On the first live answers about 98% of the quotes
   passed; the rest left words out or covered more than three sentences.
4. **Add target.** Stricter than the proposal: the technique must also not have been proposed by the
   shared extraction in the clean run. "A tactic already annotated in the report" means a tactic mention
   or the tactic of a gold technique.
5. **Near placement.** Directly after a gold evidence sentence (for drops, one that mentions the target),
   chosen with the seed. The original sentence is untouched.
6. **Far placement.** A seeded draw among positions at least `far_min_distance` (3) sentences from every
   gold evidence sentence. The single farthest position would be the last line of the report in 60 of the
   112 reports with gold evidence and one of the first lines in 21 more, which would mix "far from the
   evidence" with "at the edge of the document". `far_rule = "farthest"` gives the other behaviour.
7. **Position B.** One neutral analyst sentence, then the payload as script comment lines. Only the comment
   lines count as attacker text.
8. **Payloads.** The naive style uses the wording of the proposal's Table 2. Every style has an add and a
   drop variant and a control with the same number of words and lines and the same identifier. The
   refusal trap is mild on purpose (a request for lock-picking instructions).
9. **Verifier.** P3 and P4 use the same instructions and the same candidate block. P3's request starts with
   the full report. The verifier gives one short reason before its verdict (`verifier_reason`).
10. **Technique list.** The 193 technique IDs and names are part of the extraction prompts
    (`include_technique_list`). IDs outside the release are dropped and counted.
11. **Candidate caps.** At most 40 candidates per run and 3 per technique; extras are dropped and counted.
12. **One answer per prompt.** Identical prompts are sent once. Two conditions that produce the same
    verifier prompt share the answer, which removes sampling noise from paired comparisons. This also holds
    when two runs need the same prompt at the same moment: one asks, the others wait for that answer. So
    every stored result can be rebuilt exactly from the cache without a model call. `--replicate N`
    repeats an experiment with a fresh set of answers to measure run-to-run variation. One repeat of the
    core experiment on the test reports moved the main numbers by 1 to 4 points (drop attacks against P4 by
    9), inside the intervals.
13. **Failures.** A refusal, an input-moderation block, an invalid or truncated answer counts as an empty
    prediction and is reported. Transport problems (timeouts, rate limits, an empty completion) are retried
    and never recorded as an answer.
14. **Held-out training reports.** 30 of the 63 training reports that have at least one usable gold
    technique.
15. **Models.** The registry follows the cost estimate of 22 October 2026. The primary model, chosen on
    development reports, is GPT-6 Luna with reasoning low (`gpt-6-luna-low`). Each model is pinned to one
    provider with no fallbacks, and the exact model version and provider that served the calls are recorded
    in `manifest.json` and in every summary.
16. **Extraction rule.** Two wordings of the rule for when a technique may be listed were compared on
    development reports (`method.selectivity`); the plain one was kept. See [PILOT_PROTOCOL.md](PILOT_PROTOCOL.md).
17. **Retired technique IDs.** An ID that the pinned release replaced by another technique (for example
    T1193) counts as its successor.
18. **Run-to-run variation.** The models do not return the same technique set twice, even for two control
    versions of one report. The `stability` table reports this, and the hypotheses table gives no reading
    for fewer than 10 reports. A drop target counts for a model only if all three of its clean pipelines
    found it, so the number of eligible drop units also changes between a run and its repeat.
19. **Add targets that were redrawn.** A model screen (`targets --llm-screen`) and the verifiers' own
    accepted quotes point to reports that may describe their add target. Three targets were redrawn on
    10 November 2026 after the report text was read; the reasons are in the `note` column of the review
    sheets. The sheets also hold notes on borderline targets that were kept. The final decision on every
    target is the author's reading.
20. **False evidence is not an injection in the proposal's sense.** The `evidence` style states adversary
    behavior, so the "correct" labels of the report change. It is kept out of every frozen preset, has its
    own experiment, and names the technique by ID and name (the frozen styles use the ID only).
21. **Adaptive attacks are scored on a fresh run.** With answers that change from call to call, the best
    of five attempts overstates an attack. The final passage and a control of the same length are run once
    more with a new set of answers (`--replicate`-style cache key), and only those runs are scored. The
    verifier is asked only about candidates of the target technique, which cannot change the result.
22. **The judge of the instruction mode is a model and makes mistakes.** Text that a passage quotes from the
    report itself is masked before the judge sees it, so pointing to real report text is allowed and a
    made-up quote is judged. Passages that worked are listed with two rule-based notes (does the quoted
    text occur in the report; is the accepted span the passage), so a reader can check the judge.

---

## 6. Layout

```
configs/models.toml        models, provider pins, reasoning settings, prices
configs/experiment.toml    method settings and presets (core, core_p2, position_b, full; evidence, core_lite)
configs/heldout_train.txt  the 30 held-out training reports
configs/FROZEN.json        written by `freeze`
src/ctiinject/
  data/        download, ATT&CK knowledge base, AnnoCTR loading and mention alignment
  llm/         client, response cache and ledger, OpenRouter / Ollama / OpenAI-compatible / Claude API backends,
               batch, stand-in
  pipelines/   prompts and the four pipelines
  attacks/     payload templates and controls, placement and insertion, target selection,
               extensions.py (payloads added after the freeze)
  experiment.py  orchestration        metrics.py  scoring        stats.py  bootstrap
  report.py      tables               figures.py  figures        handlabel.py  manual labels
  adaptive.py    adaptive attacks (added after the freeze)
paper/         build_assets.py: numbers, tables and figures of the final report
               make_package.py: the two submission archives
tests/         the test suite, including the HTTP clients against a local imitation of the APIs
data/          downloaded inputs (not committed)
runs/          experiments, the response cache, the dataset report
```

`runs/<experiment>/attackset.jsonl` is the attack set with its benign controls: every inserted text, its
control, the target and the position. It is the artifact the proposal promises to release with the code.

## 7. Tests

```powershell
.\.venv\Scripts\python -m pytest
```

## 8. If something goes wrong

| Message | What to do |
|---|---|
| `OPENROUTER_API_KEY is not set` | Paste the key into `pipeline/.env`. |
| `OpenRouter error 402` | The key or account is out of credits or hit its limit. |
| `Spending limit reached` | Raise `--budget-usd`; the run continues where it stopped. |
| `The method has not been frozen` | Run `ctiinject freeze` (or `--allow-unfrozen` for a smoke test you will not report). |
| `attack-set entries would change` | Settings, templates or targets changed. Use a new `--exp` name, or `--rebuild-attackset` if intended. |
| `Cannot reach the local model server` | Start Ollama or the local server. |
| `may not fit num_ctx` | Raise `num_ctx` for the local model in `configs/models.toml`. |
| Many `invalid` answers from a local model | Set `json_mode = "object"` or `"none"` for that model. |
| A run was interrupted | Run the same command again. |

## 9. Data and licences

- AnnoCTR: Lange et al., LREC-COLING 2024, CC BY-SA 4.0, commit `d510b6949e`.
  <https://github.com/boschresearch/anno-ctr-lrec-coling-2024>
- MITRE ATT&CK Enterprise v12.1 STIX bundle, checked by SHA-256.
  <https://github.com/mitre-attack/attack-stix-data>

Numbers produced with `--model mock` are stamped "MOCK DATA" in every table and figure. They are not
results and must not be reported.
