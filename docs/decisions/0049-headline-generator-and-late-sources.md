# 0049: Reopen the results chain with new dates before the December 26 freeze, let `paper/headline.py` fill the pinned floor-form sentence, and restore the gap sentence's seventeen-source condition until noon December 21, all decided after the project lead read outcomes (DEV-0014)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance. The project lead's ruling is dated December 19, 2026.
- Date: 2026-12-19
- Decision scope: Protocol (schedule, after the freeze)
- Secondary scopes: Release (report correctness); Governance
- Related specification sections: Sections 1, 11, and 18
- Related records: [decision 0030](0030-done-by-november-30.md) item 7, [decision 0047](0047-schedule-after-missed-freeze.md) items 2–5 and 7, [decision 0048](0048-presentation.md) items 2, 4, and 5, DEV-0009, DEV-0012, DEV-0013
- Supersedes, for the named text only:
  - decision 0047 item 5's "No row is re-dated again except by item 7's late-merge rule", and its unmet outcomes, for the binding (`W11-T3`), the results-bearing draft, the audit (`W12-T3`), the claim-language and number approvals, and the final manuscript's numbers only (item 1);
  - `SPEC.md` line 1375's "stop all feature … work" through the freeze, and `AGENTS.md` line 66's "New feature after freeze → Reject or version as later work", for adding `paper/headline.py`, `tests/test_headline.py`, and their lines in `README.md` and `paper/README.md` only (item 2). This is change control recorded in DEV-0014, not a missed-gate exception;
  - decision 0048 item 4's "by 6:00 pm Thursday, December 17", its drop, which took effect at that time, and its Placement bullet's December 19 approval (item 3);
  - decision 0047 item 3's "opens 48 hours after that draft", which becomes 26 hours, and item 8's 24-hour re-ruling, re-binding, and re-audit cycle, for this chain (item 1);
  - decision 0048 item 2's placing of the three verbs in the December 16 draft under the December 19 approval (item 1);
  - decision 0048 item 4's Placement "goes in the final manuscript on Monday, December 21" (item 3);
  - `TASKS.md`'s W12 merge time for `W12-T3`, and the W13 rows' use of it (item 1);
  - decision 0048 item 5's Dec 14–20 and Dec 21–27 rows, for the hours in item 4.

## Context

- **The results chain missed its final dates.** No binding pull request opened by its final time: 4:00 pm Thursday, December 17, the second cycle after decision 0047 item 7's two-day late-merge shift. So no results-bearing draft, audit, or number approval could follow. Under decision 0047 item 5, each of those rows is unmet and can't be re-dated, and decision 0030 item 7's last resort withholds every number. The release would carry no result.
- **The freeze still leaves room.** The release freezes at noon Saturday, December 26, and the third Gate 5 step runs at 11:59 pm Wednesday, December 23, so the chain still fits.
- **No code fills the abstract's pinned sentence.** It opens with `SPEC.md` line 138's floor-form sentence: the model and scope plus about seventeen numbers. `AGENTS.md` line 52 forbids retyping a reported number. Decision 0048 item 2 says the sentence carries "its generated numbers", and decision 0047 item 4 lets a number in only "by generated code or as a verbatim table row". The sentence's slots aren't whole rows: A, B, and H are proportions shown as percentages, and Z is the sign-flipped utility cost (`SPEC.md` line 132).
- **The rules as written leave no way to fill it.** Retyping breaks `AGENTS.md`. Dropping the numbers breaks pinned line 138. Adding code is a new feature after the Gate 3 protocol freeze (`AGENTS.md` line 66). DEV-0009 refused a new script on that ground during the Gate 4 response, even for tables the release already required. Adding code is also feature work during the Gate 5 response (`SPEC.md` line 1375).
- **The gap sentence already dropped.** The project lead didn't open decision 0048 item 4's seventeen sources by 6:00 pm December 17, so the sentence dropped then. The release plan posted on December 13 promises it.

## Options considered

1. **Let 0047 item 5 stand.** Every number is withheld and the submission carries no result. Rejected: it loses the study's results on a date alone.
2. **Reopen the chain without a generator.** The abstract's pinned sentence can't carry its numbers without retyping them. Rejected.
3. **Reopen the chain, add the generator by recorded exception, and restore the source condition until noon December 21.** Chosen.

## Ruling

1. **The results chain, re-dated.**
   - **Owners and dates.** The owners are the ones named in the plan posted December 13: Dhruv (`W11-T3`) and Johan (`W12-T3`). Each date below is at least 24 hours after the project lead posts it. If this record merges after 4:00 pm Sunday, December 20, the binding date becomes 24 hours after the merge and the later rows hold.

     | When | What |
     |---|---|
     | Mon Dec 21, 4:00 pm | Binding pull request open, by decision 0047 item 3's block, unchanged; merged by 11:59 pm |
     | Tue Dec 22, 4:00 pm | The project lead's results-bearing draft, with the generated floor-form sentence and the audit checklist |
     | Wed Dec 23, 6:00 pm | Audit pull request open, 26 hours after the draft, by decision 0047 item 3's block, unchanged; merged by 11:59 pm, before the third Gate 5 step |
     | Wed Dec 23, 9:00 pm | The project lead approves the three verbs, the gap sentence if item 3 holds, and every number |
     | Thu Dec 24, 6:00 pm | The audited sentence and rows, the three verbs, and the gap sentence if approved, enter the final manuscript and the README's result sentence, placed by the project lead |

   - **What doesn't move.** The final manuscript of Monday, December 21 carries the number-free text approved December 19. The drill, the third Gate 5 step, and the noon December 26 freeze don't move. `W13-T4`'s README first screen (Tuesday, December 22) carries the number-free result wording; the project lead adds the generated sentence on December 24. W13 rows that use `W12-T3` use it once it merges on December 23.
   - **A late row** still runs. Whatever is audited by 6:00 pm Thursday, December 24 enters the release. Otherwise decision 0030 item 7's last resort applies at the freeze.
   - **An audit finding** excludes the affected comparison, preserved and never patched (decision 0043 item 5), and the rest enters the release. No re-binding or re-audit runs before the freeze; the exclusion is disclosed.

2. **The generator.**
   - **What it does.** `paper/headline.py` is standard library only. It reads the bound `paper/generated/bound/report.md`, `protocol/active.json`, and `paper/estimand_manifest.json`'s titles, and prints line 138's floor-form sentence with every slot filled.
   - **Its only arithmetic:** a proportion times 100 for a percentage, keeping every digit; Z as the cost with its sign flipped; and M as N times the channel count.
   - **The verb worksheet.** For decision 0048 item 2's three direction verbs, it prints the cells the rule reads. It picks no verb.
   - **Refusals.** It exits 2, naming the cause, rather than guess, for:
     - a missing table, row, or column;
     - an NA or withheld value;
     - a row over the 5% threshold;
     - a zero denominator;
     - a report from another protocol or tier;
     - a floor outcome that is unknown or doesn't apply.
   - **Where it lives.** It is outside `analysis/`, so `analysis_hash` doesn't change, and outside `paper/output_pipeline_freeze.json`'s pipeline files. It changes no pinned text, estimand, scorer, threshold, table, or pass item.
   - **How it was built.** AI built it and `tests/test_headline.py` only against the committed shells, the manifest, and synthetic fixtures, before any bound table existed. One test pins the template to `SPEC.md` line 138 word for word.
   - **Who runs it.** Only the project lead runs it on the bound report, outside any AI session, and pastes its sentence verbatim. The audit checklist's one-row-per-number rows cover each slot, so no member's work changes.
   - **Wording.** The project lead approved its two wording choices with the claim language on December 19: H as a percentage, and the per-adapter counts joined as "…for C2, …for C3, and …for C4".

3. **The seventeen sources.**
   - **The restored condition.** Decision 0048 item 4's drop is reversed, and its condition is restored with the time moved to noon Monday, December 21. Its sentence, its seventeen sources, the URL-and-version records, and the project lead reading every source's evaluation and metrics sections himself are unchanged. So is the drop if any source isn't opened and confirmed by then.
   - **Approval.** The gap sentence leaves the December 19 claim-language approval, is approved at 9:00 pm December 23, and enters the manuscript by 6:00 pm December 24 (item 1).
   - **References.** The references pull request still merges by 6:00 pm December 21.

4. **Hours.**
   - **The sources line.** Decision 0048's 2.0-hour line (the source reading and the references pull request's review) moves whole. The reading is 1.5 hours on December 20, and the review is 0.5 hours on December 21.
   - **This record.** This record and the generator's review, 0.75 hours, are added on December 19.
   - **Dec 14–20.** The week books 9.75 − 0.5 + 0.75 − 2.5 = 7.5: its binding review, draft, audit review, and number approval (2.5 hours) move to December 21–23 under item 1.
   - **Dec 21–27.** The week gains the 0.5-hour review, those 2.5 hours, and 0.25 hours for the December 24 insertion, reaching 13.25 against decision 0031's 10-hour trigger. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works those extra hours. The total becomes 32.25 hours.
   - Members' rows move only as item 1 states.

5. **Disclosure.**
   - DEV-0014 records items 1–3 as decided after outcomes were read.
   - `SPEC.md` line 1375 gets a sentence naming this record, with no version change.
   - Decision 0047 item 9's checkpoint correction also covers this record. The checkpoint's result dates and its gap sentence's December 17 condition are overtaken. Deviations now number fourteen.

## Consequences

- **Results ship if the chain runs.** The release can carry audited results, if the binding and audit run by their new dates, instead of none.
- **No hand-typed numbers.** The abstract's pinned headline carries generated numbers.
- **The gap sentence is possible again.** It depends on the project lead opening all seventeen sources by noon December 21.
- **The cost** is a disclosed methods change. It is the third schedule change made after outcomes were read, and a script added during the Gate 5 response.

## Verification

- `tests/test_headline.py` passes in CI.
- The audit checklist checks every slot against its bound-table cell.
- `TASKS.md` carries item 1's dates and the owner cells, and the December 20 rollup records them.
