# Contributor: Miles Schulist (milesshoe)

- Public-name consent: Yes — Miles Schulist.
- Publication consent: Yes — this record and the approved description below
  may be published under the confirmed name.
- Preferred public credit: Miles Schulist
- Component or research role: T5 demo, replay, accessibility, and release support
- Active interval: September–December 2026

## Verifiable contributions

### Demo, reporting, and accessibility

- Pull request/commit/artifact: [CANARY PR #7](https://github.com/marek-sm/CANARY/pull/7),
  merge commit `ca44b20`
  - Work performed: built the first accessible terminal replay and paper
    outline. Added a manifest and generator for empty tables with captions
    and text alternatives. Separated unknown outcomes, gate disagreements,
    incomplete repeats, and direct-injection controls in the reporting layout.
  - Acceptance evidence: the offline mock replay and generated-table check
    passed, as did the pull request's test and Docker checks.
  - Independent reviewer: `nkuhanas`
- Pull request/commit/artifact: [CANARY PR #28](https://github.com/marek-sm/CANARY/pull/28),
  merge commit `60c705c`
  - Work performed: kept terminal replay tied to generated event records; added
    known-trace coverage for display labels and three-valued security
    intersections; generated the first accessible development-output example;
    and added caption and transcript scaffolding.
  - Acceptance evidence: GitHub CI passed; the independent reviewer reproduced
    the corrected infrastructure-error behavior and reported all 1,113 tests
    passing before approval.
  - Independent reviewer: `j0hanj`
- Pull request/commit/artifact: [CANARY PR #66](https://github.com/marek-sm/CANARY/pull/66),
  owner commit `64884e6`
  - Work performed: added the one-command read-only replay fallback, staged the
    excluded demo case through C2/C3/C4 attack and clean fixtures, and added the
    plain-language replay explanation while preserving exact stored outcomes.
  - Acceptance evidence: two no-notes replay starts produced identical output;
    the pull request records 1,781 passing tests and the corpus, demo-example,
    paper-shell, and replay checks.
  - Independent reviewer: `j0hanj`; code-owner approval and the final README-only
    conflict resolution were supplied by the project lead.
- Pull request/commit/artifact: [CANARY PR #109](https://github.com/marek-sm/CANARY/pull/109),
  owner commit `d3b1910`
  - Work performed: froze the accessible pre-results output pipeline against the
    estimand manifest, deterministic shell renderer, generated table equivalents,
    and focused test evidence.
  - Acceptance evidence: all six file hashes matched and 10 focused tests
    passed. The shell-only report passed; the default report exited 2 as
    expected because the report module had not landed yet.
  - Independent reviewer: lead-side review under decision 0031.
- Pull request/commit/artifact: [CANARY PR #123](https://github.com/marek-sm/CANARY/pull/123),
  owner commit `e01b343`
  - Work performed: mapped the component methods and related-work inputs for
    the paper leads. Documented offline playback, captions, transcripts,
    privacy checks, and replay fallback. Added this contribution record.
  - Acceptance evidence: offline report, replay, output-freeze and demo-example
    checks passed, along with 749 focused tests and 23 consistency tests.
  - Independent reviewer: no separate GitHub review recorded.
- Pull request/commit/artifact: [CANARY PR #149](https://github.com/marek-sm/CANARY/pull/149),
  owner commit `4867280`
  - Work performed: made the draft captions importable, aligned the transcript
    and frame descriptions with the replay instructions, and documented the
    contributor-record checks and outstanding credit confirmations.
  - Acceptance evidence: all 37 draft cues retained their text and timing;
    790 focused tests, offline mock replay, and the output-freeze check passed.
  - Independent reviewer: no separate GitHub review recorded.

### Technical reviews and testing

- Pull request/commit/artifact: reviews of
  [PR #31](https://github.com/marek-sm/CANARY/pull/31),
  [PR #47](https://github.com/marek-sm/CANARY/pull/47),
  [PR #49](https://github.com/marek-sm/CANARY/pull/49), and
  [PR #62](https://github.com/marek-sm/CANARY/pull/62#pullrequestreview-5745265625)
  - Work performed: reviewed interruption recovery, logical-trial identity,
    evidence preservation, development-grid orchestration, defense labeling,
    and paid-run gating; recorded reproducible blocking findings and rechecked
    fixes.
  - Acceptance evidence: the GitHub reviews link the focused and complete test
    runs and the requested negative regression coverage.
  - Independent reviewer: Not applicable to review activity.
- Pull request/commit/artifact: [measurement review on #75](https://github.com/marek-sm/CANARY/pull/75#issuecomment-6725313877)
  and [sandbox report on #78](https://github.com/marek-sm/CANARY/pull/78#issuecomment-6725313966)
  - Work performed: checked the development floor, request effects, and
    budget calculation. Reported that a non-finite balance could incorrectly
    pass the budget check and traced local mock failures to a library the
    macOS sandbox blocked.
  - Acceptance evidence: the linked comments document the reproductions,
    125 passing tests, and two tests blocked by the local runtime.
  - Independent reviewer: not applicable to review activity.
- Pull request/commit/artifact: [replay review on #121](https://github.com/marek-sm/CANARY/pull/121#pullrequestreview-6015683118)
  - Work performed: verified how replay displays gate decisions, incomplete
    evidence, unknown stop reasons, stored labels, and provenance hashes.
  - Acceptance evidence: the approval records 789 passing focused tests and
    a successful `make replay`.
  - Independent reviewer: not applicable to review activity.

### Release verification

- Artifact: [CANARY v1.0.0](https://github.com/marek-sm/CANARY/releases/tag/v1.0.0),
  commit `3cfdd48`
  - Work performed: ran an AI-assisted second-computer check on a physical
    Apple M2 MacBook Air running macOS 27.0.1. A fresh clone of `main`
    matched the tag. After `uv sync --locked`, Wi-Fi was turned off and the
    macOS sandbox denied network access to both commands.
  - Acceptance evidence: `uv run --offline make replay` and
    `uv run --offline make report` both exited 0 without provider keys.
    All 2,980 tracked files matched the published `SHA256SUMS` before and
    after the checks, and the working tree stayed clean.
  - Independent reviewer: none. This follow-up verifies the project lead's
    package; it does not change the frozen release or the gate decision.

## Approved public description

Miles Schulist contributes CANARY's terminal demo and replay, accessible output
structure, and release support, and reviewed runner and grid safety behavior.
This statement makes no result or defense-efficacy claim.

## Final review

- Contributor reviewed the original record through PR #49: Yes
- Original review date: 2026-10-18
- Contributor reviewed the complete updated record: Yes
- Review date: 2026-12-30 (GitHub date, Pacific time)
- Review scope: contributions, technical reviews, release verification,
  and the public credit above. This is not a review of the manuscript.
