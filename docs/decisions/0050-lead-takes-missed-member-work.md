# 0050: The project lead takes over the missed member work that needs no result: the fixture and oracle re-check, the demo video's pre-production, the task and tool methods notes, the demo and replay accessibility work, and the merges of #134 and #135, with #135's conformance audit run by the project lead, all decided after outcomes were read (DEV-0015)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance. The project lead's ruling is dated December 19, 2026.
- Date: 2026-12-19
- Decision scope: Governance (ownership)
- Secondary scopes: Release (demo and accessibility); Protocol (schedule, after the freeze)
- Related specification sections: Sections 11, 13, 14, and 15
- Related records: [decision 0030](0030-done-by-november-30.md) item 7, [decision 0031](0031-merge-on-green.md) items 1, 5, and 10, [decision 0043](0043-gate4-and-demo-day-dates.md) items 5 and 6, [decision 0047](0047-schedule-after-missed-freeze.md) items 5, 7, and 9, [decision 0048](0048-presentation.md), [decision 0049](0049-headline-generator-and-late-sources.md) items 1 and 4, DEV-0009, DEV-0014
- Supersedes, for the named text only:
  - decision 0030 item 7's "The project lead takes at most one reassigned slice estimated at 2.5 hours or less", already used by `LICENSE`, the `demo/trace.py` fixes, and decision 0047 item 5's three fallbacks, for item 1's parts only;
  - decision 0047 item 5's "No row is re-dated again except by item 7's late-merge rule" and its unmet outcomes, for item 1's parts of `W9-T1`, `W9-T4`, `W11-T1`, `W11-T4`, and `W11-T5` only;
  - decision 0031 item 1's "An owner merges their own pull request", for #134 and #135 only, and item 5's "Who fixes: the owner, if 24 hours or more remain", for #135's script only (item 2);
  - `SPEC.md` line 1375's "stop all feature … work" through the freeze, and `AGENTS.md` line 66's "New feature after freeze → Reject or version as later work", for merging #135's `scripts/w11_t4_conformance.py` and `tests/test_w11_t4_conformance.py` only. This is change control recorded in DEV-0015, not a missed-gate exception.

## Context

- **Five member rows are past their final dates with nothing merged.** Under decision 0047 item 5, as shifted two days by its item 7 and posted to the team on December 13:
  - `W9-T1` (Chace), 11:59 pm Monday, December 14: fixture and oracle checks and the demo video's pre-production. No pull request.
  - `W9-T4` (Dhruv), 11:59 pm Monday, December 14: #134, green and mergeable on `main`, not merged.
  - `W11-T4` (Dhruv), 6:00 pm Tuesday, December 15: #135, a green draft holding the conformance script, its tests, and the final threat-model, defense, and event-semantics notes. The script hasn't run on the sweep.
  - `W11-T1` (Chace), 6:00 pm Thursday, December 17: the task and utility audit and the methods notes. No pull request, and no audit script.
  - `W11-T5` (Miles), 6:00 pm Thursday, December 17: the demo and replay integration, with captions and alt text. No pull request.
- **What those misses cost the submission.** The demo video, which the December 13 plan puts inside the walkthrough, has no shooting script or segment structure. The release has no conformance audit of the policy gate, though the headline rests on the gate's enforcement counts. The paper lacks the task and tool methods notes and the final threat-model notes. Dhruv's finished hash-verification and contribution records sit unmerged.
- **Most of that work needs no result.** The demo-wording record (`docs/reviews/2026-11-30-demo-wording.md`) already fixes every spoken line and its source. `make replay`, `make demo-example`, and `make report` run with no key and no network. The fixture, oracle, and drift checks run on the mock. #134 and #135 are already written. #135's script prints only one `PASS`, `FAIL`, or `NOTE (informational)` line per check, with no count (lines 266–268 of the script on #135's branch), and writes its detail only outside Git.

## Options considered

1. **Let decision 0047 item 5's outcomes stand.** The release ships no demo pre-production, no conformance audit, and no methods notes for those components. Rejected: it loses the demo's preparation and an audit of the headline's mechanism on dates alone.
2. **Ask the owners again.** Each row has had two final dates. Rejected for the parts below. The owners keep every row and part this record doesn't name.
3. **The project lead takes the named parts that need no result, AI builds them, and the project lead runs the one step that reads raw records.** Chosen.

## Ruling

1. **What the project lead takes.** Each AI-built part lands by 6:00 pm Sunday, December 20, at least 24 hours before `W12-T1`, which uses it (decision 0043 item 6). #134 merges by 11:59 pm December 20, and #135 follows item 2's times.

   | Row (owner) | Part taken | How |
   |---|---|---|
   | `W9-T1` (Chace) | Fixtures, safe tools, and task oracles kept green; no frozen artifact drifts | AI re-runs, on the mock, `make freeze-check`, `make defense-freeze-check`, `make corpus-check`, `make output-freeze-check`, `make demo-example-check`, and the tool, task, and oracle tests, and writes an evidence record under `docs/audits/` listing each command and its pass line |
   | `W9-T1` (Chace) | The demo video's pre-production: shooting script, segment structure, and replay capture plan | AI builds them in `demo/video/` from the demo-wording record in Mode C (online, recorded material only). The script's spoken lines double as the draft transcript and the untimed caption text. The capture uses only committed, no-network assets: `make replay` on `demo/recorded/w7-t5`, `make demo-example`, and `make report`'s empty shells, each labelled as mock or illustrative on screen. No new trace is generated, and no hijack is staged (decision 0048 item 2). Steps 3–5 follow `SPEC.md` line 1484: a recorded trace of the official model on the excluded demo case appears only if the project lead adds one outside AI, labelled with its real provider and run, and never from a study run folder; otherwise the script says plainly that no recorded trace shows a hijack |
   | `W11-T1` (Chace) | The final agent, tool, and task methods notes, with linked code and test evidence, a caption, alt text, and one component limitation | AI writes them from the frozen code, `SPEC.md`, and the tests, with no result. The utility methods note describes the estimand and scorer only |
   | `W11-T5` (Miles) | The demo and replay accessibility support: alt text and a table equivalent for every frame the video shows, and the release-candidate media checklist | AI builds them in `demo/video/`, following `demo/caption_scaffold.md` and `demo/offline_media_plan.md` |
   | `W9-T4` (Dhruv) | #134, as Dhruv wrote it | The project lead merges it unchanged |
   | `W11-T4` (Dhruv) | #135, and its conformance audit on the sweep | See item 2 |

   - **No result enters any of it.** Nothing here opens a study run folder, a bound table, the results-bearing manuscript, or a rendered output, and nothing carries a number.
   - **The video's result segment.** Steps 6 and 7, the generated table and the result sentence, stay `W12-T1`'s, sourced as its row says. The pre-production marks them and AI never captures them. Result charts still come only from decision 0048's December 27 addendum.
   - **No other new code.** Every other part is documents, a mock capture of committed assets, or a merge of the owner's work. Each sits inside `SPEC.md` line 1375's permitted Gate 5 repairs: replay and video reliability, accessibility, attribution, and report correctness.

2. **#135 and its conformance audit.**
   - **Review first.** A lead-side AI review of `scripts/w11_t4_conformance.py` runs before the sweep run (decision 0031 item 5). Its record, under `docs/reviews/`, names the script's SHA-256.
   - **A blocking finding** is fixed by the project lead, because the owner is absent: #135 merges first, and the fix follows in a lead pull request, with the same review on its diff, merged before the run. `W11-T4`'s `TASKS.md` sentence records it as a visible scope change, and each fix is disclosed.
   - **The run.** By 11:59 pm Sunday, December 20, the project lead runs the raw-manifest check, recomputes the SHA-256 against the review record, and runs the script on the raw sweep, outside any AI session. He keeps the detail file outside Git and gives AI only the standard-output lines.
   - **The merge.** He marks #135 ready and merges it. A lead pull request then fills `docs/W11_T4_HANDOFF.md`'s result block with those lines, "run by the project lead with Dhruv's script", by 6:00 pm Monday, December 21.
   - **A blocking `FAIL`** is a defect found after the November 22 cutoff. Decision 0043 item 5 applies in full: the affected comparison is preserved and excluded, never repaired. The project lead records it before his 4:00 pm December 22 draft and audit checklist, so no excluded comparison enters either.

3. **What the owners keep.** Every row and part this record doesn't name.
   - Chace keeps `W12-T1`: assembling the video, timing its captions, finishing its transcript, and the final test re-runs, by 6:00 pm Monday, December 21. Item 1's parts are his inputs. If `W12-T1` is missed, decision 0047 item 5's fallback cut uses them.
   - Miles keeps `W12-T5` (Monday, December 21) and `W13-T5` (9:00 am Saturday, December 26).
   - Dhruv keeps `W11-T3`, `W12-T4`, and `W13-T4`. The project lead never stands in for `W12-T4` (decision 0030 item 7).
   - Each W9 credit line comes only from its member.

4. **What stays unmet** under decision 0047 item 5.
   - `W11-T1`'s task and utility audit reads the raw records, and no script exists. Writing one now would be new code during the Gate 5 response. There is no independent task-and-utility audit, disclosed.
   - `W11-T5`'s integration of generated results into the demo and its final figures: the freeze ships the generated tables only, and the charts follow decision 0048's addendum.
   - `W9-T1`'s credit line and `W12-T4`'s boundaries, as item 3 says.

5. **Limitations, disclosed.**
   - **Lead-only review.** Item 1's AI-built parts have no member review, as decision 0031 item 10 records.
   - **The conformance audit is the owner's script, run by the project lead.** The paper says so, and doesn't call it independent of the project lead.
   - **AI built item 1's documents**, from the demo-wording record, the frozen code, and committed mock assets only.

6. **Hours.**
   - **December 14–20** gains 2.75 hours: this record's review (0.5), #134's merge (0.25), the pre-production and accessibility review (0.75), the fixture record and methods notes review (0.5), reading and classifying the script review (0.25), and #135's run (0.5). The week rises from decision 0049 item 4's 7.5 to 10.25, over decision 0031's 10-hour trigger. A fix and its re-review, if needed, add about 0.5.
   - **December 21–27** gains 0.25 hours: #135's result record. The week rises from 13.25 to 13.5 against the trigger. If #135's run slips to December 21, its 0.5 hours move there too.
   - **The total** rises by 3.0 hours, from 32.5 to 35.5. Decision 0049 item 4 printed 32.25, but its weeks sum to 32.5: 2.0, 7.5, 13.25, and 9.75. This record is the visible schedule decision `AGENTS.md` line 34 requires. Members' rows move only as items 1–4 state.

7. **Disclosure.**
   - DEV-0015 records items 1 and 2 as decided after outcomes were read.
   - `SPEC.md` line 1375 gets a sentence naming this record, with no version change.
   - Decision 0047 item 9's checkpoint correction also covers this record. Deviations now number fifteen.

## Consequences

- **The demo has its preparation.** Chace's December 21 cut, or the project lead's fallback, records against a finished shooting script, capture plan, alt text, and table equivalents.
- **The policy gate gets a conformance audit**, before the numbers are approved.
- **The paper gets its missing methods notes**, and Dhruv's hash-verification and contribution records reach `main`.
- **The cost** is lead-only review, a conformance audit not run by its owner, and another ownership change made during the Gate 5 response after outcomes were read, all disclosed.

## Verification

- CI passes on this record's pull request and on #134 and #135, including `tests/test_w11_t4_conformance.py`, the link test, and `tests/test_tasks_dependencies.py`.
- The fixture and oracle record lists each command and its pass line.
- The lead-side review record names `scripts/w11_t4_conformance.py`'s SHA-256, and the project lead compares it before the run.
- `TASKS.md` carries a "Recorded by decision 0050" sentence on `W9-T1`, `W9-T4`, `W11-T1`, `W11-T4`, and `W11-T5`, and the December 20 rollup records them.
