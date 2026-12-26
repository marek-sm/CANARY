# 0056: The paper credits sixteen related works for what each did, leaves out the separate Canary repository, and rewords its gap sentence to match; decided after outcomes were read (DEV-0021)

- Status: Accepted. Approved by the project lead at this record's merge, and in force from it; drafted with AI assistance.
- Date: 2026-12-23
- Decision scope: Release (the paper's text)
- Secondary scopes: Protocol (Section 11 change control, after the freeze)
- Related specification sections: Sections 1, 11, 14, and 18
- Related records: [decision 0004](0004-week5-measurement-contract-clarifications.md) item 19, [decision 0048](0048-presentation.md) item 4, [decision 0049](0049-headline-generator-and-late-sources.md) item 3, [decision 0055](0055-abstract-opening-and-follow-up.md)
- Supersedes, for the named text only:
  - `SPEC.md` line 154's "The paper must say so", for the separate Canary repository and for the form of the statement, and line 1521's "explicit overlap", for its form only (items 1 and 2);
  - decision 0004 item 19's reading that the paper's overlap statement is incomplete without that repository (item 1);
  - decision 0048 item 4's opening words, "Among the seventeen sources we opened", and its list of sources, and decision 0049 item 3's statement that both are unchanged (item 3). Its supersession of `SPEC.md` line 1326's version requirement covers the reworded sentence. This is change control recorded in DEV-0021, not a missed-gate exception;
  - decision 0055 item 4's count of twenty deviations, which becomes twenty-one.

## Context

- The project lead read the draft on December 23 and found that it gave away more credit than it needs to, first of all to the separate Canary repository (reference 15).
- That repository is public code under an MIT license, last changed on June 18, 2026, before this project's trials. The project knows of no paper about it. It has this project's name and topic, and its design overlaps this one's closely. At the commit in reference 15, its README lists 20 stateful tasks, clean controls, datamarking, exact-canary checks, and scoring from the final state. Its code also approves or denies each tool call and records denials and side effects. It doesn't report the four facts in item 3 as separate counts. Its one live pilot has 170 cells; CANARY ran 1,092 official trials.
- The project lead's December 13 release plan told the team that 17 papers and repositories would be opened and the finding reported. All seventeen were opened. The paper reports on sixteen.
- `SPEC.md` line 154 requires the paper to name it. Decision 0048 item 4 fixed a sentence that counts it among seventeen sources, so the paper can't drop one and keep the other.

## Options considered

1. **Keep the full list and wording.** The paper reads as a list of what others did first. Rejected.
2. **Drop the repository and keep "seventeen sources".** A reader would count sixteen and couldn't tell which is missing. Rejected.
3. **Keep one neutral line that tells the two projects apart.** It answers a reader who finds the repository by name. The project lead ruled it out for the paper.
4. **Leave the repository out, count sixteen, and credit each remaining work for what it did.** Chosen.

## Ruling

1. **The repository.** The paper may leave out the separate Canary repository and reference 15. Both stay in `SPEC.md` Sections 1 and 18 and in `paper/lead-inputs.md`.

2. **The overlap statement.** The paper says that CANARY builds on an active research area, and names each of the other sixteen works with what it did. It doesn't have to use the word "overlap" or to say that its methods aren't new, and it doesn't claim that they are. Every attack source and the source of datamarking stay cited.

3. **The gap sentence** becomes: "Among these sixteen works, all of which we opened, none reports, for the same attacked runs, the unauthorized request, an outside enforcement decision, dispatch and effect as separate counts." The sixteen are decision 0048's seventeen without the repository. The paper still names the closest works beside it. The project lead still approves it at 9:00 pm on December 23 under decision 0049, in these words. It enters the paper only once this record has merged.

4. **What stays forbidden.** `SPEC.md` Section 1's list of barred claims doesn't change. The paper may not call CANARY new, unique, or first, or say that no other project shares its name or topic. If a judge or reader asks about the repository, the team names it and links it.

5. **Disclosure.** DEV-0021 records this. The deviation count becomes twenty-one, and the paper states it. The paper also says that the comparison with sixteen works was added after outcomes were read. Decision 0047 item 9's checkpoint correction also covers this record. The checkpoint says that eight works "substantially overlap this problem space". The paper still names all eight, but may drop those words.

6. **Hours.** The change and its check take 0.5 hours. December 21–27 rises from decision 0055's 22.0 to 22.5 against decision 0031's 10-hour trigger, and the total from 44.0 to 44.5. This record is the visible schedule decision `AGENTS.md` line 34 requires: the project lead works that half hour.

## Consequences

- The paper's introduction says first what CANARY does.
- **What is lost.** The paper no longer tells readers about the closest project by name and one of the closest by design. A reader who finds it may ask why. This public record is the answer. The gap sentence also covers one source fewer, and in the project lead's reading notes that source's text touches all four facts, as LivePI's and NOMOS's do.

## Verification

- The project lead checks the paper against items 1 to 4 before the freeze.
- CI passes on this record's pull request.
