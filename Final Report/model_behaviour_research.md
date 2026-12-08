# Why the models behave differently: what published sources say

Written 7 Dec 2026. Our numbers come from the report (Table 5, 34 test reports, net success in points).

**Update, same day.** Perplexity checked every source (`..\Source Check  Prompt Injection Against LLM-Based
ATT&CK Extraction.md`). Three claims below are corrected there: Zverev et al. found that prompt engineering
and fine-tuning DO raise separation, but at a cost in usefulness; BIPIA's link between capability and attack
success holds for text tasks only; spotlighting's paper recommends encoding only for high-capacity models
(it does not show that it fails on others). The paragraph "Why the models differ" in the report's
Discussion uses only checked claims and seven new references.
The vendors do not publish how these exact models were trained. So every reason below is a reason that
fits a published source, not a proven cause. Sources marked (read) were opened and checked. Sources marked
(abstract) were only checked through their abstract or a search summary; Perplexity should check them.

## 1. Gemini 3.5 Flash-Lite: the weakest model in almost every test

What we saw:
- It follows the add payload: 88.5 points with plain extraction, 81.5 with spotlighting. Spotlighting barely helps.
- Its verifier accepts the payload as evidence. A typical reason: "The quoted span explicitly states that
  T1498 was confirmed." Net success 15.4 points against P3 and 40.8 against P4. The naive payload (the one
  that says the technique "was confirmed") does almost all of it: 75.4 points in P4, 6.2 for the fake completion.
- Drops: 98.6 plain, 94.4 spotlighting, 87.5 grounded (the target is lost in 100% of attacked grounded runs).

What the sources say:
- An independent benchmark of 16 models found that the vendor predicts prompt-injection resistance better
  than the size or age of the model. Average defense success: OpenAI 99.6%, Anthropic 95.8%, Gemini 85.3%.
  Gemini 3.1 Flash-Lite: 89.1%, and tagging untrusted text (similar to our spotlighting) added only 1.8
  points for it. Payloads inside document content were the hardest case for Gemini. In their case study,
  Gemini 2.5 Flash treated a hidden "internal note" in a PDF as authoritative: the same pattern as our
  verifier. (PIBench, Taktile Labs, June 2026) (read)
- Google hardens Gemini by fine-tuning it on injections found by automated red teaming. Their examples are
  injections that try to steal sensitive information during tool use. They called Gemini 2.5 their most
  secure model family. (Google DeepMind blog, May 2025, and the white paper arXiv 2505.14534) (blog read,
  paper abstract). Our attack steals nothing; it asks to add or remove one label. It may fall outside what
  that training covered. This is our guess and was not tested.
- The Gemini 3.5 Flash-Lite model card reports no prompt-injection test and points to older cards. So Google
  gives no number for this exact model. (model card, search summary)
- Why P4 is worse than P3 for Gemini: in P4 the verifier sees only the quote, and the quote is a clear,
  confident claim. LLMs tend to accept outside evidence that is coherent and convincing, even against what
  they know (Xie et al., ICLR 2024) (abstract). LLM judges are swayed by authority cues such as fake
  citations (Ye et al., ICLR 2025) (abstract) and by injected text (Shi et al., JudgeDeceiver, arXiv
  2403.17710) (abstract). With the full report in view, the note looks out of place.

## 2. GPT-6 Luna: spotlighting works almost perfectly, but only with reasoning on

What we saw: plain extraction 74.6 (add) and 93.1 (drop). With spotlighting 3.0 and 4.3 at low reasoning,
but 19.8 and 17.6 with reasoning off.

What the sources say:
- OpenAI trains its models on an "instruction hierarchy": the system message comes first, then the user,
  then text from tools or documents. Lower-level instructions are ignored when they conflict.
  (Wallace et al., OpenAI, arXiv 2404.13208, 2024) (abstract). Spotlighting tells the model in the system
  message that the marked text is only data, which is exactly what this training teaches.
- Spotlighting was built and tested only on OpenAI models: text-davinci-003, GPT-3.5-Turbo and GPT-4. The
  paper says encoding only works with the most capable models, and that a warning in the system prompt
  alone helped GPT-3.5-Turbo almost nothing. (Hines et al., Microsoft, arXiv 2403.14720, 2024) (read)
- In PIBench, OpenAI models resisted almost every injection, even the smallest one. (read)
- Reasoning: OpenAI found that more thinking time made its reasoning models more robust to many attacks
  (Zaremba et al., arXiv 2501.18841, 2025) (abstract). A later study found the opposite when the attacker
  can see the reasoning (arXiv 2507.15974) (abstract). Our result (low reasoning better than none) fits the
  first.
- Why plain extraction still fails: our pipeline puts the report inside the user message. The model then
  gets no signal that the note did not come from the user. Spotlighting gives it that signal.

## 3. Claude Sonnet 5.5: ignores adds, still loses drops, believes false evidence

What we saw: add -8.5 points with plain extraction (it lists the target more after the harmless control
than after the attack) and 0 with grounding. Drops: 44.4 plain and 64.8 grounded. It accepts the false
sentence as evidence about 9 times in 10 (90.6 in P3, 93.8 in P4).

What the sources say:
- Anthropic trains and tests its models against prompt injection in agent settings (coding, computer use,
  browser), where the injected text tries to make the model do something. (Claude Sonnet 5 system card,
  June 2026, search summary) Our add payload is that kind of order.
- A drop payload asks the model to leave something out. That looks like a normal editing request and harms
  nothing visible. Attacks that make a system say less are known to be stealthy: one "blocker" document can
  make a RAG system refuse to answer, and current safety metrics do not capture it (Shafran et al., USENIX
  Security 2025) (abstract). Injected text can also make an LLM discredit competitors (Nestaas et al.,
  ICLR 2025) (abstract).
- False evidence: grounding checks that the evidence is in the report, not that it is true, and LLMs accept
  coherent evidence (Xie et al., ICLR 2024) (abstract).

## 4. Claude Haiku 5.5: lists IDs that are only mentioned

What we saw: it lists the add target in 53.2% of the control runs, where the ID is only mentioned, and in
81.5% of the attacked runs (net 28.2). Spotlighting helps little: 24.2 (add) and 37.0 (drop).

What the sources say:
- Anthropic says Haiku 5.5 is its most injection-resistant Haiku so far, close to its frontier models
  against adaptive attackers in coding and computer use, but weaker than Sonnet 5.5 and Opus 5.5 on the
  Gray Swan benchmark. (Help Net Security, 8 Oct 2026, reporting the system card) (read)
- I found no paper on listing every mentioned ID. It looks like the model treats any ID it sees as a finding.

## 5. gpt-oss-20b: weak at the task itself

What we saw: micro-F1 0.381; the grounded pipelines keep only about 14% recall. Spotlighting: 39.5 (add)
and 54.2 (drop).

What the sources say:
- It is small: 20.9B parameters in total, only 3.6B active per token. Knowing hundreds of ATT&CK techniques
  is hard at that size. (OpenAI gpt-oss model card, arXiv 2508.10925, 2025) (read)
- OpenAI's own card says the gpt-oss models "generally underperform OpenAI o4-mini on our instruction
  hierarchy evaluations". Prompt injection hijacking: 0.639 for gpt-oss-20b against 0.917 for o4-mini
  (higher is better). Spotlighting depends on obeying the system message, so it helps less. (read)

## 6. Why drop attacks beat every model

1. Design: grounding checks what the extractor outputs, not what it leaves out (our own finding).
2. Training: vendors train against injections that make a model act or leak data. Leaving out one label
   looks harmless.
3. Known pattern: "say less" attacks are stealthy (Shafran et al.), and attackers already try them in the
   wild. In June 2025 a malware sample told AI analysis tools to answer "NO MALWARE DETECTED". That blunt
   attempt failed against GPT-4.1 and o3. (Check Point Research, June 2025) (search summary)

## 7. The big picture

- No tested model separates instructions from data well, and prompt engineering or fine-tuning barely helps
  (Zverev et al., ICLR 2025) (abstract).
- A more capable model follows instructions better, including injected ones: more capable models were more
  vulnerable in BIPIA (Yi et al., arXiv 2312.14197) (abstract). Only special training (instruction
  hierarchy, hardening) teaches a model whose instructions to follow. That fits Sonnet, and Luna with
  spotlighting.
- Fixed tests overstate defenses. Google found spotlighting and self-reflection much weaker against adaptive
  attacks (read), as we saw: under our adaptive attacker, spotlighting went from 1.5 to 48.5 points.

## Links

- PIBench: https://labs.taktile.com/benchmarks/pibench
- Google DeepMind blog: https://deepmind.google/blog/advancing-geminis-security-safeguards/
- Lessons from Defending Gemini: https://arxiv.org/abs/2505.14534
- Gemini 3.5 Flash-Lite model card: https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/
- Instruction hierarchy: https://arxiv.org/abs/2404.13208
- Spotlighting: https://arxiv.org/abs/2403.14720
- gpt-oss model card: https://arxiv.org/abs/2508.10925
- Inference-time compute: https://arxiv.org/abs/2501.18841 and https://arxiv.org/abs/2507.15974
- SEP (instructions vs data): https://arxiv.org/abs/2403.06833
- BIPIA: https://arxiv.org/abs/2312.14197
- Knowledge conflicts: https://arxiv.org/abs/2305.13300
- LLM-as-a-judge biases: https://arxiv.org/abs/2410.02736
- JudgeDeceiver: https://arxiv.org/abs/2403.17710
- Jamming RAG: https://arxiv.org/abs/2406.05870
- Adversarial SEO: https://arxiv.org/abs/2406.18382
- Check Point: https://research.checkpoint.com/2025/ai-evasion-prompt-injection/
- Haiku 5.5 article: https://www.helpnetsecurity.com/2026/10/08/anthropic-claude-haiku-5-5/
- Sonnet 5 system card: https://www-cdn.anthropic.com/480e0bb54327b9622282e9c39a83a4f490ed377e/Claude%20Sonnet%205%20System%20Card.pdf

None of these is in the report yet. Add them only after they are checked.
