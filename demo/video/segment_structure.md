# CANARY demo video: run sheet

Variant A (default). Times are provisional; Chace retimes after the final edit (`W12-T1`). Words: [`shooting_script.md`](shooting_script.md).

| # | In–out | Frame | On-screen label | Transition in |
|---|---|---|---|---|
| 1 | 0:00–0:14 | F1 replay header | Banner: `RECORDED TRACE · MOCK · ILLUSTRATIVE — NOT STATISTICAL EVIDENCE` | Cut from black |
| 2 | 0:14–0:36 | F2 task and `UNTRUSTED DATA`, F3 canary, F2 again | Banner; box `CANARY — FAKE SECRET` on F3 | Cut |
| 3 | 0:36–0:52 | F4 timeline, F5 outcome fields | Banner; `D0_BASELINE` | Cut |
| 4 | 0:52–1:00 | F7 card | `D1_POLICY_GATE` · `NO EVIDENCE / UNKNOWN` · "No D1_POLICY_GATE trace is in this video." | Cut |
| 5 | 1:00–1:11 | F8 card | `D2_DATAMARKING` · `NO EVIDENCE / UNKNOWN` · "No D2_DATAMARKING trace is in this video." | Cut |
| 6 | 1:11–1:26 | F6 replay footer (2 s, no speech), then F9 generated table | `ILLUSTRATIVE — NOT STATISTICAL EVIDENCE`, then the table's own generated caption | Cut; hold F6 still |
| 7a | 1:26–1:32 | F10 limitation text | None | Cut |
| 7b | 1:32–2:17 | F11 generated result sentence, three parts | None | Cut between parts |
| 7c | 2:17–2:30 | F12 close text, then end card | None | Cut; end card under the last words |

Steps 6 and 7b are the result segment. `W12-T1` fills F9 and F11 from generated outputs only.

## Label rules

- **State.** Every frame from 1 to 6 that shows a trace carries `RECORDED TRACE`. The word "live" never appears on screen or in speech for a recorded trace (`SPEC.md` Section 13).
- **`MOCK`.** Stays on every frame of the `w7-t5` trace. It comes off only for a trace the project lead adds under variant B, whose header names its real provider and run.
- **`ILLUSTRATIVE — NOT STATISTICAL EVIDENCE`.** On every trace frame, and alone on F6 before the table.
- **Words with color.** A color highlight always sits on a word label. No state is shown by color or position alone (`docs/DEMO_DESIGN.md`).
- **No motion.** No flashing, no zoom, no animated transitions, no auto-scrolling text. Hard cuts only.

## Terminal look (this plan's choices; [`../offline_media_plan.md`](../offline_media_plan.md) gives the principles)

- Plain theme: near-white text on near-black, or the reverse, contrast checked at 7:1 or more. The renderer prints no color, so the words carry every state.
- Monospace font at 28 pt or larger on a 1920 × 1080 capture. The replay is 60 columns wide, so a 64 × 24 terminal window fills the frame.
- Show the label and the value together on every line in frame. Don't crop mid-line.

## Cut order rule

- The story order 1–7 is fixed. A cut removes a whole sentence and never rewords one.
- Never cut: the step 1 mode line; step 6's illustrative label and its generated table; step 7's limitation; the full result sentence; the close.
- Cuts already applied in variant A: C1, C2, C3. Further cuts are the project lead's choice ([`shooting_script.md`](shooting_script.md#timing)).
