# 0053: The project lead writes the paper, the audit covers a generated results sheet instead of a paper draft, and an exactly zero difference is worded "showed no difference" (DEV-0018)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-22
- Decision scope: Release (the paper, the audit object, and claim wording)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 1, 10, 11, and 14
- Related records: [decision 0047](0047-schedule-after-missed-freeze.md) items 3 and 4, [decision 0048](0048-presentation.md) items 1 and 2, [decision 0049](0049-headline-generator-and-late-sources.md) items 1 and 2, [decision 0051](0051-lead-merges-and-readme.md), [decision 0052](0052-zero-request-headline.md), DEV-0013
- Supersedes only:
  - decision 0047 items 3 and 4, decision 0049 item 1, and decision 0051 items 1 and 2, where the audit object is the project lead's results-bearing draft (item 1);
  - decision 0049 item 1's "The final manuscript of Monday, December 21 carries the number-free text approved December 19", and its 6:00 pm December 24 row for the manuscript only (item 3);
  - decision 0047's third Gate 5 step and its one-day response, for the paper's own citation and accessibility checks only (item 3);
  - decision 0048 item 1's and `SPEC.md` line 1375's condition for the chart addendum, "at the third step or by its December 24 response", for those two checks only (item 3);
  - decision 0048's rule that no AI session opens the results-bearing manuscript, once the audit has passed and the project lead has approved the numbers (item 8);
  - `TASKS.md`'s rule that the designated club paper leads draft the manuscript, for this paper's prose only (item 2);
  - decision 0048 items 1 and 2 and decision 0052 item 2, where they fix sentences in `paper/draft/canary-draft.md`, have the deck and the walkthrough reuse them, or read words from it (items 2 and 4);
  - decision 0048 item 2's direction-word rule, where it gives "changed" for an exactly zero, collapsed interval (item 5);
  - `SPEC.md` Section 11's "Cosmetic prose or demo wording may change without a protocol version only when it changes no data or claim" (line 1326), for the paper's new text and item 5's wording. This is change control, not a missed-gate exception.

## Context

- **The paper.** `paper/draft/canary-draft.md` was drafted by AI. The project lead is writing the submitted paper in their own words, in the club's paper format. Two different papers in one repository would confuse a reader about which one the project stands behind.
- **The audit doesn't need a paper.** It checks numbers, words, and tables against the bound tables. A sheet with only those holds everything the audit reads.
- **The rule for direction words has three.** Decision 0048 item 2 allows "reduced", "increased", and "changed", and an interval that collapses at a boundary gets "changed". It didn't plan for a difference of exactly zero, where "changed" says the opposite of the table beside it.
- **What `SPEC.md` says.** Pinned line 134: "Use “changed,” not “reduced,” until the sign of the result is known." Line 1250 says a collapsed interval must carry a warning and must not be presented as proof of zero future risk.
- **A rule was broken.** Decision 0048 item 2 has the project lead apply the words "outside any AI session", and decisions 0047 items 3 and 4 and 0049 item 2 keep the bound report and its output outside one too. On the evening of December 22 the project lead pasted the generator's worksheet, with the estimate, interval, and warning for three comparisons, into the AI session that drafted this. That session said which word the old rule gave for each, proposed this wording, and, when asked, said which word it gives for each. Those values are pre-release until `W12-T3`'s audit passes.
- **The closed pull request.** #157 carried the AI draft filled with the bound tables. The project lead had it closed, unmerged, the same evening. Its page still shows that commit.

## Options considered

1. **Audit the AI draft, then write another paper.** It leaves two papers and puts more AI text on `main`. Rejected.
2. **Wait for the project lead's paper and audit that.** The audit would miss 6:00 pm Thursday, December 24, and no number could enter the release. Rejected.
3. **Audit a generated sheet now, and write the paper from it.** Chosen.

## Ruling

1. **The results sheet is the audit object.** `paper/results-sheet.md` holds the generated result sentence (`SPEC.md` line 138), the three direction words, and whole tables from the bound outputs. It has no paper text. A script writes it and the checklist, run by the project lead outside any AI session. Johan's audit keeps decision 0047 item 3's block, one checklist row for each number, word, and table, and decision 0049 item 1's times.

2. **The paper is the project lead's own writing.**
   - It keeps the result sentence word for word, first in the abstract, and the audited words for each comparison.
   - Decision 0048's sentences (a) to (d) and decision 0052's sentences become points it must make in the project lead's words, no more strongly than those records allow. Every limitation and disclosure `SPEC.md` and the decisions require stays required.
   - Decision 0030 item 7's limit still applies, because `W12-T4`'s claim boundaries never arrived. The paper's own words explain the generated sentence, the audited words, and the audited tables, and make no further claim from the results.
   - Every result number and table is placed by a script from the audited sheet, never typed. Before the freeze, the project lead runs a check, outside any AI session, that every one in the finished paper equals the sheet's. A difference stops the freeze until it is fixed. Johan's audit covers the sheet, not the finished paper, and the paper says so.
   - AI may supply facts with their sources, check the text, and build the layout. The paper says truthfully how AI was used, including that an AI draft came first.
   - It enters the repository at the freeze.

3. **The AI draft leaves `main`.** This pull request deletes `paper/draft/`. Earlier commits keep it, because other records cite them, and history isn't rewritten. The number-free wording approved on December 19 no longer fixes the paper's text. The project lead approves the new text's claim language, and the finished paper is due, by the noon December 26 freeze. The numbers' own limits don't move: a number the audit hasn't cleared by 6:00 pm Thursday, December 24 stays out, and the README takes its results by then. The December 23 Gate 5 step records the paper's citation and accessibility items as unmet if the paper isn't finished. Those two checks then run on the finished paper before the freeze, and the freeze record gives their results. For the chart addendum's condition, those two items count as met if they pass by the freeze. If either fails, the release has tables only, as decision 0048 says. Every other pass item keeps its December 24 limit.

4. **The README, deck, walkthrough, and figures** take the result sentence, words, and table rows from the sheet. Where decision 0048 item 1's `render.py` command names the draft, it reads the sheet.

5. **The fourth wording.** For the policy gate's compromise and each defense's clean-task completion, the direction word is "showed no difference" when the estimate is zero, both ends of its interval are zero, and the table marks the interval as collapsed. In every other case decision 0048's rule holds, so an interval that only touches zero still gets "changed". The project lead's script, kept outside the repository, applies the rule and prints its reason, and the project lead confirms each word against its cells.

6. **The limit goes with it.** Wherever a paper, slide, or spoken line says "showed no difference", it also says that this doesn't rule out a difference this set didn't show. The practitioner table carries that as a note. The paper's limitations say that a collapsed interval isn't proof of zero risk.

7. **How this fits line 134.** The project lead reads that line as choosing between words for a change. "Showed no difference" isn't one: it claims no change and no sign, and "reduced" stays barred. Read literally, the line would have the text say "changed" for a difference of zero, so this reading is disclosed as an interpretation made after outcomes were read, like decision 0048's reading of "sign known". It also narrows the checkpoint's "changed" wording ([`docs/commitments.md`](../commitments.md)). The result sentence keeps its own words, "changed by", with the generated number, zero or not.

8. **The AI-session rule still holds.** No further result goes into an AI session until the audit has passed and the project lead has approved the numbers. After that, AI may check the finished paper's text.

9. **Section 11.** The Gate 5 response (`SPEC.md` line 1375) allows repairs to report correctness. Item 5 is one, and items 1 to 3 replace the report's text. No measurement, estimand, table, or pinned text changes.

10. **Disclosure.** DEV-0018 records this as decided with outcomes visible, including to an AI session. The deviation count becomes eighteen, and the paper states it. Decision 0047 item 9's checkpoint correction also covers this record.

11. **Hours.** Writing the paper is estimated at 6.0 hours, against the 0.5 hours decision 0048 item 5 booked for the final manuscript. December 21–27 rises from decision 0052's 15.0 to 20.5 against decision 0031's 10-hour trigger, and the total from 37.0 to 42.5. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works those extra hours.

## Consequences

- The repository holds one paper, written by the project lead, and the audit can start before it is finished.
- The comparisons are described the way their tables read.
- **What is lost.** No team member audits the finished paper's numbers against their sources. A script and the project lead do.
- The cost is also that the paper's text is written and approved after outcomes were read, and that one more wording choice was made then. Both are disclosed.

## Verification

- The checklist has a row for every number, word, and table in the sheet, and the script refuses a table that differs from its source.
- `paper/draft/` is gone from `main`, and the link tests pass.
- CI passes on this record's pull request.
