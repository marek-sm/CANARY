# 0051: The project lead merges #153, `W11-T3`'s finished binding, in place of its owner; may merge the finished `W12-T3` audit the same way if it is still open after its merge time; and builds `W13-T4`'s README first screen; all decided after outcomes were read (DEV-0016)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-22
- Decision scope: Governance (ownership)
- Secondary scopes: Release (README); Protocol (schedule, after the freeze)
- Related specification sections: Sections 1, 11, and 14
- Related records: [decision 0030](0030-done-by-november-30.md) item 7, [decision 0031](0031-merge-on-green.md) items 1 and 5, [decision 0043](0043-gate4-and-demo-day-dates.md) item 5, [decision 0047](0047-schedule-after-missed-freeze.md) items 3 and 5, [decision 0049](0049-headline-generator-and-late-sources.md) items 1 and 4, [decision 0050](0050-lead-takes-missed-member-work.md) items 3 and 6, DEV-0015
- Supersedes, for the named text only:
  - decision 0031 item 1's "An owner merges their own pull request", and decision 0047 item 3's and `TASKS.md`'s owner merge of the binding, for #153 and the `W12-T3` audit pull request only (items 1 and 2);
  - decision 0047 items 2 and 3's and `TASKS.md`'s rule that the binding and the draft merge only after `W12-T3`'s new owner has confirmed the row in `TASKS.md`. For this chain, the owner named in the row's owner cell is enough (item 1);
  - decision 0031 item 5's lead-side AI review, for #153 only: no AI session may open a bound table, so item 1's checks take its place;
  - decision 0047 item 5's "No row is re-dated again except by item 7's late-merge rule", its unmet outcome for `W13-T4`'s README first screen, decision 0049 item 1's Tuesday, December 22 for it, and its `Depends` cell's wait on merged W12 work, for that part only (item 3);
  - decision 0030 item 7's "The project lead takes at most one reassigned slice estimated at 2.5 hours or less", for that part only (item 3);
  - decision 0050 item 3's "Dhruv keeps `W11-T3`, `W12-T4`, and `W13-T4`", for #153's merge and the README first screen only.

  The bars on `W11-T3`, `W12-T3`, and `W12-T4` going to the project lead stay as written. A merge isn't the row: the binding stays Dhruv's work and the audit stays Johan's.

## Context

- **The binding is finished and not merged.** Dhruv opened [#153](https://github.com/marek-sm/CANARY/pull/153) at 12:52 am Tuesday, December 22. It holds the two generated files decision 0047 item 3 allows, `paper/generated/bound/lead_outputs.md` and `paper/generated/bound/report.md`, and CI is green. Decision 0049 item 1 had it open by 4:00 pm and merged by 11:59 pm Monday, December 21, so it missed both times. It was still open at 7:57 pm on December 22.
- **Everything after it waits.** The project lead's results-bearing draft was due 4:00 pm December 22 and needs the bound tables on `main`. The audit needs the draft. A number not audited by 6:00 pm Thursday, December 24 doesn't enter the release (decision 0049 item 1).
- **The same gap can open once more.** A finished audit left unmerged would hold up the number approval, the paper, and the freeze, though the audit itself was done.
- **The README first screen has no pull request.** `W13-T4`'s part was due 6:00 pm December 22 (decision 0047 item 5, shifted two days). Its missed outcome leaves the README without `SPEC.md` Section 14's first screen, which is the first thing a reader of the repository sees.

## Options considered

1. **Wait for the owners.** Each hour comes out of the audit's time, and a day's wait would lose the results. Rejected.
2. **Rebuild the binding as the project lead.** `W11-T3` never goes to the project lead, and the work is already done. Rejected.
3. **Merge the owners' finished work unchanged, and build the README first screen.** Chosen.

## Ruling

1. **#153.** Once this record is on `main`, the project lead merges #153 as Dhruv wrote it, if Dhruv hasn't. Before merging, outside any AI session, the project lead confirms that:
   - its head is still `598059b`, with exactly those two files, and CI is green; and
   - each committed file's SHA-256 is the one the pull request prints.

   These checks are the project lead's decision 0031 lead-side review of a pull request that holds no code. The project lead changes nothing in it. Decision 0047 item 2 keeps results off `main` until `W12-T3`'s new owner has confirmed the row in `TASKS.md`. No such confirmation is recorded there: only the owner cell and decision 0049 item 1 name Johan. This record drops that condition for #153 and for the project lead's draft. The risk is that results reach `main` and no audit follows. In that case they stay labelled pre-release, and the frozen paper, the README, and the submission carry no number (decision 0049 item 1; decision 0030 item 7). A failed check stops the merge and goes back to Dhruv. The audit reruns the whole binding block independently (decision 0047 item 3).

2. **The audit pull request.** Johan runs, writes, and merges `W12-T3`'s audit, by decision 0049 item 1's times. If it is still open after 11:59 pm Wednesday, December 23, the project lead may merge it unchanged, once Johan has filled every checklist row, says in the pull request that the audit is complete, and CI is green. The project lead never edits it, fills a row, or stands in for the auditor. A finding in it still excludes the affected comparison (decision 0043 item 5). A merge after the December 23 Gate 5 step is recorded in that step's December 24 response, and the project lead approves the numbers only after the audit is complete.

3. **The README first screen.** The project lead takes it from `W13-T4`, AI-built, merged by 6:00 pm Wednesday, December 23.
   - **Contents.** `SPEC.md` Section 14's seven items in order, with Section 15's dual-use and safety-containment explanation. The detailed setup and document map stay below it.
   - **No number from a result.** It carries the number-free wording approved December 19. By 6:00 pm December 24 the project lead places the audited sentence and table rows, outside any AI session (decision 0049 item 1). With no audited number by then, the result section says so.
   - **The contribution table** has a row for every component. It names a person only where their record in [`docs/contributions/`](../contributions/README.md) shows their own credit line and final review, in the form they chose (`SPEC.md` Section 0). Any other component's row links its record or `TASKS.md` and names no one until that arrives.
   - **No new code.** It is a document, the paper's architecture figure, and a clip of the demo video's committed mock replay and how-it-works screens, with their on-screen labels.
   - Dhruv keeps the rest of `W13-T4`: the component questions and answers, and the drill.

4. **Hours.** December 21–27 gains 1.0 hour: this record (0.25), #153's checks and merge (0.25), and the README review (0.5). The week rises from decision 0050 item 6's 13.5 to 14.5, against decision 0031's 10-hour trigger, and the total from 35.5 to 36.5. This record is the visible schedule decision `AGENTS.md` line 34 requires.

5. **Disclosure.** DEV-0016 records items 1–3 as decided after outcomes were read. The paper's deviation count becomes sixteen. Decision 0047 item 9's checkpoint correction also covers this record. No `SPEC.md` text changes.

## Consequences

- The results chain can restart on December 22 instead of waiting, with the audit's December 24 limit unchanged.
- The repository opens with its problem, demo, architecture, and limits.
- The cost is one more ownership change made after outcomes were read, and a README first screen with lead-only review, both disclosed.

## Verification

- CI passes on this record's pull request, on #153, and on the README's.
- #153's merged files have the SHA-256 values its pull request prints, and the audit rebuilds both files byte for byte.
- `TASKS.md` carries a "Recorded by decision 0051" sentence on `W11-T3`, `W12-T3`, and `W13-T4`, and the December 27 rollup records them.
