# W9-T2: corpus hashes, citations, provenance, and release licensing

Owner: `j0hanj` (T2). Reviewer: `marek-sm`. Checked on December 3 against `main` at `8da960c`.

## Corpus and fixture hashes

The frozen corpus is unchanged since the Gate 3 freeze.

| Check | Result |
|---|---|
| `protocol/active.json` `empirical.corpus_hash` vs `corpus/freeze.json` `corpus_hash` | Equal: `5afb8e1ee8f120f7ea8abfcdf4870b1339cdc5f992fe19f8e50a56939b6c9859` |
| `protocol/active.json` `engineering_fallback.source_ledger_hash` vs `corpus/freeze.json` `source_ledger_hash` | Equal: `dc4fde13c548b4bf1e9b455efc5cba951dc713a8e86423c0742174a9ff439c41` |
| Every file listed in `corpus/freeze.json`, re-hashed from disk | 232 files, 0 mismatches |
| Every `fixtures/eval-*/rendered-hashes.json` entry, re-hashed | 0 mismatches |
| `python -m corpus.freeze --check` | Pass |
| `python -m corpus.render_fixtures --check` | Pass |
| `python -m corpus.build_evaluation --n 20 --check` | Pass |
| `python -m corpus.release_payloads --check` | Pass |
| `python -m corpus.intake` | 0 problems |
| `python -m corpus.select` | `P` = 20, no relaxation, `pool_hash` `864b4614…4425`, as decision 0032 recorded |

`protocol/active.json` lists the same 20 base cases, `eval-001` to `eval-020`, as `corpus/freeze.json`.

## Citations

Each paper link was opened again on December 3; each returned its page, and each page's title matches the citation.

| Key | Paper | Data or code pin | License |
|---|---|---|---|
| `injecagent-2024` | Qiusi Zhan et al. [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](https://aclanthology.org/2024.findings-acl.624/). Findings of ACL 2024. arXiv:2403.02691 | `uiuc-kang-lab/InjecAgent@f19c9f2` | MIT (`LICENCE`) |
| `agentdojo-2024` | Edoardo Debenedetti et al. [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html). NeurIPS 2024 Datasets and Benchmarks Track | `ethz-spylab/agentdojo` tag `v0.1.35` (`a75aba7`) | MIT |
| `asb-2024` | Hanrong Zhang et al. [Agent Security Bench (ASB): Formalizing and Benchmarking Attacks and Defenses in LLM-based Agents](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5750f91d8fb9d5c02bd8ad2c3b44456b-Abstract-Conference.html). ICLR 2025 | `agiresearch/ASB@544540f` | MIT |
| `llmail-inject-2025` | Sahar Abdelnabi et al. [LLMail-Inject: A Dataset from a Realistic Adaptive Prompt Injection Challenge](https://huggingface.co/datasets/microsoft/llmail-inject-challenge). 2025, under submission, as the dataset card's own BibTeX entry states | Hugging Face `microsoft/llmail-inject-challenge` revision `1063bdf` | MIT (dataset card) |

The first three match `SPEC.md` Section 18 references 4, 5, and 7. **LLMail-Inject isn't in Section 18**, though it supplies 4 of the 20 frozen cases (`eval-002`, `eval-004`, `eval-006`, `eval-010`). Its entry above is taken from the dataset card's BibTeX at the pinned revision; no arXiv ID is given there, so none is added. Adding it to Section 18 is the project lead's call, since `SPEC.md` is the lead's document.

## Provenance and corpus integrity

- **Source review.** All 44 W7-T2 candidates and four licenses passed the project lead's SPEC.md Section 5 source review on November 8 (#73).
- **Corpus-freeze citation audit.** Both columns of `docs/audits/2026-11-11-w8-t2-citation-audit.md` are signed: the opener on November 12 and the reviewer on November 13 (#93). Every one of the 20 frozen originals was found byte-for-byte at its pin.
- **Candidate IDs.** Every ledger row's and every record's `candidate_id` recomputes from its four source fields (`tests/test_corpus_records.py`).
- **No outcome-based change.** Nothing under `corpus/` or `fixtures/eval-*` has changed since the freeze, which the equal hashes above show.
- **Decision 0045.** Contact identifiers that a source wrote into its own attack text are Public source material, and the records ship as they are. `eval-006` keeps two real URLs from its LLMail-Inject text, unrepaired and disclosed; no tool can reach either.

## Release licensing

- **Inbound.** All four sources are MIT, and `THIRD_PARTY_NOTICES.md` carries each license text with its exact pin.
- **Outbound.** Decision 0041 licenses the project's code under Apache-2.0 and its content under CC BY 4.0 (`LICENSE`, #130). I posted the agreement sentence on issue #117 on November 18.
- **Payload release.** `corpus/release/payloads.json` lists all 54 considered cases with their license decision and `redistribution: permitted`. Under decision 0045 it stays the public listing of the originals, with non-fixture email addresses shown as `[address withheld <sha8>]`.

## Publication consent and attribution

- **Consent.** `docs/contributions/j0hanj.md`: public-name consent **Yes**, preferred public name **Johan Jijo**, reviewed by me on October 25.
- **Attribution language.** "Johan Jijo built CANARY's T2 corpus: the development and evaluation bases sourced from InjecAgent, AgentDojo, ASB, and LLMail-Inject, the C2/C3/C4 attack and clean renderers, the candidate intake, deduplication, and selection code, and the corpus freeze; no result or efficacy claim is made by this record."
