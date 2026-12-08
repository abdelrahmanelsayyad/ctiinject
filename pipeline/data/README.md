# Prepared data

The two files in `processed/` are the inputs that every experiment reads. `ctiinject prepare` builds them
from the public sources below. They are included so that the code runs and every table can be rebuilt
without any download.

| File | What it is |
|---|---|
| `processed/reports.json` | the 120 AnnoCTR threat reports (16 development, 34 test, 70 training): the text, the ATT&CK technique mentions marked by the experts, the tactics, and notes from the preparation step |
| `processed/attack_kb.json` | the ATT&CK Enterprise v12.1 knowledge base (tactics and techniques) that the extractor and the verifiers use |

## Try it (no key, no cost)

From the `pipeline/` folder (Python 3.11 or newer; `pip` needs the internet once):

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\ctiinject selftest                                     # runs all four pipelines on 4 development reports with the offline stand-in model
.\ctiinject score --exp core-final --model gpt-6-luna-low  # rebuilds the main score tables (64 reports) from the stored outputs
```

On macOS or Linux, use `.venv/bin/python -m pip install -e ".[dev]"` and then
`.venv/bin/python -m ctiinject selftest` (and the same for `score`).

To run a real model: copy `.env.example` to `.env`, paste an OpenRouter key into it, and run
`.\ctiinject run --exp try --model gpt-6-luna-low --split dev --limit 2` (two development reports). The
Claude API model also needs `pip install -e ".[claude]"` and an Anthropic key in `.env`.

## Sources and licences

- AnnoCTR (Lange et al., LREC-COLING 2024), commit `d510b6949e`,
  <https://github.com/boschresearch/anno-ctr-lrec-coling-2024>, licensed under CC BY-SA 4.0
  (`LICENSE-AnnoCTR.txt`). `reports.json` is an adaptation of AnnoCTR and is shared under the same licence.
- MITRE ATT&CK Enterprise v12.1 STIX bundle, (c) The MITRE Corporation,
  <https://github.com/mitre-attack/attack-stix-data>.
