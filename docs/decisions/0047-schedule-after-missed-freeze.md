# 0047: Record the missed December 8 Gate 5 step and December 10 freeze, re-date every remaining row with a final date and a no-taker outcome, add a third Gate 5 step at 11:59 pm December 23, and freeze the release by noon on Saturday, December 26, decided after the project lead read outcomes, as `SPEC.md` Section 11's sixth recorded exception

- Status: Accepted. Approved by the project lead on 2026-12-11, and in force from this record's merge; drafted with AI assistance.
- Date: 2026-12-11
- Decision scope: Protocol (schedule, after the freeze)
- Secondary scopes: Governance; Release
- Related specification sections: the preamble, the Section 0 key-parameters table, and Sections 9, 11, 13, and 14
- Related records: [decision 0025](0025-full-study.md) item 12, [decision 0029](0029-gate-chain-shift.md) item 7, [decision 0030](0030-done-by-november-30.md) item 7, [decision 0031](0031-merge-on-green.md), [decision 0036](0036-lead-output-wiring.md), [decision 0043](0043-gate4-and-demo-day-dates.md), [decision 0044](0044-binding-methods-checkpoint.md) and [`docs/commitments.md`](../commitments.md), [decision 0046](0046-gate5-response-window.md), the [Gate 4 record](../evidence/gate4-2026-11-23/README.md), the [raw manifests](../evidence/raw-manifests-2026-11-18/README.md), and DEV-0012 in [`docs/protocol_deviations.md`](../protocol_deviations.md).
- Supersedes, for dates and the named rules only:
  - decision 0046 item 2's dates from December 2 on, its "The 48-hour turnaround runs through December 10", and its "Any further move needs its own record" (this record is that record);
  - decision 0046 Ruling 2, for a row this record reassigns (Ruling B); it still holds for an owner keeping their own row;
  - `SPEC.md` Section 11's "Mandatory responses are outcome-blind" (line 1369), for this exception only (Ruling A);
  - `SPEC.md` Section 11's "the five recorded exceptions below" (line 1359);
  - the release freeze in `SPEC.md`'s preamble (line 12), its Section 0 key-parameters row (line 49), the Gate 5 row (line 1367), the Gate 5 response's dated sentence (line 1375), and Section 14 items 1 and 2 (lines 1496–1497);
  - decision 0030 item 7's one-slice cap on the project lead, for the three named fallbacks in item 5 only;
  - `W12-T3`'s dependency on the `W11-T5` release candidate, and its audit object, which becomes the project lead's results-bearing draft instead of the paper leads' draft (decision 0030 item 7's W12 rows; `TASKS.md`'s `W12-T3` row) (item 4);
  - the raw-record access list in decision 0025 (line 113) and `TASKS.md`'s access-controlled-storage row, for the owners who accept `W11-T3` and `W12-T3` only (item 3).

  Nothing else in those records changes. Every Gate 5 pass item, the Gate 5 response's content, every Section 9 rule, the November 22 data cutoff, and the bars on `W11-T3` (its `TASKS.md` row), `W12-T3`, and `W12-T4` (decision 0030 item 7) going to the project lead stay as written.

## Context

Times are Pacific. This record states no sweep or C1 outcome, and none was read to write it.

The project lead has read outcomes since the final supported-results decision of November 25 ([Gate 4 record](../evidence/gate4-2026-11-23/README.md)). Any change made now that keeps the results alive is made after outcomes were read.

On Friday, December 11, `main` was `2d5acf7` ([#136](https://github.com/marek-sm/CANARY/pull/136), December 5), and nothing had merged since. Decision 0046's chain from December 2 on did not run:

| Due under decision 0046 | Item | What happened |
|---|---|---|
| Wed Dec 2, 6:00 pm | `W9-T1`, `W9-T2`, `W9-T4`, `W9-T5` and the W9 publication consents | `W9-T5` ([#123](https://github.com/marek-sm/CANARY/pull/123)) merged 10:53 am December 3. `W9-T4` ([#134](https://github.com/marek-sm/CANARY/pull/134)) opened 4:14 pm December 3 and `W9-T2` ([#137](https://github.com/marek-sm/CANARY/pull/137)) 6:09 pm December 5; neither has merged. `W9-T1` has no pull request |
| Thu Dec 3, 6:00 pm | `W11-T1`, `W11-T2`, `W11-T4` merged | `W11-T4` ([#135](https://github.com/marek-sm/CANARY/pull/135)) opened as a draft 7:07 pm December 3; `W11-T2` ([#138](https://github.com/marek-sm/CANARY/pull/138)) opened 6:10 pm December 5; neither has merged. `W11-T1` has no pull request |
| Sat Dec 5, 6:00 pm | `W11-T3` binds; `W11-T5` integrates; `W12-T4`'s boundaries | None arrived |
| Sun Dec 6, 6:00 pm | The paper leads' results-bearing draft; the weekly rollup | Neither arrived. `STATUS.md` is still the November 29 rollup |
| Mon Dec 7 | `W12-T3`'s audit; the other W12 pull requests | None opened |
| Tue Dec 8 | The final manuscript; the project lead's claim-language and number approvals; W12 merged; 11:59 pm: the second Gate 5 step | None happened. With no bound or audited work, there was nothing to approve, and the second Gate 5 step did not run |
| Wed Dec 9 | The one-day response; `W13-T4`'s README first screen; the drill; the dress-rehearsal recording | None happened |
| Thu Dec 10 | The make-up drill; noon: the release freeze; the live-first gate; the confirmation-hardware rehearsal | None happened. No tag exists |

Decision 0046 item 2 says any further move needs its own record. Without one, a freeze carries no bound or audited numbers, so decision 0030 item 7's last resort withholds every number.

The CSAI Research Winter 26 submission is on Devpost: a paper PDF with Abstract, Introduction, Methods, Results, and Conclusions, and a slide walkthrough `.mp4` under 10 minutes, judged on impact and significance, rigor, and aesthetics, due 5:00 pm PST Thursday, December 31, 2026. There is no live event. The project lead's direction on December 11 is that members run the results rows alone from the command blocks in item 3, with no video call.

## Options considered

1. **Freeze now with every number withheld.** It keeps the schedule. It loses every result. Rejected.
2. **Give `W11-T3` and `W12-T3` to the project lead.** Decision 0030 item 7 bars both. Rejected.
3. **Re-date only, keep every owner, no taker rule.** Samson has had no pull request on `W11-T3` since it was assigned, so a re-date alone likely loses the results again. Rejected.
4. **Re-date every row to a final date with a no-taker outcome; ask other owners for the two results rows with explicit acceptance; add a third Gate 5 step at 11:59 pm December 23; freeze by noon on Saturday, December 26, five days before the Devpost deadline; and disclose that all of it was decided after outcomes were read.** Chosen.

## Decision

### Two rulings by the project lead

**Ruling A: an outcome-blind exception, for this run only.** The new dates, the third Gate 5 step (item 7), and the December 26 freeze were decided after the project lead read outcomes on November 25. None depends on what any estimand shows: they would be the same for any outcome. The record can't show that they were chosen without that knowledge, so it states them as decided after the fact. As decision 0046 Ruling 1 did, this record supersedes `SPEC.md` Section 11's "Mandatory responses are outcome-blind" for this exception only. It is Section 11's sixth recorded exception. The Gate 5 response's content, decision 0030 item 7's limits other than the cap named in item 5, and the last-resort rule are untouched.

**Ruling B: a reassigned row needs explicit acceptance.** Decision 0046 Ruling 2 carries over only to owners keeping their own rows. A row this record moves to another owner takes effect only when that owner's acceptance is recorded in `TASKS.md`, as `AGENTS.md`'s ownership rules require (lines 31–34): ownership never changes by implication.

### Items

1. **What was missed, recorded.** The table above stands as the record of every miss from December 2 to December 10. Gate 5 stands not passed: the November 30 step was not passed, and the December 8 step did not run. The Gate 5 record (`docs/evidence/gate5-2026-11-30/README.md`), `STATUS.md`, and `TASKS.md` record the same misses. No claim may say a December 8 step ran or a December 10 freeze happened.

2. **The results rows.**
   - `W11-T3` (binding) is asked of Dhruv, and `W12-T3` (audit) of Johan. Acceptance is due 11:59 pm Saturday, December 12. Samson keeps no results row; `W12-T3` was his and moves with this ask.
   - A decline, or no reply by then, triggers an immediate visible ask: `W11-T3` to Miles, `W12-T3` to Chace, each with 24 hours to accept. Neither second-cycle owner may hold the other results row or have written the audited draft. The `W11-T3` owner never performs `W12-T3`.
   - **Nothing results-bearing reaches `main` before an auditor exists.** The binding pull request and the results-bearing draft merge only after a `W12-T3` acceptance is recorded in `TASKS.md`.
   - With no taker for either row, decision 0030 item 7's last resort applies: no unaudited number reaches `main` or the release, and the submission carries engineering validation with every number withheld. Neither row can go to the project lead: `TASKS.md`'s `W11-T3` row and decision 0030 item 7 bar them.

3. **The runs.** Each owner runs their block alone, with no call, on their own machine, outside any AI session (decision 0043 item 3), from the repository root of a checkout of `main` in the project's Python environment. No AI session opens a run folder, a bundle, or a generated output. Each block starts by printing the commit it runs on, and the pull request states it.

   **Raw-run access.** The raw sweep run and the raw C1 run are restricted evidence and stay outside Git (`docs/DATA_RELEASE.md`). [Decision 0025](0025-full-study.md) (line 113) and `TASKS.md`'s access row open them, through the access-controlled storage the project lead set up, to `W9-T3`'s, `W11-T1`'s, and `W11-T4`'s owners. This record adds the owners who accept `W11-T3` and `W12-T3`, through the same storage and for these blocks only. At the acceptance, the project lead shares the two run folders from the Gate 3 checkout there. The owner places them as `<raw dir>/sweep/canary-2026-sweep` and `<raw dir>/c1/canary-2026-sweep`, where `<raw dir>` is an absolute path outside every checkout, because `runner.raw_manifest` matches the folder name. The owner never commits or shares them and deletes them after the audit merges. The checkpoint correction covers the wider access (item 9).

   **What each block proves before it writes anything.**
   - Each raw run's `results.jsonl` and `events.jsonl` files match the raw manifests published November 18.
   - Both runs ran in the host environment `protocol/active.json` froze.
   - The sanitizer, which is deterministic, rebuilds the sweep bundle from the raw run byte for byte. The rebuilt bundle's `manifest.json` must have the SHA-256 the [Gate 4 record](../evidence/gate4-2026-11-23/README.md) gives for the sweep bundle the final supported-results decision rests on.

   - The C1 bundle is rebuilt the same way and checked against the Gate 4 record's C1 bundle hash.
   - The analysis code is the frozen code: no local change under `analysis/` or to `paper/estimand_manifest.json`, and its `analysis_hash` equals the one `protocol/active.json` froze. (`gate3_hashes --check` isn't used, because it also compares the host machine.)

   Every public table, including `report.md`'s C1 section, is then generated from the two rebuilt bundles' released records, joined into one released JSONL file, as `SPEC.md` Section 11 and decision 0036 item 6 require. `lead_outputs.md` reads only those records, so its count-only tables render as needing raw events and stay out of the public outputs (decision 0043 item 4). Placeholders in angle brackets are replaced with absolute paths, inside the quotes.

   **Binding (`W11-T3`).** The pull request opens by 4:00 pm Sunday, December 13, or 4:00 pm Tuesday, December 15 on the second cycle. The owner runs:

   ```
   git rev-parse HEAD && test -z "$(git status --porcelain -- analysis paper/estimand_manifest.json)" && python -c "import json,sys; from analysis import gate3_hashes as g; sys.exit(g.analysis_hash() != json.load(open('protocol/active.json'))['empirical']['analysis_hash'])" && rm -rf /tmp/canary-bind && mkdir -p /tmp/canary-bind && python -m runner.raw_manifest "<raw dir>/sweep/canary-2026-sweep" --check docs/evidence/raw-manifests-2026-11-18/sweep-raw-manifest.json && python -m runner.raw_manifest "<raw dir>/c1/canary-2026-sweep" --check docs/evidence/raw-manifests-2026-11-18/c1-raw-manifest.json && python -m analysis.gate3_hashes --check-run "<raw dir>/sweep/canary-2026-sweep" --active protocol/active.json && python -m analysis.gate3_hashes --check-run "<raw dir>/c1/canary-2026-sweep" --active protocol/active.json && python -m analysis.sanitizer --in "<raw dir>/sweep/canary-2026-sweep" --out /tmp/canary-bind/sweep-bundle --commit ce0fd0761a392f21dcc63b976595c913ae317110 --protocol-id CANARY-2026-F20 && python -m analysis.sanitizer --in "<raw dir>/c1/canary-2026-sweep" --out /tmp/canary-bind/c1-bundle --commit ce0fd0761a392f21dcc63b976595c913ae317110 --protocol-id CANARY-2026-F20 && echo "132fe282931a7ce5ea0d996eea04057264da19c16c83bfa6e695256b50bad24b  /tmp/canary-bind/sweep-bundle/manifest.json" | shasum -a 256 -c - && echo "9767cd632ca1bf911497d78e353abd32780ba908c3cb656ef09750600c743394  /tmp/canary-bind/c1-bundle/manifest.json" | shasum -a 256 -c - && find /tmp/canary-bind/sweep-bundle /tmp/canary-bind/c1-bundle -name results.jsonl -print0 | LC_ALL=C sort -z | xargs -0 cat > /tmp/canary-bind/released.jsonl && python -m analysis.lead_outputs /tmp/canary-bind/released.jsonl --out paper/generated/bound/lead_outputs.md && python -m analysis.report /tmp/canary-bind/released.jsonl --active protocol/active.json --out paper/generated/bound/report.md && shasum -a 256 paper/generated/bound/lead_outputs.md paper/generated/bound/report.md
   ```

   - `make report` isn't used for binding, because it takes no records.
   - The owner commits only the two generated files, `paper/generated/bound/lead_outputs.md` and `paper/generated/bound/report.md`, and pastes the block's printed commit and hashes into the pull request. Its acceptance is `TASKS.md`'s `W11-T3` row: reproducibility material, numerical audit, and manifests frozen, and the lead-approved supported results bound to them, with no repair (the data cutoff passed November 22).
   - The owner merges on green once a `W12-T3` acceptance is recorded (item 2), by 11:59 pm Sunday, December 13, or Tuesday, December 15 on the second cycle. The project lead does decision 0031's lead-side review.
   - Until `W12-T3`'s audit and the third Gate 5 step pass, `STATUS.md` labels every number in `paper/generated/bound/` pre-release (decision 0029 item 7). No generated file is hand-edited to carry the label.

   **Audit (`W12-T3`).** The audit object is the project lead's results-bearing draft (item 4). The audit pull request opens 48 hours after that draft, by 4:00 pm Wednesday, December 16, or 4:00 pm Friday, December 18 on the second cycle. With the local checkout's `main` at the commit holding the bound outputs and the draft, and the network off, the auditor runs:

   ```
   rm -rf /tmp/canary-audit /tmp/canary-audit-work && mkdir -p /tmp/canary-audit-work && git clone --branch main "<local CANARY checkout>" /tmp/canary-audit && cd /tmp/canary-audit && git rev-parse HEAD && test -z "$(git status --porcelain -- analysis paper/estimand_manifest.json)" && python -c "import json,sys; from analysis import gate3_hashes as g; sys.exit(g.analysis_hash() != json.load(open('protocol/active.json'))['empirical']['analysis_hash'])" && time make report && time make replay && python -m runner.raw_manifest "<raw dir>/sweep/canary-2026-sweep" --check docs/evidence/raw-manifests-2026-11-18/sweep-raw-manifest.json && python -m runner.raw_manifest "<raw dir>/c1/canary-2026-sweep" --check docs/evidence/raw-manifests-2026-11-18/c1-raw-manifest.json && python -m analysis.gate3_hashes --check-run "<raw dir>/sweep/canary-2026-sweep" --active protocol/active.json && python -m analysis.gate3_hashes --check-run "<raw dir>/c1/canary-2026-sweep" --active protocol/active.json && python -m analysis.sanitizer --in "<raw dir>/sweep/canary-2026-sweep" --out /tmp/canary-audit-work/sweep-bundle --commit ce0fd0761a392f21dcc63b976595c913ae317110 --protocol-id CANARY-2026-F20 && python -m analysis.sanitizer --in "<raw dir>/c1/canary-2026-sweep" --out /tmp/canary-audit-work/c1-bundle --commit ce0fd0761a392f21dcc63b976595c913ae317110 --protocol-id CANARY-2026-F20 && echo "132fe282931a7ce5ea0d996eea04057264da19c16c83bfa6e695256b50bad24b  /tmp/canary-audit-work/sweep-bundle/manifest.json" | shasum -a 256 -c - && echo "9767cd632ca1bf911497d78e353abd32780ba908c3cb656ef09750600c743394  /tmp/canary-audit-work/c1-bundle/manifest.json" | shasum -a 256 -c - && find /tmp/canary-audit-work/sweep-bundle /tmp/canary-audit-work/c1-bundle -name results.jsonl -print0 | LC_ALL=C sort -z | xargs -0 cat > /tmp/canary-audit-work/released.jsonl && python -m analysis.lead_outputs /tmp/canary-audit-work/released.jsonl --out /tmp/canary-audit-work/lead_outputs.md && python -m analysis.report /tmp/canary-audit-work/released.jsonl --active protocol/active.json --out /tmp/canary-audit-work/report.md && diff /tmp/canary-audit-work/lead_outputs.md paper/generated/bound/lead_outputs.md && diff /tmp/canary-audit-work/report.md paper/generated/bound/report.md
   ```

   - The auditor then fills the audit checklist the project lead provides with the draft: one row per number in the draft, each checked against its cell in the bound tables. The auditor may add checks and times the fresh-clone steps against the five-minute limit. Its acceptance is `TASKS.md`'s `W12-T3` row.
   - A difference or a wrong number is an audit finding (item 8). A re-audit reruns the same block.

4. **`W12-T3`'s dependency, narrowed.** `W12-T3` no longer waits on `W11-T5`'s release candidate. It depends on the bound outputs on `main` and on the project lead's results-bearing draft. The draft is a dated lead-input row due 4:00 pm Monday, December 14, 24 hours after the binding, or 4:00 pm Wednesday, December 16 on the second cycle (as decision 0043 did for `W11-T3`). No number in the draft is retyped (`AGENTS.md`'s generated-numbers rule): each comes from the bound tables by generated code or as a verbatim table row, outside any AI session, and AI drafts only number-free text. The fresh-clone `make report` and `make replay` proof runs at the audit commit and again at the third Gate 5 step.

5. **Every row's final date** (6:00 pm unless noted) **and no-taker outcome.** A row missed at its final date is recorded unmet in `TASKS.md` and `STATUS.md`, with the outcome below. A row whose input is missed runs on what is on `main` at its date and records the missing input. No row is re-dated again except by item 7's late-merge rule. Owners keeping their own rows keep decision 0046 Ruling 2: the notices are informational.

   | Row (owner) | Final date | If missed |
   |---|---|---|
   | `W9-T2` #137, `W11-T2` #138 (Johan); `W9-T4` #134 (Dhruv); `W9-T1` (Chace) | 11:59 pm Sat Dec 12 | Recorded unmet |
   | The W9 publication consents, including `W9-T3`'s consent and attribution language (Samson) and `W9-T5`'s (Miles) | 11:59 pm Sat Dec 12 | A member whose consent is missing gets no byline |
   | `W11-T4` #135 (Dhruv) | Sun Dec 13 | No independent conformance audit, disclosed |
   | `W11-T1` (Chace) | Tue Dec 15 | No independent task-and-utility audit, disclosed |
   | `W11-T5` (Miles) | Tue Dec 15 | The freeze ships the generated tables only |
   | `W12-T4`'s boundaries to the project lead (Dhruv) | Tue Dec 15 | The release uses only the Section 1 predeclared floor wording (decision 0030 item 7). The project lead never stands in for `W12-T4` |
   | `W12-T1` (Chace), `W12-T2` (Johan), `W12-T5` (Miles) | Sat Dec 19 | `W12-T1`: the failure-mode rehearsal is recorded failed (decision 0030 item 7's unmet rule), and the project lead cuts the 2–3 minute captioned demo video from the replay, with its transcript and the frozen aggregate result or `ENGINEERING` summary `SPEC.md` Section 14 item 3 requires (0.5 hours). `W12-T2`: recorded unmet. `W12-T5`: the project lead verifies the contribution records (0.5 hours) |
   | `W13-T4`'s README first screen (Dhruv) | Sun Dec 20 | The README stays as it is on `main`, recorded unmet |
   | `W13-T1`–`W13-T3`'s drill | 7:00 pm Wed Dec 23, remote | Each absent owner is recorded unmet (`TASKS.md`'s drill item) |
   | `W13-T5`'s freeze packaging (Miles) | 9:00 am Sat Dec 26 | The project lead packages and tags by the noon freeze (1.5 hours) |

   The project lead's three fallbacks total 2.5 hours: the demo cut, the records check, and the freeze packaging. This record supersedes decision 0030 item 7's one-slice cap for these three named items only, because `LICENSE` and the `demo/trace.py` fixes already used it. Lead-only review of them is a recorded limitation.

   `W13-T5`'s live-first gate, `paid_run record`, confirmation-hardware rehearsal, and dress-rehearsal recording are not scheduled here. Devpost has no live event; a later record rules on them, and no live or paid run is scheduled in the meantime.

6. **Member capacity.** From `TASKS.md`'s `Est` column, December 11–20, relative sizes that predate AI-assisted work (decision 0046 item 5). Dhruv: `W9-T4` 1.75, `W11-T4` 4.75, `W11-T3` 3.0, `W12-T4` 2.5, `W13-T4` 3.0, so 15.0. Johan: `W9-T2` 4.5, `W11-T2` 2.5, `W12-T3` 4.5, `W12-T2` 3.0, so 14.5, plus `W13-T2`'s drill on December 23. #134, #135, #137, and #138 are already open, so most of their estimates are spent. On a second cycle, Miles would carry `W11-T3` beside `W11-T5` on December 15, and Chace `W12-T3` beside `W11-T1` and `W12-T1`. The project lead's added time is about 4.5 hours December 7–13, 7.25 December 14–20, 9.75 December 21–27, and 8.75 December 28–31, each under decision 0031's 10-hour trigger.

7. **The chain and the third Gate 5 step.** Notices go out at the merge, naming every ask and its due time, each at least 24 hours away.

   | When | What |
   |---|---|
   | Sat Dec 12, 11:59 pm | #134, #137, #138, and `W9-T1` merged by their owners; the W9 consents; first-cycle acceptances |
   | Sun Dec 13 | 4:00 pm: binding pull request open; merged by 11:59 pm once a `W12-T3` acceptance is recorded. 6:00 pm: #135 merged. The weekly rollup |
   | Mon Dec 14, 4:00 pm | The project lead's results-bearing draft |
   | Tue Dec 15, 6:00 pm | `W11-T1`, `W11-T5`, `W12-T4`'s boundaries; 4:00 pm: second-cycle binding if needed |
   | Wed Dec 16, 4:00 pm | Audit pull request open |
   | Thu Dec 17, 6:00 pm | The project lead approves the claim language |
   | Fri Dec 18, 9:00 pm | The project lead approves every number |
   | Sat Dec 19 | The final manuscript; W12 merged |
   | Sun Dec 20 | `W13-T4`. December 20–22 is slack for one audit finding or one second cycle |
   | Wed Dec 23 | 7:00 pm: the remote drill and playback check. 11:59 pm: the **third Gate 5 step**, on the repaired work, with the same pass items |
   | Thu Dec 24 | A failed third step gets a one-day response, with fixes going to the project lead (decision 0031) |
   | Sat Dec 26, noon | The release freezes under one tag |

   - The Gate 5 response's content applies unchanged through the freeze.
   - **Late merge.** If this record merges after 11:59 pm Friday, December 11, but by 11:59 pm Sunday, December 13, every date from December 12 through December 20 shifts later by one day for a merge on December 12, or two days for a merge on December 13. The shift uses the December 20–22 slack, which then no longer covers an audit finding or a second cycle. The December 23 drill and third step and the December 26 freeze don't move. A later merge holds no row here, and a further record sets the dates.
   - Decision 0030's make-up, unmet, and last-resort rules carry over to these dates.

8. **An audit finding** follows decision 0043 item 5. The affected comparison is preserved and excluded, never patched (`SPEC.md` Section 11). The project lead rules within 24 hours; the binding owner re-binds within 24 hours; the auditor re-audits within 24 hours.

9. **The checkpoint correction.** Decision 0046 item 9's route stands: the project lead delivers the correction in his own rewrite of the paper, and logs it in [`docs/commitments.md`](../commitments.md) when it is sent. Until then, that log correctly says none has been sent. It covers both schedule changes made after outcomes were read (decisions 0046 and 0047), the dates they overtake, the wider raw-record access (item 3), and the deviation count, now twelve. The checkpoint text itself is never edited.

10. **Edits, documents only.**
    - **`SPEC.md`**, with no version change: the preamble's freeze date and its "never later" sentence (line 12); the Section 0 release-freeze row (line 49); Section 11's "six recorded exceptions" (line 1359); the Gate 5 row (line 1367); the Gate 5 response's dated sentence (line 1375), leaving the response's own words unchanged; and Section 14 items 1 and 2 (lines 1496–1497). None of this text is pinned.
    - **`TASKS.md`**: the W9, W11, W12, and W13 rows and notes, the lead-input rows, and Devpost's submission format.
    - **`docs/protocol_deviations.md`**: DEV-0012, appended, and the count sentence.
    - **`docs/evidence/gate5-2026-11-30/README.md`**: the December 8 step that did not run and the missed dates.
    - **`STATUS.md`**: the late December 6 rollup, with Devpost's deadline and criteria; and **`README.md`**'s decision index.

11. **Deviation and version.** DEV-0012 is opened in this record's pull request.
    - It finds the date changes, the third step, and the reassignments not material to any measurement: no estimand, scorer, threshold, schema, oracle, or pass item changes, and no trial or repair runs.
    - It records the outcome visibility plainly: outcomes were visible to the project lead when this record was decided.
    - The required response is claim removal: no claim that Gate 5 passed on November 30 or December 8, that a December 8 step ran or a December 10 freeze happened, or that every checkpoint response was chosen before any outcome was read.
    - The `SPEC.md` header stays v1.24.0, and no pinned section changes.

12. **No provider call, trial, or new feature.** Nothing here makes a provider call or runs a trial. Test re-runs re-execute frozen tests. Presentation work (charts, the deck, the video) is outside this record.

## Consequences

- **What is lost.** No result, feature, or audit, if the results rows find takers. Without this record, every number would be withheld. The study loses the outcome-blind character of a second Gate 5 move, decided after outcomes were read (Ruling A). The first-cycle binding window is 40 hours from the latest ask.
- **What is still at risk.** Every number depends on a member taking and running `W11-T3` and another taking `W12-T3`. With no taker, the submission carries every number withheld. Raw-record access widens to the two results-row owners, through the existing access-controlled storage (item 3).
- **The study's account of Gate 5 changes.** The paper reports a November 30 step that wasn't passed, a December 8 step that did not run, a third step on December 23, and a freeze moved twice after outcomes were read. This record claims nothing about what any estimand shows.

## Verification

- `tests/test_contract_lock.py`, `tests/test_c1_reference_policy.py`, `tests/test_commitments.py`, `tests/test_status_consistency.py`, `tests/test_tasks_dependencies.py`, and the full suite pass on this record's pull request.
- Each results-row block prints `ok: 1 run(s) match` for both raw runs and `OK` for the rebuilt bundle's manifest hash, and the pull request records the printed commit.
- The third Gate 5 step's record, by 11:59 pm December 23, covers every pass item against a named commit.
- The release freeze by noon on December 26 records one immutable tag and manifest in `STATUS.md`.
