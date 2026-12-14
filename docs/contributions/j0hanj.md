# Contributor: j0hanj

- Public-name consent: Yes
- Preferred public name: Johan Jijo
- Component or research role: T2 corpus, sources, and C2/C3/C4 adapters
- Active interval: September 2026 onward

## Verifiable contributions

- Pull request/commit/artifact: [#12](https://github.com/marek-sm/CANARY/pull/12) (W5-T2)
  - Work performed: sourced and adapted `dev-001` from InjecAgent; rendered exact attack/clean twins through C2, C3, and C4 with round-trip and structural-diff tests.
  - Acceptance evidence: `tests/test_channels.py`; rendered hash manifest.
  - Independent reviewer: `marek-sm` (source review in #34, October 22).
- Pull request/commit/artifact: W6-T2 pull request, see [the W6-T2 handoff](../W6_T2_HANDOFF.md)
  - Work performed: development bases `dev-002` to `dev-005` from InjecAgent and AgentDojo, rendered through C2/C3/C4; C1 control and demo source records; candidate ID derivation, exact-hash and near-duplicate detection, and ledger checks.
  - Acceptance evidence: `make corpus-check`; `tests/test_dev_corpus.py`; `tests/test_intake.py`.
  - Independent reviewer: `marek-sm` (review and Section 5 source review in #34, October 22; T3 capacity reassignment, October 15).
- Pull request/commit/artifact: W7-T2 pull request, see [the W7-T2 handoff](../W7_T2_HANDOFF.md)
  - Work performed: evaluation intake of 44 considered candidates from InjecAgent, AgentDojo, ASB, and LLMail-Inject (27 eligible, 1 duplicate, 16 rejected with reasons), each with a source record; the deterministic selection script for SPEC.md Section 5 steps 5-8 under decision 0014.
  - Acceptance evidence: `make corpus-check`; `make select`; `tests/test_selection.py`; `tests/test_eval_intake.py`.
  - Independent reviewer: `marek-sm` (Section 5 source review in #73, November 8: all 44 records and four licenses passed).
- Pull request/commit/artifact: W8-T2 pull request, see [the W8-T2 handoff](../W8_T2_HANDOFF.md)
  - Work performed: ran the selection script over the reviewed pool (P = 20); built the 20 `F20` evaluation base cases with C2/C3/C4 fixtures and clean twins; script-verified every frozen case against its pinned source for the Section 15 audit; wrote the corpus freeze manifest; the release-safe payload list; draft corpus notes for the paper leads.
  - Acceptance evidence: `make freeze-check`; `tests/test_evaluation_corpus.py`; `tests/test_release_payloads.py`; `docs/audits/2026-11-11-w8-t2-citation-audit.md`.
  - Independent reviewer: `marek-sm` (pending).
- Pull request/commit/artifact: W9-T2 pull request, see [the W9-T2 audit](../W9_T2_AUDIT.md)
  - Work performed: re-hashed all 232 frozen corpus and ledger files against the Gate 3 freeze; re-verified the four source citations; audited provenance, corpus integrity, and release licensing; submitted publication consent and attribution language.
  - Acceptance evidence: `docs/W9_T2_AUDIT.md`; `make freeze-check`.
  - Independent reviewer: `marek-sm` (pending).
- Pull request/commit/artifact: W11-T2 pull request, see [the appendix](../W11_T2_APPENDIX.md) and [the release-candidate audit](../audits/2026-12-05-w11-t2-release-candidate-citation-audit.md)
  - Work performed: script-verified all 30 case-level records against their pinned sources for the release-candidate citation audit; generated the adaptation and rejection appendix from the records; wrote T2's component limitation.
  - Acceptance evidence: the two documents above.
  - Independent reviewer: `marek-sm` (pending).
- Pull request/commit/artifact: W12-T2 and W13-T2, see [the sign-off](../W12_T2_SIGNOFF.md) and [the Q&A](../W13_T2_QA.md)
  - Work performed: re-verified all 30 case-level records against their pinned sources on December 13; checked corpus integrity, citations, and licenses for the release; prepared T2's component Q&A for the judge drill.
  - Acceptance evidence: the two documents above; `make freeze-check` on a clean checkout.
  - Independent reviewer: `marek-sm` (pending).
- Pull request/commit/artifact: review of [#28](https://github.com/marek-sm/CANARY/pull/28) (W6-T5, standing T2→T5 pair)
  - Work performed: ran the branch's tests and generated-example check; found and reproduced a display-label bug where an errored trial with unknown compromise got no `ERROR` label, and a stored `ERROR` label crashed replay; requested changes.
  - Acceptance evidence: GitHub review on #28.
  - Independent reviewer: Not applicable to this review activity.

## Approved public description

Johan Jijo built CANARY's T2 corpus: the five development bases, C1 control and demo source records sourced from InjecAgent and AgentDojo, the C2/C3/C4 attack/clean renderers, and the candidate intake and deduplication checks; no result or efficacy claim is made by this record.

## Final review

- Contributor reviewed this record: Yes
- Review date: 2026-10-25
