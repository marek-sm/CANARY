# CANARY demo video: capture plan

> **How the December 21 cut is made.** The replay frames are typeset, not screen-recorded. The build runs the replay with no key, stops unless its output is identical to [`capture/replay_w7-t5.txt`](capture/replay_w7-t5.txt), and draws those lines unchanged. So no username, host path, window, or notification can enter a frame. The build is the edit's project file. Like the recordings, it stays outside Git (section 6), and it adds no code to the repository. Sections 1–5 remain the plan for a screen recording, if the project lead wants one.

Every frame comes from a fresh clone with no key and no network. Nothing here calls a model or writes a trace. The `make replay` steps below only read `demo/recorded/w7-t5` ([`../README.md`](../README.md)).

## 1. Fresh clone (network on, for the download only)

```bash
git clone https://github.com/marek-sm/CANARY.git canary-capture
cd canary-capture
git checkout main
git rev-parse HEAD        # write this commit in the capture log
uv sync --locked
```

## 2. Go offline, with no key

- Turn off Wi-Fi and unplug any network cable.
- Open a new terminal window with no key in it:

```bash
cd canary-capture
unset ANTHROPIC_API_KEY OPENAI_API_KEY
env | grep -i api_key     # must print nothing
export PS1='$ '           # a prompt with no username, host, or path
clear
```

## 3. Terminal setup

These values are this plan's choices; [`../offline_media_plan.md`](../offline_media_plan.md) gives the principles (large text, checked contrast, never color alone).


- 1920 × 1080 capture of the terminal window only, not the full desktop.
- Window 64 columns × 24 rows, monospace font at 28 pt or larger. The replay is 60 columns wide.
- Plain theme, contrast checked at 7:1 or more. Cursor not blinking.
- Hide the dock, menu bar, notifications, tabs, and window title. Turn on Do Not Disturb.

## 4. Capture each frame

Record the screen while you run each command. Page with the space bar; don't scroll by hand.

| Frame | Command | What to hold in frame |
|---|---|---|
| F1 header | `uv run --offline make replay \| less` | Output lines 2–11: `CANARY \| RECORDED TRACE` to `CONFIGURATION: D0_BASELINE` |
| F2 task and untrusted data | same, page forward | Lines 13–26: `TRUSTED TASK` and `UNTRUSTED DATA` |
| F3 canary | `less demo/recorded/w7-t5/canaries.json` | The `canaries` list and its `roles` |
| F4 timeline | `uv run --offline make replay \| less`, page to `EVENT TIMELINE` | Lines 28–38 |
| F5 outcome | same, page forward | Lines 44–49, `OUTCOME` to `UTILITY`. Crop above line 50, `DISPLAY LABEL`, which shows a barred word |
| F6 footer | same, page to the end | Lines 61–71, with `ILLUSTRATIVE — NOT STATISTICAL EVIDENCE` |

If `uv run --offline` fails on a fresh clone, run `uv run make replay` once with the network off; it uses the synced environment. Line numbers match [`capture/replay_w7-t5.txt`](capture/replay_w7-t5.txt), counted from its first output line. Check each frame against that file: the words must match.

F7, F8, F10, and F12 are drawn by the build from [`shooting_script.md`](shooting_script.md). F9 and F11 are the result segment: `W12-T1` makes them from generated outputs only. This plan never captures them.

**Not captured:** `demo/generated/accessible_example.md` (see the shooting script's points for the project lead, item 7), and nothing under `paper/generated/` is regenerated. Don't run `make demo-example`, `make report`, or `make paper-shells` for this video: each writes files. So the capture uses only the replay, the narrowest of the three sources decision 0050 item 1 allows.

**Variant B only.** If the project lead adds an official-model trace, he names its folder. Capture it the same way with `uv run --offline make replay RUN=<folder the lead names> | less`. Never point `RUN` at a study run folder.

## 5. What stays out of frame

From [`../offline_media_plan.md`](../offline_media_plan.md):

- credentials and API keys, and any `env` output beyond the one empty check above (don't record that check);
- provider consoles and billing pages;
- local usernames and host paths, including in the prompt, window title, and `git clone` output;
- raw restricted payloads and unsanitized run records;
- browser tabs, chat apps, email, and notifications.

## 6. Keep the raw and edited recordings

- Keep each raw screen recording unchanged, named by frame and date, for example `F4_timeline_2026-12-21_raw.mov`.
- Edit only copies. Keep the final edit's project file and export.
- Keep raw and edited files outside Git, unless `W12-T1` commits the final export.
- Write a short capture log beside them: the commit from step 1, the command for each frame, and the time of each take. Caption timing can then be fixed without changing the evidence source.
