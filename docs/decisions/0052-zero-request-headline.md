# 0052: When no evaluable policy-violating request was made under the policy gate, the abstract's generated sentence prints `SPEC.md` Section 10's zero-denominator label, the paper says that the gate's blocking wasn't tested, and the practitioner table takes the hero figure's place; decided after the generator refused on the bound report (DEV-0017)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-22
- Decision scope: Release (report correctness)
- Secondary scopes: Release (presentation); Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 1, 10, 11, and 14
- Related records: [decision 0048](0048-presentation.md) items 1 and 2, [decision 0049](0049-headline-generator-and-late-sources.md) items 1 and 2, [decision 0051](0051-lead-merges-and-readme.md), DEV-0014
- Supersedes, for a zero request denominator only:
  - decision 0049 item 2's refusal for "a zero denominator", for the two conformance tables' eligible requests. A per-channel count with no observed endpoint is still refused;
  - decision 0048 item 1's hero figure, its place on page 1 and on deck slide 2, and its rule that no practitioner-table cell is filled any other way, for the label only (item 3);
  - decision 0048 item 2's list of the abstract's sentences, for item 2's added sentence, and its "the hero figure for (a)" (item 3);
  - `SPEC.md` Section 11's "Cosmetic prose or demo wording may change without a protocol version only when it changes no data or claim" (line 1326), for item 2's sentences only. They narrow what the paper claims. This is change control, not a missed-gate exception.

## Context

- **What happened.** On the evening of December 22, the project lead ran the results-draft step on the bound report merged in [#153](https://github.com/marek-sm/CANARY/pull/153). `paper/headline.py` refused: the "D1_POLICY_GATE unauthorized block conformance" table has no eligible unauthorized request. That refusal is itself an outcome. It is pre-release until `W12-T3`'s audit passes.
- **The protocol already says what to print.** `SPEC.md` Section 10, pinned before the study: "If any request-level conformance denominator is zero, print `NA (0 eligible requests)`; never coerce it to 0% or 100%." The bound tables do this. The generator didn't implement it.
- **The text assumed otherwise.** The paper's conclusions say that the tables show how often the gate stopped a policy-violating request. With no such request, they can't.
- **The Gate 5 response allows this repair.** `SPEC.md` line 1375 permits repairs to report correctness.

## Options considered

1. **Leave the refusal.** The abstract can't carry its pinned sentence, and no result enters the release. Rejected.
2. **Fill the sentence with "0 of 0" alone.** It prints exact counts but leaves out Section 10's label, and a reader could take it for perfect blocking. Rejected.
3. **Print the exact counts with Section 10's label, and say in plain words what the study didn't test.** Chosen.

## Ruling

1. **The generator.** With zero eligible requests, the sentence keeps its pinned words and exact counts, and adds the label after them: "blocked 0 of 0 evaluable policy-violating requests before dispatch and 0 of 0 escaped enforcement, NA (0 eligible requests), while …". With any eligible request, its output is unchanged. It refuses a zero denominator that sits beside a count above zero, or that lacks the label. It also refuses when requests with an unknown outcome or no evaluation were left out of the zero, because item 2's sentences could then be false.

2. **The paper.** `paper/draft/canary-draft.md` gains marked sentences that the fill step keeps only when the count is zero, and one clause that it keeps only when it isn't. In the abstract: "No evaluable policy-violating request was made under the policy gate, so this study doesn't test how well the gate blocks one." Sections 2.5 and 3.2 and the conclusions say the same. Section 2.6 discloses that the sentences were added once the tables had shown it. The project lead approves these words with the others on December 23.

3. **The hero figure.** It is one bar from 0 to the number of eligible requests, so with none there is no bar to draw. The practitioner table then takes its place on page 1 of the submitted PDF and on deck slide 2, and is named as the source of headline sentence (a). It shows every defense's attack outcome and cost by decision 0048's rule, which was fixed before the bound tables existed, so nothing new is designed around the results. The swap itself is decided because the count is zero, and DEV-0017 says so. Its two request cells copy the tables' own zero-denominator label beside the counts, so no bare "0 of 0" appears. It stays in its other two places.

4. **Claims.** With a zero count, no text, slide, or spoken line may say that the gate blocked, contained, or let through a policy-violating request in this study. The pinned sentence, headline sentence (a), and the table and section titles stay as they are. How the gate works may still be described, and its tests may still be cited as tests.

5. **Who checks the zero.** The project lead compares it with the raw records and event logs, outside any AI session, before the results draft merges: every policy-gate trial is present and holds its requests, no request is unauthorized or blocked in either source, content-filter steps included, and none has an unknown outcome or no evaluation. If a source disagrees, the draft doesn't merge, and decision 0043 item 5 applies. `W12-T3`'s audit then rebuilds the tables from the raw runs.

6. **Hours.** December 21–27 gains 0.5 hours for this record, the fix's review, and the raw check. The week rises from decision 0051's 14.5 to 15.0 against decision 0031's 10-hour trigger, and the total from 36.5 to 37.0. This record is the visible schedule decision `AGENTS.md` line 34 requires.

7. **Disclosure.** DEV-0017 records items 1–3 as decided with outcomes visible, and the paper's deviation count becomes seventeen. Decision 0047 item 9's checkpoint correction also covers this record. No `SPEC.md` text changes.

## Consequences

- The results draft and the audit can go ahead, with the pinned sentence and its generated numbers.
- **What is lost.** With a zero count, the study can't show how well the gate blocks. The headline sentence and the hero figure were built around that count.
- What stays is every other table: compromise and model violations under each configuration, and what each defense cost in legitimate work.

## Verification

- `tests/test_headline.py` covers a zero denominator, one that contradicts its row, one without the label, and one that left requests out. It checks the label against `SPEC.md`'s own text.
- The project lead's raw check agrees with the bound tables on every point in item 5.
- CI passes on this record's pull request.
