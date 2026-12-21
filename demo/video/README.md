# CANARY demo video: pre-production

This folder prepares the two-to-three-minute captioned CANARY demo video (`SPEC.md` Section 14 item 3). The Devpost slide walkthrough reuses it ([decision 0048](../../docs/decisions/0048-presentation.md) item 2).

- **What it is.** Pre-production only: a shooting script, a run sheet, a capture plan, draft captions and transcript, alt text, and a media checklist. The project lead took this work under [decision 0050](../../docs/decisions/0050-lead-takes-missed-member-work.md) items 1 and 3: the `W9-T1` pre-production and the `W11-T5` accessibility support.
- **Who built it.** AI built it, from the [demo-wording record](../../docs/reviews/2026-11-30-demo-wording.md) and committed mock assets only. The project lead reviews it. No member reviewed it.
- **No result.** No study run folder, bound table, results-bearing manuscript, or rendered output was opened. No number from a study result appears here. The result segment, steps 6 and 7, is left for `W12-T1` to fill from generated outputs.
- **Mode C.** The video follows the record's online, asynchronous mode: recorded material only. Nothing runs live, and no hijack is staged.

## What `W12-T1` (Chace) still does

By 6:00 pm Monday, December 21:

- assembles the video from these files;
- fills the result segment from generated outputs only;
- times the captions after the final edit, starting from [`captions_draft.srt`](captions_draft.srt);
- finishes the transcript from [`transcript_draft.md`](transcript_draft.md); and
- runs the final tool and task test re-runs that `W12-T1`'s row names.

The SRT is an importable Variant A draft. Its times follow the run sheet and
must be retimed to the final audio. Replace the result placeholder only with
the generated material cleared for the release. The [media checklist](media_checklist.md)
records what can be checked before the final cut and what waits for it.

## Files

| File | What it holds |
|---|---|
| [`shooting_script.md`](shooting_script.md) | Segment table for steps 1–7, variants A (default) and B, the result segment, the cuts, points for the project lead, and the barred-words checklist |
| [`segment_structure.md`](segment_structure.md) | One-screen run sheet: order, timecodes, transitions, labels, terminal look, and the cut order rule |
| [`capture_plan.md`](capture_plan.md) | Commands to capture each frame from a fresh, no-key, no-network clone, what stays out of frame, and how to keep the recordings |
| [`transcript_draft.md`](transcript_draft.md) | Draft transcript, speaker-labelled, with silent frames and non-speech audio noted |
| [`captions_draft.srt`](captions_draft.srt) | Draft captions with provisional times; Chace retimes them |
| [`alt_text.md`](alt_text.md) | Alt text and a table equivalent for every frame |
| [`media_checklist.md`](media_checklist.md) | Release-candidate media checklist, each item with its owner |
| [`capture/replay_w7-t5.txt`](capture/replay_w7-t5.txt) | Plain-text copy of `make replay`'s output, the source of frames F1–F6 |
