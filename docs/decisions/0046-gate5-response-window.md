# 0046: Keep the November 30 Gate 5 step and its response, lengthen the response window to December 8, add a second Gate 5 step that night, and freeze the release by noon on December 10, decided after the project lead read outcomes, as `SPEC.md` Section 11's fifth recorded exception

- Status: Accepted. Approved by the project lead on 2026-11-30, and in force from this record's merge; drafted with AI assistance.
- Date: 2026-11-30
- Decision scope: Protocol (schedule, after the freeze)
- Secondary scopes: Governance; Release
- Related specification sections: the preamble, the Section 0 key-parameters table, and Sections 9, 11, 13, and 14
- Related records: [decision 0021](0021-two-week-shift.md), [decision 0027](0027-acceptance-by-work.md), [decision 0028](0028-restore-strength.md) item 8, [decision 0029](0029-gate-chain-shift.md) item 7, [decision 0030](0030-done-by-november-30.md) item 7, [decision 0031](0031-merge-on-green.md), [decision 0041](0041-license-and-author-order.md) item 5, [decision 0043](0043-gate4-and-demo-day-dates.md), [decision 0044](0044-binding-methods-checkpoint.md) and [`docs/commitments.md`](../commitments.md), [decision 0045](0045-source-contact-identifiers.md), and DEV-0011 in [`docs/protocol_deviations.md`](../protocol_deviations.md).
- Supersedes, for dates and the named rules only:
  - decision 0043 item 6's dates from November 30 on: its November 30, December 1, and December 2 rows, and "The 48-hour turnaround runs through December 2" (now through December 10);
  - decision 0043 item 6's one-day Gate 5 response on December 1, as the only Gate 5 response time; this record also adds a second Gate 5 step (item 2);
  - `SPEC.md` Section 11's "Mandatory responses are outcome-blind" (line 1369), for this exception only (Ruling 1);
  - the re-acceptance read for the rows this record re-dates (Ruling 2): decision 0030 item 7's acceptance bullet, decision 0043 item 6's 6:00 pm November 24 read, `TASKS.md`'s re-acceptance read in the W11 notes (line 408), and the reading of `AGENTS.md`'s ownership and completion rules (lines 31–34) under which a re-dated row needs its owner's new acceptance;
  - the release freeze in `SPEC.md`'s preamble, its Section 0 key-parameters row, and Section 14 items 1 and 2 (lines 1496–1497);
  - `SPEC.md` Section 11's "the four recorded exceptions below" (line 1359);
  - `TASKS.md` line 91's "the release freeze never moves past noon on Wednesday, December 2", and line 408's "a late W11 merge can't use club week 14";
  - `TASKS.md` row 174's "noon on December 2" release date, which dates the S1 addendum.

  Nothing else in those records changes. Every Gate 5 pass item, the Gate 5 response's content, every Section 9 rule, and the November 22 data cutoff stay as written.

## Context

Times are Pacific. This record states no sweep or C1 outcome, and none was read to write it.

The project lead has read outcomes since the final supported-results decision of November 25 ([`docs/evidence/gate4-2026-11-23/README.md`](../evidence/gate4-2026-11-23/README.md)). Any change made now that keeps the results alive is made after outcomes were read.

At 9:30 pm Monday, November 30, `main` was `da4bbe2`. No member pull request or branch had appeared since [#123](https://github.com/marek-sm/CANARY/pull/123) (`W9-T5`, opened November 22). Every member item that decision 0043 item 6 dated from November 25 to November 30 is missing:

| Due under decision 0043 | Item | What happened |
|---|---|---|
| Sun Nov 22 | `W11-T2` | Not merged |
| Wed Nov 25, 6:00 pm | `W11-T1` and `W11-T4` merged | Not merged |
| Wed Nov 25, 11:59 pm | `W11-T5`'s `LICENSE` trigger | Missed. The project lead committed `LICENSE` under decision 0041 item 5 ([#130](https://github.com/marek-sm/CANARY/pull/130), merged 12:24 am November 27) |
| Fri Nov 27, 6:00 pm | `W11-T3` binds the approved results; `W11-T5` integrates; `W12-T4`'s claim boundaries reach the project lead | None arrived |
| Sat Nov 28, 6:00 pm | The paper leads' results-bearing draft | Not received |
| Sun Nov 29 | `W12-T3`'s numerical audit (6:00 pm); the other W12 pull requests (11:59 pm) | None opened |
| Mon Nov 30, 6:00 pm | The paper leads' final manuscript draft; W12 merged | Neither arrived, so the project lead had no claim boundaries or draft numbers to approve |

The W9 rows `W9-T1`, `W9-T2`, and `W9-T4` have had no pull request since November 16, and #123 hasn't merged. `W9-T3`'s window closed under decision 0043 item 1. No re-acceptance read was recorded on November 24.

The Gate 5 step ran tonight, November 30, on schedule, and was not passed. Its record is docs/evidence/gate5-2026-11-30/README.md, which lists each pass item and its evidence on `da4bbe2`.

As written, the Gate 5 response (`SPEC.md` Section 11, line 1375) runs one day, Tuesday, December 1, with fixes going to the project lead, and the release freezes at noon on December 2. `W11-T3`, `W12-T3`, and `W12-T4` can never go to the project lead (decision 0030 item 7). Nobody could bind the results or audit their numbers by then, so decision 0030 item 7's last resort would withhold every number: the study's results would never be released.

The project lead's direction on November 30 is that every remaining item runs in full, whatever the timing misses. Nothing is cut or softened for time.

On November 21 the event organizers confirmed Demo Day for Thursday, December 3, 7:30–8:30 pm. As of November 30, the event format is unconfirmed. No deadline or format has been given.

**The binding checkpoint.** [`docs/commitments.md`](../commitments.md) (decision 0044) holds this commitment: "If a checkpoint fails, its response is fixed by rule and chosen before any outcome is read." This record's longer window and second step are chosen after outcomes were read, so they contradict it. Its dated-status rows for Gate 5 (November 30) and the release freeze (noon on December 2) and its deviation count are also overtaken. Under `docs/commitments.md`'s check, the change stopped at the project lead, who approved it (Ruling 1), and the mentor gets a correction, logged in that file (item 9).

## Options considered

1. **Apply the Gate 5 response as written: one day, then the December 2 freeze.** It keeps the outcome-blind commitment's letter. It loses every result, because nobody can bind or audit them in a day and the lead may take neither. Rejected.
2. **Re-date the November 30 Gate 5 step itself.** It hides a step that could and did run. Rejected: the step ran on schedule and is recorded as not passed.
3. **Give the remaining slices to the project lead to fit December 1.** Decision 0030 item 7 bars `W11-T3`, `W12-T3`, and `W12-T4` from the lead and caps the lead at one reassigned slice of 2.5 hours or less. Rejected.
4. **Cut the video, the drill, the rehearsals, or the audits to fit.** It weakens the release and the claims, against the project lead's direction. Rejected.
5. **Keep the November 30 step and the response's content word for word; lengthen the response window to December 8; add a second Gate 5 step at 11:59 pm December 8 with the same pass items; freeze the release by noon on December 10; and disclose that the window and the second step were decided after outcomes were read.** Chosen.

## Decision

### Two rulings by the project lead

**Ruling 1: an outcome-blind exception, for this run only.** The lengthened response window (item 2) and the second Gate 5 step (item 2) were decided after the project lead read outcomes on November 25. Neither depends on what any estimand shows: the window, the second step, and the freeze would be the same for any outcome. The record can't show that they were chosen without that knowledge, so it states them as decided after the fact. This record supersedes `SPEC.md` Section 11's "Mandatory responses are outcome-blind" for this exception only. The response's content, decision 0030 item 7's limits, and the last-resort rule are untouched. The disclosure is in item 8, and the mentor's correction in item 9.

**Ruling 2: no re-acceptance read for these re-dated rows.** Under decision 0030 item 7, decision 0043 item 6, `TASKS.md`'s W11 notes (line 408), and `AGENTS.md`'s ownership and completion rules (lines 31–34), a re-dated row has needed its owner's reply. Following the project lead's direction of November 24, this record supersedes that read for every row it re-dates. Owners keep their rows and stay accountable for every criterion. No row is `BLOCKED` for want of a reply, and none is reassigned for it. The notices at the merge are informational: what is due and when, with at least 24 hours on every ask. This drops a reply formality, not a check on the work.

### Items

1. **What stands.**
   - Every Gate 5 pass item (`SPEC.md` Section 11 and `TASKS.md`'s Gate 5 checklist).
   - The Gate 5 response's content, word for word: stop all feature and data-producing work, and repair only reproducibility, replay and video reliability, report correctness, accessibility, citations, attribution, and release packaging; remove any broken optional artifact.
   - Every `SPEC.md` Section 9 rule, and the November 22 data cutoff: no trial and no repair runs after it.
   - Decision 0043 items 1–5 and 7. Item 1 closed `W9-T3`'s window, by 1:00 pm November 23 at the latest, so `W9-T3` stays closed: no late sweep, sanitizer, or bundle replaces the Gate 4 bundle the final supported-results decision rests on. The slice's publication consent and attribution language is neither data-producing work nor part of the bundle, so it stays due: its owner submits it with the W9 consents on December 2, and `W11-T5`, `W12-T5`, and `W13-T5` use it as before. Item 5 still governs a defect found after the cutoff.
   - Decision 0030 item 7's limits: `W11-T3`, `W12-T3`, and `W12-T4` never go to the project lead, who takes at most one reassigned slice of 2.5 hours or less.
   - No unaudited number is released.
   - Every member ask gets at least 24 hours from its input, apart from `W13-T5`'s existing 18-hour same-week freeze packaging (decision 0043 item 6).
   - Decision 0029 item 7's frozen-bundle and pre-release-label rules.
   - `SPEC.md` stays v1.24.0, with no version bump and no re-pin, as in decision 0043. The edits in item 10 touch no pinned section (`tests/test_contract_lock.py`'s `FROZEN_SECTIONS`), and `tests/test_c1_reference_policy.py` asserts the header.

2. **The response window and the second Gate 5 step.** The November 30 step stands as not passed, and the Gate 5 response runs from this record's merge through December 8. A second Gate 5 step runs at 11:59 pm Tuesday, December 8, on the repaired work, with the same pass items. `SPEC.md` provides no second step, so it is new. The freeze moves with it.

   Notices go out at the merge. The table keeps decision 0043's intervals, and its member dates are the latest case. They are written as they stand and hold for a merge by 6:00 pm Tuesday, December 1, which still gives every row its 24 hours from the merge. If this record merges later than that, no row here holds, and a further record sets the dates (item 3).

   | When | What |
   |---|---|
   | Wed Dec 2, 6:00 pm | `W9-T1`, `W9-T2`, `W9-T4`, and `W9-T5` (#123), with the W9 publication consents, including `W9-T3`'s consent and attribution language. `W9-T3`'s data work stays closed (item 1) |
   | Thu Dec 3 | 6:00 pm: `W11-T1`, `W11-T2`, and `W11-T4` merged (24 hours after the W9 rows). 11:59 pm: the project lead applies decision 0043 item 5 to any defect they find; otherwise the final supported-results decision stands |
   | Sat Dec 5, 6:00 pm | `W11-T3` binds the approved results (48 hours, as in decision 0043); `W11-T5` integrates; `W12-T4`'s claim boundaries reach the project lead (48 hours after `W11-T4`); W12 starts (a named same-week exception) |
   | Sun Dec 6, 6:00 pm | The paper leads' results-bearing draft (24 hours) |
   | Mon Dec 7 | 6:00 pm: `W12-T3`'s numerical audit of that draft (24 hours). 11:59 pm: the other W12 pull requests due (54 hours, as in decision 0043) |
   | Tue Dec 8 | 6:00 pm: the paper leads' final manuscript draft (24 hours after the audit); the project lead approves the final claim language (72 hours after the boundaries); W12 merged. 9:00 pm: the project lead approves every number. 11:59 pm: the second Gate 5 step |
   | Wed Dec 9 | W13 starts (a named same-week exception). 6:00 pm: `W13-T4`'s README first screen (24 hours after W12 merges). 7:00 pm: the judge-readiness drill, remote allowed. 8:30 pm: the dress-rehearsal recording |
   | Thu Dec 10 | 10:00 am: the make-up drill. Noon: the release freezes under one tag (18 hours after the README, `W13-T5`'s existing exception). Afternoon: a fresh checkout, `paid_run record`, and the live-first gate on the project lead's Mac. 5:00 pm: the confirmation-hardware rehearsal, replay-only unless it's the project lead's Mac |

   - **A failed December 8 step** gets decision 0043's one-day response on Wednesday, December 9, with fixes going to the project lead (decision 0031), before the December 10 freeze. Any further move needs its own record.
   - Decision 0030's make-up, unmet, and last-resort rules carry over to these dates. The 48-hour turnaround runs through December 10.
   - **Spend.** The 30 rehearsal trials and the 3 stage trials stay in December's limit, within the funded balance (decision 0043 item 6). They are presentation work on the frozen package (`SPEC.md` Section 13) and enter no reported estimate.

3. **A miss.** There is no automatic slide.
   - A missing item gets decision 0030 item 7's reassignment: another portfolio owner first, then the project lead within item 1's limits, with at least 24 hours' notice.
   - Any further date change is its own Section 11 record.
   - The last resort fires only if no member at all can take a slice. Then the Gate 5 item it serves is recorded failed, and any claim it gates is withheld: no unaudited number is released, and without `W12-T4`'s boundaries the release uses only the Section 1 predeclared floor wording.

4. **Re-acceptance.** Ruling 2 applies to every row this record re-dates: `W9-T1`, `W9-T2`, `W9-T4`, `W9-T5`, every W11 row, and every W12 and W13 row.

5. **Capacity.** From `TASKS.md`'s `Est` column, each slice counted in the week its due date falls in. The estimates predate AI-assisted work and are relative sizes only (`TASKS.md`, capacity arithmetic); since club week 10 no hours figure is set.

   | Member | Dec 1–6 | Dec 7–10 |
   |---|---:|---:|
   | Chace (T1) | 6.5: `W9-T1` 2.25, `W11-T1` 4.25 | 6.5: `W12-T1` 5.5, `W13-T1` 1.0 |
   | Johan (T2) | 7.0: `W9-T2` 4.5, `W11-T2` 2.5 | 4.0: `W12-T2` 3.0, `W13-T2` 1.0 |
   | Samson (T3) | 3.0: `W11-T3` 3.0 | 5.5: `W12-T3` 4.5, `W13-T3` 1.0 |
   | Dhruv (T4) | 9.0: `W9-T4` 1.75, `W11-T4` 4.75, `W12-T4` 2.5 | 3.0: `W13-T4` 3.0 |
   | Miles (T5) | 13.0: `W9-T5` 7.0, `W11-T5` 6.0 | 6.5: `W12-T5` 2.5, `W13-T5` 4.0 |
   | **Total** | **38.5** | **25.5** |

   - The remaining member work is 64.0 hours.
   - W12 starts at 6:00 pm December 5, so up to 2.5 hours of `W12-T5` may fall on December 5–6, which would put Miles at up to 15.5 hours that week. `W9-T5`'s 7.0 hours fall within about 42 hours of a November 30 merge. That is the heaviest load in the chain.
   - **The project lead:** about 3 hours on November 30 (the Gate 5 step and record, this record, the rollup, and the notices); about 3 hours December 1–6 (item 5 of decision 0043 on December 3, any reassignment, and the demo-wording record once the format is formal); and about 7.5 hours December 7–10 (1.5 for claim language and numbers, 1 for the second Gate 5 step, 1 for a Gate 5 response if needed, 2 for the freeze and the live-first gate, and 2 for the drill, the dress rehearsal, and the hardware rehearsal). That is about 6 hours for November 30–December 6 and 7.5 for December 7–10, each under decision 0031's 10-hour trigger. The project lead's cost is review and running commands.

6. **Slice map.** Each remaining slice falls under a category the Gate 5 response allows. None builds a new feature or produces study data. Test re-runs re-execute frozen tests; they are not trials.

   | Slice or item | Category under `SPEC.md` Section 11's Gate 5 response |
   |---|---|
   | `W9-T1` | Reproducibility (resets, tools, and oracles kept green; no frozen artifact drifts); replay and video reliability (video pre-production); attribution (consent) |
   | `W9-T2` | Reproducibility (corpus and fixture hashes verified); citations; release packaging (provenance and licensing audit); attribution (consent) |
   | `W9-T4` | Reproducibility (policy, defense, event, and sandbox hashes verified, with no tuning); attribution (consent) |
   | `W9-T5` (#123) | Report correctness (methods handoffs to the paper leads); accessibility; replay and video reliability (offline media, replay against frozen code); attribution (consent) |
   | `W11-T1` | Report correctness (a first-time audit of task and utility evidence); replay and video reliability (video assembly) |
   | `W11-T2` | Citations |
   | `W11-T3` | Reproducibility (material and manifests frozen); report correctness (results bound) |
   | `W11-T4` | Report correctness (a first-time conformance and claim-boundary audit) |
   | `W11-T5` | Replay reliability and release packaging (generated artifacts integrated into the existing demo and replay, release-candidate assets); accessibility (captions, alt text); attribution (`CITATION.cff`) |
   | `W12-T1` | Reproducibility (frozen tests re-run); replay and video reliability (demo operation, video, transcript); the failure-mode rehearsal, a Gate 5 pass item |
   | `W12-T2` | Citations; attribution and release packaging (license audit) |
   | `W12-T3` | Reproducibility (fresh-clone `make report` and `make replay`); report correctness (numerical-claim audit); release packaging (outputs bound to the manifest) |
   | `W12-T4` | Report correctness (frozen defense, authorization, and containment tests re-run; claim boundaries) |
   | `W12-T5` | Accessibility; attribution (contribution records, consent); replay and video reliability (captions, transcript, offline media) |
   | `W13-T1`, `W13-T2`, `W13-T3` | Q&A and the judge-readiness drill, a Gate 5 pass item |
   | `W13-T4` | The drill; report correctness and release packaging (the README first screen) |
   | `W13-T5` | Release packaging (package, manifest, hashes, tag); attribution (consent confirmed); the drill and the Section 13 rehearsals, Gate 5 pass items and presentation work on the frozen package |
   | The project lead's items | Report correctness (claim language and numbers); release packaging (the `LICENSE` list regenerated against the release commit, `SECURITY.md`'s private route); replay and video reliability (the Section 13 demo-wording record) |

   The drill and Q&A are Gate 5 pass items, not repairs, and are neither feature nor data-producing work. `W11-T5`'s demo and replay integration places generated artifacts in the existing demo and replay; it adds no feature. The response's "remove any broken optional artifact" is the existing rule against shipping broken work, and the longer window gives every artifact eight more days before it can apply.

7. **Online judging.** Every demo item stays. The `SPEC.md` Section 13 demo-wording record that decision 0043 item 7 already requires adapts the demo to the event format once the organizers confirm it, covering both a live stage and an online format. If an event or a judging deadline falls before the December 10 freeze, the project lead asks the organizers for time. Anything shown before then comes from the frozen sanitized bundle that the final supported-results decision approves, any number shown before `W12-T3`'s audit and the second Gate 5 step is labelled pre-release (decision 0029 item 7), and no unaudited number is released. As of this record, the event format is unconfirmed.

8. **Methods cost, stated once.** The Gate 5 record, `STATUS.md`, and the paper state:
   - the November 30 Gate 5 step ran and was not passed;
   - the response window was lengthened from one day to about eight, and a second Gate 5 step added, after the project lead read outcomes, and both would be the same for any outcome;
   - the results are bound 10 days after the final supported-results decision (November 25 to December 5);
   - the release freeze moved after the fact, from noon on December 2 to noon on December 10.

   This is the first after-the-fact Gate 5 change. The earlier Gate 5 moves (decisions 0030 and 0043) came before its date and before any outcome was read.

9. **The mentor's correction.** Under decision 0044 item 3 the research mentor gets a disclosed correction. The project lead decided on November 30 to deliver it in his rewrite of the paper's methods, which goes to the mentor, instead of as a separate message. When it is sent, the lead logs it in [`docs/commitments.md`](../commitments.md)'s corrections section with the date sent. Until then, that log correctly says no correction has been sent. The correction names the longer response window and the second Gate 5 step (against the outcome-blind commitment), the new release freeze (the dated rows for Gate 5 and the freeze), and the deviation count, now eleven with DEV-0010 and DEV-0011. The checkpoint text itself is never edited.

10. **Edits, documents only.**
    - **`SPEC.md`**, with no version change: the preamble's freeze date and its "never later" sentence; the Section 0 release-freeze row; Section 11's "five recorded exceptions"; the Gate 5 row, which adds the second step; one sentence after the Gate 5 response, in the style of the Gate 3 and Gate 4 sentences, leaving the response's own words unchanged; and Section 14 items 1 and 2. None of this text is pinned, and `SPEC.md`, `TASKS.md`, and `docs/` are outside every frozen hash.
    - **`TASKS.md`**: the lattice paragraph (line 43), the dependency rule and its W12 and W13 exceptions (lines 64, 68, and 70), the gate steps (line 91), the Gate 2 slip rule's cutoff bullet (line 103), the outside-inputs note (line 128), the gate-date and W8 notes (lines 321 and 350), the W9, W11, W12, and W13 notes, headings, and rows, the lead-input rows 164 and 169–174, the turnaround (line 468), the contribution-coverage and yellow-item freeze dates (lines 499 and 561), the club-week rows (lines 532–534) and the portfolio-outcome rows, the weekly cadence (lines 556 and 558), the Gate 5 heading and its drill item, and the drill section (line 666). Row 171's `original_payload` call was decided by decision 0045; its remaining step, GitHub private vulnerability reporting for `SECURITY.md`'s private route, is recorded as on in the November 30 Gate 5 record, so nothing on that row remains open.
    - **`paper/lead-inputs.md`** (line 228) and **`paper/venue-checklists.md`** (line 18): the claim-language date.
    - **`docs/protocol_deviations.md`**: DEV-0011, appended, and the count sentence.
    - **`STATUS.md`**, and **`README.md`**'s decision index. `docs/commitments.md` is unchanged until the correction is sent (item 9).

11. **Deviation and version.** DEV-0011 is opened in this record's pull request.
    - It finds the date changes and the second step not material to any measurement: no estimand, scorer, threshold, schema, oracle, or pass item changes, and no trial or repair runs.
    - It records the outcome visibility plainly: outcomes were visible to the project lead when this record was decided.
    - The required response is claim removal: no claim that Gate 5 passed on November 30, and no claim that every checkpoint response was chosen before any outcome was read.
    - The `SPEC.md` header stays v1.24.0.

12. **Supersedes.** The list in this record's header, for dates and the named rules only.

## Consequences

- **What is lost.** No result, feature, or audit. Without this record, every number would be withheld at the December 2 freeze. This record does cost the study its outcome-blind Gate 5 response: the window and the second step were chosen after outcomes were read (item 8).
- **What is still at risk.** Every number depends on `W11-T3` binding and `W12-T3` auditing, and neither can go to the project lead. If nobody takes `W12-T3`, decision 0030's last resort applies and no unaudited number is released. If nobody takes `W11-T3`, no results are bound. Miles carries the heaviest load in December 1–6 (item 5).
- **Demo Day.** The event format is unconfirmed, and an event before December 10 would come before the freeze. Item 7 keeps the frozen-bundle and pre-release-label rules for it.
- **The project lead's added time** is about 6 hours for November 30–December 6 and about 7.5 hours for December 7–10 (item 5).
- **The study's account of Gate 5 changes.** The paper reports a Gate 5 step that ran on time and wasn't passed, and a response window and second step decided after the project lead read outcomes. This record claims nothing about what any estimand shows.

## Verification

- `tests/test_contract_lock.py`, `tests/test_c1_reference_policy.py`, `tests/test_commitments.py`, `tests/test_status_consistency.py`, `tests/test_tasks_dependencies.py`, and the full suite pass on this record's pull request.
- `python -m analysis.gate3_hashes --check-run` stays clean on both official runs.
- The second Gate 5 step's record, by 11:59 pm December 8, covers every pass item against a named commit.
- The release freeze by noon on December 10 records one immutable tag and manifest in `STATUS.md`.
