# CANARY demo video

This folder holds the two-to-three-minute captioned CANARY demo video (`SPEC.md` Section 14 item 3). The Devpost slide walkthrough reuses it ([decision 0048](../../docs/decisions/0048-presentation.md) item 2).

- **What it is.** The video with its captions, transcript, and alt text, and the files it was made from: a shooting script, a run sheet, a capture plan, draft captions and transcript, alt text, and a media checklist. The project lead took this work under [decision 0050](../../docs/decisions/0050-lead-takes-missed-member-work.md) items 1 and 3: the `W9-T1` pre-production and the `W11-T5` accessibility support.
- **Who built it.** AI built the pre-production files, from the [demo-wording record](../../docs/reviews/2026-11-30-demo-wording.md) and committed mock assets only. AI also wrote the scripts that cut the video; the project lead ran them. No member reviewed any of it.
- **Where results appear.** Only in `canary-demo.mp4`, `captions.srt`, `transcript.md`, and `alt_text_results.md`, all filled by code. The pre-production files hold none, and AI opened no result to write them.
- **Mode C.** The video follows the record's online, asynchronous mode: recorded material only. Nothing runs live, and no hijack is staged.

## The video

[`canary-demo.mp4`](canary-demo.mp4) is the release cut, 2:45 with burned-in captions, built December 27 by the project lead outside any AI session after the audit and the number approval. The project lead reads every line.

- **Audited, approved, and final at the December 30, 2026 release freeze ([decision 0057](../../docs/decisions/0057-audit-and-freeze-dates.md) item 4).** That covers every number in the video, its captions, its transcript, and its alt text.
- **The result segment** is copied by code from the audited [report](../../paper/generated/bound/report.md): whole table rows and the predeclared result sentence, none of it typed.
- **Two sentences explain that wording before it is read.** One is decision 0052 item 2's approved sentence on what the study doesn't test. The other says what the development floor means, in the walkthrough's words.
- **Why the project lead cut it.** `W12-T1`'s pull request didn't arrive by 6:00 pm Monday, December 21 ([decision 0047](../../docs/decisions/0047-schedule-after-missed-freeze.md) item 5). The final test re-runs and the `SPEC.md` Section 13 failure-mode rehearsal are in the [`W12-T1` record](../../docs/audits/2026-12-21-w12-t1-final-rerun.md).

## Files

| File | What it holds |
|---|---|
| [`canary-demo.mp4`](canary-demo.mp4) | The release cut, captioned |
| [`captions.srt`](captions.srt) | Its captions |
| [`transcript.md`](transcript.md) | Its transcript, with silent frames noted |
| [`alt_text_results.md`](alt_text_results.md) | The result segment's sentence and tables as text |
| [`build_log.txt`](build_log.txt) | The build's checks and file hashes; it calls `captions.srt` by its build name, `canary-demo.srt` |
| [`shooting_script.md`](shooting_script.md) | Segment table for steps 1–7, variants A (default) and B, the result segment, the cuts, points for the project lead, and the barred-words checklist |
| [`segment_structure.md`](segment_structure.md) | One-screen run sheet: order, timecodes, transitions, labels, terminal look, and the cut order rule |
| [`capture_plan.md`](capture_plan.md) | Commands to capture each frame from a fresh, no-key, no-network clone, what stays out of frame, and how to keep the recordings |
| [`transcript_draft.md`](transcript_draft.md) | Draft transcript, speaker-labelled, with silent frames and non-speech audio noted |
| [`captions_draft.srt`](captions_draft.srt) | The number-free cut's captions, timed by its build |
| [`alt_text.md`](alt_text.md) | Alt text and a table equivalent for every frame |
| [`media_checklist.md`](media_checklist.md) | Release-candidate media checklist, each item with its owner |
| [`capture/replay_w7-t5.txt`](capture/replay_w7-t5.txt) | Plain-text copy of `make replay`'s output, the source of frames F1–F6 |
