# 0055: One plain sentence opens the paper's abstract, before the generated result sentence, and the paper may say that the S1 follow-up is registered; decided after outcomes were read (DEV-0020)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-23
- Decision scope: Release (the paper's text)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 1, 11, and 14
- Related records: [decision 0035](0035-s1-registered-followup.md), [decision 0048](0048-presentation.md) item 2, [decision 0053](0053-results-sheet-and-no-difference.md) item 2, [decision 0054](0054-compact-tables-and-supplement.md) item 5
- Supersedes, for the named text only:
  - decision 0048 item 2's "it stays first", decision 0053 item 2's "first in the abstract", and DEV-0013's "which stays first and unchanged", for the result sentence's place only. Its words, numbers, and generator don't change (item 1);
  - decision 0035's November 17 note that the paper has no permission to state that a follow-up is registered, and its item 7's place for that statement, the limitations section (item 2);
  - `SPEC.md` Section 11's protocol-version requirement (line 1326), for the one statement in item 2 only. This is change control recorded in DEV-0020, not a missed-gate exception;
  - decision 0054 item 5's count of nineteen deviations, which becomes twenty.

## Context

- The abstract opens with a generated sentence of about 125 words, with full configuration names and many numbers. A reader who doesn't know the project can't tell from it what the problem is or who the answer is for. The submission's first judging criterion is impact and significance.
- `SPEC.md` Section 1 fixes that sentence's words. It doesn't say that nothing may come before it. The checkpoint sent to the research mentor commits the headline to the floor form, not to a place in the abstract ([`docs/commitments.md`](../commitments.md)). Only decisions 0048 and 0053 and DEV-0013 put it first.
- The team's December 13 release plan says that the abstract opens with the result sentence.
- Conference guides ask a conclusion to suggest further research. S1 is this project's registered next step, and decision 0035's note held its mention back until a record gave it a Section 11 route.

## Options considered

1. **Leave both as they are.** The abstract stays hard to enter, and the paper can't name its own next step. Rejected.
2. **Shorten or move the generated sentence.** Its words are pinned, and moving it to the end would bury the result. Rejected.
3. **Put one sentence with no result before it, and allow the statement about S1.** Chosen.

## Ruling

1. **The abstract.** One plain sentence may come before the generated result sentence. It says what problem the study addresses and for whom. It has no number, no result, no direction word, and no claim that the study is new or the first. The result sentence follows at once, word for word.

2. **The follow-up.** The paper may say once, in its paragraph on future work, that a separate follow-up with stronger published attacks is registered, that its design was public before the main trials ran, that it has no results, and that it may never run. It says nothing about what the follow-up might find. Decision 0035 has a lapse stated wherever the registration is: if S1 lapses before the freeze, the paper says so there. If it lapses later, `STATUS.md` records it, and the frozen paper already says that it may never run.

3. **Everything else stays.** The deck, the walkthrough, and the README keep their order. No table, number, estimand, or pinned text changes, and `W12-T3`'s audit doesn't change.

4. **Disclosure.** DEV-0020 records this as decided with outcomes visible. The deviation count becomes twenty, and the paper states it. The paper also says that both sentences were added after outcomes were read. Decision 0047 item 9's checkpoint correction also covers this record.

5. **Hours.** The change and its check take 0.5 hours. December 21–27 rises from decision 0054's 21.5 to 22.0 against decision 0031's 10-hour trigger, and the total from 43.5 to 44.0. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works that half hour.

## Consequences

- A reader learns the problem before the numbers.
- **What is lost.** The abstract no longer opens with the predeclared sentence, so the paper can't say that it does. The paper calls it the abstract's result sentence instead.
- Two more wording choices were made after outcomes were read. Both are disclosed.

## Verification

- The fill script puts the generated sentence in once, reads it back word for word, and stops on a difference.
- The project lead checks the opening sentence against item 1 and the follow-up statement against item 2 before the freeze.
- CI passes on this record's pull request.
