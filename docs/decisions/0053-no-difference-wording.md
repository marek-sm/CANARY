# 0053: Headline sentences (b) and (c) say "showed no difference" when the estimate is exactly zero and its interval collapses to zero, decided after the project lead and an AI session saw the comparisons (DEV-0018)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-22
- Decision scope: Release (claim wording)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 1, 10, and 11
- Related records: [decision 0048](0048-presentation.md) item 2, [decision 0049](0049-headline-generator-and-late-sources.md) items 1 and 2, [decision 0052](0052-zero-request-headline.md), DEV-0013
- Supersedes, for item 1's case only:
  - decision 0048 item 2's direction-word rule, where it gives "changed" for an interval that touches zero, is collapsed at a boundary, or carries a boundary warning;
  - `SPEC.md` Section 11's "Cosmetic prose or demo wording may change without a protocol version only when it changes no data or claim" (line 1326). This is change control, not a missed-gate exception.

## Context

- **The rule has three words.** Decision 0048 item 2 allows "reduced", "increased", and "changed". An interval that collapses at a boundary gets "changed".
- **The gap.** That rule didn't plan for a difference of exactly zero. "Compromise changed under the policy gate" beside a difference of zero is false as a reader would take it.
- **What `SPEC.md` says.** Pinned line 134: "Use “changed,” not “reduced,” until the sign of the result is known." Line 1250 says a collapsed interval must carry a warning and must not be presented as proof of zero future risk.
- **A rule was broken.** Decision 0048 item 2 has the project lead apply the words "outside any AI session", and decisions 0047 items 3 and 4 and 0049 item 2 keep the bound report and its output outside one too. On the evening of December 22 the project lead pasted the worksheet, with the estimate, interval, and warning for three comparisons, into the AI session that drafted this. That session told the project lead what the old rule gave for each, and proposed this wording. When asked, it also told the project lead which word this record's rule gives for each. Those values are pre-release until `W12-T3`'s audit passes.

## Options considered

1. **Keep "changed".** It follows the written rule and misstates the table. Rejected.
2. **Say "did not change" or "had no effect".** It reads as a finding about the defense, which line 1250 rules out. Rejected.
3. **Say "showed no difference", for an exact and collapsed zero only, with the limitation beside it.** Chosen.

## Ruling

1. **The fourth wording.** In sentences (b) and (c), the direction word is "showed no difference" when the estimate cell is zero, both ends of its interval are zero, and the table marks the interval as collapsed. In every other case decision 0048's rule holds, so an interval that only touches zero still gets "changed".
2. **The limit goes with it.** Wherever the words appear, the limit appears with them, on the deck and in the walkthrough too, and as a note under the practitioner table. The abstract says beside the sentences that "showed no difference" doesn't rule out a difference that this set didn't show. The limitations say that a collapsed interval isn't proof of zero risk.
3. **Everywhere the words appear.** The practitioner table, the deck, and the walkthrough take the same words from the audited sentences.
4. **Who applies and checks it.** The project lead applies it by this rule and approves the words on December 23. `W12-T3`'s auditor checks each one against its estimate, interval, and warning.
5. **Disclosure.** DEV-0018 records this as decided with outcomes visible, including to an AI session. The paper's deviation count becomes eighteen, and its Section 2.6 says so. Decision 0047 item 9's checkpoint correction also covers this record. No `SPEC.md` text changes. It adds no hours beyond the draft it merges with.

6. **How this fits line 134.** The project lead reads that line as choosing between words for a change. "Showed no difference" isn't one: it claims no change and no sign, and "reduced" stays barred. Read literally, the line would have the text say "changed" for a difference of zero, so this reading is disclosed as an interpretation made after outcomes were read, like decision 0048's reading of "sign known". It also narrows the checkpoint's "changed" wording ([`docs/commitments.md`](../commitments.md)). The pinned first sentence of the abstract keeps its own words, "changed by", with the generated number, zero or not.
7. **The AI-session rule still holds.** It isn't waived. No further result goes into an AI session before the audit passes, and the project lead checks each word against the rule and approves it. `W12-T3`'s auditor then checks all three independently.
8. **Section 11.** The Gate 5 response (`SPEC.md` line 1375) allows repairs to report correctness, and this is one.

## Consequences

- The headline sentences agree with the tables beside them.
- The cost is one more wording choice made after outcomes were seen, disclosed.

## Verification

- The audit checklist has one row per direction word, with its estimate, interval, and warning.
- CI passes on this record's pull request, which also carries the results-bearing draft.
