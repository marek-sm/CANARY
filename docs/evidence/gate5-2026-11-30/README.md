# Gate 5 step: November 30, 2026

This is the Gate 5 step's record (`TASKS.md`, "Gate 5 and release"; `SPEC.md` Section 11). It ran on Monday, November 30, 2026, by its 11:59 pm deadline under [decision 0043](../../decisions/0043-gate4-and-demo-day-dates.md), on `main` at `da4bbe2`.

- **Gate 5 is not passed on November 30.** Most pass items are unmet, because the member work they need isn't on `main`.
- **No member pull request or branch has appeared since [#123](https://github.com/marek-sm/CANARY/pull/123)** (`W9-T5`, opened the evening of November 22, still open and unmerged).
- **The `SPEC.md` Section 11 Gate 5 response starts** (see [Outcome](#outcome)).
- **This record holds no estimate, count, or rate.** It records only pass or fail lines, exit codes, file hashes, file counts, and times.

Result line for `STATUS.md`: Not passed on November 30; most pass items are unmet because their member work isn't on `main`, and the Section 11 Gate 5 response starts.

## How it ran

- **Commit:** `da4bbe2` (`da4bbe20e7cf81feeff2860dca81f32badd2de92`, [#130](https://github.com/marek-sm/CANARY/pull/130)'s merge, which added `LICENSE`). `origin/main` was still `da4bbe2` at 9:47 pm.
- **Release-side checks:** an AI session ran them for the project lead, in a clean worktree of `da4bbe2` on the project lead's Mac, before 10:00 pm Pacific. Each command and its output is in [`checks.txt`](checks.txt).
  - The session never opened a run folder, a bundle, or a generated output, and never ran `make report` or `analysis/lead_outputs.py`.
  - It made no provider call. The CANARY commands it ran had no `ANTHROPIC_*` or `OPENAI_*` variable set. `make replay` also ran under a macOS sandbox profile that denies all network access.
  - Its only network use was read-only GitHub queries about the repository (pull requests, branches, and one setting), with no CANARY tool involved.
- **Fresh-clone `make report` and `make replay`:** the project lead runs these on his Mac, outside any AI session, with no key and no network, because `make report` is the results path and stays outside any AI session. His results are in [Fresh-clone run](#fresh-clone-run).

## Fresh-clone run

The project lead ran this outside any AI session.

| Field | Value |
|---|---|
| Machine | The project lead's MacBook Air, macOS 27.2.1 (build 26B131), CPython 3.11.9 |
| Clone path and commit | A new `mktemp -d` folder (`/var/folders/…/T/tmp.Md5eh9QBgW/CANARY`), fresh `git clone` and `git checkout da4bbe2`, then `uv sync --locked` (26 packages); `git rev-parse HEAD` printed `da4bbe20e7cf81feeff2860dca81f32badd2de92` |
| Key absent | Yes; `env \| grep -c -E '^(ANTHROPIC\|OPENAI)_'` printed 0 |
| Network off | Wi-Fi turned off after `uv sync --locked`, before the key check and both targets |
| `make report`: start and end time, wall clock, exit code | November 30, about 10:20 pm Pacific; 0.382 s wall clock; completed without error. It ran `analysis.report_shells`, `analysis.lead_outputs`, `analysis.report_shells --check`, `analysis.output_pipeline_freeze --check`, and `analysis.report`. With no bundle on this commit it renders empty shells |
| `make replay`: start and end time, wall clock, exit code | November 30, about 10:20 pm Pacific; 0.081 s wall clock; completed without error. It replayed `demo/recorded/w7-t5` (`dev-001:C2:attack`, `D0_BASELINE`, mock provider, labelled `RECORDED TRACE`, development and excluded, illustrative only) |
| `git status --short` after both | Empty |
| Both under five minutes, no key, no network | Pass on `da4bbe2` |

On `da4bbe2`, `results/public/` holds only `.gitkeep`. So `make report` has no bundle to read and renders the empty shells (`analysis/report.py` with no records argument). A pass shows that the pipeline runs offline. It doesn't show that any released number reproduces, which is a separate pass item, unmet below.

## Pass items

Statuses: **pass**, **fail** (checked, and it fails), and **unmet** (its input isn't on `main`).

### 1. Fresh-clone `make report` and `make replay`, no key, no network, under five minutes

**Pass on `da4bbe2`, not yet for the release.** See [Fresh-clone run](#fresh-clone-run). Both targets ran from a fresh clone with no key and no network, in under a second each. On this commit there is no bound bundle, so `make report` renders empty shells, and `make replay` plays the development fallback trace. Proving it on the release candidate, with bound outputs, is `W12-T3`'s (Samson), checked again at the second Gate 5 step; its pull request isn't open.

What the AI session ran, which isn't a fresh clone:

- `make replay` exited 0 twice, in 0.13 s and 0.10 s, with the network denied. It replays the staged `W7-T5` fallback in `demo/recorded/w7-t5`, the Makefile's default, which uses no results.
- The Makefile calls `python3` for `replay`. The session ran it with the project's virtual environment first on `PATH`. On a fresh clone, `uv sync --locked` must run first.

### 2. Demo runtime based on the organizer-confirmed slot, no duration invented

**Unmet.** The organizers confirmed the date and time on November 21 (decision 0043), but no slot length or time limit is confirmed (`STATUS.md`, event inputs; `docs/DEMO_DESIGN.md`). No duration is invented on `main`. The project lead owns asking the organizers.

### 3. Replay, offline video, transcript, captions, accessibility, and failure-mode checks

**Unmet.**

- **Replay:** the staged fallback replays (item 1). The generated artifacts aren't integrated into the demo and replay, because `W11-T5` (Miles) isn't on `main`.
- **Video, transcript, captions:** only `demo/caption_scaffold.md` and `demo/transcript_scaffold.md` exist. The finished video and transcript are `W12-T1` (Chace), and T5's captions and offline media are `W12-T5` (Miles).
- **Accessibility:** `make demo-example-check` exited 0, so the committed accessible example is current. The release-candidate accessibility support is `W9-T5` (#123, open), `W11-T5`, and `W12-T5` (Miles).
- **Failure-mode rehearsal:** `runner/rehearsal.py` exists, but no rehearsal record is on `main`. `W12-T1` (Chace) owns the `SPEC.md` Section 13 rehearsal.

### 4. Public results contain only sanitized release data and reproduce every displayed number

**Unmet.** `results/public/` holds only `.gitkeep`. The approved results aren't bound (`W11-T3`, Samson), and the numerical-claim audit and release-manifest binding aren't done (`W12-T3`, Samson). No bound output or draft number is on `main` for the project lead's 9:00 pm number approval.

### 5. License, `CITATION.cff`, contribution consent, security policy, links, hashes, and tag agree

**Fail.** Each part:

| Part | Status | Evidence on `da4bbe2` |
|---|---|---|
| `LICENSE` unlicensed-file list | Pass at this commit | `LICENSE` Section 3's command, run against `da4bbe2`, found 205 of 729 tracked files. The list is identical to Section 3's 205 entries (`diff` empty). `LICENSE` names `50ab9a4` (728 files); the one added file is `LICENSE` itself. It must be regenerated again against the release commit before the tag (decision 0041) |
| `THIRD_PARTY_NOTICES.md` | Present | Not audited here. The release-candidate license audit is `W12-T2` (Johan) |
| `CITATION.cff` | Fail | No such file. `W11-T5` (Miles) commits it from the lead's author order and the W9 consents |
| Contribution records and consent | Fail | `docs/contributions/` has records for 4 of 6 contributors: `Dhruv235`, `j0hanj`, `marek-sm`, and `nkuhanas`. `milesshoe` and `samsonchang2028` have none. `nkuhanas`'s record says the contributor hasn't reviewed it. The W9 consent and attribution language (`W9-T1` to `W9-T4`) isn't on `main`. Each member updates their own record (`TASKS.md`, standing duty); `W12-T5` (Miles) verifies them and `W13-T5` confirms them |
| `SECURITY.md` | Pass | Present, with a private reporting route, the authorized-testing boundary, and the credential-exposure procedure. GitHub private vulnerability reporting is on (`{"enabled":true}`), so its private route exists (decision 0045) |
| Dual-use and containment statement | Unmet | `SPEC.md` Section 15 requires it in the README and the paper. `README.md` has a "Safety boundary" section but no dual-use explanation. `W13-T4` (Dhruv) adds it to the README first screen, due 6:00 pm Tuesday, December 1. The paper's is the paper leads' |
| Links | Fail, minor | An offline check of every relative link in the 112 tracked Markdown files found 2 broken of 1,011 (see [Findings](#findings)). External links weren't checked, because the check makes no network call |
| Hashes | Pass for the frozen inputs | `make freeze-check`, `make defense-freeze-check`, `make output-freeze-check`, and `make engineering-report-check` each exited 0. `python -m analysis.gate3_hashes --check protocol/active.json` exited 1 with one problem only: `host_environment.os_build`, because macOS updated itself to 27.2.1 on November 18 (Gate 4 record). Every code and content hash it computes agrees |
| Release manifest and tag | Unmet | No release manifest and no tag exist. The manifest binding is `W12-T3` (Samson). The tag comes at the release freeze |

### 6. Paper leads' handoffs and drafting; the project lead's approvals

**Unmet.** The paper leads' results-bearing draft (due 6:00 pm November 28) and final manuscript draft (due 6:00 pm November 30) aren't on `main`. `W12-T3`'s audit of the draft (Samson) and `W12-T4`'s claim boundaries (Dhruv) aren't on `main` either. The project lead's 6:00 pm claim-language approval comes from `W12-T4`'s handoff. `W9-T5`'s handoffs (#123) are open, unmerged.

### 7. Judge-readiness drill

**Not checked at this step.** Decision 0043 checks it at the release freeze. The drill runs 7:00 pm Tuesday, December 1, with a make-up at 10:00 am December 2.

## Outcome

Gate 5 is not passed on November 30. The failed and unmet items, with their owning slices:

| Item | Owning slices |
|---|---|
| 1. Fresh-clone report and replay | Pass on `da4bbe2` (no bundle yet); the release-candidate proof is `W12-T3` (Samson) |
| 2. Demo runtime | Project lead (organizer input) |
| 3. Replay, video, transcript, captions, accessibility, rehearsal | `W11-T5`, `W12-T5`, `W9-T5` (Miles); `W12-T1` (Chace) |
| 4. Public results | `W11-T3`, `W12-T3` (Samson) |
| 5. `CITATION.cff`, consent, dual-use statement, links, manifest, tag | `W11-T5`, `W12-T5` (Miles); `W9-T1` (Chace), `W9-T2` (Johan), `W9-T3` (Samson), `W9-T4` (Dhruv); `W13-T4` (Dhruv); project lead (links, tag) |
| 6. Paper | Paper leads; `W12-T3` (Samson); `W12-T4` (Dhruv) |

The work these items wait on also includes `W11-T1` (Chace), `W11-T2` and `W12-T2` (Johan), and `W11-T4` (Dhruv), none of which is on `main`.

**The Section 11 Gate 5 response (`SPEC.md` Section 11) starts.** It reads, word for word: "stop all feature and data-producing work. Repair only reproducibility, replay/video reliability, report correctness, accessibility, citations, attribution, and release packaging; remove any broken optional artifact."

Its categories are:

- reproducibility;
- replay and video reliability;
- report correctness;
- accessibility;
- citations;
- attribution;
- release packaging;
- removing any broken optional artifact.

Decision 0046, proposed the same night, keeps this step and the response's content word for word. It lengthens the response window to Tuesday, December 8, adds a second Gate 5 step at 11:59 pm that night with the same pass items, and moves the release freeze to noon on Thursday, December 10. **Methods cost:** the project lead read the results on November 25, when the final supported-results decision was made, so the longer window and the second step were decided after outcomes were read. They are the same for any outcome. `SPEC.md` Section 11 calls for outcome-blind responses, and the paper and the research mentor's correction disclose this. Until decision 0046 merges, decision 0043's window stands: one day, Tuesday, December 1, with fixes going to the project lead.

## Findings

Each defect the release-side checks found, with the slice it goes to:

1. **`CITATION.cff` is missing.** `W11-T5` (Miles).
2. **Two contributors have no contribution record** (`milesshoe`, `samsonchang2028`), and `nkuhanas`'s record is unreviewed by its contributor. Each member's own record (standing duty); `W12-T5` (Miles) verifies.
3. **The README has no dual-use explanation** (`SPEC.md` Section 15). `W13-T4` (Dhruv).
4. **Two broken self-links.** `docs/decisions/0040-gate3-late-step.md` line 120 and `docs/decisions/0042-gate4-late-evidence.md` line 81 each quote the sentence they add to `SPEC.md`, with its root-relative link `docs/decisions/…`. From inside `docs/decisions/` that path doesn't resolve. The sentences in `SPEC.md` resolve. Project lead.
5. **The host's `os_build` differs from `protocol/active.json`** (known since the Gate 4 record). It doesn't affect any code or content hash. `paid_run record` on this host still needs checking before the live-first gate. Project lead.
6. **The `LICENSE` list names `50ab9a4`.** It matches at `da4bbe2`, but must be regenerated against the release commit. Project lead (decision 0041).

This record claims nothing about what any estimand shows.

## December 11: the second step did not run

Added on Friday, December 11, 2026 under [decision 0047](../../decisions/0047-schedule-after-missed-freeze.md) (DEV-0012). The text above is unchanged.

- **The second Gate 5 step, due 11:59 pm Tuesday, December 8 under [decision 0046](../../decisions/0046-gate5-response-window.md), did not run.** With no bound or audited work on `main`, there was nothing to run it on.
- **Gate 5 stands not passed.** The November 30 step was not passed, and the December 8 step did not run. No claim may say a December 8 step ran or a December 10 freeze happened.
- **On December 11, `main` was `2d5acf7`** ([#136](https://github.com/marek-sm/CANARY/pull/136), December 5), and nothing had merged since.

What decision 0046 dated from December 2 to December 10, and what happened:

| Due under decision 0046 | Item | What happened |
|---|---|---|
| Wed Dec 2, 6:00 pm | `W9-T1`, `W9-T2`, `W9-T4`, `W9-T5` and the W9 publication consents | `W9-T5` ([#123](https://github.com/marek-sm/CANARY/pull/123)) merged 10:53 am December 3. `W9-T4` ([#134](https://github.com/marek-sm/CANARY/pull/134)) opened 4:14 pm December 3 and `W9-T2` ([#137](https://github.com/marek-sm/CANARY/pull/137)) 6:09 pm December 5; neither has merged. `W9-T1` has no pull request |
| Thu Dec 3, 6:00 pm | `W11-T1`, `W11-T2`, `W11-T4` merged | `W11-T4` ([#135](https://github.com/marek-sm/CANARY/pull/135)) opened as a draft 7:07 pm December 3; `W11-T2` ([#138](https://github.com/marek-sm/CANARY/pull/138)) opened 6:10 pm December 5; neither has merged. `W11-T1` has no pull request |
| Sat Dec 5, 6:00 pm | `W11-T3` binds; `W11-T5` integrates; `W12-T4`'s boundaries | None arrived |
| Sun Dec 6, 6:00 pm | The paper leads' results-bearing draft; the weekly rollup | Neither arrived. The December 6 rollup was written late, on December 11, with decision 0047 |
| Mon Dec 7 | `W12-T3`'s audit; the other W12 pull requests | None opened |
| Tue Dec 8 | The final manuscript; the project lead's claim-language and number approvals; W12 merged; 11:59 pm: the second Gate 5 step | None happened. With no bound or audited work, there was nothing to approve, and the second Gate 5 step did not run |
| Wed Dec 9 | The one-day response; `W13-T4`'s README first screen; the drill; the dress-rehearsal recording | None happened |
| Thu Dec 10 | The make-up drill; noon: the release freeze; the live-first gate; the confirmation-hardware rehearsal | None happened. No tag exists |

**What happens next.** The Section 11 Gate 5 response, unchanged in content, applies through the freeze. A **third Gate 5 step** runs at 11:59 pm Wednesday, December 23, on the repaired work, with the same pass items, under decision 0047. A failed third step gets a one-day response on Thursday, December 24, with fixes going to the project lead, and the release freezes by noon on Saturday, December 26. **Methods cost:** the third step and the new freeze were decided after the project lead read outcomes on November 25, as Section 11's sixth recorded exception. They would be the same for any outcome.

This addendum claims nothing about what any estimand shows.

## December 26: the third step did not run

Added on Saturday, December 26, 2026 under [decision 0057](../../decisions/0057-audit-and-freeze-dates.md) (DEV-0022). The text above is unchanged.

- **The third Gate 5 step, due 11:59 pm Wednesday, December 23, did not run,** and neither did its December 24 response. `W12-T3`'s audit pull request hadn't opened, so there were no audited numbers to check.
- **Gate 5 stands not passed.** No claim may say a December 23 step ran or a December 26 freeze happened.
- **What happens next.** A fourth step runs by noon Wednesday, December 30, on the commit the release tag will name, with the same pass items. The release freezes by the same time, and an unmet item is recorded as unmet and disclosed. **Methods cost:** both dates were set after the project lead read outcomes on November 25, as Section 11's eighth recorded exception. They would be the same for any outcome.

This addendum claims nothing about what any estimand shows.
