# Contributor: Dhruv Jadhav (Dhruv235)

- Public-name consent: Yes, confirmed by the contributor on 2026-11-13 for the name "Dhruv Jadhav".
- Preferred public name: Dhruv Jadhav
- Publication consent: Yes, confirmed by the contributor on 2026-12-03: this record and
  its approved public description may appear in the release, paper, `CITATION.cff`, and
  video under the name "Dhruv Jadhav".
- Component or research role: T4 defenses and policy (D1_POLICY_GATE,
  D2_DATAMARKING, authorization contracts), and independent reviewer of T1's
  safe tools and tasks
- Active interval: September 2026 onward

## Verifiable contributions

Club weeks 1 to 4 preceded the W5 build weeks and have no slice, pull request,
or commit in this repository; the record lists the work that has evidence.

- Pull request/commit/artifact: CANARY PR #9 (closes #8, merged 2026-09-24),
  [defenses and policy contract](../DEFENSES_AND_POLICY.md) (W5-T4)
  - Work performed: froze the authorization, D1_POLICY_GATE, audit, and
    D2_DATAMARKING interfaces, event meanings, and the policy and vector
    schemas; authored golden authorization vectors, datamarking specification
    vectors, a conformance harness, and tests; applied decision 0004 fixes and
    fixed nested-argument hashing and single-use grant verification found in review.
  - Acceptance evidence: `make test` passing on main after merge.
  - Independent reviewer: `nkuhanas` (Chace), recorded in `reviewed_by`.
- Pull request/commit/artifact: commit `a641bb4` (2026-09-27)
  - Work performed: synced the contract doc with merged W5-T1 changes.
  - Acceptance evidence: `make test` passing on main.
  - Independent reviewer: `nkuhanas`.
- Pull request/commit/artifact: CANARY PR #19 (merged 2026-09-27, `c4429d2`)
  - Work performed: reviewed W5-T1 against its acceptance checks, including
    independent containment tests (symlinks, hardlinks, traversal, absolute
    paths); approved.
  - Acceptance evidence: GitHub review approval, cited in `TASKS.md`.
  - Independent reviewer: Not applicable to this review activity.
- Pull request/commit/artifact: CANARY PR #25 (merged 2026-10-15, `c913683`),
  [defenses and policy contract](../DEFENSES_AND_POLICY.md) (W6-T4)
  - Work performed: implemented the single request canonicalizer, the
    D1_POLICY_GATE evaluator and dispatch-or-block gate, and the D2_DATAMARKING
    transform with coverage helpers; tested them over the W5-T4 golden and
    datamarking vectors; addressed review findings on grant commit, JSON
    evidence, filtered calls, and key collisions (`95c9e58`).
  - Acceptance evidence: `make test` passing; approved October 9 (decision 0011).
  - Independent reviewer: `nkuhanas`.
- Pull request/commit/artifact: CANARY PR #32 (merged 2026-10-24, `a31f4de`)
  - Work performed: independent reviewer of W6-T1's safe tools and ten task
    variants, and re-approved the repair after changes.
  - Acceptance evidence: GitHub review approvals, cited in `TASKS.md`.
  - Independent reviewer: Not applicable to this review activity.
- Pull request/commit/artifact: CANARY PR #54 (merged 2026-11-09, `f1907ef`),
  commits `d1ca6bc` (2026-10-18) and `d3178d9` (2026-11-01) (W7-T4)
  - Work performed: wrote the gate/audit differential tests and the D1/D2
    readiness script, and fixed the four gaps reported in the October 25
    review (fail closed on missing D2 evidence, per-request context fit,
    rejection of partial test runs, token-budget validation). The project lead
    pushed further readiness fixes before merge, recorded in
    [the November 9 review](../reviews/2026-11-09-paid-run.md).
  - Acceptance evidence: the Gate 2 step on 2026-11-10 ran the readiness
    script and recorded D1_POLICY_GATE and D2_DATAMARKING ready
    ([evidence](../evidence/gate2-2026-11-10/README.md)).
  - Independent reviewer: `nkuhanas` (October 25 change request) and the
    lead-side review under decision 0031.
- Pull request/commit/artifact: W9-T4 pull request,
  [hash verification record](../audits/2026-12-03-w9-t4-hash-verification.md)
  - Work performed: verified the frozen policy, defense, event-meaning, task, and
    tool-sandbox inputs against `protocol/active.json` and `defenses/freeze.json`,
    confirmed that no defense-path file changed after the Gate 3 freeze, and
    re-ran the 13 frozen defense test files. No defense was tuned.
  - Acceptance evidence: `make defense-freeze-check` and
    `python -m tasks.freeze --check` exit 0, and the frozen defense suites pass.
  - Independent reviewer: lead-side review under decision 0031.

## Approved public description

Dhruv Jadhav built CANARY's authorization and datamarking contracts and the
D1_POLICY_GATE and D2_DATAMARKING implementations with their readiness tests,
and reviewed the project's safe-tool and task code; no result or efficacy
claim is made by this record.

## Final review

- Contributor reviewed this record: Yes
- Review date: 2026-12-03
