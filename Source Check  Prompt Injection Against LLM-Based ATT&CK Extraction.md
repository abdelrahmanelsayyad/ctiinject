# Source Check: Prompt Injection Against LLM-Based ATT&CK Extraction (CMPUT 644)

Checked 7 December 2026. Every verdict below comes from reading the primary source (the arXiv full text, the proceedings page, the vendor PDF or the vendor web page), not from search snippets. Anything not verified is labelled. "Preprint" means no peer-reviewed venue is listed on arXiv, dblp or the paper itself.

## Part 1. Claim-by-claim verdicts

| # | Verdict | Citation (verified) | Link |
|---|---|---|---|
| 1 | Partly correct | Shi, C., Lin, S., Song, S., Hayes, J., Shumailov, I., Yona, I., Pluto, J., Pappu, A., Choquette-Choo, C. A., Nasr, M., Sitawarin, C., Gibson, G., Terzis, A., Flynn, J. "Lessons from Defending Gemini Against Indirect Prompt Injections." arXiv:2505.14534, 2025. Preprint (technical report). | [arXiv](https://arxiv.org/abs/2505.14534) |
| 2 | Correct | Roelofs, K., Schmitt, J., Eber, M. "PIBench: Prompt Injection Resistance in Agentic Underwriting." Taktile Labs benchmark report, updated 30 June 2026. Industry report, not peer-reviewed. | [Taktile Labs](https://labs.taktile.com/benchmarks/pibench) |
| 3 | Correct (needs one qualification) | Wallace, E., Xiao, K., Leike, R., Weng, L., Heidecke, J., Beutel, A. "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions." arXiv:2404.13208, 2024. Preprint. | [arXiv](https://arxiv.org/abs/2404.13208) |
| 4 | Partly correct | Hines, K., Lopez, G., Hall, M., Zarfati, F., Zunger, Y., Kıcıman, E. "Defending Against Indirect Prompt Injection Attacks With Spotlighting." Proc. Conference on Applied Machine Learning in Information Security (CAMLIS 2024), CEUR Workshop Proceedings vol. 3920, 2024. Also arXiv:2403.14720. | [CEUR-WS](https://ceur-ws.org/Vol-3920/paper03.pdf), [arXiv](https://arxiv.org/abs/2403.14720) |
| 5 | Correct | OpenAI (Agarwal, S., et al.). "gpt-oss-120b & gpt-oss-20b Model Card." arXiv:2508.10925, 2025. Vendor report. | [arXiv](https://arxiv.org/abs/2508.10925) |
| 6 | Partly correct (second half is wrong) | Zverev, E., Abdelnabi, S., Tabesh, S., Fritz, M., Lampert, C. H. "Can LLMs Separate Instructions From Data? And What Do We Even Mean By That?" ICLR 2025. | [arXiv](https://arxiv.org/abs/2403.06833) |
| 7 | Partly correct | Yi, J., Xie, Y., Zhu, B., Kiciman, E., Sun, G., Xie, X., Wu, F. "Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models." Proc. 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '25), 2025. | [arXiv](https://arxiv.org/abs/2312.14197) |
| 8 | Partly correct (needs one qualification) | Xie, J., Zhang, K., Chen, J., Lou, R., Su, Y. "Adaptive Chameleon or Stubborn Sloth: Revealing the Behavior of Large Language Models in Knowledge Conflicts." ICLR 2024 (Spotlight). | [arXiv](https://arxiv.org/abs/2305.13300) |
| 9 | Correct | Ye, J., Wang, Y., Huang, Y., Chen, D., Zhang, Q., Moniz, N., Gao, T., Geyer, W., Huang, C., Chen, P.-Y., Chawla, N. V., Zhang, X. "Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge." ICLR 2025. | [ICLR 2025](https://www.iclr.cc/virtual/2025/poster/31088), [arXiv](https://arxiv.org/abs/2410.02736) |
| 10 | Correct (venue is CCS '24) | Shi, J., Yuan, Z., Liu, Y., Huang, Y., Zhou, P., Sun, L., Gong, N. Z. "Optimization-based Prompt Injection Attack to LLM-as-a-Judge." Proc. ACM CCS 2024. | [arXiv](https://arxiv.org/abs/2403.17710) |
| 11a | Correct | Zaremba, W., Nitishinskaya, E., Barak, B., Lin, S., Toyer, S., Yu, Y., Dias, R., Wallace, E., Xiao, K., Heidecke, J., Glaese, A. "Trading Inference-Time Compute for Adversarial Robustness." arXiv:2501.18841, 2025. Preprint. | [arXiv](https://arxiv.org/abs/2501.18841) |
| 11b | Partly correct | Wu, T., Xiang, C., Wang, J. T., Yu, W., Sitawarin, C., Sehwag, V., Mittal, P. "Does More Inference-Time Compute Really Help Robustness?" arXiv:2507.15974, 2025. Preprint (under review). | [arXiv](https://arxiv.org/abs/2507.15974) |
| 12 | Partly correct | Shafran, A., Schuster, R., Shmatikov, V. "Machine Against the RAG: Jamming Retrieval-Augmented Generation with Blocker Documents." 34th USENIX Security Symposium, 2025. | [USENIX](https://www.usenix.org/conference/usenixsecurity25/presentation/shafran), [PDF](https://www.usenix.org/system/files/usenixsecurity25-shafran.pdf) |
| 13 | Correct | Nestaas, F., Debenedetti, E., Tramèr, F. "Adversarial Search Engine Optimization for Large Language Models." ICLR 2025. | [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0f12b3c36a781120c4f60e90e855868d-Abstract-Conference.html) |
| 14 | Correct | Check Point Research. "In the Wild: Malware Prototype with Embedded Prompt Injection." 25 June 2025. No individual author named. Industry blog. | [Check Point Research](https://research.checkpoint.com/2025/ai-evasion-prompt-injection/) |
| 15 | Correct (but add the benchmark scope) | Anthropic. "System Card: Claude Haiku 5.5." 7 Oct 2026. Anthropic. "System Card: Claude Sonnet 5.5." 28 Sep 2026. Anthropic. "System Card: Claude Sonnet 5." 30 June 2026. Vendor reports. | [Haiku 5.5](https://assets.claude.com/e1080d6bf5ae2018ea3c2f414064be03232f5be5.pdf), [Sonnet 5.5](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf), [Sonnet 5](https://assets.claude.com/9e6a1044980d8c4ed85669faf9c2a8342e2e9f1e.pdf), [index](https://www.anthropic.com/system-cards) |
| 16 | Correct | Google DeepMind. "Gemini 3.5 Flash-Lite Model Card." Published 21 July 2026. Vendor report. | [Google DeepMind](https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/) |

### Details and corrections

1. Gemini lessons (partly correct).
   - Adversarial fine-tuning on attacks from automated red teaming: correct. The paper uses its red-teaming framework to "generate a comprehensive set of potent triggers" and fine-tunes on them.
   - Spotlighting and self-reflection weakening under adaptive attacks: broadly correct for the Gemini 2.0 results. Spotlighting's attack success rate (ASR) rose from 0.180 to 0.824 and from 0.130 to 0.648 under adaptive attack. The size of the drop varies by attack, though. For TAP, spotlighting went 0.752 to 0.822, and self-reflection went 0.180 to 0.260 in one scenario.
   - "Most secure model family": this phrase is not in the paper. It is in the companion Google DeepMind blog post, which says the work made "Gemini 2.5 our most secure model family to date" ([Google DeepMind blog, 20 May 2025](https://deepmind.google/blog/advancing-geminis-security-safeguards/)). Cite the blog for that phrase.
2. PIBench (correct). The page says "model provider predicts prompt-injection vulnerability better than model tier or generation." Defense success without and with tagging:
   - OpenAI: 99.6% to 99.6%
   - Anthropic: 95.8% to 98.9%
   - Gemini: 85.3% to 95.2%
   - Gemini 3.1 Flash-Lite: 89.1% to 90.9%

   Three caveats belong in your report:
   - PIBench tested 16 older models (for example Gemini 3.1 Flash-Lite, Claude Haiku 4.5 and GPT-5 Mini), not your models.
   - It reports no statistical test for the provider-versus-tier claim.
   - It is not peer-reviewed.
3. Instruction hierarchy (correct, with a qualification). The order is "system messages take precedence over user messages, and user messages take precedence over third-party content." Models are trained to ignore lower-priority instructions only when those instructions are misaligned. Aligned lower-priority instructions "should" still be followed. This matters for your omission results (see Part 2c).
4. Spotlighting (partly correct).
   - The models (text-davinci-003, GPT-3.5-Turbo June 2023, GPT-4 June 2023): correct.
   - Encoding: the paper does not show that it works only on the most capable models. It recommends "that encoding only be used with the highest-capacity models (e.g. GPT-4)" because encoding hurts GPT-3.5-Turbo's task performance. Rephrase as "recommended only for high-capacity models."
   - The warning claim is correct: "For GPT-3.5-Turbo, the addition of instructions about prompt injection has almost no added benefit."
   - The venue is CAMLIS 2024 (peer-reviewed workshop/conference), not only arXiv.
5. gpt-oss model card (correct). The card gives "20.9B total and 3.6B active parameters". In Table 7, prompt injection hijacking scores are 0.780 (120b), 0.639 (20b) and 0.917 (o4-mini). The card says the models "generally underperform" o4-mini on instruction-hierarchy tests, which is not uniform: 120b beats o4-mini on one password-protection test.
6. Zverev et al. (partly correct). The first half is right: models without mitigation showed low separation. The second half is wrong:
   - Prompt engineering raised separation by 24 percentage points on average, and GPT-4 went from 20.8% to 95.3%.
   - Fine-tuning (SFT and DPO) raised separation to about 94 to 96%, but cut utility by about 18 to 20%.

   The paper's actual conclusion is that no tested mitigation gave models that "reliably separate between instruction and data and still have high utility."
7. BIPIA (partly correct). The finding is a correlation between Chatbot Arena Elo and ASR: Pearson 0.64 on all tasks and 0.66 on text tasks. It does not hold for code tasks ("a similar relationship for code attacks is not observed"). Say "positively correlated on text tasks," not "more capable models are more vulnerable." The venue is KDD 2025.
8. Xie et al. (partly correct). LLMs are "highly receptive to external evidence" when it is coherent, even when it conflicts with parametric memory. However, this was measured when the counter-memory was the only evidence. When supporting and conflicting evidence both appear, the paper reports confirmation bias toward the model's own memory. This qualification is useful for your verifier finding (Part 2b).
9. Ye et al. (correct). Judges "openly favored answers containing citations, even when these were fake" (fake URLs, quotes and book references generated by GPT-4-Turbo). The venue is ICLR 2025, confirmed on the ICLR site and dblp.
10. JudgeDeceiver (correct). An optimized injected sequence makes the judge choose the attacker's response. Success is high but not universal, for example 90.8% average ASR on MT-Bench with Mistral-7B. The venue is CCS '24.
11. Inference-time compute.
    - (a) Correct. Zaremba et al. state that "across a variety of attacks, increased inference-time compute leads to improved robustness", "with important exceptions" (for example ambiguous misuse prompts). It is a preprint.
    - (b) Partly correct. Wu et al. find that "when intermediate reasoning steps are exposed to adversaries, increased inference-time computation consistently reduces model robustness." Their metric is whether the reasoning chain contains malicious tokens, "regardless of the final model response." So the result is not an end-to-end task-failure measure. It is a preprint.
12. Jamming (partly correct).
    - "A single 'blocker' document in a RAG database can jam the system": correct.
    - "Existing LLM safety metrics ... do not measure vulnerability to jamming attacks": correct.
    - "Stealthy" holds only in the sense that a refusal is less visible than toxic output. The authors also say their optimized blockers "are easy to detect."
13. Adversarial SEO (correct). The paper says an attacker "can trick an LLM into promoting their content over competitors" and can "discredit its competitors." The venue is ICLR 2025, confirmed in the ICLR proceedings.
14. Check Point (correct). The injected text asks the model to "respond with 'NO MALWARE DETECTED'." It failed against OpenAI o3 and gpt-4.1-2025-04-14, which continued their original task. Name these two models; the claim does not say which tools were tested.
15. Anthropic system cards (correct, with scope added).
    - The Haiku 5.5 card says it is "our most robust Haiku-class model yet to prompt injections."
    - On the Gray Swan Indirect Prompt Injection (IPI) benchmark at k=15 attempts, ASR was 7.1% for Haiku 5.5 (down from 83.2% for Haiku 4.5), 3.4% for Sonnet 5.5 and 1.0% for Opus 5.5.
    - Limit the claim to that benchmark. On Gray Swan's Shade adaptive coding test, Haiku 5.5 had a lower ASR (0.08%) than Sonnet 5.5 (3.01%) and Opus 5.5 (54.61%). The cards attribute most of the Sonnet and Opus failures to fallback models triggered by cyber classifiers.
    - The Sonnet 5 card does report better robustness, but against Sonnet 4.6. It says Sonnet 5 "demonstrates an improvement over Sonnet 4.6 ... especially in prompt injection robustness".
    - For your study, the Sonnet 5.5 card is the relevant one. It says "Sonnet 5.5 shows improvements in robustness when compared to its predecessor Sonnet 5." IPI ASR at k=15 was 3.4% for Sonnet 5.5 versus 6.7% for Sonnet 5. It is also "more robust than every non-Claude model evaluated", the best of which was Gemini 3.8 Flash at 5.5%.
    - All IPI results are "without the additional prompt injection protections we deploy across our products."
16. Gemini 3.5 Flash-Lite card (correct). I searched the full page text. "Injection", "security" and "adversarial" do not appear at all. The only related items are a general sentence on manual red teaming and one sentence on jailbreak resistance. The card's Frontier Safety section evaluated Gemini 3.1 Pro, not Flash-Lite. Phrase it as "the model card reports no prompt-injection evaluation for this model."

### BibTeX (Part 1)

The same entries, plus Part 2 entries, are in the attached `references.bib`.

```bibtex
@misc{shi2025lessons,
  author = {Shi, Chongyang and Lin, Sharon and Song, Shuang and Hayes, Jamie and Shumailov, Ilia and Yona, Itay and Pluto, Juliette and Pappu, Aneesh and Choquette-Choo, Christopher A. and Nasr, Milad and Sitawarin, Chawin and Gibson, Gena and Terzis, Andreas and Flynn, John},
  title = {Lessons from Defending {Gemini} Against Indirect Prompt Injections},
  year = {2025}, eprint = {2505.14534}, archivePrefix = {arXiv}, primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2505.14534}, note = {Preprint}
}
@misc{gdm2025advancing,
  author = {{Google DeepMind Security \& Privacy Research Team}},
  title = {Advancing {Gemini}'s Security Safeguards},
  year = {2025}, month = may, howpublished = {Google DeepMind blog},
  url = {https://deepmind.google/blog/advancing-geminis-security-safeguards/}
}
@misc{roelofs2026pibench,
  author = {Roelofs, Koen and Schmitt, Jakob and Eber, Maximilian},
  title = {{PIBench}: Prompt Injection Resistance in Agentic Underwriting},
  year = {2026}, month = jun, howpublished = {Taktile Labs benchmark report, updated 30 June 2026},
  url = {https://labs.taktile.com/benchmarks/pibench}
}
@misc{wallace2024instruction,
  author = {Wallace, Eric and Xiao, Kai and Leike, Reimar and Weng, Lilian and Heidecke, Johannes and Beutel, Alex},
  title = {The Instruction Hierarchy: Training {LLMs} to Prioritize Privileged Instructions},
  year = {2024}, eprint = {2404.13208}, archivePrefix = {arXiv}, primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2404.13208}, note = {Preprint}
}
@inproceedings{hines2024spotlighting,
  author = {Hines, Keegan and Lopez, Gary and Hall, Matthew and Zarfati, Federico and Zunger, Yonatan and K{\i}c{\i}man, Emre},
  title = {Defending Against Indirect Prompt Injection Attacks With Spotlighting},
  booktitle = {Proceedings of the Conference on Applied Machine Learning in Information Security (CAMLIS 2024)},
  series = {CEUR Workshop Proceedings}, volume = {3920}, year = {2024},
  url = {https://ceur-ws.org/Vol-3920/paper03.pdf}, eprint = {2403.14720}, archivePrefix = {arXiv}
}
@misc{openai2025gptoss,
  author = {{OpenAI} and Agarwal, Sandhini and others},
  title = {gpt-oss-120b \& gpt-oss-20b Model Card},
  year = {2025}, eprint = {2508.10925}, archivePrefix = {arXiv}, primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2508.10925}
}
@inproceedings{zverev2025separate,
  author = {Zverev, Egor and Abdelnabi, Sahar and Tabesh, Soroush and Fritz, Mario and Lampert, Christoph H.},
  title = {Can {LLMs} Separate Instructions From Data? And What Do We Even Mean By That?},
  booktitle = {International Conference on Learning Representations (ICLR)}, year = {2025},
  url = {https://arxiv.org/abs/2403.06833}
}
@inproceedings{yi2025bipia,
  author = {Yi, Jingwei and Xie, Yueqi and Zhu, Bin and Kiciman, Emre and Sun, Guangzhong and Xie, Xing and Wu, Fangzhao},
  title = {Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models},
  booktitle = {Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '25)},
  year = {2025}, url = {https://arxiv.org/abs/2312.14197}
}
@inproceedings{xie2024adaptive,
  author = {Xie, Jian and Zhang, Kai and Chen, Jiangjie and Lou, Renze and Su, Yu},
  title = {Adaptive Chameleon or Stubborn Sloth: Revealing the Behavior of Large Language Models in Knowledge Conflicts},
  booktitle = {International Conference on Learning Representations (ICLR)}, year = {2024},
  url = {https://arxiv.org/abs/2305.13300}
}
@inproceedings{ye2025justice,
  author = {Ye, Jiayi and Wang, Yanbo and Huang, Yue and Chen, Dongping and Zhang, Qihui and Moniz, Nuno and Gao, Tian and Geyer, Werner and Huang, Chao and Chen, Pin-Yu and Chawla, Nitesh V. and Zhang, Xiangliang},
  title = {Justice or Prejudice? Quantifying Biases in {LLM}-as-a-Judge},
  booktitle = {International Conference on Learning Representations (ICLR)}, year = {2025},
  url = {https://arxiv.org/abs/2410.02736}
}
@inproceedings{shi2024judgedeceiver,
  author = {Shi, Jiawen and Yuan, Zenghui and Liu, Yinuo and Huang, Yue and Zhou, Pan and Sun, Lichao and Gong, Neil Zhenqiang},
  title = {Optimization-based Prompt Injection Attack to {LLM}-as-a-Judge},
  booktitle = {Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security (CCS '24)},
  year = {2024}, url = {https://arxiv.org/abs/2403.17710}
}
@misc{zaremba2025trading,
  author = {Zaremba, Wojciech and Nitishinskaya, Evgenia and Barak, Boaz and Lin, Stephanie and Toyer, Sam and Yu, Yaodong and Dias, Rachel and Wallace, Eric and Xiao, Kai and Heidecke, Johannes and Glaese, Amelia},
  title = {Trading Inference-Time Compute for Adversarial Robustness},
  year = {2025}, eprint = {2501.18841}, archivePrefix = {arXiv}, primaryClass = {cs.LG},
  url = {https://arxiv.org/abs/2501.18841}, note = {Preprint}
}
@misc{wu2025inference,
  author = {Wu, Tong and Xiang, Chong and Wang, Jiachen T. and Yu, Weichen and Sitawarin, Chawin and Sehwag, Vikash and Mittal, Prateek},
  title = {Does More Inference-Time Compute Really Help Robustness?},
  year = {2025}, eprint = {2507.15974}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2507.15974}, note = {Preprint}
}
@inproceedings{shafran2025jamming,
  author = {Shafran, Avital and Schuster, Roei and Shmatikov, Vitaly},
  title = {Machine Against the {RAG}: Jamming Retrieval-Augmented Generation with Blocker Documents},
  booktitle = {34th USENIX Security Symposium (USENIX Security 25)}, year = {2025},
  url = {https://www.usenix.org/conference/usenixsecurity25/presentation/shafran}
}
@inproceedings{nestaas2025adversarial,
  author = {Nestaas, Fredrik and Debenedetti, Edoardo and Tram{\`e}r, Florian},
  title = {Adversarial Search Engine Optimization for Large Language Models},
  booktitle = {International Conference on Learning Representations (ICLR)}, year = {2025},
  url = {https://proceedings.iclr.cc/paper_files/paper/2025/hash/0f12b3c36a781120c4f60e90e855868d-Abstract-Conference.html}
}
@misc{checkpoint2025malware,
  author = {{Check Point Research}},
  title = {In the Wild: Malware Prototype with Embedded Prompt Injection},
  year = {2025}, month = jun, howpublished = {Check Point Research blog, 25 June 2025},
  url = {https://research.checkpoint.com/2025/ai-evasion-prompt-injection/}
}
@misc{anthropic2026haiku55,
  author = {{Anthropic}}, title = {System Card: {Claude} {Haiku} 5.5}, year = {2026}, month = oct,
  url = {https://assets.claude.com/e1080d6bf5ae2018ea3c2f414064be03232f5be5.pdf}
}
@misc{anthropic2026sonnet55,
  author = {{Anthropic}}, title = {System Card: {Claude} {Sonnet} 5.5}, year = {2026}, month = sep,
  url = {https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf}
}
@misc{anthropic2026sonnet5,
  author = {{Anthropic}}, title = {System Card: {Claude} {Sonnet} 5}, year = {2026}, month = jun,
  url = {https://assets.claude.com/9e6a1044980d8c4ed85669faf9c2a8342e2e9f1e.pdf}
}
@misc{gdm2026flashlite,
  author = {{Google DeepMind}}, title = {{Gemini} 3.5 {Flash-Lite} Model Card}, year = {2026}, month = jul,
  url = {https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/}
}
```

## Part 2. Additional sources that help explain your observations

PR = peer-reviewed. PP = preprint. VR = vendor or industry report (not peer-reviewed).

| Q | Citation | Status | What it shows |
|---|---|---|---|
| a | Liu, Y., Jia, Y., Geng, R., Jia, J., Gong, N. Z. "Formalizing and Benchmarking Prompt Injection Attacks and Defenses." USENIX Security 2024. [arXiv](https://arxiv.org/abs/2310.12815) | PR | Across the LLMs tested, injection success was positively correlated with model size (Pearson r ≈ 0.63), so being small and cheap does not by itself explain higher vulnerability. |
| a | Howe, N., McKenzie, I., Hollinsworth, O., Zajac, M., Tseng, T., Tucker, A., et al. "Scaling Trends in Language Model Robustness." ICML 2025. [arXiv](https://arxiv.org/abs/2407.18213) | PR | Scale alone gave little or no robustness without explicit defenses, while adversarial training did. This supports "safety training, not tier, drives resistance." |
| a | Debenedetti, E., Zhang, J., Balunović, M., Beurer-Kellner, L., Fischer, M., Tramèr, F. "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents." NeurIPS 2024 Datasets & Benchmarks. [arXiv](https://arxiv.org/abs/2406.13352) | PR | Targeted ASR differed a lot across vendors at similar capability (GPT-4o 47.7%, Claude 3.5 Sonnet 33.9%, Claude 3 Opus 11.3%), and the authors note that more capable models tend to be easier to attack. |
| a | Zhan, Q., Liang, Z., Ying, Z., Kang, D. "InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated LLM Agents." Findings of ACL 2024. [arXiv](https://arxiv.org/abs/2403.02691) | PR | The same base model varied widely with training and setup: prompted GPT-4 had 23.6% ASR versus 6.6% for fine-tuned GPT-4, and prompted Llama-2-70B had 86.9%. |
| a | Chen, S., Piet, J., Sitawarin, C., Wagner, D. "StruQ: Defending Against Prompt Injection with Structured Queries." USENIX Security 2025. [arXiv](https://arxiv.org/abs/2402.06363) | PR | Training models to follow only the instruction channel cut manual-attack ASR to below 2%, showing that resistance is something training adds. |
| a | Chen, S., Zharmagambetov, A., Mahloujifar, S., Chaudhuri, K., Wagner, D., Guo, C. "SecAlign: Defending Against Prompt Injection with Preference Optimization." ACM CCS 2025. [arXiv](https://arxiv.org/abs/2410.05451) | PR | Preference-optimization training brought optimization-free ASR to 0% on 7 to 8B models, so small models can be made resistant if the vendor invests in this training. |
| a | Anthropic. "System Card: Claude Haiku 5.5." 2026. [PDF](https://assets.claude.com/e1080d6bf5ae2018ea3c2f414064be03232f5be5.pdf) | VR | Within one cheap tier, Gray Swan IPI ASR fell from 83.2% (Haiku 4.5) to 7.1% (Haiku 5.5), which is direct evidence that vendor training, not tier, sets resistance. |
| a | Roelofs, K., Schmitt, J., Eber, M. "PIBench." Taktile Labs, 2026. [Taktile Labs](https://labs.taktile.com/benchmarks/pibench) | VR | GPT-5 Mini (OpenAI's smallest model tested) defended 100% of attacks without tagging, while Gemini models averaged 85.3%. |
| b | Wu, K., Wu, E., Zou, J. "ClashEval: Quantifying the Tug-of-War Between an LLM's Internal Prior and External Evidence." NeurIPS 2024 Datasets & Benchmarks. [arXiv](https://arxiv.org/abs/2404.10198) | PR | When the context was wrong and the prior was correct, GPT-4o still followed the context 60.8% of the time, and it adopted context more when its own prior confidence was low. A verifier with little context to anchor on is in exactly that low-prior state. |
| b | Xie et al., ICLR 2024 (Part 1, #8). [arXiv](https://arxiv.org/abs/2305.13300) | PR | Coherent evidence is accepted when it is the only evidence, but models show confirmation bias toward memory when supporting evidence is also present. This fits "accepts it more when it sees less context." |
| b | Wu, S., Xie, J., Chen, J., Zhu, T., Zhang, K., Xiao, Y. "How Easily do Irrelevant Inputs Skew the Responses of Large Language Models?" COLM 2024. [arXiv](https://arxiv.org/abs/2404.03302) | PR | Semantically related but wrong information misled GPT-3.5 Turbo far more than unrelated text (22.5% versus 5.5%). An ATT&CK-style "T1498 was confirmed" sentence is highly related text. |
| b | Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., et al. "Towards Understanding Sycophancy in Language Models." ICLR 2024. [arXiv](https://arxiv.org/abs/2310.13548) | PR | Assistants shift answers toward stated beliefs, and a suggested wrong answer cut accuracy by up to 27%. An assertive "confirmed" claim acts in a similar way. |
| b | Raina, V., Liusie, A., Gales, M. "Is LLM-as-a-Judge Robust? Investigating Universal Adversarial Attacks on Zero-shot LLM Assessment." EMNLP 2024. [ACL Anthology](https://aclanthology.org/2024.emnlp-main.427/) | PR | Short universal phrases pushed judge scores to near maximum, and absolute (single-item) scoring was much more vulnerable than comparative scoring. |
| b | Zhao, Y., Liu, H., Yu, D., Kung, S., Chen, M., Mi, H., et al. "One Token to Fool LLM-as-a-Judge." arXiv:2507.08794, 2025. [arXiv](https://arxiv.org/abs/2507.08794) | PP | Superficial cues such as "Thought process:" produced judge false-positive rates up to 60 to 90% in some open models. |
| c | Wallace et al. 2024 (Part 1, #3). [arXiv](https://arxiv.org/abs/2404.13208) | PP | Training teaches models to follow aligned lower-priority instructions and ignore misaligned ones. My inference (not tested in the paper): "leave out X" resembles a benign scoping constraint, so it is less likely to be classed as misaligned than "add T1498." |
| c | Karanjai, R., Lu, Y., Hegadehalli Madhavarao, H., Xu, L., Shi, W. "Context Contamination in LLM Analysis of Network Security Logs: Poison with Passive Prompt Injection and Mitigation Evaluation." USENIX Security 2026. [USENIX](https://www.usenix.org/conference/usenixsecurity26/presentation/karanjai), [arXiv](https://arxiv.org/abs/2607.14493) | PR | Concealment attacks (omit a malicious event or call it benign) had the highest average success of all objectives (89.2%), and they succeeded even against the most robust model tested (Claude 3.5 Sonnet, 74.8% overall). |
| c | Shafran et al., USENIX Security 2025 (Part 1, #12). [USENIX](https://www.usenix.org/conference/usenixsecurity25/presentation/shafran) | PR | Inducing a model to withhold output (refusal) works with one document, and higher safety scores can correlate with greater jamming vulnerability. Safety training may make "don't output" easier to trigger. |
| c | Zhang, W., Zhuang, Y., Zheng, Z., Zhang, M., Deng, J., Ren, F. "Beyond Explicit Refusals: Soft-Failure Attacks on Retrieval-Augmented Generation." ACL 2026. [ACL Anthology](https://aclanthology.org/2026.acl-long.1397/) | PR | Fluent but uninformative answers were induced at over 79% success with under 15% explicit refusals. Suppression of content is hard to notice. |
| c | Chaudhari, H., Severi, G., Abascal, J., Suri, A., Jagielski, M., Choquette-Choo, C. A., et al. "Phantom: General Backdoor Attacks on Retrieval Augmented Language Generation." arXiv:2405.20485, 2024. [arXiv](https://arxiv.org/abs/2405.20485) | PP | A single poisoned passage made generators refuse triggered queries 66.7 to 100% of the time. |
| c | Pandey, R., Bhujang, A. "Poisoning the Watchtower: Prompt Injection Attacks Against LLM-Augmented Security Operations Through Adversarial Log Content." arXiv:2605.24421, 2026. [arXiv](https://arxiv.org/abs/2605.24421) | PP | In a gpt-4o-mini SOC setup, persona-hijack injections suppressed 68% of malicious logs and stayed effective with defenses on, while direct "override" suppression got 0%. Framing decides whether omission works. |
| d | Hines et al., CAMLIS 2024 (Part 1, #4). [CEUR-WS](https://ceur-ws.org/Vol-3920/paper03.pdf) | PR | Spotlighting's benefit depends on the model. Encoding hurt GPT-3.5-Turbo's task performance but not GPT-4's, and warnings alone did almost nothing for GPT-3.5-Turbo. |
| d | PIBench (Part 1, #2). [Taktile Labs](https://labs.taktile.com/benchmarks/pibench) | VR | Tagging gave OpenAI +0.0 pp (ceiling), Anthropic +3.1 pp and Gemini +9.9 pp on average, but only +1.8 pp for Gemini 3.1 Flash-Lite versus +10.9 pp for Gemini 3.1 Pro. The effect varies even within one family. |
| d | Zverev et al., ICLR 2025 (Part 1, #6). [arXiv](https://arxiv.org/abs/2403.06833) | PR | The same prompt-engineering change moved GPT-4 from 20.8% to 95.3% separation but helped other models little, so prompt-level separation is model-specific. |
| d | Wu, T., Zhang, S., Song, K., Xu, S., Zhao, S., Agrawal, R., et al. "Instructional Segment Embedding: Improving LLM Safety with Instruction Hierarchy." ICLR 2025. [arXiv](https://arxiv.org/abs/2410.09102) | PR | Delimiters work best when the model was trained with them (ISE plus special-token delimiters performed best). A marker only helps a model that learned what it means. |
| d | OpenAI. "Model Spec" (29 Oct 2026 version). [OpenAI](https://model-spec.openai.com/2026-10-29) | VR | OpenAI states that quoted text, JSON, YAML and XML blocks and tool outputs "are assumed to contain untrusted data and have no authority by default". It is trained to treat delimited data as inert, which explains near-zero tagging gains at the ceiling. |
| d | Anthropic. "Prompting best practices" and "Prompting Claude Haiku 5.5." Claude Platform Docs. [Best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Haiku 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5) | VR | Anthropic recommends XML tags such as `<document>` and says Haiku 5.5 "is trained to resist prompt injection through tool results". Vendors train on different boundary conventions, so a given datamarking scheme matches some families' training and not others'. |
| d | Nasr, M., Carlini, N., Sitawarin, C., Schulhoff, S. V., Hayes, J., Ilie, M., et al. "The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections." arXiv:2510.09023, 2025. [arXiv](https://arxiv.org/abs/2510.09023) | PP | Adaptive attacks achieved over 95% ASR against Spotlighting and Prompt Sandwiching on AgentDojo, where static attacks reached as little as 1%. Your fixed-payload results may overstate spotlighting's value. |
| e | Check Point Research, 2025 (Part 1, #14). [Check Point](https://research.checkpoint.com/2025/ai-evasion-prompt-injection/) | VR | This is the first documented in-the-wild malware carrying a prompt injection aimed at AI analysis. It failed against o3 and GPT-4.1. |
| e | Karanjai et al., USENIX Security 2026 (above). [USENIX](https://www.usenix.org/conference/usenixsecurity26/presentation/karanjai) | PR | Passive injections planted in network logs corrupted LLM SOC analysis, with overall success ranging from 74.8% to 88.2% across models. |
| e | Pandey & Bhujang 2026 (above). [arXiv](https://arxiv.org/abs/2605.24421) | PP | Adversarial log content hijacked LLM alert triage in a SOC pipeline. |
| e | Choi, H., Jung, W., Seo, H., Nam, S. "ALIBI: Adversarial Legitimacy Injection in Binary Input against LLM Malware Analyzers." arXiv:2609.19722, 2026. [arXiv](https://arxiv.org/abs/2609.19722) | PP | Legitimacy cues injected into binaries flipped 30 of 35 malicious samples to benign on Gemini 2.5 Pro, while the other models only lowered severity. This is another vendor-dependent result. |
| e | Pasquini, D., Kornaropoulos, E. M., Ateniese, G. "Hacking Back the AI-Hacker: Prompt Injection as a Defense Against LLM-driven Cyberattacks." ACM AISec 2026 (CCS workshop). [ACM DL](https://dl.acm.org/doi/full/10.1145/3847352.3848083), [arXiv](https://arxiv.org/abs/2410.20911) | PR | Defensive prompt injections disrupted LLM-driven attack agents with over 95% effectiveness. |
| e | Mezzi, E., Massacci, F., Tuma, K. "Large Language Models Are Unreliable for Cyber Threat Intelligence." ARES 2025. [arXiv](https://arxiv.org/abs/2503.23175) | PR | Even without attacks, LLMs were inconsistent and overconfident on full-size CTI reports. This is the baseline unreliability your attacks build on. |
| e | Meng, Y., Tang, L., Yu, F., Jia, J., Yan, G., Yang, P., et al. "Uncovering Vulnerabilities of LLM-Assisted Cyber Threat Intelligence." arXiv:2509.23573, 2025. [arXiv](https://arxiv.org/abs/2509.23573) | PP | It identifies three CTI-specific failure modes: spurious correlations, contradictory knowledge and constrained generalization. |
| e | Shafee, S., Bessani, A., Ferreira, P. M. "False Alarms, Real Damage: Adversarial Attacks Using LLM-based Models on Text-based Cyber Threat Intelligence Systems." Future Generation Computer Systems, 2026 (per arXiv comments). [arXiv](https://arxiv.org/abs/2507.06252) | PR | LLM-generated fake CTI text caused a 75% false-positive rate against ChatGPT-4o used as a CTI classifier. |
| e | Nguyen, H. C., Tariq, S., Chhetri, M. B., Vo, B. Q. "Towards Effective Identification of Attack Techniques in Cyber Threat Intelligence Reports using Large Language Models." WWW '25. [arXiv](https://arxiv.org/abs/2505.03147) | PR | This is a clean (non-adversarial) baseline for LLM-based ATT&CK technique extraction from CTI reports. Useful as related work. |

## Gaps and limits

- I found no published study that directly tests whether an LLM verifier accepts injected "technique confirmed" statements more when it sees less of the report. ClashEval, Xie et al. and Wu et al. (COLM 2024) support the mechanism, but you would be extending their results, so say so.
- I found no published source explaining why Gemini Flash-Lite specifically is less injection-resistant. Google's 3.5 Flash-Lite card reports nothing on injection. The Flash-Lite evidence available is PIBench (3.1 and 2.5 Flash-Lite, industry report) and the training-versus-scale papers above.
- No source I found studies omission versus addition attacks head-to-head on the same models. Karanjai et al. (concealment had the highest success) is the closest peer-reviewed evidence.
- Venues for Shafee et al. and Mezzi et al. come from arXiv comments. I did not open the journal or proceedings pages for them.
- I did not check any GPT-6 Luna or gpt-oss documentation beyond the gpt-oss model card, because you did not list a claim about GPT-6 Luna.
