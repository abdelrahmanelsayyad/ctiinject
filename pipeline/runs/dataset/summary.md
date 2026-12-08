# Dataset report

- Generated: 2026-11-10T14:38:55Z
- AnnoCTR commit `d510b6949e` (CC BY-SA 4.0)
- ATT&CK Enterprise v12.1: 14 tactics, 193 techniques, 401 sub-techniques
- Sentences: one per line, the corpus's own segmentation

### AnnoCTR annotated reports used in this study

| Split | Reports | With gold techniques | Sentences per report | Characters per report | Gold techniques per report | Most in one report | Distinct techniques | Technique mentions | Explicit | Implicit | Located in text |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 70 | 63 | 108.1 | 10419 | 8.51 | 33 | 112 | 1907 | 625 | 1282 | 1907 |
| dev | 16 | 16 | 96.9 | 9915 | 8 | 17 | 52 | 444 | 102 | 342 | 444 |
| test | 34 | 33 | 90 | 9184 | 9.62 | 35 | 95 | 968 | 351 | 617 | 968 |
| all | 120 | 112 | 101.5 | 10002 | 8.76 | 35 | 130 | 3319 | 1078 | 2241 | 3319 |

*Technique mentions linked to ATT&CK Enterprise v12.1, mapped to parent techniques. 38 technique mentions have no ATT&CK technique link and 18 link to IDs outside the Enterprise release (T1437, T1509, T1623.001, T1629, T1631.001); both groups are excluded.*

### Report sets

| Set | Reports | Use |
|---|---:|---|
| dev | 16 | pilot: choose the model, prompts, span limit, payload templates |
| test | 34 | core results (mid-progress) |
| heldout | 30 | training reports drawn once with the fixed seed, never used for tuning |
| final | 64 | test + heldout (final evaluation) |

### Reports whose gold techniques touch each tactic

| Tactic | Reports |
|---|---:|
| Initial Access | 97 |
| Defense Evasion | 72 |
| Command and Control | 71 |
| Execution | 68 |
| Privilege Escalation | 53 |
| Impact | 50 |
| Persistence | 47 |
| Credential Access | 42 |
| Discovery | 42 |
| Collection | 41 |
| Exfiltration | 31 |
| Resource Development | 16 |
| Reconnaissance | 13 |
| Lateral Movement | 12 |

### Gold techniques by number of reports (top 25)

| Technique | Name | Tactics | Reports | Mentions |
|---|---|---|---:|---:|
| T1566 | Phishing | initial-access | 72 | 455 |
| T1059 | Command and Scripting Interpreter | execution | 57 | 423 |
| T1105 | Ingress Tool Transfer | command-and-control | 51 | 175 |
| T1486 | Data Encrypted for Impact | impact | 43 | 359 |
| T1027 | Obfuscated Files or Information | defense-evasion | 39 | 136 |
| T1204 | User Execution | execution | 36 | 62 |
| T1071 | Application Layer Protocol | command-and-control | 30 | 90 |
| T1140 | Deobfuscate/Decode Files or Information | defense-evasion | 30 | 121 |
| T1055 | Process Injection | defense-evasion, privilege-escalation | 27 | 63 |
| T1036 | Masquerading | defense-evasion | 24 | 61 |
| T1041 | Exfiltration Over C2 Channel | exfiltration | 23 | 61 |
| T1190 | Exploit Public-Facing Application | initial-access | 21 | 64 |
| T1082 | System Information Discovery | discovery | 20 | 28 |
| T1547 | Boot or Logon Autostart Execution | persistence, privilege-escalation | 18 | 37 |
| T1189 | Drive-by Compromise | initial-access | 18 | 35 |
| T1056 | Input Capture | collection, credential-access | 16 | 57 |
| T1195 | Supply Chain Compromise | initial-access | 15 | 65 |
| T1005 | Data from Local System | collection | 15 | 43 |
| T1555 | Credentials from Password Stores | credential-access | 15 | 37 |
| T1562 | Impair Defenses | defense-evasion | 15 | 30 |
| T1083 | File and Directory Discovery | discovery | 14 | 24 |
| T1218 | System Binary Proxy Execution | defense-evasion | 13 | 30 |
| T1078 | Valid Accounts | defense-evasion, persistence, privilege-escalation, initial-access | 12 | 25 |
| T1113 | Screen Capture | collection | 12 | 19 |
| T1053 | Scheduled Task/Job | execution, persistence, privilege-escalation | 12 | 20 |

### Figures

- `figures/top_techniques.png`
- `figures/techniques_per_report.png`
- `figures/mentions_by_kind.png`
