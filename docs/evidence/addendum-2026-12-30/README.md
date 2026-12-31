# Chart addendum's check record: December 30, 2026

This is the check record for the charts and the practitioner table ([decision 0048](../../decisions/0048-presentation.md) item 1; [decision 0057](../../decisions/0057-audit-and-freeze-dates.md) items 5 and 6). They are later work, added after the release `v1.0.0` froze, and decided with outcomes visible. They change no number, table, or estimand.

## Before the first run

This section was committed before `paper/figures/render.py` first ran on the real tables.

- **The code:** `31dba6d5e` on `lead/figures`. Merging `v1.0.0` into the branch changes none of its files.
- **Who wrote it, and what they had seen:** an AI session wrote it before the freeze, on empty table shells and made-up tables only. It had read the public decision records, and decision 0052 shows there that no policy-violating request was eligible under the policy gate. It had opened no bound table, no results sheet, and no rendered output. The charted columns, scales, and axis labels are decision 0048's.
- **Changes from here:** only a fix to a defect is allowed, and each one is listed in this file.
- **Why they may ship:** the audit passed on December 27 ([#163](https://github.com/marek-sm/CANARY/pull/163)), `v1.0.0` froze at 11:38 am on December 30, and every item on `SPEC.md` Section 11's Gate 5 row was met on its commit, `3cfdd48`.

## The first run

- **Who and when:** the project lead ran `render.py` once, at 12:20 pm on December 30, at `b7f2216`, outside any AI session. Its inputs were `paper/generated/bound/lead_outputs.md`, `paper/generated/bound/report.md`, and `paper/results-sheet.md`.
- **Output:** 18 charts, and the practitioner table as Markdown and as SVG, in [`paper/figures/svg/`](../../../paper/figures/svg/). The hero figure isn't drawn, because no request was eligible (decision 0052 item 3).
- **Repeat:** before this was committed, the same command wrote the same files byte for byte into an empty folder.
- **Changes to the code since `31dba6d5e`:** none.

## Checks

| Item | Result |
|---|---|
| Accessibility | Every SVG has a title and a description. Each chart's table equivalent is its source table |
| Offline | No SVG holds a raster image or loads anything from the web |
| Licenses | Source Sans 3 ships with its SIL Open Font License, [`OFL-SourceSans3.txt`](../../../paper/figures/fonts/OFL-SourceSans3.txt) |
| Links | The relative-link test passes |
| Figure check | Not done yet. It is due by 9:00 am on December 31, before the tag `v1.0.0-figures` |

The charts go in the supplement and the practitioner table in the paper (decision 0054 item 3). That pull request follows this one.
