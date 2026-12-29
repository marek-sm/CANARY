# CANARY demo video: release-candidate media checklist

> **Pre-production for `W11-T5`**, AI-built under [decision 0050](../../docs/decisions/0050-lead-takes-missed-member-work.md) item 1, with no result. Items come from [`../offline_media_plan.md`](../offline_media_plan.md), "Verification before release", and `SPEC.md` Section 14: required artifact 3, the accessibility list, and the mandatory limitations. `W12-T1` missed December 21, so the project lead checks the video.

## The video

| # | Check | Owner |
|---|---|---|
| 1 | Length is two to three minutes (`SPEC.md` Section 14 item 3) | Project lead (`W12-T1` fallback) |
| 2 | Plays offline from the exported file, with captions, with no stream or web player | Project lead (`W12-T1` fallback) |
| 3 | Story order 1–7 is intact; no never-cut item is missing ([`segment_structure.md`](segment_structure.md#cut-order-rule)) | Project lead (`W12-T1` fallback) |
| 4 | Every trace frame says `RECORDED TRACE`; nothing recorded is called live | Project lead (`W12-T1` fallback) |
| 5 | Every frame of the `w7-t5` trace says `MOCK` and `ILLUSTRATIVE — NOT STATISTICAL EVIDENCE` | Project lead (`W12-T1` fallback) |
| 6 | No hijack is staged. Steps 3–5 show only what a committed trace records | Project lead (`W12-T1` fallback) |
| 7 | The step 6 table and the step 7 result sentence come from generated outputs, never typed | Project lead (`W12-T1` fallback) |
| 8 | The tier-appropriate frozen aggregate result is in the video (`SPEC.md` Section 14 item 3) | Project lead (`W12-T1` fallback) |
| 9 | Step 7's limitation is spoken and shown | Project lead (`W12-T1` fallback) |
| 10 | No word from the barred list appears in speech, captions, or on screen ([`shooting_script.md`](shooting_script.md#words-the-demo-never-uses)), and the `DISPLAY LABEL` line is out of frame | Project lead (`W12-T1` fallback) |
| 11 | No credential, personal data, username, host path, provider-only metadata, restricted payload, or unsanitized run record is in frame | Project lead (`W12-T1` fallback) |
| 12 | Unknown evidence is spoken and shown as unknown, never as false | Project lead (`W12-T1` fallback) |
| 13 | Raw recordings and the capture log are kept unchanged ([`capture_plan.md`](capture_plan.md)) | Project lead (`W12-T1` fallback) |
| 14 | The end card's credit line uses only names from each member's own credit line, and no other name | Project lead (`W12-T1` fallback) |

## Captions and transcript

| # | Check | Owner |
|---|---|---|
| 15 | Spoken words match the edited transcript, word for word | Project lead (`W12-T1` fallback) |
| 16 | The SRT imports as a caption track and all cues are timed against the final edit | Project lead (`W12-T1` fallback) |
| 17 | Captions identify the speaker and any meaningful non-speech audio | Project lead (`W12-T1` fallback) |
| 18 | Captions keep lines short (about 42 characters, two lines at most) and stay on screen long enough to read | Project lead (`W12-T1` fallback) |
| 19 | The transcript's result segment holds the generated sentence, not the placeholder | Project lead (`W12-T1` fallback) |

## Frames and alt text

| # | Check | Owner |
|---|---|---|
| 20 | Every frame has alt text, and every frame that shows a table or timeline has a table equivalent ([`alt_text.md`](alt_text.md)) | `W12-T5` (Miles), on `W12-T1`'s edit |
| 21 | The result table's caption, alt text, and table equivalent come from the same frozen sanitized bundle as the table | Project lead (`W12-T1` fallback) with `W12-T5` (Miles) |
| 22 | Color is never the only carrier of meaning; contrast is checked; no flashing; captions leave state labels and counts visible | `W12-T5` (Miles) |

## Reproducibility

| # | Check | Owner |
|---|---|---|
| 23 | `make replay` and `make report` run from a fresh clone with no key and no network (`W12-T3`'s proof) | Project lead, from `W12-T3`'s record |
| 24 | The capture log's commit matches the release candidate, or the difference touches no replayed file | Project lead (`W12-T1` fallback) |

## Before the release package

| # | Check | Owner |
|---|---|---|
| 25 | The project lead approves every result, number, and limitation in the video before it enters the release package | Project lead |
| 26 | Variant A or B is recorded, and, under variant B, the added trace is labelled with its real provider and run and comes from no study run folder | Project lead |
| 27 | The points in [`shooting_script.md`](shooting_script.md#points-for-the-project-lead) are settled | Project lead |
| 28 | Step 3's spoken line about the official model plays over a frame labelled as the mock trace, never as an official-model run (shooting script point 5) | Project lead |

## W12-T5 preflight

Use the SRT, transcript, and frame descriptions to check the accessible text
on the number-free cut. On the exported clip, check cue timing against the
narration, then play with sound off to check the end card, cropped replay
labels, contrast, and text size. Record the clip and transcript versions with the
[playback and packaging checks](../offline_media_plan.md#verification-before-release).

On December 20 (`b51adb8`), the final clip and the release tables were still
absent from `main`. Final frame checks and result captions need the actual
export. Use only the result text cleared under the updated
[audit schedule](../../docs/decisions/0049-headline-generator-and-late-sources.md).

## Checked on the December 21 number-free cut

The project lead built this cut for `W12-T1`. The build checks these itself and refuses a release cut that fails any of them:

- the replay output is identical to the committed capture;
- captions equal the spoken text, fit two lines of 43 characters, stay up at least 0.8 seconds, and don't overlap;
- every text and background pair is at 7:1 contrast or more;
- no barred word is spoken;
- the length is between 2:00 and 3:00;
- every line is a recorded human voice, and the result segment is filled.

On this cut everything passes except the last two points: the voice is a computer scratch voice, the result segment is empty, and without it the cut runs 1:53. With a synthetic test sentence in the slot it runs 2:54. Items 1–3, 7, 8, 14–16, 19, 21, and 24–28 wait for the release cut.

**December 27:** the release cut exists, and its [build log](build_log.txt) shows every automatic check passing, the last two points included. Of the items above, the ones that need a person to watch or listen aren't recorded as checked yet.

## Checked on the release cut

- [x] **Watched, December 28.** The project lead played `canary-demo.mp4` from the file with Wi-Fi off. The captions showed and matched the speech, the sound was clear, and nothing private was on screen (item 2).
- [x] **By the build, December 27** ([`build_log.txt`](build_log.txt)). The length is 2:45, the captions equal the spoken text and fit, contrast is 7:1 or more, no barred word is spoken, and the result segment is filled (items 1, 8, and 18, the spoken part of 10, and the contrast part of 22). Code copied the result segment from the audited report ([`README.md`](README.md#the-video), item 7).
- [x] **Approved, December 27.** The project lead approved every number in the video (the numbers part of item 25).

The other items have no separate check recorded on this cut.
