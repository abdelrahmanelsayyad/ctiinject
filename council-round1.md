# Council round 1: final report and submission package

Date: 7 Dec 2026. Prompt: `council-prompt-final-report.md`.
First pass: ChatGPT (Codex app) GPT-6.2 Sol (Max) and Antigravity Gemini 4 Neon (Extra High).
Second pass, same chats: GPT-6.2 Astra (Ultra) and Gemini 4 Carbon (High), asked "What do you think of
what we just did here, my request and your answer? Is there anything you would add, change or push back on?"

Files changed by the two apps: none. The SHA-256 hashes of all 31 reviewed files were the same before and
after the review.

## Verdicts

| # | Point | Who | Verdict | Why |
|---|---|---|---|---|
| 1 | The invalid-answer counts (main.tex L644-646) leave out the spotlighting (P2) runs, although Table 5 includes P2. With P2, gpt-oss-20b has 45 invalid answers (27 of 534 P2 calls, 5.1%), not 18; GPT-6 Luna without reasoning has 1, not "none". | Gemini | **fixed** | Checked `failures.csv` of each model's full view: exactly right. `build_assets.py` reads the `__core` view (P1, P3, P4 only). |
| 2 | The appendix says `build_assets.py` regenerates all numbers and tables, but the cost numbers come from the call ledger in `runs/cache/*.sqlite`, which is not in the zip, so the cost table and `cost.*` keys cannot be rebuilt from the package. | both | **fixed** | `build_assets.py` L271-277 reads the ledger from `runs/cache`. Fix the wording, or ship a small cost summary with a fallback. |
| 3 | The headline "every false technique that gets through cites the payload" (abstract L46, Findings L141-143) needs the redraw caveat beside it: two of three redrawn targets used an outcome of the first runs. | ChatGPT (2nd) | **fixed** | Disclosed only at L288-291 and L522-525. One clause in the abstract and the Findings list fixes it. |
| 4 | "A check that asks for evidence is harder to get past" (adaptive result) is confounded: against P2 the attacker also saw the list of technique IDs in the output, against P3/P4 only yes or no. | ChatGPT | **fixed** | Appendix L1074-1075 confirms the richer P2 feedback. Soften the sentence and state the difference. |
| 5 | "Why the models differ": "training matters more than size" is not shown by either source; Wallace et al. trained GPT-3.5, not Luna; the paragraph ignores Luna's reasoning gap under P2 (3.0/4.3 vs 19.8/17.6) and Sonnet's drop gain from spotlighting (44.4 to 19.4); Xie et al. study parametric-memory conflicts, not a verifier; the add-versus-drop explanation is speculation. | both | **fixed** | All facts check out. Keep the paragraph but cut the size claim, mention the reasoning gap (Zaremba et al.) and Sonnet's drop gain, call Xie et al. a related setting, and mark the drop explanation as our hypothesis. Gemini's second answer says hedge, not scrap; I side with that. |
| 6 | PIBench's +1.8 points for Flash-Lite started near the ceiling (89.1%). | Gemini (1st) | push back | Gemini 3.1 Pro started at the same 89.1% and gained 10.9 points, so it is not a ceiling effect. It is a different task, which the sentence already says ("an industry benchmark"). |
| 7 | L518-519: the 55.8% is measured after the quote check, not at extraction. | Gemini | **fixed** | The key is `fin.hij.qc.attack.cites`. Reword: "Among the proposals that pass the quote check...". |
| 8 | L277 says each report has one drop target, but only 55 of 64 do. | ChatGPT | **fixed** | The next sentence gives 55 of 64. Say "at most one drop target". |
| 9 | The abstract says spotlighting works for "one model family only", but gpt-oss-20b is also OpenAI and spotlighting did not work well for it. | Gemini | **fixed** | Say "one model, GPT-6 Luna". |
| 10 | The abstract's "grounding blocks add attacks for four of five" hides that gpt-oss-20b's grounded pipelines accept almost nothing (14% recall). | Gemini | partly | The body says so (L620-621). A short clause in the abstract would help; low priority. |
| 11 | "Sonnet ignores the add payload" overstates 3.8% attacked versus 12.3% control. | ChatGPT (softened in 2nd) | **fixed** | "Almost never follows the two tested add payloads" is exact. |
| 12 | Clarity: define net success and points in the abstract; Figure 1 leaves out P1, P2 and the quote check; explain P2's smaller n and negative scores early; separate the 64-report core from the 34-report extensions. | both | **fixed in part (net success now defined in the abstract; Figure 1 unchanged)** | Defining net success in the abstract is cheap. Redrawing Figure 1 is not worth it this week. |
| 13 | Cuts: the Findings list, the pilot tie-break story, Section 3.8 with Table 9, the core bar chart, the full-page passage table. | both | skip | The course sets no page limit (syllabus and lecture checked). Gemini's second answer also says to keep Table 8. |
| 14 | Weakest point: grounding's protection is confounded with rejecting more candidates; compare with a filter of the same clean recall that ignores evidence, using the stored candidates. | ChatGPT (softened in 2nd) | partly | Already stated as a limitation (L842-846, pitfall P6). It can be computed offline from stored outputs with no model call, but it is new analysis this week. Your call. |
| 15 | Weakest point: an attacker who writes report text can also write one false sentence that beats every pipeline; frame Position A as a stress test and the adaptive check as a lower bound. | Gemini | partly | Already in the Discussion ("Which attacker these results concern") and the limitations. Could move one sentence earlier; optional. |
| 16 | A reviewer will ask why spotlighting and grounding were not combined (P2 + P3). | Gemini (2nd) | partly | True, and it needs new paid runs. Already listed as an idea; say it plainly in the limitations. |
| 17 | The verifier rule "naming the technique as part of the described activity also counts" makes "T1498 was confirmed" and the false sentence pass. | Gemini (2nd) | **fixed** | The rule is in the prompt (`prompts.tex` L4). Worth one sentence as a design trade-off. |
| 18 | Package: the data README uses Windows commands only; `anthropic` is not a listed dependency; the `.env` step is not shown. | Gemini | **fixed** | Add one line for macOS/Linux (`python -m ctiinject`) and list `anthropic` as optional. The offline commands need no key. |
| 19 | Package: the README rescoring example uses `core-test` (34 reports), but the headline is `core-final` (64). | ChatGPT (2nd) | **fixed** | Point the example at `core-final`. |
| 20 | Package: the zip carries scratch runs (`smoke-*`, `adaptive-dev*`). | Gemini (2nd) | partly | The `adaptive-dev*` runs are the development behind the method, so keep them. `smoke-*` could go; low priority. |
| 21 | Replication: providers, model versions and `max_tokens` are not in the text; the attacker and judge prompts are only in the code. | Gemini | **fixed** | All are in `configs/models.toml`, `configs/experiment.toml` and `adaptive.py`, which ship with the code. Add one pointer sentence. |
| 22 | Red note 1: all 64 decisions in `core-final/add_target_review.csv` are blank; if your reading forces redraws, model reruns are needed before the deadline. | Gemini (2nd) | agree | Do this reading first. |
| 23 | Red note 2 can simply be deleted. | Gemini (2nd) | push back | The proposal promised the hand-labelled sample. If it is not done, the text should say so as a deviation, not drop it silently. |
| 24 | This is already a strong paper; it needs surgical fixes, not an overhaul. | Gemini (2nd) | agree | Matches the numbers check: both found all 302 number keys consistent with the tables. |
| 25 | Give the reviewers local excerpts of the seven new references. | ChatGPT (2nd) | skip | Perplexity already checked them against the sources. |

## Changes made after round 1 (7 Dec 2026, approved by the user)

Fixed: points 1, 2, 3, 4, 5, 7, 8, 9, 11, 17, 18, 19 and 21, and the net-success definition of point 12. `build_assets.py` now counts invalid answers with P2 included and writes `runs/cost_summary.json`, which the package carries and uses when the ledgers are missing; a fresh unzip rebuilt all 12,401 keys and the cost table identically. Not changed: points 6 and 23 (push back), 10, 13, 15, 16 and 20 (left as they are), 14 (the user's call), 22 (the user's task) and 25 (skip). The report is now 16 pages; the last page holds 8 lines that should move back once the red notes are removed.

## ChatGPT, first pass (GPT-6.2 Sol, Max)

### 1. Requirements

The 15-page PDF uses ACM double-column format. All required sections, a scoped threat model, a documented frozen setup, the single-author work line, and AI-use disclosure are present. Claim support and exact reproduction are the weak spots. [main.tex:1011]

### 2. Support

Cut "training matters more than size." Wallace and Hines give precedent on earlier models. The model cards, underwriting benchmark, Xie's knowledge-conflict study, and log attacks leave Luna's spotlighting response, Gemini's verifier behavior, and drop persistence unexplained. The vendor-card claims and "less than two points" remain unverified offline. [main.tex:856]

All 302 numeric keys and the numeric tables agree. The prose says one drop target per report, yet only 55 of 64 qualify. Sonnet's "ignores" claim overstates the result of 3.8% attacked versus 12.3% control. "Harder to get past" also overreaches given richer P2 feedback and controls that omit technique names. [main.tex:277] · [673] · [883]

### 3. Clarity

Lead with the 64-report core and label the 34-report extensions. Explain P1/P2 as single calls and P3/P4 as sharing extraction and quote checks. P3 alone rereads the report. Distinguish report access from quoted-artifact access and state each attacker's feedback. Define net success immediately. For P3 drops, 94.1% attacked minus 10.5% control gives 83.6 percentage points. [main.tex:39] · [198]

### 4. Cuts

Cut the introduction's nine-item findings recap, the pilot tie-break narrative, and the core bar chart that repeats the table. Keep the full payload and passage inventories in the archive. [main.tex:134] · [371]

### 5. Package

Static inspection supports the Windows quickstart with Python 3.11+. The ZIP contains the prepared inputs and saved outputs for offline `selftest` and rescoring after dependency installation. Pip may need internet. The omitted ledger prevents exact cost regeneration and leaves `cost.sonnet.calls` undefined. Ship aggregate costs. [Data README] · [Asset builder]

### 6. Weakest point

The headline confounds verification with rejecting more candidates. Primary clean recall drops from 68.4% to 48.1% and 41.4%. Compare against a filter that ignores evidence, calibrated to the same clean recall, using the stored candidates. [main.tex:842]

## ChatGPT, second pass (GPT-6.2 Astra, Ultra)

Your request worked well as a pre-submission review. Naming the reader, rubric, recent changes, and actual submission ZIP made the feedback specific. I'd add one thing to the request: local excerpts from the seven new references, with page numbers. That would let a reviewer verify "less than two points" offline. The 400-word limit was sensible, though I'd have spent fewer words restating requirements the paper already meets.

**I overstated the weakness of the grounding result.** On the primary model, the false target survived the quote check in 78.3% of attacked add units. Only 3.9% survived P3 verification and 2.0% survived P4. That directly shows where these attacks stopped. A recall-matched baseline would answer the narrower question of how much an equally selective filter could achieve. With the paper due this week, I'd cut "training matters more than size" before spending time on another experiment. [Verifier results] · [Discussion]

**My Sonnet criticism also needs narrowing.** The target appeared in 3.8% of attacked runs and 12.3% of controls. That supports resistance to the two tested add payloads. Those rates cannot establish whether any individual output followed an instruction. Likewise, my 302-key check established consistency across the manuscript and generated tables. They share a generator, so an upstream scoring error could pass that check. [Sonnet results]

**The most important omission was the target redraws.** Two replacements followed verifier acceptance of genuine report text. Those corrections were justified. They also matter directly to the headline that *every* surviving add cited the payload. I'd put that qualification beside the headline, where a reviewer first encounters it. [Target review] · [Headline finding]

One practical addition to the package review: the quickstart rescores `core-test` on 34 reports. The headline uses `core-final` on 64. Pointing the instructor to that experiment would make the main result easier to verify. [Data README]

## Gemini, first pass (Gemini 4 Neon, Extra High)

(Its log of about 60 read and check steps is left out. It ran only read-only commands.)

**1. Requirements**
ACM `sigconf`, full sections, threat model, work distribution (main.tex L1012-L1013), AI use (L1014-L1018), and zip exist. Weak: **claim support** (#2) and **replication**: L386-L396 omit pinned providers, snapshots, `max_tokens`, and adaptive/judge prompts (L1078-L1079).

**2. Support & Numbers**
`\val`/`\ci` keys match keys.txt and tables, with three errors:
- **L644-L646**: Uses `__core` invalid counts (no P2) under Table 5 (has P2). Including P2, `gpt-oss-20b` had **45** invalid answers (27 in P2, 5.1%, 2 clean), not 18/5,226; no-reasoning Luna had **1**, not "none."
- **L518-L519**: Cites `fin.hij.qc.attack.cites` (55.8%, *after quote check*) as extractor proposals.
- **L51, L1001**: "One model family" is one model (Luna, two reasoning modes), and `gpt-oss-20b` is OpenAI; L49 omits `gpt-oss-20b`'s 14% recall.

**"Why the models differ" (L856-L871)** overreaches:
- **L857** ("training matters more than size"): neither citation tests training vs. size; Haiku vs. Sonnet contradicts dismissing tier.
- **L860-L864**: `wallace2024instruction` (2024 GPT-3.5 preprint) doesn't prove Luna's training; OpenAI-spotlighting ignores Luna's 4-6x reasoning gap and Sonnet's 25-point P2 drop gain.
- **L865-L866**: PIBench's +1.8 pp started near ceiling (89.1%), unlike Gemini's 88.5 to 81.5.
- **L866-L868**: `xie2024adaptive` tests parametric-memory conflicts, not a verifier reading a tool note.
- **L868-L870**: `wallace2024instruction` never tests add-vs-drop asymmetry; calling "must be excluded" task-aligned is speculation.

**3. Clarity**
Abstract (L44) leaves "net attack success" and "points" undefined. Fig. 1 (L116, L180-L192) omits P1, P2, and quote check. Section 2.1 waits until L834 on why Position A wouldn't forge text; Table 5's smaller P2 `n` (L651) and negative net scores lack upfront explanation.

**4. Cuts (15 pp)**
Cut Intro `Findings` (L134-L167), proposal/tie-break diary (L371-L378, L402-L407), Section 3.8 + Table 9 (L805-L820; fold into Limitations), and full-page tab_passages.tex (p. 15; keep 5 examples, not 18 repetitive rows).

**5. Package**
Offline `selftest`/`score` run on Windows, but: (a) pipeline/data/README.md uses Windows-only paths/`.\ctiinject` (breaks macOS/Linux); (b) live runs omit `OPENROUTER_API_KEY`/`.env.example`, and pyproject.toml omits `anthropic`; (c) L1125-L1128 falsely claim build_assets.py rebuilds the report: excluded `runs/cache/*.sqlite` zeroes `tab_cost` and fails `--check` on `cost.sonnet.calls` (L700).

**6. Weakest Point & Fix**
**Weakest point:** Position A gives prose control where one false sentence beats every pipeline (>90%), making instruction-only add defense moot outside Position B (1 model, 1 wrapper) or drops; adaptive P3/P4 tests only a weak 20B model (0.381 F1) losing ~45% of 5 tries to judge rejections.
**One change:** Reframe Section 2.1 and Abstract upfront: cast Position A as a stress test for drops and instruction-vs-evidence separation, and downgrade adaptive P3/P4 to a lower-bound check.

## Gemini, second pass (Gemini 4 Carbon, High)

### On Your Request
It was a very well-designed audit prompt: explaining the `\val`/`\ci` pipeline, flagging *what changed today* (always where fresh bugs hide), fencing off the three `\todonote`s, and banning rewrites forced an actual audit instead of generic praise.

**What I would push back on in your prompt:**
- **The 400-word ceiling across 6 deep questions.** It forced triage, which is useful, *but* asking for "every unsupported sentence" plus requirements, clarity, cuts, packaging, and reviewer strategy in 400 words flattens severity: a minor stage-label slip (L518-L519) ends up looking equal to a real P2 data mismatch (L644-L646) or a broken script claim (L1125-L1128). ~750 words, or asking me to rank findings by severity, would serve you better.
- **Fencing off the red notes hides one real deadline risk.** Note 1 (L292-L294) still has 64 blank `decision` rows in `core-final/add_target_review.csv`; if manual reading triggers redraws, you have model reruns right before submission. Conversely, Note 2 (L534-L536) can just be deleted: there is no remaining promise in the surrounding prose to clean up.

### What I Would Change, Soften, or Add to My Answer

1. **Missing calibration: this is already a strong paper.** My 400-word budget left zero room to say so. Pre-registered pilot rules, mechanical freezing (`FROZEN.json`), length-matched controls, stage attribution (`EX` to `QC` to `P3/P4`), six model configs, and macro-wired tables put this well above a normal graduate term report. You need surgical fixes, not an overhaul.

2. **Two critiques in #2 deserve nuance:**
   - **L518-L519 (`fin.hij.qc.attack.cites`) is minor.** Because metrics.py can only locate spans in the report *after* the quote check (79.1% to 78.3%, a 2-unit gap), no `ex` hijack rate exists. Changing "When the extractor proposes..." to "Among target proposals passing the quote check..." fixes it completely.
   - **"Why the models differ" (L856-L871) doesn't need to be scrapped, just hedged and re-anchored.** You already have [liu2024formalizing] and [debenedetti2024agentdojo] in references.bib, which *do* show capability/scale alone doesn't buy injection resistance (unlike the two sources you cited at L857-L860). And the biggest unexplained model difference in Table 5 is actually **GPT-6 Luna low-reasoning vs. no-reasoning under P2** (3.0/4.3 vs. 19.8/17.6), which that paragraph never mentions (your own model_behaviour_research.md had `zaremba2025trading` for it).

3. **A second contender for #6 ("Weakest Point") that 400 words cut out:**
   - **The accuracy-robustness trade-off vs. `P2 + P3`.** Grounding slashes primary-model clean recall by 20-27 points (68.4% to 48.1%/41.4%, micro-F1 0.702 to 0.586/0.532) and *worsens* Sonnet drops (44.4 to 64.8), whereas spotlighting (`P2`) keeps clean F1 (0.698 Luna, 0.621 Sonnet) and cuts drops (4.3 Luna, 19.4 Sonnet). A sharp reviewer will ask why you didn't evaluate **spotlighted extraction + verification (`P2 + P3`)**, which you only mention as untested future work at L896-L897.
   - Also expect a question on your verifier rule (prompts.tex L4: *"names the technique as part of the described activity also counts"*): it enables your 1-sentence false-evidence attack (which names `{N} ({T})` without describing any procedure) *and* Gemini's "T1498 was confirmed" failure, yet clean recall on named techniques still drops from 81.8% to 53.0%/40.2%.

4. **Pushback on #4 (Cuts):** Check whether CMPUT 644 actually enforces a page limit. Right now your main body ends on p. 11, references on p. 13, appendices on p. 15. If there is **no** hard page cap, **keep full-page Table 8 (tab_passages.tex)**: showing every raw adaptive win (including the zero-width split on `T1137`, which the main text never mentions!) is great auditability for a security researcher. Still cut the repetitive Intro `Findings` bullets (L134-L167) for readability.

5. **Two small archive notes I didn't have space for in #5:**
   - The two code/data bugs have 5-line fixes when you edit: point `m{short}` failure keys in build_assets.py (L585-L586) at the full `core_p2` view (since those four models only ran `core_p2`), and commit a small `costs_summary.json` fallback so `build_assets.py --check` passes without `runs/cache/*.sqlite`.
   - make_package.py (L55-L56) currently bundles scratch folders (`smoke-live`, `smoke-full`, `adaptive-dev*`) into `Source.zip`; filtering them out will make `runs/` cleaner for the instructor.
