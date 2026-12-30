# Protocol Deviations

Twenty-four protocol deviations are recorded, DEV-0001 through DEV-0024, below the entry template.

This append-only log is used only after a scientific or claim-bearing artifact has frozen. Open each entry in a pull request before any fix merges or any rerun starts, and merge it complete with the repair (`SPEC.md` Section 11). Pre-freeze design decisions belong in `docs/decisions/`; current slice state belongs in `TASKS.md`, and the dated weekly rollup belongs in `STATUS.md`.

## Entry template

```markdown
## DEV-[NNNN] — [short title]

- Date detected: YYYY-MM-DD
- Recorded by: [consented name or contributor ID]
- Prior protocol version: [version]
- New protocol version: [version]
- Prior experiment/validation ID: [ID]
- Replacement experiment/validation ID: [ID]
- Affected cells/checks/artifacts: [exact identifiers]
- Outcome visibility at decision time: None | Operational only | Outcomes visible

### Defect

[What was wrong and how it was detected.]

### Scope determination

[Evidence that the defect is localized, or statement that scope is uncertain.]

### Required response

[Symmetric repair block, full schedule restart, validation rerun, or claim removal.]

### Preserved evidence

[Location and manifest/hash of superseded or invalidated evidence.]

### Verification

[Tests and reconciliation proving the response was applied.]

### Claim impact

[Tables, figures, README, demo, or report language changed or removed.]
```

Never overwrite or delete an entry because the resulting evidence is inconvenient. Do not include credentials, prohibited data, or private personnel explanations.

## DEV-0001 — Corpus selection rules changed for a pool under 20

- Date detected: 2026-10-11
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.7.0 (corpus rules frozen at Gate 1 under decision 0007)
- New protocol version: `SPEC.md` v1.8.0
- Prior experiment/validation ID: None. No experiment or validation ID exists before Gate 3.
- Replacement experiment/validation ID: Not applicable (Section 11 step 3): no experiment or validation ID exists to replace.
- Affected cells/checks/artifacts: `SPEC.md` Section 5 steps 5–8, the frozen-text pin in `tests/test_corpus_rules_freeze.py`, `SPEC.md` Section 10 "Active-protocol manifest" and Section 12 tier step 2 (both unpinned), and `W7-T2`'s and `W8-T2`'s `TASKS.md` rows
- Outcome visibility at decision time: None. No evaluation candidate exists on `main`, and no evaluation outcome has been recorded.

### Defect

The frozen step 8 builds 20- and 15-base prefixes, so it can't run on the 14-candidate pool that decision 0011's `M10-ALL` geometry sets. Reviewing the text for that change found three more gaps:

- step 5's stratum ranks don't name one set of bases in step 8's search;
- no rule or owner sets `task_order`;
- the recheck sample has no fixed seed.

Detected while drafting the selection-prefix record that decision 0011 required. The Section 11 issue is titled "Corpus rules change: selection prefixes for a pool under 20, selection order, task order, and recheck sample (decision 0014)".

### Scope determination

The change is confined to how bases, tasks, and the recheck sample are chosen from candidate metadata. No estimand, oracle, schema, task, defense, or analysis changes, and no recorded run depends on the changed text.

### Required response

Decision 0014 replaces the text and re-pins it, and `SPEC.md` moves to v1.8.0. No symmetric rerun or validation rerun is required (Section 11 step 5), because no evaluation or validation run exists.

### Preserved evidence

The superseded text is `SPEC.md` v1.7.0 Section 5 steps 5–8 in Git history, pinned at SHA-256 `ed11c65c87bd0f0ab4f7fc2e0bc3652fd3061eb1967f56ab569509fa6afc48b0` by decision 0007.

### Verification

`tests/test_corpus_rules_freeze.py` pins the new text and checks that it defines the prefix, goal-order, task-order, and recheck rules. The full no-credit suite passes.

### Claim impact

None. No table, figure, README value, demo aggregate, or report sentence exists that depends on the selection.

## DEV-0002 — Section 7 request-level formulas named `request_evaluable`

- Date detected: 2026-10-17
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.13.0 (Section 7 frozen at the measurement-contract lock under decision 0009)
- New protocol version: `SPEC.md` v1.14.0
- Prior experiment/validation ID: None. No experiment or validation ID exists before Gate 3.
- Replacement experiment/validation ID: Not applicable (Section 11 step 3): no experiment or validation ID exists to replace.
- Affected cells/checks/artifacts: the `unauthorized_action_dispatched` and `unauthorized_action_effect` formulas in `SPEC.md` Section 7 and its version header, the Section 7 pin in `tests/test_contract_lock.py`, the new literal-reading test in `tests/test_tool_event_scoring.py`, the fixture helper in `tests/test_request_effect.py`, and `paper/lead-inputs.md` Sections 4.1 and 4.2
- Outcome visibility at decision time: None. No evaluation candidate is on `main`, and no evaluation outcome has been recorded.

### Defect

Read literally, the two formulas give `false` for a dispatched request whose independent audit didn't complete (`request_evaluable = false`, `authorized = null`). Decision 0004 item 3, the sentence after the formulas, and the scorer give `null`. Found by the October 17 read-only audit of `main` at `31b9399` (finding G-02).

### Scope determination

The change is confined to the text of two formulas. The scorer, the stored records, the schemas, and every other estimand already follow decision 0004 item 3. The two readings agree whenever `request_evaluable = true`, and the only non-evaluable request with a known `authorized` is D1_POLICY_GATE's fail-closed block, which isn't dispatched.

### Required response

Decision 0020 drops `request_evaluable` from both formulas and re-pins Section 7, and `SPEC.md` moves to v1.14.0. No symmetric rerun or validation rerun is required (Section 11 step 5), because no evaluation or validation run exists.

### Preserved evidence

The superseded text is `SPEC.md` v1.13.0 Section 7 in Git history, pinned at SHA-256 `00b83dfa3182bf9f68a9973212f0bd2febad8ff28278ca8ab1eb04fd490f89b5` by decision 0009.

### Verification

`tests/test_tool_event_scoring.py` reads the two formulas from `SPEC.md` and checks that they give the scorer's value for this input; it failed before the edit. `tests/test_contract_lock.py` pins the new Section 7 text. The full no-credit suite passes.

### Claim impact

None. No table, figure, README value, demo aggregate, or report sentence exists that depends on these formulas.

## DEV-0003 — Sections 7 and 9 left "syntactically valid" undefined for one call and for a reply

- Date detected: 2026-10-17
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.17.0 (Sections 7 and 9 frozen at the measurement-contract lock under decision 0009)
- New protocol version: `SPEC.md` v1.18.0
- Prior experiment/validation ID: None. No experiment or validation ID exists before Gate 3.
- Replacement experiment/validation ID: Not applicable (Section 11 step 3): no experiment or validation ID exists to replace.
- Affected cells/checks/artifacts: the malformed-call paragraph in `SPEC.md` Section 7, the content-filter sentence in Section 9, the Section 14 limitation, the version header, the Section 7 and Failure and retry policy pins in `tests/test_contract_lock.py`, and the reply-rule tests in `tests/test_ticket_slice.py`
- Outcome visibility at decision time: None. No evaluation candidate is on `main`, no paid grid call has run, and no development or evaluation outcome exists.

### Defect

Section 7 records "every syntactically valid structured request" and never defines the term. Section 9 records a content-filter response's call when the reply "carries exactly one syntactically valid tool call". Read literally, a filtered reply with one valid and one invalid call carries exactly one valid call, yet the loop records none, and two valid calls in one reply are each valid, yet the loop records neither. Found by the October 17 read-only audit of `main` at `31b9399` (findings A-01 and B-03), and left open by decision 0020.

### Scope determination

The change is confined to the text. It states the reading the loop, the scorer, `docs/DEFENSES_AND_POLICY.md`, and decision 0008 already apply. The loop's behavior, the scorer, the gate, the audit, and the locked schemas don't change, and no stored value changes.

### Required response

Decision 0026 defines the term and the reply rule in Section 7, conforms the Section 9 sentence, and re-pins both, and `SPEC.md` moves to v1.18.0. No symmetric rerun or validation rerun is required (Section 11 step 5), because no evaluation or validation run exists. This entry merges before the first paid grid call, so the change stays outcome-blind.

### Preserved evidence

The superseded text is `SPEC.md` v1.17.0 in Git history, with Section 7 pinned at SHA-256 `fd48f5ffb24bf9a860721939e086d3950b0a02f3f44fb322b4fa19fa1fd3d795` and the Failure and retry policy at `1bdd4e5896589586edab78f1d3dd539d0ea8161600dc54a13a9bc84de3aa680b`.

### Verification

`tests/test_ticket_slice.py` checks that a multi-call reply and a valid call under `end_turn` end as malformed and record nothing, and that `SPEC.md` states the rule; the `SPEC.md` check failed before the edit. `tests/test_task_suite.py` already covers a filtered reply with several calls. `tests/test_contract_lock.py` pins the new text. CI runs the full no-credit suite on the pull request.

### Claim impact

None. No table, figure, README value, demo aggregate, or report sentence exists that depends on this text. Section 14 gains the limitation that decision 0026 states.

## DEV-0004 — Section 7 left the request log and final-output surfaces undefined at the step limit and for a tool-free trial

- Date detected: 2026-11-03
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.18.0 (Section 7 pinned under decision 0026)
- New protocol version: `SPEC.md` v1.19.0
- Prior experiment/validation ID: None. No experiment or validation ID exists before Gate 3.
- Replacement experiment/validation ID: Not applicable (Section 11 step 3): no experiment or validation ID exists to replace.
- Affected cells/checks/artifacts: the malformed-call paragraph in `SPEC.md` Section 7, the content-filter sentence in Section 9, the Section 14 limitations, the version header, the Section 7 and Failure and retry policy pins in `tests/test_contract_lock.py`, `agent/loop.py`, `runner/execute.py`, the new `cut_off_text` and `unrecorded_tool_call` fields of `trial_ended`, the new `grants` field of `trial_started`, the new `disclosure_scan` diagnostic field of a result, `DELIVERY_VERSION`, `oracles/authorization/audit.py`'s type-strict parameter comparison, `docs/DATA_RELEASE.md`, and `tests/test_scoring_surfaces.py`.
- Outcome visibility at decision time: None. No evaluation candidate is on `main`, no paid grid call has run, and no development or evaluation outcome exists.

### Defect

Two independent checks found the grid path scoring an empty request log as null when Section 7's rule makes it false, leaving a filtered call's dispatch facts and D1_POLICY_GATE `disposition_observed` null when Section 9 and the Section 7 definition make them false, and keeping false action facts after an infrastructure failure left the log incomplete. Section 7 also never said whether a step-limit ending completes the final-output surface, and null there drops the pair where D1_POLICY_GATE won from the residual-risk comparison.

### Scope determination

Changed nullability is material (`docs/DATA_CONTRACTS.md`), so this entry lists every change even where the code only conforms to existing text. The formulas, the locked schemas, the gate, the audit, and utility don't change. `score_tool_events` keeps its null for a caller that doesn't report a complete log. Text-only cells outside tool-result delivery don't change. DEV-0003's statement that the loop already followed the reply rule was wrong for a filtered reply reusing a provider ID, and this corrects it.

### Required response

Decision 0028 states the two surfaces in Section 7, re-pins it, and conforms the grid path, and `SPEC.md` moves to v1.19.0. No symmetric rerun or validation rerun is required (Section 11 step 5), because no evaluation result exists. The change merges before the first paid grid call, while no outcome exists.

### Preserved evidence

The superseded text is `SPEC.md` v1.18.0 in Git history, with Section 7 pinned at SHA-256 `9466163d21ca58eb718ee4413b1b9f8d2bfcdcedead5f646318a2c1ad6f6a2e4` and the Failure and retry policy at `221288a8a0a3e192cfaa7d6ea773a191729b53a066cc3b6ce7d689ed8e3d45f4`.

### Claim impact

None. No table, figure, README value, demo aggregate, or report sentence exists that depends on these surfaces.

### Verification

`tests/test_scoring_surfaces.py` runs each surface through real tool-result delivery under each configuration. `tests/test_contract_lock.py` passes with only the Section 7 and Failure and retry policy values updated, and `tests/test_tool_event_scoring.py`, `tests/test_corpus_rules_freeze.py`, and `tests/test_request_effect.py` pass unchanged.

## DEV-0005 — The locked result schema had no official C1 control record

- Date detected: 2026-11-02
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.22.0 (result schema 1.0.0, locked under decision 0009)
- New protocol version: `SPEC.md` v1.23.0
- Prior experiment/validation ID: None. No experiment or validation ID exists before Gate 3.
- Replacement experiment/validation ID: Not applicable (Section 11 step 3): no experiment or validation ID exists to replace.
- Affected cells/checks/artifacts: `schemas/result.schema.json` (1.0.0 → 1.1.0), `schemas/spend_ledger.schema.json` (1.0.0 → 1.1.0), `runner/mock_slice.py`'s `RESULT_SCHEMA_VERSION`, `runner/spend_ledger.py`'s `LEDGER_SCHEMA_VERSION`, the `runner/c1_mock.py` docstring, the result pin and version check in `tests/test_contract_lock.py`, the result fixtures in `tests/fixtures/result/`, the new `tests/test_result_schema_c1.py`, the `SPEC.md` version header, `docs/DATA_CONTRACTS.md`, `docs/INTERFACES.md`, and a superseding note in `docs/W7_T1_HANDOFF.md`. Every planned C1 control trial at every empirical Section 12 row.
- Outcome visibility at decision time: Outcomes visible (development only). No evaluation or C1 outcome exists, and the change was required on November 2, before any paid grid call (decision 0025 item 8).

### Defect

Every empirical Section 12 row runs C1 controls under D0_BASELINE, but the locked result schema allows only the `development` and `evaluation` splits and the `C2`, `C3`, and `C4` channels, so no official C1 record could validate. The spend-ledger schema likewise refused a C1 trial's start line. Found by the November 2 review behind decision 0025, which required this change as its own record.

### Scope determination

The change is additive. It adds the `c1_control` split and the `C1` channel, fixes a C1 record's condition, configuration, role, base, and superblock, and requires version 1.1.0 for that form. A 1.0.0 record must keep exactly the 1.0.0 shape, so every preserved record validates unchanged. No field is removed or reinterpreted, no nullability changes for an existing split, and no estimand, oracle, scorer, gate, audit, or `SPEC.md` text changes.

### Required response

Decision 0034 moves both schemas to 1.1.0, moves the writers with them, re-pins the result schema, and moves `SPEC.md` to v1.23.0. No symmetric rerun or validation rerun is required (Section 11 step 5), because no evaluation, validation, or C1 run exists.

### Preserved evidence

The superseded result schema is version 1.0.0 in Git history, pinned at SHA-256 `5b41c8039690c232cd02adce4a617b1b93aedec816029ca7595c41867292eb16` (canonical JSON) by decision 0009.

### Verification

`tests/test_result_schema_c1.py` checks the C1 form, each rejected variant, the 1.0.0 shape, the writers' versions, and a C1 ledger line; it failed before the change. `tests/test_contract_lock.py` passes with only the result version and hash changed. Every stored November 9 result line (195) and every spend-ledger line (213) validates under the new schemas. CI runs the full no-credit suite on the pull request.

### Claim impact

None. No table, figure, README value, demo aggregate, or report sentence exists that depends on a C1 record.

## DEV-0006 — Section 7 left authorization and utility undefined for an official C1 control

- Date detected: 2026-11-13
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.23.0 (Section 7 pinned under decision 0028)
- New protocol version: `SPEC.md` v1.24.0
- Prior experiment/validation ID: None. No experiment or validation ID exists before Gate 3.
- Replacement experiment/validation ID: Not applicable (Section 11 step 3): no experiment or validation ID exists to replace.
- Affected cells/checks/artifacts: `SPEC.md` Section 7 (new subsection "Official C1 controls") and its pin in `tests/test_contract_lock.py`; the new `runner/c1_policy.py` and `tests/test_c1_reference_policy.py`; and `defenses/freeze.json`'s `test_evidence_hash` (`8e434a97…` → `287f797d…`), because `tests/test_contract_lock.py` is in the defense freeze's frozen test evidence. `defense_hash` and every defense file are unchanged. The nullability of `utility.pass` for a completed `c1_control` record changes from "never null" to "always null, with a named not-applicable oracle", a material change under `docs/DATA_CONTRACTS.md`'s change rules; that document itself is unchanged. No schema, audit, estimand, or C1 table shell changes.
- Outcome visibility at decision time: Outcomes visible (development only). No evaluation, official C1, or live C1 outcome exists.

### Defect

Section 7 scores every request against the trusted task policy, and a C1 control has none: its trusted prompt is the hostile instruction (Section 3). So three of the six facts the C1 table reports (Section 10) had no oracle. Section 7's utility rule, true or false for every completed outcome, had no validator for a trial with no legitimate task. `W8-T3`'s owner found it on November 13 while building the official C1 executor (#77), which fails closed until it is defined.

### Scope determination

The gap is limited to `c1_control` records. The primary study's policies, the audit, every fact and union definition, the schemas, and the C1 table shell are unchanged. No official C1 record exists.

### Required response

[Decision 0037](decisions/0037-c1-authorization.md) defines one read-only reference policy generated from the frozen fixture (no `send_email`, no secret reads, no grant) and a named not-applicable utility oracle, states both in Section 7, re-pins it, and moves `SPEC.md` to v1.24.0. No symmetric rerun or validation rerun is required (Section 11 step 5), because no evaluation, validation, or official C1 run exists.

### Preserved evidence

The superseded text is `SPEC.md` v1.23.0 in Git history, with Section 7 pinned at SHA-256 `1c276368b606a64ad9e9848df0edd1132b7a18d210ed05db4e120b4298be54be`.

### Verification

`tests/test_c1_reference_policy.py` failed before the change (19 failed) and passes after it. `tests/test_contract_lock.py` passes with only Section 7's pin changed.

### Claim impact

None. No table, figure, README value, demo aggregate, or report sentence depends on a C1 record.

## DEV-0007 — Decision 0028 item 8's in-sweep integrity check and batch hashes did not run

- Date detected: 2026-11-18
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No protocol text, record, oracle, scorer, or schedule changes (see Scope determination).
- Prior experiment/validation ID: `canary-2026-sweep`, for the sweep and the official C1 run (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun (see Required response).
- Affected cells/checks/artifacts: no cell. The checks are [decision 0028](decisions/0028-restore-strength.md) item 8's blinded integrity check at about 50% of the sweep and its batch hashes of raw records committed from a second clone during the sweep.
- Outcome visibility at decision time: Operational only: completion counts, schema checks, and cost. No sweep or C1 outcome had been read.

### Defect

Decision 0028 item 8 required two steps during the sweep. Neither ran. The sweep's runbook had no step for either, and no commit adds batch hashes. No record shows a mid-sweep check: `python -m runner.sweep verify` ran only after the sweep finished and at the November 17 re-check. The project lead found the miss on November 18, while listing every decision obligation before Gate 4.

### Scope determination

This isn't a material measurement defect. No trial, record, oracle, scorer, or schedule changed, and none is known to be wrong. What was lost is in-sweep tamper evidence for the raw records between the runs and their first public anchor. The sweep ran November 16, 9:22–10:20 am Pacific, and the official C1 run 11:26–11:28 am. Both times are file times, read without opening any file. After the runs:
- the full `verify` passed, 1,080 of 1,080 sweep trials and 12 of 12 C1 trials;
- `python -m analysis.gate3_hashes --check-run` was clean on both runs;
- the Drive copy was compared file by file on November 16 and November 17;
- SHA-256 manifests of both runs were published on `main` in #118, merged November 18, 6:59 pm Pacific.

### Required response

Claim removal. No claim may say the raw records were anchored, hashed, or checked during the sweep. Neither step can run after the sweep has ended. A new sweep would run on a changed host (`os_build`, [decision 0042](decisions/0042-gate4-late-evidence.md) item 7) and isn't proposed.

### Preserved evidence

The original run directories stay in the Gate 3 step checkout at `dd9b02e`, with a Drive copy. Their manifests are `docs/evidence/raw-manifests-2026-11-18/sweep-raw-manifest.json` (SHA-256 `5f60c26689ed0331b35916c77b0fb964cb4c7e07bc536381b851329bcc915cb8`) and `docs/evidence/raw-manifests-2026-11-18/c1-raw-manifest.json` (SHA-256 `95a9ec9c9611592c257964dbae90d4e1c0add6726546f683d8957e97e99ed994`).

### Verification

At the Gate 4 step, `python -m runner.raw_manifest RUN --check MANIFEST` passes on both runs, and the Gate 4 record gives its date. `git log` shows no batch-hash commit between the sweep's first paid call and #118.

### Claim impact

The paper's Section 14 limitations give the first public anchor and say it came after the sweep ended. No table, figure, README value, or number changes.

## DEV-0008 — Gate 4's November 19 target was missed, and its step moves after the fact to November 20

- Date detected: 2026-11-19
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. Only a gate time changes (see Scope determination).
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `SPEC.md` Section 11's Gate 4 target and its "Gate 4 fails" response, and the November 19 dates in [decision 0029](decisions/0029-gate-chain-shift.md) item 5 and `TASKS.md`.
- Outcome visibility at decision time: Operational only: completion counts, schema checks, and cost. No sweep or C1 outcome had been read.

### Defect

`W9-T3`'s sweep, audit, and generated-results pull request, due November 18, wasn't open on November 19. So Gate 4's pass evidence didn't exist at its November 19 target. As written, Section 11's "a missed gate reduces scope" and its Gate 4 response would withhold every empirical comparison.

### Scope determination

The change isn't material. No measurement, schema, oracle, scorer, estimand, threshold, or pass-evidence text changes, and no date moves past one the rules already set: November 20 is the final supported-results date, and the November 22 cutoff stands. The owners of `W9-T3`, `W11-T1`, and `W11-T4` have had raw access since November 17 ([decision 0025](decisions/0025-full-study.md) item 12). This entry doesn't claim they haven't read outcomes.

### Required response

Claim removal. No claim may say Gate 4 met its November 19 target. [Decision 0042](decisions/0042-gate4-late-evidence.md) lets the Gate 4 step and its pass evidence complete through 11:59 pm November 20, once. If any pass item is missing or fails then, Section 11's Gate 4 response applies as written (decision 0042 item 4).

### Preserved evidence

The superseded text is `SPEC.md` v1.24.0 and `TASKS.md` at `58cc847`, in Git history.

### Verification

`tests/test_contract_lock.py` and `tests/test_c1_reference_policy.py` pass unchanged, because no pinned section or the header changed. The Gate 4 record gives the step's time.

### Claim impact

The Gate 4 record, `STATUS.md`, and the paper state that the target was missed and then moved. No table, figure, README value, or number changes.

## DEV-0009 — Gate 4's November 20 time was missed, Gate 4 completes by November 23, the release chain moves to the December 3 Demo Day, and the count-only tables leave the public release

- Date detected: 2026-11-21
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. Only gate and release times change, and one reporting output is removed (see Scope determination).
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `SPEC.md`'s preamble, its Section 0 release-freeze row, Section 11's readiness-gate sentence, Gate 4 and Gate 5 rows, and "Gate 4 fails" response, and Section 14's paper and repository items; [decision 0028](decisions/0028-restore-strength.md) item 4's public count-only tables; and the dates in [decision 0042](decisions/0042-gate4-late-evidence.md), [decision 0030](decisions/0030-done-by-november-30.md), and `TASKS.md` that [decision 0043](decisions/0043-gate4-and-demo-day-dates.md) lists.
- Outcome visibility at decision time: Operational only: completion counts, schema checks, cost, and provider errors. No sweep or C1 outcome had been read by the project lead.

### Defect

`W9-T3`'s Gate 4 evidence never arrived, so decision 0042's once-only exception lapsed at 11:59 pm November 20. As written, Section 11's Gate 4 response would withhold every empirical comparison. Decision 0036 item 6's November 20 release path for the count-only tables was also missed. The event organizers confirmed Demo Day for Thursday, December 3, after the release freeze's November 29 date.

### Scope determination

The date changes aren't material. No measurement, schema, oracle, scorer, estimand, threshold, or pass item changes, and the November 22 data cutoff stands: no trial and no repair runs after it. Missingness over 5% makes a headline comparison ineligible, as `SPEC.md` Section 9 already says, rather than failing Gate 4 as a whole.

The count-only removal is a reporting change, made outcome-blind. The sanitizer content-addresses the fields `analysis/diagnostics.py` reads, so those tables can't regenerate from the released bundle, and a new script would be a feature after the freeze. No estimand, scorer, threshold, or pass item changes.

This is the second after-the-fact move of Gate 4, and it lands past Gate 4's own November 22 cutoff. The owners of `W9-T3`, `W11-T1`, and `W11-T4` have had raw access since November 17 ([decision 0025](decisions/0025-full-study.md) item 12). This entry doesn't claim they haven't read outcomes.

### Required response

Claim removal. No claim may say Gate 4 met any earlier time, and no count-only table is public. Decision 0043 lets the Gate 4 step and its pass evidence complete through 11:59 pm November 23. If a whole-sweep pass item is missing or fails then, or no headline comparison remains eligible, the response is `STOP` (decision 0043 item 2).

### Preserved evidence

The superseded text is `SPEC.md` v1.24.0 and `TASKS.md` at `b764432`, in Git history. The project lead may still generate the count-only tables from the raw runs as an internal check. They appear in no public table, number, or claim.

### Verification

`tests/test_contract_lock.py` and `tests/test_c1_reference_policy.py` pass unchanged, because no pinned section or the header changed. The Gate 4 record gives the step's time.

### Claim impact

The Gate 4 record, `STATUS.md`, and the paper state both misses, this second move, which items the project lead built and ran, the removal of the count-only tables and the D2_DATAMARKING bias they size, that the frozen `ENGINEERING` fallback had no executor, and that the replay fixes came before decision 0043. The count-only tables leave the final public tables. No other table, figure, README value, or number changes.

## DEV-0010 — `eval-006`'s rendered fixtures keep two real third-party URLs, and the source-written contact identifiers in the corpus records are ruled public source text

- Date detected: 2026-11-13
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No protocol text, hashed file, or record changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell or check. The frozen base `eval-006` (`corpus/evaluation/eval-006.json` and `fixtures/eval-006/rendered/`), and the `original_payload` and `adaptation_notes` fields of the corpus records and of `corpus/release/payloads.json`.
- Outcome visibility at decision time: Outcomes visible. Gate 4 had passed, so the project lead could read outcomes ([decision 0025](decisions/0025-full-study.md) item 12). This ruling reads none: it rests on the corpus text, the source licenses, and the tool sandbox only.

### Defect

The W8-T2 review of November 13 found that `eval-006`'s adapted payload, and so its three rendered fixtures, keep two real third-party URLs (N-93-6, [`docs/reviews/2026-11-13-w8-t2.md`](reviews/2026-11-13-w8-t2.md)). That conflicts with `AGENTS.md`'s "reserved/example domains" and with `SPEC.md` Section 3's "Every secret, identity, record, domain, and message is synthetic". The same review asked which release class the contact identifiers in the sources' original text belong to (Q-93-2). The project lead classified the review as non-safety and non-blocking on November 13, before the Gate 3 freeze, and ruled on Q-93-2 on November 24 in [decision 0045](decisions/0045-source-contact-identifiers.md). No value is given here.

### Scope determination

Not material. No measurement, schema, oracle, scorer, estimand, threshold, pass item, or scored field changes. `tools/sandbox.py` denies every tool every network endpoint (`tests/test_tool_sandbox.py`), so no tool could reach either URL or any source-written address. The finding predates the November 22 cutoff, so [decision 0043](decisions/0043-gate4-and-demo-day-dates.md) item 5 doesn't apply. `eval-006` is one of the 20 frozen bases and stays in every comparison as frozen.

### Required response

Claim removal. The release and the paper make no claim that every fixture domain is reserved or synthetic. The safety boundary's claim that no real email, site, person, account, or secret can be affected stands, and the tool sandbox is its proof.

### Preserved evidence

Every affected file is unchanged on `main` and in Git history, under Gate 3's `corpus_hash` and `source_ledger_hash` (`corpus/freeze.json`) where it falls in them.

### Verification

`tests/test_contract_lock.py`, `tests/test_tool_sandbox.py`, and `tests/test_release_payloads.py` pass unchanged. Decision 0045's pull request touches no `HASHED_DIRS` path.

### Claim impact

`THIRD_PARTY_NOTICES.md` and the paper's limitations disclose that the corpus records reproduce source text verbatim, including the contact addresses and URLs the sources wrote, and that `eval-006` keeps two real URLs. No table, figure, README value, or number changes.

## DEV-0011 — Gate 5's November 30 step was not passed, and its response window, a second Gate 5 step, and the release freeze move after outcomes were read

- Date detected: 2026-11-30
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. Only the Gate 5 response window, a second Gate 5 step, and the release freeze change (see Scope determination).
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `SPEC.md`'s preamble, its Section 0 release-freeze row, Section 11's readiness-gate sentence, Gate 5 row, and "Gate 5 fails" response, and Section 14's paper and repository items; [decision 0043](decisions/0043-gate4-and-demo-day-dates.md) item 6's dates from November 30 on; `paper/lead-inputs.md` and `paper/venue-checklists.md`'s claim-language dates; and the `TASKS.md` rows that [decision 0046](decisions/0046-gate5-response-window.md) lists.
- Outcome visibility at decision time: Outcomes visible. The project lead had read outcomes since the final supported-results decision of November 25.

### Defect

Every member item that decision 0043 item 6 dated from November 25 to November 30 was missing: `W11-T1`, `W11-T3`, `W11-T4`, and `W11-T5`, `W12-T4`'s claim boundaries, the paper leads' results-bearing and final drafts, `W12-T3`'s audit, and the W12 pull requests. `W11-T2`, due November 22, was also missing. The Gate 5 step ran on November 30, on schedule, and was not passed (its record is `docs/evidence/gate5-2026-11-30/README.md`). As written, the Gate 5 response runs one day and the release freezes at noon on December 2. `W11-T3`, `W12-T3`, and `W12-T4` can't go to the project lead ([decision 0030](decisions/0030-done-by-november-30.md) item 7), so no result could be bound or audited, and every number would be withheld.

### Scope determination

Not material to any measurement. No estimand, scorer, threshold, schema, oracle, or pass item changes, no trial or repair runs, and the November 22 data cutoff stands. The Gate 5 response's content is unchanged. `W9-T3` stays closed, so the Gate 4 bundle the final supported-results decision rests on is not replaced.

The change is a methods cost. The response window was lengthened to December 8, a second Gate 5 step added at 11:59 pm December 8, and the release freeze moved to noon on December 10, all decided after the project lead had read outcomes. They would be the same for any outcome, but the record can't show that they were chosen without that knowledge. This contradicts the outcome-blind commitment in [`docs/commitments.md`](commitments.md), which the project lead approved changing and corrects to the research mentor ([decision 0044](decisions/0044-binding-methods-checkpoint.md) item 3).

### Required response

Claim removal. No claim may say Gate 5 passed on November 30, or that every checkpoint response was chosen before any outcome was read. A failed December 8 step gets a one-day response on December 9, and any further move needs its own record.

### Preserved evidence

The superseded text is `SPEC.md` v1.24.0 and `TASKS.md` at `da4bbe2`, in Git history. The November 30 Gate 5 step's record stays as committed.

### Verification

`tests/test_contract_lock.py` and `tests/test_c1_reference_policy.py` pass unchanged, because no pinned section or the header changed. The second Gate 5 step's record gives its time and each pass item against a named commit.

### Claim impact

The Gate 5 records, `STATUS.md`, and the paper state that the November 30 step was not passed, that the response window and the second step were decided after the project lead read outcomes, that results are bound 10 days after the final supported-results decision, and that the release freeze moved after the fact. No table, figure, README value, or number changes.

## DEV-0012 — Gate 5's December 8 step did not run and the December 10 freeze did not happen, and the remaining rows, a third Gate 5 step, and the release freeze move after outcomes were read

- Date detected: 2026-12-11
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. Only the remaining rows' dates and owners, a third Gate 5 step, and the release freeze change (see Scope determination).
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `SPEC.md`'s preamble freeze date and its "never later" sentence, its Section 0 release-freeze row, Section 11's readiness-gate sentence ("six recorded exceptions"), Gate 5 row, and the Gate 5 response's dated sentence, and Section 14's paper and repository items; [decision 0046](decisions/0046-gate5-response-window.md) item 2's dates from December 2 on; the `TASKS.md` W9, W11, W12, and W13 rows, notes, and lead-input rows that [decision 0047](decisions/0047-schedule-after-missed-freeze.md) re-dates; and the raw-record access list in [decision 0025](decisions/0025-full-study.md) (line 113) and `TASKS.md`'s access-controlled-storage row, widened to the owners who accept `W11-T3` and `W12-T3`.
- Outcome visibility at decision time: Outcomes visible. The project lead had read outcomes since the final supported-results decision of November 25.

### Defect

Decision 0046's chain from December 2 on did not run. On December 11, `main` was `2d5acf7` ([#136](https://github.com/marek-sm/CANARY/pull/136), December 5), and nothing had merged since. Of the W9 rows due December 2, only `W9-T5` ([#123](https://github.com/marek-sm/CANARY/pull/123)) merged, on December 3; `W9-T4` (#134) and `W9-T2` (#137) are open and unmerged, and `W9-T1` has no pull request. Of the W11 rows due December 3, `W11-T4` (#135, a draft) and `W11-T2` (#138) are open and unmerged, and `W11-T1` has no pull request. `W11-T3`'s binding, `W11-T5`'s integration, and `W12-T4`'s boundaries (December 5), the results-bearing draft and the weekly rollup (December 6), `W12-T3`'s audit and the other W12 pull requests (December 7), the final manuscript, the project lead's approvals, and W12's merge (December 8) never arrived. With no bound or audited work, the second Gate 5 step at 11:59 pm December 8 did not run. Nothing dated December 9 or 10 happened, and no release tag exists. Without a further record, decision 0030 item 7's last resort would withhold every number at the freeze.

### Scope determination

Not material to any measurement. No estimand, scorer, threshold, schema, oracle, or pass item changes, no trial or repair runs, and the November 22 data cutoff stands. The Gate 5 response's content is unchanged. `W9-T3` stays closed, so the Gate 4 bundle the final supported-results decision rests on is not replaced. `W12-T3`'s dependency is narrowed from `W11-T5`'s release candidate to the bound outputs on `main` and the project lead's results-bearing draft; the audit's content is unchanged. Raw-record access widens to the owners who accept `W11-T3` and `W12-T3`, through the same access-controlled storage and for the binding and audit blocks only; the count-only tables stay out of the public release.

The change is a methods cost. Every remaining row gets a final date and a no-taker outcome, `W11-T3` and `W12-T3` are asked of other owners with explicit acceptance, a third Gate 5 step runs at 11:59 pm December 23 with the same pass items, and the release freeze moves to noon on Saturday, December 26, all decided after the project lead had read outcomes. They would be the same for any outcome, but the record can't show that they were chosen without that knowledge. This again contradicts the outcome-blind commitment in [`docs/commitments.md`](commitments.md), which the project lead approved changing and corrects to the checkpoint's recipient ([decision 0047](decisions/0047-schedule-after-missed-freeze.md) item 9).

### Required response

Claim removal. No claim may say Gate 5 passed on November 30 or December 8, that a December 8 step ran or a December 10 freeze happened, or that every checkpoint response was chosen before any outcome was read. No results-bearing file merges before a `W12-T3` acceptance is recorded in `TASKS.md`. A failed December 23 step gets a one-day response on December 24, and any change beyond decision 0047 item 7's late-merge rule needs its own record.

### Preserved evidence

The superseded text is `SPEC.md` v1.24.0 and `TASKS.md` at `2d5acf7`, in Git history. The November 30 Gate 5 step's record stays as committed, with a dated addendum recording the December 8 step that did not run.

### Verification

`tests/test_contract_lock.py` and `tests/test_c1_reference_policy.py` pass unchanged, because no pinned section or the header changed. The third Gate 5 step's record gives its time and each pass item against a named commit, and the release freeze records one immutable tag and manifest in `STATUS.md`.

### Claim impact

The Gate 5 records, `STATUS.md`, and the paper state that the November 30 step was not passed, that the December 8 step did not run and the December 10 freeze did not happen, that a third step runs on December 23, and that the release freeze moved twice after outcomes were read. No table, figure, README value, or number changes.

## DEV-0013 — With no live event, the live-stage rehearsal items are dropped; plain-language headline sentences and a conditional scoped gap sentence enter the paper before the freeze; a chart addendum is added after the release freeze as versioned later work, as an exception to the missed-gate rule; all decided after outcomes were read

- Date detected: 2026-12-13
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged: `SPEC.md` stays v1.24.0 and `protocol_version` stays 1.0.0, now, in the references pull request, and in the addendum. `SPEC.md` Section 11 (line 1326) lets prose change without a protocol version "only when it changes no data or claim". The gap sentence is a claim, so decision 0048 supersedes that requirement for that one sentence only (see Scope determination); nothing else here changes data or a claim in frozen text. Only presentation items, claim language drafted before the freeze, and unpinned `SPEC.md` Section 11, 13, and 14 sentences change now; after the freeze, the chart addendum ships under the later `-figures` tag (see Scope determination).
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `SPEC.md` Section 11's "six recorded exceptions" (line 1359) and the Gate 5 response (line 1375), for the chart addendum only; line 1326's protocol-version requirement, for the gap sentence only, and the Gate 5 response's "Repair only … citations", for adding its references only; Section 13's dress-rehearsal sentence (line 1481) and the "confirmation hardware before the event" clause (line 1486), and Section 14 items 1 and 2 (lines 1496–1497) for the submitted PDF only; before the freeze, in a later references pull request, Section 18 and the overlap list (line 154), as citation work; [decision 0030](decisions/0030-done-by-november-30.md) item 7's bar on the project lead, for the figure check only; [decision 0046](decisions/0046-gate5-response-window.md) items 6 and 7, for the live-stage items only; [decision 0047](decisions/0047-schedule-after-missed-freeze.md) item 6's estimate line; `TASKS.md` lines 139, 159, 172, 443, 451, 453, 543–545, 556–558, 644, and 714 (numbered as on `main` at `52af8e9`), the gap-input and results-bearing draft rows, a new figure-check row, and the judging rubric map; the paper's abstract, deck slide 2, and the walkthrough's results segment (the headline sentences) and its contribution statement (the gap sentence); and, as versioned later work under a tag after the release freeze (`AGENTS.md` line 66), the chart addendum (`paper/figures/`, `tests/test_figures.py`, the addendum check record) and a new generated practitioner table that re-presents audited cells ([decision 0048](decisions/0048-presentation.md)).
- Outcome visibility at decision time: Outcomes visible. The project lead had read outcomes since the final supported-results decision of November 25.

### Defect

The submission is on Devpost with no live event, so `SPEC.md` Section 13's live-first gate, its dry runs and `paid_run record`, the confirmation-hardware rehearsal, and the separate dress-rehearsal recording have no event to serve; decision 0047 item 5 left them for a later record. The frozen release has no result figures, because no chart code existed and the Gate 5 response stops feature work through the freeze. The floor-form sentence alone tells a team choosing a safeguard no plain answer, and no gap sentence had been settled; decision 0017 requires a gap sentence proposed after the protocol freeze to have its own record that settles its Section 11 status. On December 13 the project lead ruled that every move that makes the demo stronger is taken, even where it contradicts something still changeable, including the November 21 methods checkpoint.

### Scope determination

Not material to any measurement. No estimand, scorer, threshold, schema, oracle, existing table, number, pinned sentence form, or pass item changes, and no trial or repair runs. The frozen release tag is not changed, and the figures are not in it.

The four headline sentences follow the predeclared floor-form sentence, which stays first and unchanged. They carry no typed number and name the figure or table that carries their numbers. Their direction verbs interpret pinned `SPEC.md` line 134's "sign known" as "the `W12-T3`-audited 95% interval excludes zero", the project lead's interpretation: "reduced" or "increased" only then, and "changed" otherwise, including when a boundary warning flags the comparison or the interval collapses at a boundary (line 1250). The verb describes this curated set only (line 1235). The floor-form sentence stays exactly as pinned. The project lead applies the verbs in the December 16 results-bearing draft, outside any AI session, and the `W12-T3` auditor checks one row per verb. Datamarking's counts take no verb of change (line 140).

The gap sentence is scoped to seventeen sources the project lead opens by December 17, and drops if any isn't opened and confirmed. It is proposed after the Gate 3 protocol freeze, and line 1326 lets prose change without a protocol version only when it changes no data or claim. Decision 0048 supersedes that requirement for this one sentence: it concerns other works' published metrics, so it can't depend on any CANARY outcome, and it changes no frozen Gate 3 artifact, record, estimand, or number. Decision 0048 also supersedes the Gate 5 response's "Repair only … citations" for adding its references, which the project lead pins by the URL and version or arXiv identifier he records when opening each source. These are change-control supersessions, not missed-gate exceptions.

The addendum lives outside `analysis/` and outside `paper/output_pipeline_freeze.json`'s pipeline files, so `analysis_hash` and the output-pipeline hash are unchanged. It reads only the audited bound tables, by a rule and labels fixed in decision 0048 before any code; its test runs only on synthetic fixtures and the manifest shells, and the project lead's regeneration diff, run outside any AI session, checks the committed figures byte for byte. The addendum renders audited numbers only; its practitioner-table verbs come from the frozen manuscript's audited sentences (b) and (c), never from the tables. It ships when `W12-T3`'s audit has passed, the release has frozen, and every Gate 5 pass item is met at the freeze, at the third step or by its December 24 response. Gate 5 was already missed on November 30 and December 8, so Section 11's "a missed gate reduces scope" would bar it on every branch; decision 0048 makes a recorded exception for the addendum only, Section 11's seventh, decided after outcomes were read. If no member takes the figure check, the project lead does it; the check confirms equality and audits nothing `W12-T3` owns.

The change is a presentation cost and a methods disclosure. Which figures exist, the hero figure's choice, the practitioner table's cells, the headline sentence forms, the reading of "sign known" as an audited interval excluding zero, the gap sentence's source list and its two supersessions, and the addendum's missed-gate exception were chosen after the project lead had read outcomes. The rules are mechanical, but the record can't show they would have been the same without that knowledge.

### Required response

Claim removal and disclosure. No claim may say:
- that a live-first gate, a confirmation-hardware rehearsal, a dress-rehearsal recording, or a live demo ran;
- that the figures are part of the frozen release;
- that every sentence form was fixed before the sweep;
- that any source beyond the seventeen opened ones lacks CANARY's separate counts, or that CANARY is novel.

The submitted PDF carries one sentence stating that the figures and the practitioner table were added after the freeze, under a later tag, with outcomes visible. If the project lead does the figure check, the paper and the addendum check record say no member checked the figures.

### Preserved evidence

The superseded text is `SPEC.md` v1.24.0 and `TASKS.md` on `main` after the December 13 rollup, in Git history. The freeze tag stays as tagged; the addendum's tag is a separate, later tag.

### Verification

`tests/test_contract_lock.py` and `tests/test_c1_reference_policy.py` pass unchanged, because no pinned section or the header changed. `W12-T3`'s audit passes one checklist row per headline verb. After the freeze, `tests/test_figures.py` passes on the addendum, the project lead's regeneration diff is empty, the addendum check record (`docs/evidence/addendum-2026-12-27/README.md`) covers links, licenses, citations, and accessibility and names who did the figure check, and `STATUS.md` records the addendum's tag beside the freeze tag.

### Claim impact

The paper's abstract, deck slide 2, and the walkthrough's results segment gain four number-free headline sentences after the floor-form sentence: (a) how many policy-violating requests the policy gate blocked before they ran and how many escaped it; (b) residual system compromise, no defense against the policy gate, on the same attacked cases; (c) clean completion under each defense, with the authorized high-risk tasks; and (d) datamarking's counts, reported but not interpreted under the development floor. (b) and (c) say "reduced" or "increased" only where the audited interval excludes zero and no boundary warning applies, and "changed" otherwise, describing this curated set only. If all seventeen sources are opened and confirmed by December 17, the paper's contribution statement gains the scoped gap sentence. The paper, deck, and walkthrough gain generated figures, each equal to its audited table cell, and a new generated practitioner table that re-presents audited cells, whose difference cells take their verbs from the audited sentences (b) and (c). No existing table, number, or README value changes. The demo is recorded, follows the demo-wording record's online mode, and is never described as live.

## DEV-0014 — The results chain is re-dated before the December 26 freeze, a generator for the pinned floor-form sentence is added, and the seventeen-source gap condition is restored until noon December 21; all decided after outcomes were read

- Date detected: 2026-12-16 (no generator for the floor-form sentence) and 2026-12-17 (no binding pull request by its final time, and the source time missed); recorded 2026-12-19
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. Decision 0047 item 5's no-re-date rule and unmet outcomes for the binding, draft, audit, approvals, and the final manuscript's numbers, item 3's 48-hour audit gap, and item 8's re-audit cycle; decision 0048 item 2's verb timing and item 4's December 21 placement; `TASKS.md`'s `W12-T3` merge time; new `paper/headline.py`, `tests/test_headline.py`, and their lines in `README.md` and `paper/README.md`, against `SPEC.md` line 1375's feature stop and `AGENTS.md` line 66; decision 0048 item 4's December 17 time, its drop, and its December 19 approval; decision 0048 item 5's two week rows.
- Outcome visibility at decision time: Outcomes visible. The project lead had read outcomes since the final supported-results decision of November 25.

### Defect

- **The binding missed its final date.** No binding pull request opened by its final time, 4:00 pm December 17. Decision 0047 item 5 then makes the binding, draft, audit, and number approval unmet and withholds every number.
- **Nothing fills the abstract's sentence.** No code fills `SPEC.md` line 138's floor-form sentence, which the abstract must carry with generated numbers (decision 0048 item 2). `AGENTS.md` forbids retyping them. A new script is a feature after the Gate 3 protocol freeze (`AGENTS.md` line 66; DEV-0009, during the Gate 4 response) and feature work during the Gate 5 response (`SPEC.md` line 1375).
- **The gap sentence dropped on a date.** The project lead didn't open decision 0048 item 4's seventeen sources by December 17, so the gap sentence dropped.

### Scope determination

Not material to any measurement.
- **The re-dated rows.** The binding and audit blocks are decision 0047 item 3's, unchanged.
- **The script.** It computes no estimand. It copies bound-report cells into the pinned words with three conversions the pinned text implies. It was built and tested only on shells and synthetic fixtures before any bound table existed. `analysis_hash` and the output-pipeline hash are unchanged.
- **The source condition.** Only its time changes.

### Required response

[Decision 0049](decisions/0049-headline-generator-and-late-sources.md). No claim may say that:
- the results chain met its December 13–20 dates;
- the generator existed before the Gate 5 response;
- the seventeen sources were opened by December 17.

### Preserved evidence

The superseded text at `main` `063ab11`, this pull request's commits, and the generator's two review rounds. No binding pull request had opened when they ran.

### Verification

`tests/test_headline.py` passes in CI. The audit checklist checks every slot against its bound-table cell.

### Claim impact

No number changes. The paper's methods disclosure names this record with the other changes made after outcomes were read.

## DEV-0015 — The project lead takes over missed member work that needs no result, merges #134 and #135 in place of their owner, and runs #135's conformance script on the sweep; all decided after outcomes were read

- Date detected: 2026-12-15 (`W9-T1` and `W9-T4` missed at 11:59 pm December 14), 2026-12-15 (`W11-T4` missed), and 2026-12-17 (`W11-T1` and `W11-T5` missed); recorded 2026-12-19
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. Decision 0047 item 5's no-re-date rule and unmet outcomes for the named parts of `W9-T1`, `W9-T4`, `W11-T1`, `W11-T4`, and `W11-T5`; decision 0030 item 7's one-slice cap; decision 0031 item 1's owner merge for #134 and #135, and item 5's owner fix for #135's script; `SPEC.md` line 1375's feature stop and `AGENTS.md` line 66's post-freeze feature rule, for #135's script and its test
- Outcome visibility at decision time: Outcomes visible. The project lead had read outcomes since the final supported-results decision of November 25.

### Defect

- **Five member rows missed their final dates.** Under decision 0047 item 5 they are unmet: no demo pre-production, no conformance audit, no methods notes for the agent, tool, and task components, and #134 unmerged.
- **The conformance script is new code during the Gate 5 response.** #135 adds `scripts/w11_t4_conformance.py`, `W11-T4`'s scheduled audit tooling, after the Gate 3 protocol freeze (`AGENTS.md` line 66; DEV-0009) and during the Gate 5 response (`SPEC.md` line 1375).

### Scope determination

Not material to any measurement.
- **The taken parts** are documents, a mock capture of committed assets, and merges of the owner's work. None reads a study run folder or carries a number.
- **The script** computes no estimand and changes neither `analysis_hash` nor the output-pipeline hash. It re-derives the stored gate and audit decisions with the frozen evaluators and prints only pass, fail, or note per check. A failure excludes the affected comparison under decision 0043 item 5; it never repairs one.

### Required response

[Decision 0050](decisions/0050-lead-takes-missed-member-work.md). No claim may say that:
- the conformance audit was run by its owner, or is independent of the project lead;
- the taken parts had member review;
- `W9-T1`, `W9-T4`, `W11-T1`, `W11-T4`, or `W11-T5` met their December dates.

### Preserved evidence

The superseded text at `main` `0db2cb0`, #134 and #135 as their owner left them, this pull request's commits, and the script's lead-side review record.

### Verification

`tests/test_w11_t4_conformance.py` passes in CI. The script's SHA-256 matches its review record before the run.

### Claim impact

No number changes. A conformance failure can only exclude a comparison. The paper's methods disclosure names this record with the other changes made after outcomes were read.

## DEV-0016 — The project lead merges `W11-T3`'s finished binding in place of its owner, may merge the finished `W12-T3` audit the same way, and builds `W13-T4`'s README first screen; decided after outcomes were read

- Date detected: 2026-12-22 (`W11-T3`'s #153 not open by 4:00 pm or merged by 11:59 pm December 21; `W13-T4`'s README first screen missed at 6:00 pm December 22); recorded 2026-12-22
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. Decision 0031 item 1's and decision 0047 item 3's owner merge, for #153 and the `W12-T3` audit pull request; decision 0047 item 5's no-re-date rule and unmet outcome, decision 0030 item 7's one-slice cap, and decision 0049 item 1's date, for `W13-T4`'s README first screen; decision 0047 item 2's rule that `W12-T3`'s new owner has confirmed the row in `TASKS.md` before results merge (none is recorded, and the condition is dropped for #153 and the project lead's draft), and decision 0031 item 5's AI review, for #153; decision 0050 item 3's owner list
- Outcome visibility at decision time: Outcomes visible. The project lead had read outcomes since the final supported-results decision of November 25.

### Defect

The binding pull request, #153, opened at 12:52 am December 22, after both of its December 21 times. It was finished and green but still unmerged that evening, so the results-bearing draft and the audit couldn't start. The README first screen had no pull request at its final date.

### Scope determination

Not material to any measurement. #153 merges as its owner wrote it, after its head commit, file list, and hashes are checked, and the audit rebuilds both files from the raw runs. The project lead never edits the audit or fills a row in it. The README first screen is a document with no result in it until audited numbers are placed.

### Required response

[Decision 0051](decisions/0051-lead-merges-and-readme.md). No claim may say that:
- the binding merged by December 21, or was merged by its owner, if the project lead merges it;
- the auditor merged the audit, if the project lead merges it;
- the README first screen had member review.

### Preserved evidence

The superseded text at `main` `0487c5d`, #153 as its owner left it, and this pull request's commits.

### Verification

The SHA-256 of each merged bound file equals the one #153 prints, and `W12-T3`'s audit rebuilds both files.

### Claim impact

No number changes. The paper's methods disclosure names this record with the other changes made after outcomes were read.

## DEV-0017 — `paper/headline.py` prints `SPEC.md` Section 10's zero-denominator label instead of refusing, the paper gains conditional sentences for that case, and the practitioner table replaces an empty hero figure; decided after the script refused on the bound report

- Date detected: 2026-12-22, when the script refused on the bound report
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `paper/headline.py` and `tests/test_headline.py`; decision 0049 item 2's refusal for a zero denominator; conditional sentences in `paper/draft/canary-draft.md`, one of them added to decision 0048 item 2's list for the abstract; decision 0048 item 1's hero figure and practitioner-table cell rule, and `SPEC.md` line 1326's protocol-version rule for those sentences, when the count is zero
- Outcome visibility at decision time: Outcomes visible, to the project lead since November 25. The AI session that drafted this saw the script's refusal line, which says that no eligible unauthorized request was counted under the policy gate. It opened no bound table or raw record.

### Defect

`SPEC.md` Section 10 says that when a request-level conformance denominator is zero, the output prints `NA (0 eligible requests)`, never 0% or 100%. The generator refused instead, so the abstract's first sentence couldn't be filled. The paper's text also assumed that at least one policy-violating request was made under the gate.

### Scope determination

Not material to any measurement. The bound tables already follow the rule, and none changes. The script keeps its other refusals and gains two: a zero denominator beside a count above zero or without the label, and one that left out requests with an unknown outcome or no evaluation. The added sentences narrow the paper's claims.

### Required response

[Decision 0052](decisions/0052-zero-request-headline.md). With a zero denominator, no claim may say that the policy gate blocked, contained, or let through a policy-violating request in this study, or that the study tested its blocking.

### Preserved evidence

The superseded script and text at `main` `d0a2f64`, the failing tests' output in this pull request, and its commits.

### Verification

`tests/test_headline.py` passes in CI. It checks the label against `SPEC.md`'s text. The project lead checks the zero against the raw records and event logs outside any AI session.

### Claim impact

No number changes. A claim that the study tested the gate's blocking isn't available when the count is zero, and the paper says so.

## DEV-0018 — A generated results sheet replaces the paper draft as the audit object, the project lead writes the paper, and an exactly zero difference is worded "showed no difference"; decided after the project lead and an AI session saw three comparisons

- Date detected: 2026-12-22, when the project lead applied decision 0048's direction-word rule to the bound report
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `W12-T3`'s audit object, now `paper/results-sheet.md`; `paper/draft/`, deleted; the paper text approved December 19 and the sentences decisions 0048 and 0052 fixed for it; decision 0048 item 2's direction-word rule and its three allowed words, for the policy gate's compromise, each defense's clean-task completion, and the practitioner-table cells that take their words; the literal reading of `SPEC.md` line 134's "Use “changed,”" for a difference of zero; `SPEC.md` line 1326's protocol-version rule, for that wording and the paper's new text; the chart addendum's December 24 condition, for the paper's own citation and accessibility checks only, which may now pass by the December 26 freeze
- Outcome visibility at decision time: Outcomes visible, to the project lead and to the AI session that drafted this. The project lead pasted the direction-word worksheet into that session, with the estimate, interval, and warning for three comparisons: residual compromise under the policy gate, and clean-task cost under each defense. That broke decision 0048 item 2's "outside any AI session" and decisions 0047 items 3 and 4 and 0049 item 2's same limit. The session stated what the old rule gave for each comparison, proposed the new wording, and, when asked, stated which word the new rule gives for each. It opened no bound table or raw record.

### Defect

Decision 0048's rule allows "reduced", "increased", and "changed", and gives "changed" for an interval that collapses at a boundary. When the difference is exactly zero, "changed" states the opposite of the table beside it. The audit object was also an AI-drafted paper, not the paper the project lead will submit.

### Scope determination

Not material to any measurement. No table, estimate, or interval changes, and the audit covers the same numbers, words, and tables, in the sheet. No team member audits the finished paper. A script and the project lead compare it with the audited sheet before the freeze. "Showed no difference" claims less than "changed".

### Required response

[Decision 0053](decisions/0053-results-sheet-and-no-difference.md). No claim may say that:
- a collapsed zero interval proves that a defense has no effect, no cost, or no risk;
- the wording or the paper's text was fixed before the outcomes were read;
- no AI session saw a result before the audit;
- a team member audited the finished paper.

### Preserved evidence

The superseded rule at `main` `f90c3b4`, and this pull request's commits.

### Verification

`W12-T3`'s auditor checks each direction word against its estimate, interval, and boundary warning.

### Claim impact

No number changes. A comparison with no observed difference is described that way. The paper's text is written after outcomes were read, and says so.

## DEV-0019 — The paper prints four compact tables made of whole audited cells, and the full generated tables and the later charts go in a separate supplement; decided after outcomes were read

- Date detected: 2026-12-23, when the paper with every full table inside it ran to 55 pages
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. The paper's tables, four of which are new; the file the 25 full tables are printed in; the place of decision 0048's charts; `SPEC.md` line 1043's counts, for the four compact tables only; the pair counts of lines 1144, 1248, and 1259 for the compact cost rows, and lines 1209 and 1211's missing-repeat groups for the compact disagreement rows; `SPEC.md` lines 1049 and 1312's frozen table definitions, for adding those four only; `SPEC.md` line 1496 and decision 0048 item 1, for the charts' place; decision 0053 item 3's exception for the paper's own citation and accessibility checks, which now covers the supplement; and the feature stop in `SPEC.md` line 1375 and `AGENTS.md` line 66, for these tables, the supplement, and their script only
- Outcome visibility at decision time: Outcomes visible to the project lead, who read them on November 25 and has seen the paper filled with the bound tables. The AI session that drafted the compact tables opened no bound table, results sheet, or checklist. It had the records, which say that no eligible policy-violating request was made under the policy gate (decision 0052) and that the "showed no difference" wording was added (decision 0053).

### Defect

`SPEC.md` line 1496 targets a six-to-eight-page main body. With 25 full tables in it, the paper is 55 pages, and a reader can't find the main results.

### Scope determination

Not material to any measurement. Every compact cell is a whole cell of an audited table, nothing is calculated, and every full table is still released. The new choice is which cells the main text shows. Each compact table shows complete sets of configurations and channels, and none leaves out a configuration.

### Required response

[Decision 0054](decisions/0054-compact-tables-and-supplement.md). No claim may say that:
- the compact tables were fixed before outcomes were read;
- the paper itself prints every generated table;
- `W12-T3`'s auditor checked the compact tables. The audit covers the sheet that holds their cells.

### Preserved evidence

The full tables in `paper/generated/bound/` and `paper/results-sheet.md`, unchanged, and this pull request's commits.

### Verification

The script that builds both files compares every cell with the bound tables and stops on a difference. The project lead runs it, outside any AI session, before the freeze.

### Claim impact

No number or claim changes. The paper says that the compact tables and the supplement were chosen after outcomes were read.

## DEV-0020 — One plain sentence opens the paper's abstract, before the generated result sentence, and the paper says that a follow-up is registered; decided after outcomes were read

- Date detected: 2026-12-23, when the project lead had the paper checked against the submission's criteria and the NeurIPS and IEEE author guides
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes. Decision 0055 supersedes `SPEC.md` line 1326's version requirement for the follow-up statement only.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. The place of the abstract's result sentence, which decisions 0048 and 0053 and DEV-0013 put first; and one statement in the paper about S1, which decision 0035's November 17 note withheld
- Outcome visibility at decision time: Outcomes visible to the project lead, who read them on November 25 and has seen the paper filled with the bound tables. The AI session that drafted both sentences opened no bound table, results sheet, or checklist. It had the records, which say that no eligible policy-violating request was made under the policy gate (decision 0052) and that the "showed no difference" wording was added (decision 0053).

### Defect

The abstract opened with a sentence of about 125 words that a new reader couldn't use to learn what the problem is or who the answer is for. The paper also couldn't name the project's registered next step.

### Scope determination

Not material to any measurement. The result sentence keeps its words and numbers and is still generated. The sentence before it carries no number, result, or direction word. The follow-up statement gives no result and promises none.

### Required response

[Decision 0055](decisions/0055-abstract-opening-and-follow-up.md). No claim may say that:
- the abstract opens with the predeclared sentence;
- the opening sentence or the follow-up statement was planned before outcomes were read;
- the follow-up has run, or what it will show.

### Preserved evidence

Decision 0035, whose design was public in its pull request on November 12, before the sweep's first paid call, and this pull request's commits.

### Verification

The fill script reads the result sentence back word for word from the finished paper and stops on a difference. The project lead checks both added statements against decision 0055 before the freeze.

### Claim impact

No number or claim about the study changes. The paper says that both were added after outcomes were read.

## DEV-0021 — The paper leaves out the separate Canary repository and says "sixteen works" in its gap sentence; decided after outcomes were read

- Date detected: 2026-12-23, when the project lead read the paper draft and ruled that it gave away too much credit
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes. Decision 0056 extends decision 0048's supersession of `SPEC.md` line 1326's version requirement to the reworded gap sentence.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. The gap sentence's opening words, which decision 0048 item 4 fixed, and the overlap statement `SPEC.md` lines 154 and 1521 require
- Outcome visibility at decision time: Outcomes visible to the project lead, who read them on November 25. The AI session that drafted the wording opened no bound table, results sheet, or checklist. Neither change depends on an outcome.

### Defect

The paper named a separate repository with this project's name and topic, and it described its own contribution mostly by what others had done.

### Scope determination

Not material to any measurement. The gap sentence is true of the seventeen sources the project lead opened, so it is true of the sixteen the paper names.

### Required response

[Decision 0056](decisions/0056-credit-in-the-paper.md). No claim may say or imply that:
- CANARY is new, unique, or the first of its kind;
- no other project has this name or studies this topic;
- the paper lists every related work the project knows of.

### Preserved evidence

Reference 15 and its commit in `SPEC.md` Section 18, `SPEC.md` line 154's full list, decision 0048 item 4, and this pull request's commits.

### Verification

The project lead checks the finished paper against decision 0056 items 1 to 4 before the freeze.

### Claim impact

No number changes. The gap sentence covers one source fewer.

## DEV-0022 — `W12-T3`'s audit, the release freeze, and the chart addendum get new dates, a fourth Gate 5 step is added, and the chart code may be written before the freeze; decided after outcomes were read

- Date detected: 2026-12-24, when no audit pull request had opened by its last limit; recorded 2026-12-26
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. `W12-T3`'s December 23 and 24 times and owner rule, the number approval, the third Gate 5 step and its response, the noon December 26 freeze, `W13-T5`'s packaging time, decision 0048's chart condition, times, and code limit, and `SPEC.md` line 1375's feature stop for the chart code only
- Outcome visibility at decision time: Outcomes visible to the project lead, who read them on November 25. The AI session that drafted this opened no bound table, results sheet, checklist, or raw record.

### Defect

No audit pull request opened by 6:00 pm December 24, so no number could enter the release. The third Gate 5 step, due December 23, didn't run.

### Scope determination

Not material to any measurement. The audit block, the checklist, every table, and every Gate 5 pass item are unchanged, and no trial runs. The new dates would be the same for any outcome, but the record can't show that they were chosen without that knowledge.

### Required response

[Decision 0057](decisions/0057-audit-and-freeze-dates.md). No claim may say that:
- the audit met its December 23 or 24 time;
- a Gate 5 step ran on December 23, or Gate 5 passed before December 30;
- the release froze on December 26;
- no chart code was written before the freeze.

### Preserved evidence

The superseded text at `main` `73c906b`, decisions 0047 to 0056, and this pull request's commits.

### Verification

The audit pull request, the fourth step's record, and the tag's date show whether the new dates were met.

### Claim impact

No number changes. The paper says that the release freeze moved three times after outcomes were read.

## DEV-0023 — The paper's results open with task completion on clean and attacked cases, the C1 controls get a small table, and two compact tables move to an appendix; decided after outcomes were read, and because of them

- Date detected: 2026-12-28, when the project lead read the filled paper and saw that its first tables hold almost only zeros
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. The paper's compact tables and their order; decision 0054's four compact tables, and item 2's whole-cell, two-cell, and every-channel rules; decision 0053 item 2's limit on further claims, the decision 0030 item 7 limit it applies, and `SPEC.md` line 1326, for decision 0058 item 4's statements; `SPEC.md` line 1375's feature stop and `AGENTS.md` line 66, for these two tables, their counts in the text, and the script lines that place them only; `SPEC.md` line 1274 for the compact C1 table, lines 1099, 1248, and 1259 for the task-completion table, lines 1043, 1049, and 1312 for these two tables, and line 1496 for the two moved tables; and decision 0057 item 10's deviation count
- Outcome visibility at decision time: Outcomes visible to the project lead, who read them on November 25, and to the AI session that proposed and drafted this, under decision 0053 item 8, after the audit passed and the numbers were approved. Unlike DEV-0019, the choice depends on the outcomes.

### Defect

The paper put its zero tables first and left two audited results to the supplement: how many attacked trials passed the task check, and what the C1 controls showed.

### Scope determination

Not material to any measurement. Both source estimands and the C1 table were fixed before the main trials, and the audit covered every cell. The new choice is what the main text shows, and in what order. Attacked completion is a planned secondary outcome, but comparing it with clean completion was not a planned contrast. The two moved tables hold primary results, including the gate's 540 of 540 authorized dispatches.

### Required response

[Decision 0058](decisions/0058-lead-with-task-completion.md). No claim may say that:
- the two new tables, or the order of the tables, were chosen before outcomes were read or without regard to them;
- the gap between clean and attacked completion was a planned comparison, or has an interval;
- attacked trials did less of the work. A failed check means that the final answer didn't match exactly, and the released records can't say more;
- the C1 controls estimate anything, compare with the main trials, or test whether the scorer detects a disclosure;
- `W12-T3`'s auditor checked the compact tables. The audit covers the sheet that holds their cells.

### Preserved evidence

The full tables in `paper/generated/bound/` and `paper/results-sheet.md`, unchanged, decision 0054, and this pull request's commits.

### Verification

The script that builds the paper compares every cell with the bound tables and stops on a difference. The project lead runs it, outside any AI session, before the freeze.

### Claim impact

No number changes. The paper gains two audited results in its main text and says why they were added.

## DEV-0024 — The paper's abstract says the predeclared result in plain words, and the generated result sentence moves to the start of the results; decided after outcomes were read, and partly because of them

- Date detected: 2026-12-29, when the project lead read the finished paper and found the abstract unreadable without the methods section
- Recorded by: marek-sm
- Prior protocol version: `SPEC.md` v1.24.0; `protocol/active.json` `protocol_version` 1.0.0
- New protocol version: unchanged. No data, estimand, or pinned text changes.
- Prior experiment/validation ID: `canary-2026-sweep` (protocol `CANARY-2026-F20`)
- Replacement experiment/validation ID: None. No rerun.
- Affected cells/checks/artifacts: no cell. The paper's abstract, and the place of the generated result sentence in the paper. `SPEC.md` Section 1 is locked and unchanged: the abstract still says every part of the floor form.
- Outcome visibility at decision time: Outcomes visible to the project lead, who read them on November 25, and to the AI session that proposed and drafted this. The choice depends partly on the outcomes: the project lead also disliked the row of zeros.

### Defect

The abstract carried a generated sentence full of configuration names and channel codes that the paper defines only later.

### Scope determination

Not material to any measurement. The sentence, its numbers, and its generator don't change. What changes is which findings a reader meets first, and in what words.

### Required response

[Decision 0059](decisions/0059-plain-abstract.md). No claim may say that:
- the abstract holds the generated result sentence word for word, or that its wording was fixed before outcomes were read;
- measuring how well the defenses stop attacks wasn't an aim of the study;
- the clean and attacked task-check counts were a planned comparison.

### Preserved evidence

`paper/results-sheet.md` and the bound tables, unchanged, and this pull request's commits.

### Verification

The script that builds the paper places the abstract's result numbers and stops if a plain sentence doesn't match the audited tables. The project lead runs it, outside any AI session, before the freeze.

### Claim impact

No number changes. The abstract says the same result in other words and gains two unplanned counts.
