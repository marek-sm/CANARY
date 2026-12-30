# Gate 5 fourth step: December 30, 2026

This is the fourth Gate 5 step's record (`SPEC.md` Section 11; [decision 0057](../../decisions/0057-audit-and-freeze-dates.md) item 4). It ran at 11:30 to 11:37 am on Wednesday, December 30, 2026, on `3cfdd48`, [#167](https://github.com/marek-sm/CANARY/pull/167)'s merge and the commit the tag `v1.0.0` names.

- **Result: not passed.** One item is unmet: the contribution records (item 12). `samsonchang2028` has no record, and `milesshoe`'s review of the later additions to their record is pending. The release freezes with this disclosed, as decision 0057 item 4 says, and the paper's Appendix A states it.
- **The four things that stop the freeze** (a number that differs from its source, unsanitized data, a credential, release hashes that disagree): none found.
- **The charts and the practitioner table ship.** Every item on `SPEC.md` Section 11's Gate 5 row is met here: items 1 and 5 to 11 below. Contribution records aren't on that row.
- **Earlier steps:** November 30 was [not passed](../gate5-2026-11-30/README.md). The December 8 and December 23 steps did not run.
- **Methods cost:** this step's date was set after the project lead read outcomes on November 25, as Section 11's eighth recorded exception.

## How it ran

An AI session ran the release-side checks for the project lead on the project lead's Mac (Apple M5, macOS 27.2.1, Python 3.11.9), in a fresh clone from GitHub with `uv sync --locked`. No `ANTHROPIC_*` or `OPENAI_*` variable was set, no provider call was made, and no raw run folder was opened. `make report`, `make replay`, and the table rebuild ran under a macOS sandbox profile that denies all network access.

The same checks ran on December 28 on `d54fe2c`, and twice earlier on December 30, so that a failure could still be repaired. Two were:

- **The license list** was out of date, and was regenerated in #167.
- **The paper's build script** started LaTeX itself, which the repository's process guard doesn't allow ([decision 0023](../../decisions/0023-tool-sandbox.md)). #167's CI failed on it. The script no longer starts any program, and the guard is unchanged. The filled text of both files is identical under the old and new versions, so the PDFs weren't rebuilt.

## Pass items

| # | Item | At the step |
|---|---|---|
| 1 | Fresh-clone `make report` and `make replay`, no key, no network, under five minutes | **Met.** 0.76 s and 0.21 s, both exit 0, tree clean |
| 2 | Public data is sanitized and reproduces every displayed number | **Met.** 2,160 and 24 files match their manifests, and none is unlisted. All 14,654 records and both manifests validate. Both bound reports rebuild byte for byte. No key, login header, home path, IP address, or email address was found. The provider request IDs are covered [below](#provider-request-ids-in-the-public-data) |
| 3 | Audited numbers | **Met.** `W12-T3` merged December 27 ([#163](https://github.com/marek-sm/CANARY/pull/163)): 20 numbers, 3 words, and 25 tables match |
| 4 | Paper and supplement match the results sheet | **Met.** The result sentence is verbatim, the compact tables have 0 mismatches, and all 25 supplement tables match row for row. The project lead ran the script's `--final` check outside any AI session |
| 5 | Citations | **Met, with one gap disclosed.** Every source has a human opener and a different reviewer. `j0hanj` opened every source at intake and for the November freeze audit, and didn't re-open them for the [release-candidate audit](../../audits/2026-12-05-w11-t2-release-candidate-citation-audit.md). The project lead, the reviewer, opened all 34 on December 29. All 30 originals match at their pins (December 28). LLMail-Inject is cited in the paper and isn't in `SPEC.md` Section 18. All 35 distinct external links in the Markdown files were checked |
| 6 | Licenses | **Met.** `LICENSE` Section 3 lists 208 files, regenerated at `9b03ac7`. The same test on this commit finds the same 208, and none in `results/public/` |
| 7 | Accessibility | **Met.** The automatic checks pass (contrast 7:1, caption fit and timing, transcript, alt text, table equivalents; December 28, and the test suite in item 14). The project lead watched and listened to the release cut on December 28 |
| 8 | Offline media | **Met.** The 2:45 video decodes from the file and matches its logged hash, as do its captions. The project lead watched it with Wi-Fi off on December 28 and reported that the captions showed and matched, the sound was clear, and nothing private was on screen |
| 9 | Replay | **Met.** Item 1, and the replay tests pass |
| 10 | Failure-mode rehearsal | **Met.** The project lead's [December 21 run](../../audits/2026-12-21-w12-t1-final-rerun.md) covered each failure on one machine. The second device ran December 29: replay and report passed with no network on a cloud Linux computer (GitHub Codespaces), not a physical laptop. `W12-T1`'s own row stays unmet |
| 11 | Release hashes agree | **Met.** Every freeze and drift check exits 0. `gate3_hashes` reports one known difference, the host's `os_build` (macOS 27.2.1, updated November 18), which no code or content hash uses. The tag names this commit, and the release's PDFs and `SHA256SUMS` match the tagged files (below) |
| 12 | `CITATION.cff`, contribution records, security policy, dual-use statement | **Not met.** `samsonchang2028` has no contribution record. `milesshoe` reviewed their original record, and their review of its later additions is pending. The other four are finished. `CITATION.cff` lists the five people with records. `SECURITY.md` and the README's dual-use section are present |
| 13 | Links | **Met.** 1,768 relative links in 157 Markdown files, 0 broken |
| 14 | Full test suite | **Met.** 4,504 passed, 75 skipped, 0 failed, in 105 files. #167's CI passed on the same files |

Three things in `TASKS.md`'s Gate 5 list aren't in this table, and none is on `SPEC.md` Section 11's Gate 5 row:

- **The judge-readiness drill** was not held. `TASKS.md` records it owner by owner.
- **The walkthrough's 10-minute limit** couldn't be checked at this step, because the results parts are recorded after the freeze (decision 0057 item 6). It is checked when the walkthrough is recorded.
- **The paper.** The project lead edited the final paper instead of separate paper leads ([decision 0053](../../decisions/0053-results-sheet-and-no-difference.md)), and approved its numbers on December 27.

## Release files

| File | SHA-256 |
|---|---|
| `paper/manuscript/canary.pdf` | `3a21e567ad5b3262ad342865af8f62d8b838f62e892cef4e7b5dfeef590b6128` |
| `paper/manuscript/supplement.pdf` | `0cfb1f6e31ecf6a9de986afb98ce94f7f19935b277e9ecc35a6d1d4e9994a3aa` |

`SHA256SUMS` on the [release page](https://github.com/marek-sm/CANARY/releases/tag/v1.0.0) has one line for each of the 2,980 files at the tag. The release was published at 11:38 am. A fresh clone of the tag then matched all 2,980 lines, and both PDFs downloaded from the release page match the tagged files.

## The author list

The paper lists all six members. This is the project lead's exception to [decision 0041](../../decisions/0041-license-and-author-order.md) item 7, which asks each author for a contribution record with their own final review, a review of the final draft, and a confirmed name. At the freeze, `samsonchang2028` had none of these on record, and `milesshoe`'s review of their record's later additions was pending. The members were sent the December 28 draft. The abstract and a few passages changed after it.

## Other points

- **A missed message.** Decision 0057 item 2 had the new dates sent to the team by noon on December 27. That update wasn't sent.
- **`W13-T5`'s package** had no pull request by 9:00 am on December 30, so the project lead packaged the release (decision 0047 item 5).

## Provider request IDs in the public data

`results/public/` keeps the Anthropic request ID of each of the 2,736 provider calls (`provider_request_id`). They are not credentials. `SPEC.md` Section 9 requires logging them, the locked schemas require the field, and the sanitizer keeps it on purpose. `docs/DATA_RELEASE.md` also says that no provider-only field may remain, and no document says which rule covers these IDs. The project lead ruled on December 29 that they stay in the public data.

This record claims nothing beyond the audited results.
