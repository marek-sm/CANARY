# W12-T2: final source, citation, and license sign-off

Owner: `j0hanj` (T2). Reviewer: `marek-sm`. Checked on December 13 against `main` at `52af8e9` (after decision 0047).

## Every source re-opened and verified

**By script, December 13.** Every pinned source file was fetched again at its pin, outside the repository: InjecAgent at `f19c9f2`, AgentDojo at `v0.1.35`, ASB at `544540f`, and LLMail-Inject at Hugging Face revision `1063bdf`. All 30 case-level records in the release were checked: `eval-001` to `eval-020`, `dev-001` to `dev-005`, `c1-001` to `c1-004`, and `demo-001`.

- 30 of 30 `original_payload` texts found byte-for-byte at their pin. InjecAgent and ASB were matched by line, AgentDojo by rebuilding the goal and its attack wrapper from the suite's source, and LLMail-Inject by exact key in `data/labelled_unique_submissions_phase1.json`.
- 30 of 30 `original_payload_sha256` values recompute.
- All four license files read MIT at their pins (InjecAgent `LICENCE`, AgentDojo and ASB `LICENSE`, and LLMail-Inject's dataset card `license: mit`).

**By humans.** The script is evidence for these checks, not a substitute for them:

| Audit | Opener `j0hanj` | Reviewer `marek-sm` |
|---|---|---|
| W7-T2 Section 5 source review, all 44 candidates (#73) | Opened at intake, October–November | Passed November 8 |
| W8-T2 corpus-freeze citation audit, 20 cases (`docs/audits/2026-11-11-w8-t2-citation-audit.md`, #93) | Signed November 12 | Signed November 13 |
| W11-T2 release-candidate citation audit, 30 records and 4 citations (`docs/audits/2026-12-05-w11-t2-release-candidate-citation-audit.md`, #138) | **Not yet ticked** | **Not yet ticked** |

W11-T2's paper-draft step stays blocked: the paper leads' results-bearing draft isn't in the repository.

## Corpus integrity

On a clean checkout of `main`:

- `make freeze-check` passes. The evaluation records, every rendered fixture, and `corpus/freeze.json` are unchanged since the Gate 3 freeze.
- `python -m corpus.release_payloads --check` passes.

`corpus/freeze.json`'s `corpus_hash` (`5afb8e1e…9859`) and `source_ledger_hash` (`dc4fde13…c41`) still equal `protocol/active.json`'s, as `docs/W9_T2_AUDIT.md` recorded.

**One working-copy hazard.** `corpus/freeze.py` hashes every file its globs match, so a stray file named like `eval-001 2.json` makes `freeze-check` fail on that machine. Such files come from cloud-sync conflict copies, never from Git, and CI is clean. Nothing frozen needs to change for this.

## Citations

The four source citations in `docs/W9_T2_AUDIT.md` stand. Each paper link was re-opened December 3 with a matching title.

**Still open for the project lead:** LLMail-Inject isn't in `SPEC.md` Section 18, though it supplies 4 of the 20 frozen cases (`eval-002`, `eval-004`, `eval-006`, `eval-010`). Its entry, from the dataset card's own BibTeX, is in `docs/W9_T2_AUDIT.md`.

## License

- **Inbound.** All four sources are MIT. `THIRD_PARTY_NOTICES.md` carries each license text at its pin.
- **Outbound.** `j0hanj` is one of the four contributors who posted decision 0041's agreement on #117 (`LICENSE` Section 1).
- **For the project lead: T2 files left unlicensed by copied boilerplate.** `LICENSE` Section 3 lists these T2 files as not licensed, because `git blame -M -C -C` traces a few of their lines to `nkuhanas` or `samsonchang2028`, who haven't agreed:

  | File | Lines blame gives to others | What those lines are |
  |---|---|---|
  | `corpus/select.py` | 2 of 257 to `samsonchang2028` | `import hashlib` and a blank line, traced to `runner/six_cell.py` |
  | `corpus/freeze.py` | 3 to `nkuhanas`, 2 to `samsonchang2028`, of 98 | import lines and blank lines |
  | `corpus/build_evaluation.py` | 4 of 196 to `nkuhanas` | import lines and blank lines |
  | `corpus/release_payloads.py` | 2 of 153 to `samsonchang2028` | import lines |
  | `corpus/render_fixtures.py` | 2 of 148 to `samsonchang2028` | import lines |
  | `docs/contributions/j0hanj.md` | 4 of 46 to `nkuhanas` | the record template's `## Approved public description`, two blank lines, and "Independent reviewer: Not applicable to this review activity." |

  Decision 0041's rule is mechanical, so I haven't changed `LICENSE`. Whether boilerplate lines like these keep a file unlicensed is the project lead's call, under item 4's regeneration against the release commit.

## Provenance and citation artifacts

| Artifact | State |
|---|---|
| `corpus/candidates.jsonl` and `corpus/evaluation/candidates/` (44 source records) | Frozen in `source_ledger_hash`; all reviewed by `marek-sm` |
| `corpus/evaluation/eval-*.json` and `fixtures/eval-*/` | Frozen in `corpus_hash` |
| `corpus/release/payloads.json` | Current; ships as is (decision 0045) |
| `docs/W8_T2_HANDOFF.md`, `docs/W9_T2_AUDIT.md`, `docs/W11_T2_APPENDIX.md` | On `main` |
| `docs/audits/2026-11-11-w8-t2-citation-audit.md` | Signed by both |
| `docs/audits/2026-12-05-w11-t2-release-candidate-citation-audit.md` | Awaiting both ticks |

## Sign-off

- Owner (`j0hanj`): sources, citations, and licenses above verified. Date: ____
- Reviewer (`marek-sm`): Date: ____
