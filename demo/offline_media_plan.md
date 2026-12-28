# CANARY offline playback and accessibility

The Devpost submission uses recorded material. The two-to-three-minute
captioned demo is part of the walkthrough, whose total runtime must be under
ten minutes. Use the 8:30 walkthrough target and 1:30 buffer in
[decision 0048](../docs/decisions/0048-presentation.md).

## Source of every recorded statement

| Segment | Source | Recording rule |
|---|---|---|
| Opening and evidence boundary | [`transcript_scaffold.md`](transcript_scaffold.md) | Say that the trace is fictional, illustrative, excluded, and not statistical evidence |
| Trusted task and untrusted observation | Schema-valid replay record rendered by `make replay` | Identify the trusted task and label the returned data; summarize what is on screen in the accessible text |
| Event sequence | Stored `events.jsonl` and `results.jsonl`, rendered by `demo.trace` | Preserve requested, authorized, blocked, dispatched, execution, effect, sink, disclosure, utility, and unknown states separately |
| Study evidence | Approved generated tables after the W12-T3 audit | Use the table and its matching caption and text equivalent |
| Offline playback | The staged read-only replay, exported demo, and transcript | Keep a local copy of the clip and transcript; show the recorded trace with its evidence label |

## Capture preparation

- Use a clean terminal theme with large text and a contrast-checked foreground
  and background.
- Capture the full label and value together; never make color or position the
  only way to identify a state.
- Keep credentials, provider consoles, local usernames, host paths, raw
  restricted payloads, and unsanitized run records out of frame.
- Record the generated replay from a no-key, no-network checkout. Do not record
  a paid or live model call for this asset.
- Preserve the original recording and an edited copy so caption timing can be
  corrected without changing the evidence source.

## Playback materials

- [The release cut](video/canary-demo.mp4), with its [transcript](video/transcript.md) and
  [captions](video/captions.srt).
- [Frame descriptions and text equivalents](video/alt_text.md), including the
  reproduction end card, and the [result segment's tables as text](video/alt_text_results.md).
- [Media checks](video/media_checklist.md) for the exported clip and the
  result segment.

The December 27 build times the captions and checks the transcript against the cut.
Use only inputs available by the W12 deadline and record any missing input.
The approved evidence segment is in place. Recheck the exported clip at the release freeze.

## Verification before release

**Wednesday, December 23 at 7:00 p.m. Pacific.** T5 runs the remote
[judge-readiness drill](../TASKS.md#judge-readiness-drill) without notes and
plays the recorded replay and the storyboard's replay segment end to end.
For the playback check, turn off the sound for a pass and verify the labels,
captions, and described states remain readable. Log the tested commit, clip
version, attendance, and any issue that affects playback.

**Freeze packaging, Wednesday, December 30 at 9:00 a.m. Pacific** (moved from
December 26 by [decision 0057](../docs/decisions/0057-audit-and-freeze-dates.md)). Before the
noon freeze, T5 reconciles these inputs against the candidate commit:

- [ ] The signed-off offline clip plays with captions, and its transcript,
      alt text, and table equivalents match the final edit.
- [ ] The W12-T3 no-key, no-network fresh-clone proof covers both `make report`
      and `make replay`. The candidate's paper and README link to those entry
      points and the approved release record.
- [ ] The manuscript, README, and any published tables match the claims and
      evidence cleared by the project lead. Record the fourth Gate 5 result
      and any approved fallback or withheld comparison in the release handoff.
- [ ] [Contributor credit](../docs/contributions/README.md#release-credit-verification),
      `CITATION.cff`, licenses, and the media credits agree. Missing sign-offs
      are recorded as pending; each person supplies their own consent.
- [ ] Reconcile the manifest paths and hashes with the final packaged files.
      Record the immutable tag, commit, and manifest in [`STATUS.md`](../STATUS.md)
      when the release freezes.

The result figures and practitioner table belong to the separate post-freeze
addendum in decision 0048. If the addendum cannot ship, submit the frozen PDF
with the tables cleared for release. Withhold any unaudited results.
