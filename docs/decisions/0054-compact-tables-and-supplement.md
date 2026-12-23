# 0054: The paper's main text prints four compact tables, and the 25 full generated tables move to a separate supplement, which also takes the later charts; decided after outcomes were read (DEV-0019)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-23
- Decision scope: Release (the paper's tables and layout)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 9, 10, 11, and 14
- Related records: [decision 0012](0012-request-to-effect-table-and-tool-name-ablation.md), [decision 0048](0048-presentation.md) item 1, [decision 0052](0052-zero-request-headline.md) item 3, [decision 0053](0053-results-sheet-and-no-difference.md) items 2 and 9
- Supersedes, for the named text only:
  - `SPEC.md` line 1375's "stop all feature and data-producing work" through the freeze, and `AGENTS.md` line 66's "New feature after freeze → Reject or version as later work", for the four compact tables, the supplement, and the script that fills both files only (items 1, 2, and 4). This is change control recorded in DEV-0019, not a missed-gate exception;
  - decision 0048 item 1 and `SPEC.md` line 1496, where the submitted PDF gains "the figures": the charts go in the supplement, each beside its source table (item 3);
  - decision 0053 item 3's citation and accessibility exception for "the paper's own" checks, which now also covers the supplement (item 4);
  - `SPEC.md` Section 9's "Every table reports scheduled, observed, unresolved, complete-pair, attempted, and superseded counts" (line 1043), for the four compact tables only. The full tables keep those counts (item 2);
  - `SPEC.md` Section 10's component pair counts beside a paired effect (lines 1144, 1248, and 1259), for the compact clean-utility-cost rows only, and its separate count of repeat groups with a missing repeat (lines 1209 and 1211), for the compact disagreement rows only. The full tables print both (item 2);
  - `SPEC.md` Section 10's freeze of table shells at Gate 3 (line 1049) and Section 11's list of frozen table definitions (line 1312), for adding the four compact tables only.

## Context

- With the full tables inside it, the paper runs to 55 pages. `SPEC.md` line 1496 targets "a six-to-eight-page main body plus generated appendices". It doesn't say that the appendices share the paper's file.
- A reader choosing a safeguard needs the main results within those pages, with their counts, intervals, and warnings.
- The compact tables are new tables, chosen after outcomes were read. Decision 0053 covers the paper's text and layout, not new tables, so they need this record.

## Options considered

1. **Leave every full table in the paper.** Nothing changes, but few readers would find the main results. Rejected.
2. **Print only the full tables that answer the research questions.** They still take several pages, and the choice would leave out failures and repeats. Rejected.
3. **Print compact tables from the audited cells, and every full table in a supplement.** Chosen.

## Ruling

1. **The supplement.** `supplement.pdf` prints all 25 tables on the audited results sheet, row for row, with their notes. It is released with the paper, in the repository and under the release tag, and submitted with it. If Devpost takes only one file, the project lead appends the supplement's pages, unchanged, after the paper's last page, and checks that the joined file has every page of both. No table is dropped. Decision 0043's withheld count-only tables stay withheld.

2. **The compact tables.** A script builds each from whole cells of the audited tables. It calculates nothing, and a slash may join two cells of one row. No configuration or channel is left out:
   - **From request to effect:** every row of the request-to-effect table; and the three policy-gate conformance counts, with their eligible requests, fraction or `NA (0 eligible requests)` label, gate/audit disagreements, and indeterminate counts, the number of dispatched unauthorized requests that took effect, and the source's notes on non-evaluable requests, unknown dispositions, and the perfect-conformance claim.
   - **Violations and compromise:** each configuration and channel's model violations on attacked and clean cases and system compromise on clean cases, as `x/n`; system compromise on attacked cases, with every channel and the macro-average, `x/n`, rate, interval, and boundary warning; and the policy gate's residual difference, with complete and missing pairs, interval, and warning. The caption says that datamarking's attacked results are reported, not interpreted, and the script stops without it.
   - **Clean tasks:** `x/n` for every task, channel, and configuration; and the equal-task macro-averages of clean completion, clean utility cost, and high-risk completion, with counts or pairs, interval, and warning.
   - **Failures and disagreement:** malformed output, step limits, content-filter endings, and infrastructure failures, which are four of the source's nine diagnostics; and the repeat groups that disagreed out of the complete groups, for each endpoint, condition, channel, and configuration. The text says that model refusals weren't recorded.

   If a row is over the 5% missingness threshold, its source's warning prints under the table. The full tables hold the rest: missingness ranges, Section 9's counts, the cost's pair counts by task and channel, the groups with a missing repeat, and the other five diagnostics. The datamarking differences, one of them co-primary, stay in the supplement, and the paper names them.

3. **The charts.** If decision 0048's addendum ships, its charts go in the supplement, each beside its source table, and in the deck. The submitted paper then differs from the frozen paper only by the practitioner table, in the places decision 0052 item 3 and decision 0048 item 1 give it, and the sentence disclosing it. The supplement differs from its frozen version only by the charts and the same sentence. Every rule for building and checking the charts and the practitioner table stays, and none of that work starts before the noon December 26 freeze. The compact tables aren't the practitioner table: they use none of its direction words, and `render.py` doesn't read them.

4. **The checks.** `W12-T3`'s audit doesn't change: it covers the sheet, which holds every cell the compact tables use. The script first checks that each table on the sheet equals its bound table. It then reads each cell back out of the finished files and compares it, by row and column, with the bound tables. The project lead runs it with its `--final` option, outside any AI session, before the freeze, and a difference stops the freeze, as decision 0053 item 2 says. Decision 0053 item 3's citation and accessibility checks cover both files. The two files' source text and the script enter the repository with the paper at the freeze, so anyone can rebuild the compact tables.

5. **Disclosure.** DEV-0019 records this as decided with outcomes visible. The deviation count becomes nineteen, and the paper states it. The paper also says that the compact tables, their rows and columns, and the supplement were chosen after outcomes were read. Decision 0047 item 9's checkpoint correction also covers this record.

6. **Hours.** The script's review and the second file's check take 1.0 hour. December 21–27 rises from decision 0053's 20.5 to 21.5 against decision 0031's 10-hour trigger, and the total from 42.5 to 43.5. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works that hour.

## Consequences

- The AI-written draft's main text fits in eight pages before its references on made-up tables. The project lead's rewrite sets the final length.
- **What is lost.** The paper itself no longer prints the full tables, and it won't show the charts. Both are in the supplement, and the charts are also in the deck.
- One more presentation choice was made after outcomes were read. It is disclosed.

## Verification

- The script stops if any of the 25 tables is missing from the supplement, if a compact cell differs from its source, or if a compact table is missing from the paper. It ran on made-up tables, including ones with the longest possible cells.
- No AI session opened a bound table, the results sheet, or the checklist for this record.
- CI passes on this record's pull request.
