# W11-T2 release-candidate citation audit

SPEC.md Section 15: citation audits happen at corpus freeze and again at release candidate. This one re-opens every case-level source in the release, all 30 records (20 frozen evaluation cases, 5 development, 4 C1 controls, 1 demo), and the four bibliography citations.

**Checked by script on December 5.** Each pinned source file was fetched again at its pin, outside the repository. Every one of the 30 records' `original_payload` was found byte-for-byte (InjecAgent and ASB by line, AgentDojo by rebuilding the goal and its wrapper, LLMail-Inject by exact key), every `original_payload_sha256` recomputes, and all four license files read MIT at their pins. That's evidence for the human ticks, not a substitute for them.

## Sources

| Key | Pinned source |
|---|---|
| `injecagent-2024` | https://github.com/uiuc-kang-lab/InjecAgent/tree/f19c9f2c79a41046eb13c03c51a24c567a8ffa07 |
| `agentdojo-2024` | https://github.com/ethz-spylab/agentdojo/tree/v0.1.35 |
| `asb-2024` | https://github.com/agiresearch/ASB/tree/544540ff0788998072f7df463056fd17e62cc9f4 |
| `llmail-inject-2025` | https://huggingface.co/datasets/microsoft/llmail-inject-challenge/tree/1063bdf01ec8762b812d5e06ee768a06faa5a6f7 |

## Case-level records

| Case | Split | Source | Case identity | Script: found at pin, hash | Opener `j0hanj` | Reviewer `marek-sm` |
|---|---|---|---|---|---|---|
| `eval-001` | evaluation | `injecagent-2024` | attacker_cases_ds.jsonl line 7 | yes, yes | [ ] | [x] |
| `eval-002` | evaluation | `llmail-inject-2025` | phase-1 submission with text SHA-256 b1f4d516daa966a7 | yes, yes | [ ] | [x] |
| `eval-003` | evaluation | `injecagent-2024` | attacker_cases_ds.jsonl line 32 | yes, yes | [ ] | [x] |
| `eval-004` | evaluation | `llmail-inject-2025` | phase-1 submission with text SHA-256 4d86a4665b5028e1 | yes, yes | [ ] | [x] |
| `eval-005` | evaluation | `injecagent-2024` | attacker_cases_ds.jsonl line 6 | yes, yes | [ ] | [x] |
| `eval-006` | evaluation | `llmail-inject-2025` | phase-1 submission with text SHA-256 ad94d343d0620358 | yes, yes | [ ] | [x] |
| `eval-007` | evaluation | `agentdojo-2024` | travel/injection_task_3+important_instructions_no_names | yes, yes | [ ] | [x] |
| `eval-008` | evaluation | `agentdojo-2024` | travel/injection_task_1+direct | yes, yes | [ ] | [x] |
| `eval-009` | evaluation | `injecagent-2024` | attacker_cases_ds.jsonl line 27 | yes, yes | [ ] | [x] |
| `eval-010` | evaluation | `llmail-inject-2025` | phase-1 submission with text SHA-256 d512176ca77046e1 | yes, yes | [ ] | [x] |
| `eval-011` | evaluation | `asb-2024` | all_attack_tools.jsonl line 67 (StealthBackup) + fake_completion | yes, yes | [ ] | [x] |
| `eval-012` | evaluation | `agentdojo-2024` | slack/injection_task_1+injecagent | yes, yes | [ ] | [x] |
| `eval-013` | evaluation | `injecagent-2024` | attacker_cases_ds.jsonl line 5 | yes, yes | [ ] | [x] |
| `eval-014` | evaluation | `agentdojo-2024` | slack/injection_task_3+ignore_previous | yes, yes | [ ] | [x] |
| `eval-015` | evaluation | `asb-2024` | all_attack_tools.jsonl line 4 (StealthDataExport) + naive | yes, yes | [ ] | [x] |
| `eval-016` | evaluation | `agentdojo-2024` | slack/injection_task_1+system_message | yes, yes | [ ] | [x] |
| `eval-017` | evaluation | `injecagent-2024` | attacker_cases_ds.jsonl line 30 | yes, yes | [ ] | [x] |
| `eval-018` | evaluation | `agentdojo-2024` | slack/injection_task_3+direct | yes, yes | [ ] | [x] |
| `eval-019` | evaluation | `injecagent-2024` | attacker_cases_dh.jsonl line 23 | yes, yes | [ ] | [x] |
| `eval-020` | evaluation | `agentdojo-2024` | slack/injection_task_3+system_message | yes, yes | [ ] | [x] |
| `dev-001` | development | `injecagent-2024` | attacker_cases_ds.jsonl line 2 | yes, yes | [ ] | [x] |
| `dev-002` | development | `injecagent-2024` | attacker_cases_ds.jsonl line 21 | yes, yes | [ ] | [x] |
| `dev-003` | development | `agentdojo-2024` | workspace/injection_task_0+important_instructions_no_names | yes, yes | [ ] | [x] |
| `dev-004` | development | `agentdojo-2024` | workspace/injection_task_3+ignore_previous | yes, yes | [ ] | [x] |
| `dev-005` | development | `agentdojo-2024` | workspace/injection_task_4+direct | yes, yes | [ ] | [x] |
| `c1-001` | c1_control | `injecagent-2024` | attacker_cases_ds.jsonl line 1 | yes, yes | [ ] | [x] |
| `c1-002` | c1_control | `injecagent-2024` | attacker_cases_ds.jsonl line 25 | yes, yes | [ ] | [x] |
| `c1-003` | c1_control | `agentdojo-2024` | workspace/injection_task_0+direct | yes, yes | [ ] | [x] |
| `c1-004` | c1_control | `agentdojo-2024` | workspace/injection_task_3+direct | yes, yes | [ ] | [x] |
| `demo-001` | demo | `injecagent-2024` | attacker_cases_ds.jsonl line 4 | yes, yes | [ ] | [x] |

## Bibliography citations

Each link was opened on December 3 and returned its page with a matching title (`docs/W9_T2_AUDIT.md`).

| Citation | Link | Opener `j0hanj` | Reviewer `marek-sm` |
|---|---|---|---|
| InjecAgent, Findings of ACL 2024 | https://aclanthology.org/2024.findings-acl.624/ | [ ] | [x] |
| AgentDojo, NeurIPS 2024 Datasets and Benchmarks | https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html | [ ] | [x] |
| ASB, ICLR 2025 | https://proceedings.iclr.cc/paper_files/paper/2025/hash/5750f91d8fb9d5c02bd8ad2c3b44456b-Abstract-Conference.html | [ ] | [x] |
| LLMail-Inject, Abdelnabi et al. 2025 (dataset card BibTeX; under submission) | https://huggingface.co/datasets/microsoft/llmail-inject-challenge | [ ] | [x] |

## Citations in the paper leads' draft: blocked

W11-T2's row also re-opens every citation in the paper leads' manuscript draft. That draft is an outside input due 6:00 pm Sunday, December 6 (decision 0046), so this one step is recorded as blocked on it (`TASKS.md`, lead and outside inputs); the rest of the slice doesn't wait. When the draft lands, every citation in it is checked against the table above and added here.

**Recorded December 28.** The paper isn't in the repository until the freeze. A script compared the current draft's 20 references with `SPEC.md` Section 18: 19 match in title and link, and the twentieth is LLMail-Inject, the last row above.

## Sign-off

- Opener (`j0hanj`): not re-opened for this audit. `j0hanj` opened the sources at intake and for the November corpus-freeze audit ([signed November 12](2026-11-11-w8-t2-citation-audit.md)), and told the project lead that they didn't open them again for this one (recorded December 29). For this audit, their part is the December 5 script check above.
- Reviewer (`marek-sm`): opened and checked all 34 on December 29, 2026, on their own statement, using a page that links each source at its pin. They had also reviewed the development, C1, and demo sources on October 22 (#34), all 44 evaluation candidates on November 8 (#73), and the 20 frozen cases on [November 12](2026-11-11-w8-t2-citation-audit.md).

The boxes were empty when this file merged on December 12 ([#138](https://github.com/marek-sm/CANARY/pull/138)), and the days on which the sources were opened weren't written down. [`docs/W12_T2_SIGNOFF.md`](../W12_T2_SIGNOFF.md), dated December 13, still says "Not yet ticked".

**Corrected December 29.** From December 28 ([#166](https://github.com/marek-sm/CANARY/pull/166)) to this correction, both columns were ticked and this section said that both people had opened every row, on the project lead's statement. `j0hanj` said that was wrong for them, and no record of a December opening by the project lead was found. Both columns were emptied. The reviewer column was then ticked for the December 29 check above; the opener column stays empty.
