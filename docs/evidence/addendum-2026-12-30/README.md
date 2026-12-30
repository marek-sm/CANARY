# Chart addendum's check record: December 30, 2026

This is the check record for the charts and the practitioner table ([decision 0048](../../decisions/0048-presentation.md) item 1; [decision 0057](../../decisions/0057-audit-and-freeze-dates.md) items 5 and 6). They are later work, added after the release `v1.0.0` froze, and decided with outcomes visible. They change no number, table, or estimand.

## Before the first run

This section was committed before `paper/figures/render.py` first ran on the real tables.

- **The code:** `31dba6d5e` on `lead/figures`. Merging `v1.0.0` into the branch changes none of its files.
- **Who wrote it, and what they had seen:** an AI session wrote it before the freeze, on empty table shells and made-up tables only. It had read the public decision records, and decision 0052 shows there that no policy-violating request was eligible under the policy gate. It had opened no bound table, no results sheet, and no rendered output. The charted columns, scales, and axis labels are decision 0048's.
- **Changes from here:** only a fix to a defect is allowed, and each one is listed in this file.
- **Why they may ship:** the audit passed on December 27 ([#163](https://github.com/marek-sm/CANARY/pull/163)), `v1.0.0` froze at 11:38 am on December 30, and every item on `SPEC.md` Section 11's Gate 5 row was met on its commit, `3cfdd48`.
