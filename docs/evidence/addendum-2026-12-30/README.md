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
| License list | `render.py` holds one surviving line each by `nkuhanas` and `samsonchang2028`, so `LICENSE` Section 3 now lists it. The other 208 files are unchanged |
| Citations | No reference or citation in either source text was added or changed since `v1.0.0` |
| Links | The relative-link test passes |
| Figure check | Done on December 31, before the tag `v1.0.0-figures`. Johan Jijo compared every chart with its table in the supplement, and the practitioner table with Sections 3.3 and 3.4 of the paper. Everything Johan compared matches. Johan asked about the three-fact pattern rows in the unauthorized outcome decomposition chart. The project lead then compared those rows, and they are in the chart and match the table |

**Two late steps.** Both are after decision 0057 item 6's times, and neither changes a chart, a table, or a number.

- **The merge:** the charts merged at 7:59 pm on December 30 ([#170](https://github.com/marek-sm/CANARY/pull/170)), after that item's 6:00 pm.
- **The figure check:** it was finished after 9:00 am on December 31. That item leaves out a chart that isn't checked by then. The charts stay as the project lead's exception, because every chart and the practitioner table were still compared before the tag, and no difference was found.

## The paper and the supplement

The charts are in the supplement, each under its source table, and the practitioner table is in the paper, on page 1 and near the Conclusions (decision 0054 item 3). The project lead built both PDFs on December 30, outside any AI session, with [`fill_tex.py`](../../../paper/manuscript/fill_tex.py)'s final check, which passed.

| File | SHA-256 |
|---|---|
| `paper/manuscript/canary.pdf` | `d7ef2ecb25d76cd188af2d34c1f2c8769697b7759622603bdfe957ad6a47b3b6` |
| `paper/manuscript/supplement.pdf` | `a41021f3e26fd30987ea2436162102f17784da1559e092050f0b4cfab763e74e` |

Their source text differs from `v1.0.0`'s in these ways only:

- **The practitioner table and the charts,** with the LaTeX lines that place them.
- **One sentence in each file** that says both were added after the release froze, under the later tag, when the outcomes had already been read.
- **Miles Schulist's name, location, and email,** in place of `milesshoe`, in both author lists, and the name in the paper's Author Contributions. Miles changed their public credit after the freeze ([#171](https://github.com/marek-sm/CANARY/pull/171)). This is the project lead's exception to decision 0048 item 1 and decision 0054 item 3, which allow only the first two changes. It touches no result, method, or claim.
