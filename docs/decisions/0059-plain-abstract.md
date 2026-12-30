# 0059: The paper's abstract says the predeclared result in plain words, and the generated result sentence moves to the start of the results; decided after outcomes were read, and partly because of them (DEV-0024)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-29
- Decision scope: Release (the paper's abstract)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 1, 11, and 14
- Related records: [decision 0048](0048-presentation.md) item 2, [decision 0052](0052-zero-request-headline.md) items 2 and 4, [decision 0053](0053-results-sheet-and-no-difference.md) item 2, [decision 0055](0055-abstract-opening-and-follow-up.md) items 1 and 4, [decision 0058](0058-lead-with-task-completion.md) items 3 and 4
- Supersedes, for the fall 2026 paper only:
  - decision 0048 item 2, decision 0053 item 2, and decision 0055 item 1, where they put the result sentence and the direction sentences in the abstract;
  - decision 0058 item 3's "The abstract doesn't change", and item 4's limit of its statements to Section 3 and the conclusions, for item 2's counts;
  - `SPEC.md` line 1326's protocol version for prose that adds a claim, for item 2's sentences only;
  - decision 0058's count of twenty-three deviations, which becomes twenty-four.

`SPEC.md` Section 1 is locked and doesn't change. It says that the abstract, the README, and the demo matrix "instantiate this form without changing its meaning". Item 2 keeps that: the abstract says every part of the floor form in plain words. Only the later rule that it must be word for word there is superseded. The README and the demo video keep the generated sentence.

## Context

- The generated sentence is about 125 words of configuration names, channel codes, and zeros, and the paper defines those names only in its methods. A reader who opens the paper at the abstract can't follow it.
- The project lead read the finished paper on December 29 and asked for an abstract without the code names. They also said they didn't like the row of zeros. The choice is therefore partly because of the results.
- The team's December 13 plan says that the abstract opens with the result sentence. Decision 0055 had already put a sentence before it. This record changes the plan again.

## Options considered

1. **Leave the abstract.** It keeps the protocol's place for the sentence and stays unreadable to the teams the paper is for. Rejected.
2. **Move the sentence and leave the zeros out of the abstract.** It would hide the main finding. Rejected.
3. **Move the sentence, unchanged, to the start of the results, and say the same findings in plain words in the abstract, the zeros included.** Chosen.

## Ruling

1. **The result sentence** opens the paper's results, word for word, placed by the script. The paper says there that its form was fixed before the main trials.

2. **The abstract** is the project lead's own writing. It must say:
   - the model, 20 base attacks, 60 cases, the 1,080 main trials, the tier, and the setups compared;
   - that no attacked trial broke the policy, with the count for each channel, or ended in compromise, even with no defense;
   - that the gate met no policy-violating request that could be judged, that too few development attacks worked to interpret datamarking's counts, with that count, and that the study therefore can't show how well either defense stops attacks;
   - the change in clean-task completion under each defense, with the result sentence's own numbers, and that every clean high-risk task was completed, both with no defense and under the gate;
   - that the results cover one agent, one model, and a fixed set of attacks.

   It may give decision 0058 item 4's two counts, if it says that the comparison wasn't planned. It gives no difference between them and doesn't say that attacks cost work. It doesn't say that stopping attacks wasn't the study's aim, because two of the three research questions ask about it. Decision 0052 item 4's limit stays.

3. **The checks.** The script places every result number in the abstract. It stops if the audited tables don't show zero violations and compromises in all three setups on attacked cases, the same count in every setup and channel, every authorized request dispatched under the gate, and all high-risk clean tasks completed with and without it. `W12-T3`'s audit doesn't change.

4. **Disclosure.** DEV-0024 records this as decided with outcomes visible and partly because of them. The deviation count becomes twenty-four, and the paper states it. The paper says that the sentence moved, when, and why, and that the abstract was rewritten and gained two unplanned counts. Decision 0047 item 9's checkpoint correction also covers this record.

5. **Hours.** The change and its check take 0.5 hours. December 28–31 rises from decision 0058's 16.75 to 17.25 against decision 0031's 10-hour trigger, and the total from 46.25 to 46.75. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works that half hour.

## Consequences

- A reader learns what was built, what was tested, and what was found without knowing the project's names.
- **What is lost.** The abstract no longer carries the generated sentence itself. A reader who wants its exact words finds them at the start of the results.

## Verification

- The script fills and checks the paper on the audited tables and stops on a difference.
- The project lead checks the finished abstract against item 2 before the freeze.
- CI passes on this record's pull request.
