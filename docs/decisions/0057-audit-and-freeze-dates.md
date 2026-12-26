# 0057: The missed audit is due 6:00 pm December 29, a fourth Gate 5 step and the release freeze run by noon December 30, and the charts follow that day; decided after outcomes were read, as `SPEC.md` Section 11's eighth recorded exception (DEV-0022)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-26
- Decision scope: Protocol (schedule, after the Gate 3 freeze)
- Secondary scopes: Release; Governance
- Related specification sections: the preamble, the Section 0 key-parameters table, and Sections 11 and 14
- Related records: [decision 0030](0030-done-by-november-30.md) item 7, [decision 0047](0047-schedule-after-missed-freeze.md) items 3, 5, and 7, [decision 0048](0048-presentation.md) items 1, 2, and 5, [decision 0049](0049-headline-generator-and-late-sources.md) items 1 and 3, [decision 0051](0051-lead-merges-and-readme.md) item 2, [decision 0053](0053-results-sheet-and-no-difference.md) item 3, [decision 0054](0054-compact-tables-and-supplement.md) item 3, [decision 0056](0056-credit-in-the-paper.md) item 3, DEV-0012, DEV-0014
- Supersedes, for this run and the named text only:
  - the noon December 26 release freeze in `SPEC.md`'s preamble (line 12), its Section 0 row (line 49), Section 11's Gate 5 response (line 1375), and Section 14 items 1 and 2 (lines 1496–1497), and wherever decisions 0047 to 0056 set it as a deadline still to come: each now means item 2's freeze. What those texts say was planned or missed stays;
  - decision 0049 item 1's December 23 and 24 rows and its "A late row" limit, its item 3's December 24 time for the gap sentence, and decision 0053 item 3's December 24 limits on a number, on the README's results, and on "every other pass item" (items 2, 4, and 7);
  - decision 0047 item 5's "No row is re-dated again except by item 7's late-merge rule", for `W12-T3` and `W13-T5` only, and decision 0047's Ruling B for `W12-T3`: as in decision 0051 item 1, the name in the row's owner cell is enough (items 2 and 3);
  - decision 0047's third Gate 5 step and its December 24 response, `SPEC.md` line 1367's third step, line 1359's "seven recorded exceptions" and its "A missed gate reduces scope", and line 1369's "Mandatory responses are outcome-blind", for this exception only, which covers the chart addendum after the December 23 miss (item 4);
  - decision 0047 item 3's rule that the bound numbers stay labelled pre-release until the third Gate 5 step passes (item 4);
  - decision 0030 item 7's one-slice cap on the project lead, for `CITATION.cff` only (item 4);
  - decision 0048 item 1's and `SPEC.md` line 1375's chart condition, "at the third step or by its December 24 response", and decision 0053 item 3's two-check version of it (item 4);
  - decision 0048 item 1's December 27 and 28 times, its 24-hour asks for the figure check, and item 2's December 28 recording date and December 30 PDF upload time (item 6);
  - `SPEC.md` line 1375's feature stop, `AGENTS.md` line 66, decision 0048 item 1's "No chart code is written before the noon December 26 freeze", and decision 0054 item 3's same limit, for writing and testing the chart code only (item 5). It takes the option decision 0048 rejected as its third. This is change control recorded in DEV-0022, not a missed-gate exception.

## Context

- **The audit didn't arrive.** `W12-T3`'s pull request was due by 6:00 pm Wednesday, December 23, with a last limit of 6:00 pm Thursday, December 24. None was open on the morning of Saturday, December 26. So no number or direction word was approved, and none entered the paper or the README.
- **The third Gate 5 step didn't run.** It was due at 11:59 pm December 23. There is no record of it, and the audited numbers it checks didn't exist. Its December 24 response didn't run either.
- **What the rules do now.** A number the audit hasn't cleared stays out (decision 0053 item 3), so a freeze at noon December 26 would carry no result. The charts and the practitioner table would be lost too, because they need the audit and every Gate 5 item met by December 24.
- **What time is left.** The submission closes at 5:00 pm Thursday, December 31.

## Options considered

1. **Freeze on December 26 without results.** It keeps the date and loses every result of 1,092 trials. Rejected.
2. **Publish the numbers without an audit, or have the project lead audit them.** Decision 0030 item 7 bars both. Rejected.
3. **Give the audit and the freeze new dates before the submission closes, and disclose it.** Chosen.

## Ruling

1. **What was missed.** The Context above is the record of it. If this record merges after noon Saturday, December 26, that freeze was missed, not moved. The dates below are the same either way.

2. **The new dates.** Each is a latest time, and work may finish earlier.

   | When | What |
   |---|---|
   | Sun Dec 27, noon | The project lead has sent these dates to Johan, Chace, and the team |
   | Mon Dec 28, 5:00 pm | Johan has a draft audit pull request open, with the commit and the results decision 0047 item 3's block printed |
   | Tue Dec 29, 6:00 pm | The audit pull request is complete: every checklist row is filled, and the auditor says so in it |
   | Tue Dec 29, 9:00 pm | The project lead approves the direction words and every number |
   | Wed Dec 30, 9:00 am | The approved numbers and words are in the paper, the supplement, the README, and the demo video. The sanitized results are in `results/public/`. `W13-T5`'s package is ready |
   | Wed Dec 30, noon | The fourth Gate 5 step has run (item 4), and the release is frozen under one tag |

   A number enters the release only if the audit has cleared it and the project lead has approved it before the freeze. Otherwise decision 0030 item 7's last resort applies, as before. The audit block, the checklist, the audit object, and the finding rule (decision 0049 item 1: exclude the comparison, never patch it) don't change.

3. **Who audits.** Johan owns `W12-T3`. If Johan says they can't do it, or the draft pull request isn't open by 5:00 pm Monday, December 28, the row moves to Chace, and the project lead changes the owner cell in `TASKS.md` that evening. That leaves Chace 25 hours, after a day's notice on Sunday. Chace is the second choice decision 0047 item 2 named, did no binding, and didn't write the results sheet. `AGENTS.md` line 31 allows no backup owner, and this isn't one: Johan is the only owner until the row moves, and the owner cell is the visible reassignment line 34 requires.
   - **Raw runs.** If the row moves, the project lead shares the two raw run folders with Chace for this block, on decision 0047 item 3's terms: never committed or shared, and deleted once the audit merges. Johan then deletes their copies. Decision 0025 item 12 already opened the raw records to Chace as `W11-T1`'s owner.
   - **Merging.** Decision 0051 item 2 holds for either auditor: the project lead may merge a complete audit unchanged, and never edits it or fills a row. The project lead never audits, and neither does Dhruv, who made the tables.

4. **The fourth Gate 5 step.** It runs by noon Wednesday, December 30, on the commit the tag will name, with the same pass items.
   - Items that don't need the audit are checked from Monday, December 28, so that a failure can still be repaired under the Gate 5 response, whose content doesn't change. They are checked again at the step.
   - The step has no response day after it. An unmet item is recorded as unmet, and the release freezes with it disclosed. **Four things stop the freeze** until they are fixed or the affected item is removed: a number that differs from its source, unsanitized data, a credential, or release hashes that disagree.
   - The pre-release label ends at the freeze for each number the audit cleared and the project lead approved.
   - `CITATION.cff` is missing because `W11-T5` was missed. The project lead adds it, AI-built, by decision 0041's rules.
   - The step's record merges right after the tag, because a record can't sit in the commit it names.
   - **The charts and the practitioner table** ship only if the audit has passed, the release has frozen, and every Gate 5 pass item in `SPEC.md` line 1367 is met at this step. The failure-mode rehearsal can be met by the project lead's [December 21 run](../audits/2026-12-21-w12-t1-final-rerun.md) once its second device is done, though `W12-T1`'s own row stays unmet. The judge-readiness drill isn't in that list: `TASKS.md` records it owner by owner (decision 0047 item 5), and it doesn't decide the charts.
   - This is Section 11's eighth recorded exception. Like the fifth, sixth, and seventh, it was decided after the project lead read outcomes on November 25, and its dates would be the same for any outcome.

5. **Chart code may be written now, on made-up tables.** From this record's merge, AI may write decision 0048 item 1's `render.py`, `style.css`, the bundled font files with their license, and `tests/test_figures.py`, against the empty table shells and synthetic fixtures only.
   - Decision 0048 fixed the columns and labels before any bound table existed, though after the project lead had read outcomes. Decisions 0052, 0053, and 0054 later changed the hero figure, one wording and its note, and where the charts go. This record changes none of it.
   - The code is written in an AI session that has seen no result, and stays on an unmerged branch.
   - Running it on the real tables, committing its output, and merging it wait for the freeze. The check record names the code's commit before that first run. Any later change only fixes a defect, and the check record lists it.
   - Under the old rule, all of it would have to be written, tested, and checked in the six hours after the freeze.

6. **After the freeze.**

   | When | What |
   |---|---|
   | Wed Dec 30, 6:00 pm | The chart pull request is merged, with the practitioner table |
   | Wed Dec 30, 9:00 pm | `W12-T3`'s auditor has checked every chart and the practitioner table against the bound tables |
   | Thu Dec 31, 9:00 am | If that check isn't done, the project lead has done it, disclosed as decision 0048 says, and the later tag is made |
   | Thu Dec 31, noon | The project lead has submitted the paper, the supplement, and the walkthrough. Devpost closes at 5:00 pm |

   - A chart that hasn't been checked by 9:00 am December 31 is left out, and its table stands. If the pull request isn't merged by then, the frozen paper and supplement are submitted.
   - The parts of the walkthrough that show no result may be recorded from Monday, December 28. The results parts are recorded after the freeze, and any part that shows a chart after its check.
   - The addendum's check record is `docs/evidence/addendum-2026-12-30/README.md`.

7. **The gap sentence.** The project lead approved it on December 23, in decision 0056 item 3's words. It missed its December 24 time, because decision 0056 hadn't merged. It enters the paper by the freeze.

8. **Hours.** The audit's review, the number approval and insertion, the Gate 5 step, the freeze, and the chart work (5.25 hours) move from December 21–27 to December 28–31, and December 24's 0.5-hour reserve lapses. This record adds 0.5 hours, and `results/public/` and `CITATION.cff` add 0.75. December 21–27 falls from decision 0056's 22.5 to 17.25, December 28–31 rises from 9.75 to 15.75, and the total rises from 44.5 to 45.25. Both weeks are over decision 0031's 10-hour trigger. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works those hours.

9. **Edits, in this pull request.** `SPEC.md` lines 12, 49, 1359, 1367, 1375, 1496, and 1497, with no version change; `TASKS.md`'s `W12-T3`, `W13-T5`, figure-check, claim-language, and manuscript rows, and its W12, W13, Gate 5, fallback, and Devpost notes; the Gate 5 record; `demo/offline_media_plan.md`; DEV-0022; and the README's decision list. The December 27 rollup updates `STATUS.md`. It merges after decisions 0054, 0055, and 0056.

10. **Disclosure.** DEV-0022 records this as decided with outcomes visible. The deviation count becomes twenty-two, and the release freeze has moved three times after outcomes were read. The paper states both. Decision 0047 item 9's checkpoint correction also covers this record.

## Consequences

- The results, the charts, and the practitioner table can still be in the submission.
- **What is lost.** The days between the freeze and the deadline fall from five to one, so there is almost no room for another miss. The Gate 5 step has no response day.
- Every number still depends on one member's audit.
- The methods cost is a fourth schedule change after outcomes were read, and chart code written before the freeze. Both are disclosed.

## Verification

- `tests/test_contract_lock.py`, `tests/test_commitments.py`, `tests/test_status_consistency.py`, `tests/test_tasks_dependencies.py`, `tests/test_markdown_links.py`, and the full suite pass on this record's pull request.
- The audit pull request shows the block's printed commit and hashes, and every checklist row.
- The fourth step's record lists every pass item against the commit the tag names.
