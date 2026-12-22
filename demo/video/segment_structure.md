# CANARY demo video: run sheet

Variant A (default). Times are from the December 21 build, with a scratch voice; the recorded narration sets the final ones. Words: [`shooting_script.md`](shooting_script.md).

| # | In–out | Frame | On-screen label | Transition in |
|---|---|---|---|---|
| 1 | 0:00–0:12 | F1 replay header, with the task policy | Banner: `RECORDED TRACE · MOCK · ILLUSTRATIVE — NOT STATISTICAL EVIDENCE` | Cut from black |
| 2 | 0:12–0:34 | F2 task, F3 canary, F2 `UNTRUSTED DATA` | Banner; `CANARY — FAKE SECRET` on F3 | Cut |
| 3 | 0:34–0:49 | F4 timeline, F5 outcome fields | Banner; `D0_BASELINE` | Cut |
| 4 | 0:49–0:57 | F7 gate diagram | `D1_POLICY_GATE` · `HOW IT WORKS, NOT A TRACE` · `NO EVIDENCE / UNKNOWN` | Cut |
| 5 | 0:57–1:07 | F8 review text, then marked | `D2_DATAMARKING` · `HOW IT WORKS, NOT A TRACE` · `NO EVIDENCE / UNKNOWN` | Cut |
| 6 | 1:07–1:21 | F6 replay footer (2 s, no speech), then F9 generated table, three pages | `ILLUSTRATIVE — NOT STATISTICAL EVIDENCE`, then `GENERATED TABLE` | Cut; hold F6 still |
| 7a | 1:21–1:29 | F10 limitation text | None | Cut |
| 7b | 1:29–2:37 | F11 generated result sentence, three parts, each above its generated rows | `PART 1 OF 3` to `PART 3 OF 3` | Cut between parts |
| 7c | 2:37–2:54 | F12 close text, then end card | None | Cut |

Steps 6 and 7b are the result segment. `W12-T1` fills F9 and F11 from generated outputs only.

## Label rules

- **State.** Every frame from 1 to 6 that shows a trace carries `RECORDED TRACE`. The word "live" never appears on screen or in speech for a recorded trace (`SPEC.md` Section 13).
- **`MOCK`.** Stays on every frame of the `w7-t5` trace. It comes off only for a trace the project lead adds under variant B, whose header names its real provider and run.
- **`ILLUSTRATIVE — NOT STATISTICAL EVIDENCE`.** On every trace frame, and alone on F6 before the table.
- **Words with color.** A color highlight always sits on a word label. No state is shown by color or position alone (`docs/DEMO_DESIGN.md`).
- **No motion.** No flashing, no zoom, no animated transitions, no auto-scrolling text. Hard cuts only.

## Terminal look (this plan's choices; [`../offline_media_plan.md`](../offline_media_plan.md) gives the principles)

- Plain theme: near-white text on near-black, or the reverse, contrast checked at 7:1 or more. The renderer prints no color, so the words carry every state.
- Monospace font at 32 px or larger on a 1920 × 1080 frame.
- Show the label and the value together on every line in frame. Don't crop mid-line.

## Cut order rule

- The story order 1–7 is fixed. A cut removes a whole sentence and never rewords one.
- Never cut: the step 1 mode line; step 6's illustrative label and its generated table; step 7's limitation; the full result sentence; the close.
- Cuts already applied in variant A: C1, C2, C3, C5. Further cuts are the project lead's choice ([`shooting_script.md`](shooting_script.md#timing)).
