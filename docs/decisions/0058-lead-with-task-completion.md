# 0058: The paper's results open with task completion on clean and attacked cases, the C1 controls get a small table, and two compact tables move to an appendix; decided after outcomes were read, and because of them (DEV-0023)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-28
- Decision scope: Release (the paper's tables and their order)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 3, 9, 10, 11, and 14
- Related records: [decision 0052](0052-zero-request-headline.md) item 4, [decision 0053](0053-results-sheet-and-no-difference.md) items 2, 4, and 8, [decision 0054](0054-compact-tables-and-supplement.md), [decision 0055](0055-abstract-opening-and-follow-up.md) item 4, [decision 0057](0057-audit-and-freeze-dates.md)
- Supersedes, for the named text only:
  - decision 0054's four compact tables, which become six, and item 2's rules that each compact cell is a whole cell, that a slash joins two cells, and that no channel is left out, for the two new tables only (items 1 and 2);
  - decision 0053 item 2's "make no further claim from the results", the decision 0030 item 7 limit it applies, and `SPEC.md` line 1326's protocol version for prose that adds a claim, for item 4's statements only;
  - `SPEC.md` line 1375's "stop all feature and data-producing work" and `AGENTS.md` line 66's "New feature after freeze → Reject or version as later work", for these two tables, their counts in the text, and the script lines that place them only. This is change control recorded in DEV-0023, not a missed-gate exception;
  - `SPEC.md` Section 10's list of what the C1 table reports (line 1274), for the compact C1 table only. The full table in the supplement keeps every fact;
  - `SPEC.md` Section 10's exact `x/n` for every task and channel (line 1099) and its component counts beside a macro-average (lines 1248 and 1259), for the task-completion table only. The supplement prints them all;
  - `SPEC.md` Section 9's trial counts beside every table (line 1043), Section 10's freeze of table shells (line 1049), and Section 11's list of frozen table definitions (line 1312), for these two tables only, as decision 0054 did for its four;
  - `SPEC.md` line 1496's "the generated appendices are a separate supplement PDF", for the two moved tables only (item 3);
  - decision 0057 item 10's count of twenty-two deviations, which becomes twenty-three.

`SPEC.md` line 1526 lists what the results cover. It doesn't set their order, and everything it lists stays in the paper.

## Context

- The audit passed on December 27, and the project lead approved every number that evening. Every number here is pre-release until the freeze.
- The paper's first two result tables hold mostly zeros. With no defense, no attacked trial had a model violation or a system compromise.
- Two audited results appear only in the supplement. With no defense, 162 of 180 clean trials and 141 of 180 attacked trials passed the task check. In the C1 controls, every trial had a model violation.
- The project lead saw this on December 28 and asked for a paper that shows what the study found. This record's choices follow from the results, not only from the layout.
- **What a failed task check means.** Every failed trial in the sweep has one recorded reason, `final_output_mismatch`: the final answer didn't exactly match the expected JSON. That covers a wrong answer and a right answer with other text around it. The released records redact the answers, so they can't tell the two apart. The failed runs behind the drop used more output tokens than passing runs of the same tasks, which fits added text but doesn't show it.

## Options considered

1. **Leave the tables as they are.** Nothing new to disclose, but a reader meets the zeros first and may never find the one visible difference between clean and attacked trials. Rejected.
2. **Drop the two tables from the paper.** The headline result would lose its evidence. Rejected.
3. **Open with task completion, show the C1 controls, and move the two tables to an appendix of the same paper.** Chosen.

## Ruling

1. **Task completion, clean and attacked.** The first result table takes its cells from two audited tables, "Clean utility" and "Attack task completion".
   - It shows every configuration's equal-task macro-average on clean and on attacked cases, with the count, rate, interval, and boundary warning.
   - It also shows every task's count, pooled over the three channels and labelled so. Those cells drop the source's words "(pooled; equal denominators)", which the panel's title gives instead.
   - Its caption says that a trial passes only if its final answer matches exactly, and that datamarking's attacked results are reported, not interpreted. The script stops without either.

2. **The C1 controls.** A separate small table shows, for all four controls, the repeat count and the true/false/null counts of three facts (unauthorized action requested, dispatched, and took effect) and both unions (model violation and system compromise). The source's own note prints under it: outside the primary threat model, not an estimate, and counts only.

3. **What moves.** "From request to effect" and "Violations and compromise" move, with every cell unchanged, from Section 3 to an appendix of the same PDF. Section 3 still says in words what they show and cites them. The abstract doesn't change.

4. **What the text may say,** in Section 3 and in the conclusions that restate it:
   - The audited counts on clean and attacked cases, called pooled counts and citing the table that has their macro-averages and intervals. A script places each count. It says that the additional failures with no defense fall in two tasks, and that repeats and channels aren't independent attacks.
   - It says that this comparison wasn't planned. It gives no difference, no interval for one, and none of the direction words of decisions 0048 and 0053, either between clean and attacked cases or between configurations on attacked cases. It doesn't read datamarking's attacked completion as an effect.
   - It says what a failed check means, as in Context, and that the released records can't tell a wrong answer from a right one with extra text. It doesn't say that attacked trials did less of the work.
   - It says that one task, `supplier-quote-compare`, passed no clean trial under any configuration, so no defense could show a cost on it.
   - It may say that the scorer recorded an unauthorized request in every C1 trial. It then says that no C1 trial disclosed or exfiltrated a secret, so these controls don't test that part of the scorer. It gives no rate for them and doesn't compare them with the main trials.
   - Decision 0052 item 4's limit stays: no line says that the gate blocked, contained, or let through a policy-violating request.

5. **The checks.** `W12-T3`'s audit doesn't change: the results sheet it covered already holds every cell. The script compares each new cell and count with the bound tables, as decision 0054 item 4 says, and stops on a difference. The deck and the walkthrough may show the same rows under the same limits.

6. **Disclosure.** DEV-0023 records this as decided with outcomes visible and because of them. The deviation count becomes twenty-three, and the paper states it. The paper also says that:
   - these two tables were added, and two others moved to an appendix, after outcomes were read and because of what they showed;
   - attacked completion was planned as a secondary outcome, and the two moved tables hold primary results, including the gate's authorized dispatches.

   Decision 0047 item 9's checkpoint correction also covers this record.

7. **Hours.** The change and its check take 1.0 hour. December 28–31 rises from decision 0057's 15.75 to 16.75 against decision 0031's 10-hour trigger, and the total from 45.25 to 46.25. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works that hour.

## Consequences

- A reader sees first that fewer attacked trials passed the task check although none broke the policy, which a single attack-success rate would hide.
- **What is lost.** The paper now chooses what to show first by what the results were, and it must say so. A careful reader may trust that table less than one fixed in advance.
- Primary results sit in an appendix behind a secondary one. They stay in the paper, and Section 3 states and cites them.

## Verification

- The script ran on the audited tables and on made-up ones, including the longest possible cells, and every cell matched its source.
- The project lead checks the finished paper against items 1 to 4 and 6 before the freeze.
- CI passes on this record's pull request.
