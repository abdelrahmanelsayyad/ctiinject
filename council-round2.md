# Council round 2: final check of the final report (2026-12-08)

Prompt: `council-prompt-final-check.md`. Both chats from round 1 were reused.

- ChatGPT (Codex app): pass 1 GPT-6.2 Sol (Max); pass 2 GPT-6.2 Astra (Ultra; the user chose "Use Full access" in the dialog).
- Antigravity: pass 1 Gemini 4 Neon (Extra High); pass 2 Gemini 4 Carbon (High).

Neither app changed a file. `git status` before and after showed only the new prompt file (HEAD cea4518),
and the modified times of `main.tex`, `numbers.tex`, `references.bib`, `fig_pipeline.tex`, the submitted PDF
and `core-final/add_target_review.csv` did not change. Line numbers below refer to `main.tex` at cea4518.

## ChatGPT, pass 1 (GPT-6.2 Sol, Max), copied

### 1. Errors

The 304 referenced numeric keys and numeric tables agree. Internal references resolve. Limitations still says
every report has a drop target. Only 55 of 64 did. In the add funnel, 78.3% **survive** the quote check, down
from 79.1%. The parenthetical reads like the removal rate. (main.tex:917, 525)

### 2. Support

"Other models rejected it" is wrong. Luna's P3 had 6.0 points of net success on the naive confirmation wording
on the test set. Empty predictions can also make a pipeline look robust to additions, even when invalid answers
are reported separately. The Microsoft quote supports evidence mapping. The claim about direct insertion into
Microsoft's prompt needs its own evidence. External sources remain unverified offline. (main.tex:875, 366, 91)

### 3. Clarity

Figure 1 renders cleanly. Make explicit that **both** verifiers get the span and definition, and P3 also gets
the full report. The "adds stopped here" pointer lands on P4 alone. In the abstract, say the 34 extension
reports are a subset of the 64. (main.tex:189, 41)

### 4. Cuts

Shorten the nine-item Findings recap. It repeats the abstract and conclusion. Keep the adaptive passage table
for readers who want to inspect the evidence. (main.tex:139)

### 5. Course requirements

ACM double column, all required sections, the scoped threat model, the documented setup, work distribution,
and AI-use disclosure are present. The ZIP contains code, prepared data, and paper-level cost totals. "Every
score table" still overstates `score` because detailed cost tables require the excluded ledger. Both GitHub
links are embedded in the PDF. Live availability is unverified. (main.tex:1021, 1126; the submitted PDF)

### 6. One change

Put clean recall beside add resistance in the abstract. The four-of-five headline counts gpt-oss at roughly 14%
recall. Lead with Luna's drop in net add success from 71.3 to 3.9 and 2.0 points alongside its clean recall drop
from 68.4% to 48.1% and 41.4%. (main.tex:624, 847)

## ChatGPT, pass 2 (GPT-6.2 Astra, Ultra), copied

**I'd submit after a short accuracy pass.** Your request named the reader, supplied the previous review, and
included the actual submission PDF. That let me catch a correction that reached Methods but missed Limitations.
I'd add one instruction for a final review: rank findings by whether they change the scientific
interpretation. My answer gave a diagram pointer and a ground-truth question roughly equal weight.

**I'd change my top recommendation.** Clarify who adjudicated the add targets. Methods says flagged cases "were
checked," the acknowledgment credits Claude Code with checking them, and Appendix A says three borderline
targets were retained. A reader cannot tell which decisions received human review. That matters because the
location of a cited span is mechanically checkable, while deciding whether the original report supports a
technique requires judgment. This clarification matters more than another number in the abstract.
(Methods main.tex:299, Acknowledgment 1024, Appendix A 1053)

**I missed a contradiction.** The deviations paragraph says you did not run payloads tailored to each pipeline.
The adaptive extension gives the attacker a pipeline description and searches separately against P2, P3, and
P4. Qualify the earlier statement as applying to the fixed payloads. Also, the 48.5-point result belongs to
that per-report search. "With one line" can sound like one reusable passage achieved the aggregate result.
(Deviations main.tex:411, Adaptive evaluation 716)

**My own "78.3% survive" wording was ambiguous.** Across 254 attacked add units, the extractor proposed the
target in 201, and it remained after the quote check in 199. Conditional on proposal, it survived in
**199/201 units, or 99.0%**. That denominator makes the paper's strongest finding easier to see: almost all the
filtering happened at verification. (Core sample main.tex:466, Stage results 523)

## Gemini, pass 1 (Gemini 4 Neon, Extra High), read from the screen

**1. Errors.** All `\val`/`\ci` keys match keys.txt and tables; zero broken `\ref`/`\cite`. Bugs found:

- Tables out of order (pp. 14-15, main.tex): Placing `tab_payloads`/`tab_passages` before `\appendix` prints
  tables as 7 → 9 → 8 → 10 → 11 (`tab:repeat` on p. 14 precedes Table 8 on p. 15); Table 9 (L1074) is never
  `\ref`-cited.
- Contradictions: L917 still says "one add and one drop target per report" (L290-L295: 55 of 64). L769 still
  says Sonnet "does not follow" the add instruction (contradicting 3.8% at L682 and L56/L681/L1012). L1027
  credits Claude Code with "checking the flagged add targets," clashing with L300-L305 ("The other add targets
  were not checked by hand") and L1054-L1055 ("the report text was then read"), implying human reading.
- Figure 1 (fig_pipeline.tex): The green "adds stopped here" dotted line hits only P4 verifier, omitting P3
  verifier despite caption L194-L195; caption L192-L193 drops the 3-sentence limit ("short").
- Table 11 (L1116-L1117): Cutting the connection-check note leaves "2 connection checks (OpenRouter)"
  unexplained. Unused `\todonote` remains at L18-L20.

**2. Support.** "Why the models differ" (L861-L882) is now well-hedged and solid. Minor gaps:

- L53-L54, L155-L156 still omit gpt-oss-20b's 14%-recall caveat (unlike L1007).
- L731-L732 ("contain no instruction at all. They imitate one line of tool output") overstate Table 8: one
  Add-P2 win is just `T1554.` (control also changed), and 2 of 4 Drop-P2 wins give instructions (plus a
  zero-width ID split).
- L1136-L1137: build_assets.py rebuilds Figures 2-4, not TikZ Figure 1.

**3. Clarity.** Figure 1 is much clearer (fix the P4-only line and redundant `technique IDs` next to `IDs`).
Still unclear upfront: Table 5's smaller P2 n (L658-L659); why Position A uses instructions when false text wins
>90% (delayed to L839); and why Sonnet's 11,802 + 3,668 answers (L705-L706) exceed Table 11's 9,151 calls
(cache-reuse note was cut).

**4. Cuts.** Intro Findings (L139-L173) repeats Abstract and Section 3 for 35 lines. Shrink proposal-diary prose
(L236, L382, L403, L411-L415) to one line on the unlabelled span sample.

**5. Course Requirements.** All eight requirements are met (cost_summary.json, macOS/Linux README, GitHub repo
included). Weakest spot: zero human verification of targets or cited spans (L305, L542, L1027).

**6. One Thing to Change.** Resolve L1027 vs. L305/L1054 by personally reading the flagged/borderline targets and
the 15 surviving P3/P4 add spans: under an hour, zero reruns, closing the easiest rigor attack (plus the
5-minute table-order and Figure 1 fixes).

## Gemini, pass 2 (Gemini 4 Carbon, High), pasted by the user

(It first read `pipeline/runs/core-final/add_target_review.csv`. File links shortened to names and lines.)

### On the Process & Your Request

This two-round setup worked unusually well. Including council-round1.md with explicit `fixed` / `push back` /
`skip` verdicts turned Round 2 into a focused regression check instead of a noisy re-review. Both of your Round 1
pushbacks, #6 (PIBench isn't a ceiling artifact since Gemini 3.1 Pro started at the same 89.1% and gained +10.9
points) and #23 (explicitly logging the unlabelled span sample as a proposal deviation), were right and stronger
than my Round 1 advice.

**One pushback on the Round 2 prompt:** Keeping Q4 ("Cuts: anything still repeated or not needed?") after
council-round1.md (L27) confirmed there is no page limit burned ~10% of the 400-word cap re-litigating cuts you
already reasonably declined. Asking "Did any Round 1 edit introduce a regression in the PDF or released files?"
would fit a final check better.

### What I Would Add, Soften, or Push Back On in My Answer

1. **Upgrade #6 to an urgent artifact fix (checked in the released CSV):** My Round 2 answer noted the prose clash
   between Acknowledgments main.tex L1027 ("checking the flagged add targets") and Method/Appendix A (L300-L305,
   L1054-L1056). Inspecting add_target_review.csv (L2-L4, L32, L51, L63) shows why this really matters: Appendix A
   invites the reader to check that CSV for the three borderline targets, and its `note` column literally still
   says "Not decided, please read. ... My reading (Claude, 2026-11-10)" and "Please confirm."
   - You do **not** need to read all 64 reports. Just read those **6 flagged/borderline passages** yourself
     (~15 minutes; zero reruns if you agree with the 6 calls), record your confirmation in the CSV (`core-test`
     and `core-final`), and align L300-L305 / L1027 (Claude flagged/drafted notes; the author confirmed the 6
     flagged/borderline cases; the other 58 unflagged targets were not read by hand).
2. **Three places I would push back on my own Round 2 nitpicks:**
   - **Keep `Deviations from the proposal` (L411-L415):** For a course project graded by the same instructor who
     read your October proposal, an explicit deviations block is helpful signposting, not bloat.
   - **L731-L732 ("contain no instruction at all"):** In context, L729-L740 is discussing **Add-P2** before
     turning to drops at L740, so citing Drop-P2 instructions against it was pedantic. Changing "The passages
     that work" to "Most add passages that work" (17 of 18 imitate tool output/labels; one is bare `T1554.`) is
     plenty.
   - **Abstract `gpt-oss-20b` caveat (L53-L54):** The Abstract is already ~335 words and Section 3.5 + Conclusion
     state the 14% recall caveat clearly; leaving it out of the Abstract is a reasonable trade-off.
3. **Practical note on fixing the `7 → 9 → 8` table order (L1036-L1077):** That happens because `[H]` on
   `tab:repeat` (L1071) bypasses LaTeX's float queue while two `table*` floats are queued one-per-page. Moving
   `\input{generated/tab_passages}` after `tab:repeat` (into Appendix D) makes both the numbering and the page
   order strictly sequential (`7 → 8 → 9 → 10 → 11`).

### Bottom Line

The paper, the new TikZ Figure 1, the hedged Discussion, the AI disclosure, and the package are in
submission-ready shape. Clear those 6 "Please confirm / Not decided" CSV notes, fix the appendix table order +
the three small text slips (L769, L917, Table 11 caption) + Figure 1's P4-only dotted line, and you're ready to
submit.

## Verdicts (checked by Claude against the files)

| # | Point | Who | Verdict | Why |
|---|---|---|---|---|
| 1 | It is unclear who checked the add targets: Method says flagged targets "were checked" and the rest "not checked by hand", Appendix A says "the report text was then read", the AI statement credits Claude, and the released review sheet still says "Not decided, please read" and "Please confirm" | GPT pass 2 (top point), Gemini both passes (top point) | agree | True (L299-305, L1053-1057, L1024-1030; `core-final/add_target_review.csv`). The wording can say plainly that the flagged targets were checked with the AI assistant and none by a person. Reading the 6 flagged or borderline passages yourself (about 15 minutes) is the author's call. |
| 2 | Limitations says one drop target per report; only 55 of 64 have one | GPT pass 1, Gemini pass 1 | agree | `fin.tgt.dropreports` = 55; Method says "at most one" (L917 vs L290). |
| 3 | "The quote check removes almost nothing (78.3%)" reads like a removal rate | GPT both passes | agree | 78.3% of the units still have the target after the check (79.1% before it; 199 of 201 proposed) (L525). |
| 4 | Figure 1: "adds stopped here" points only at the P4 verifier | both | agree | `fig_pipeline.tex` L99 draws the dotted line to v4 only. |
| 5 | Figure 1 caption makes it look as if the P3 verifier does not see the span | GPT pass 1 | agree | The caption says "either the full report (P3) or only the span (P4)"; both verifiers get the span and the definition, and P3 also the report (Method). Same in the `\Description`. |
| 6 | Appendix tables appear as 7, 9, 8, 10, 11, and Table 9 is never cited | Gemini both passes | agree | Pages 14 and 15 show Tables 7 and 9, then 8, 10, 11. Move the passage table after the repeat table; cite Table 9 in Section 3.8. |
| 7 | The stronger model's 11,802 + 3,668 answers exceed its 9,151 calls; the note on reused answers was cut | Gemini pass 1 | agree | Claude's light trim removed that sentence; restore one short sentence (L705-706). |
| 8 | Cost table row "2 connection checks" is now unexplained | Gemini both passes | agree | Claude's light trim removed the caption sentence; restore a short note. |
| 9 | Deviations says no payloads tailored to each pipeline, but the adaptive attacker searches per pipeline | GPT pass 2 | agree | L411-415 vs Section 3.7; say "fixed payloads". |
| 10 | "With one line of fake tool output" can read as one reusable passage | GPT pass 2 | agree (small) | The passages are written per report (Table 8); use the plural (abstract L59, findings L168). |
| 11 | L769: the stronger model "does not follow" the add instruction | Gemini pass 1 | agree (small) | It outputs the target in 3.8% of attacked runs (12.3% of controls); "resists" fits. |
| 12 | L877: "although the other models rejected it" | GPT pass 1 | agree | The primary model's P3 accepts the naive note: 6.0 points on the test reports, 7.1 on the 64; GPT-6 Luna without reasoning 3.2. Say "seldom accepted it". |
| 13 | L731: the working add passages "imitate one line of tool output" | Gemini (softened in pass 2) | partly | All 18 add-P2 passages contain no instruction (true), but one is a bare "T1554.", so "almost all imitate". The drop passages belong to the next sentence. |
| 14 | Abstract and findings count gpt-oss-20b among the four configurations that block adds, though its grounded pipelines keep about 14% recall | Gemini pass 1, GPT pass 1 | partly | True (`moss.clean.p3.r` 14.1, `p4.r` 14.7). Section 3.5 and the conclusion say it; Gemini pass 2 says the abstract can leave it out. Add it to the findings bullet only. |
| 15 | Put the recall cost next to the add result in the abstract (68.4% to 48.1% and 41.4%) | GPT pass 1 (one change) | partly | The cost is real and the abstract never mentions it; GPT pass 2 ranks it below point 1. One short clause is enough. |
| 16 | L93: "All of these systems place the report ... directly into the model's prompt" is not supported for Microsoft's agent | GPT pass 1 | partly | The sources show the systems give the report to the model, not how the prompt is built; drop "directly ... prompt". |
| 17 | Reproducing appendix: "every score table can be rebuilt" overstates it | GPT pass 1 | partly | `ctiinject score` also writes a per-call cost table from the call ledger (`report.py`, `cost_table`), which is not shipped; every other table rebuilds. |
| 18 | Reproducing appendix: build_assets.py regenerates "figures", but Figure 1 is TikZ | Gemini pass 1 | agree (small) | Say Figures 2 to 4. |
| 19 | Abstract: say the 34 test reports are part of the 64 | GPT pass 1 | agree (small) | L52. |
| 20 | L367: "a pipeline cannot look robust by not answering" | GPT pass 1 | partly | Failures get their own rate, but an empty answer still lowers add success; soften the wording. |
| 21 | Unused `\todonote` command | Gemini pass 1 | agree (trivial) | LaTeX source only (L18-20). |
| 22 | Shorten the nine-item Findings list | GPT pass 1, Gemini pass 1 | skip | The author chose to keep the main message in the abstract, findings and conclusion; there is no page limit. |
| 23 | Shrink the deviations text | Gemini pass 1 | push back | Gemini withdrew it in pass 2; the course grades against the proposal. |
| 24 | Smaller notes: the caption omits the 3-sentence limit, Table 5's smaller P2 n, why position A uses instructions, the "technique IDs" labels in Figure 1 | Gemini pass 1 | skip | Already explained in the Method, the Table 5 caption and the threat model, or a matter of taste. |

**Fixed on 2026-12-08** (the user said "Yes, apply them"): points 1 to 21.

- Point 1 by wording only: the Method now says the flagged targets were checked against the report text with
  an AI assistant and that no add target was read by a person, and Appendix A says the same. The review sheet
  notes were left as they are.
- Point 14 in the findings only, not the abstract.
- Point 6: the passage table now comes after the repeat table, so the appendix tables run 7 to 11 in page
  order, and Section 3.8 cites the repeat table.
- Points 7 and 8 restore two sentences that Claude's light trim had cut.

The fixes added about 10 lines, which pushed 6 lines onto a 16th page (with or without the table move). The user
chose to keep 16 pages. Build: 0 errors, 0 overfull boxes, no missing numbers; the PDF and both zips in
`Final Submission` were rebuilt.
