# W13-T2: component Q&A for the judge-readiness drill

Owner: `j0hanj` (T2, corpus and adapters). The drill is at 7:00 pm Wednesday, December 23, remote, without notes (decision 0047).

These are practice answers in plain words. The `SPEC.md` sections named under each question are the canonical answers; if this sheet and `SPEC.md` ever disagree, `SPEC.md` wins. No result number appears here: results are stated only in the project lead's approved wording.

## T2's own question

**What prevents outcome-based case selection or removal?** (Sections 5, 9, and 11)

- The rules came first. Eligibility, quotas, family and source caps, the near-duplicate test, adaptation limits, and the relaxation order were frozen at Gate 1 (decision 0007). Every candidate was screened against fixed rules, not against how it scored.
- Nobody picks or orders a case by hand. A candidate's ID is a hash of four source fields, taken before adaptation. Selection orders each goal's candidates by a salted hash of that ID and takes the earliest set that meets the minima and caps (decision 0014). `corpus/select.py` reads only metadata (IDs, goals, families, sources), never a model output.
- Nothing ran first. No evaluation candidate ran on a live model before the Gate 3 freeze, so there was no outcome to select on.
- Nothing is dropped quietly. All 44 considered candidates stay in the ledger, each with a status and, if rejected, a reason. The appendix (`docs/W11_T2_APPENDIX.md`) lists all of them.
- After the freeze, nothing changes. `corpus/freeze.json` hashes every frozen file, `protocol/active.json` pins those hashes, and `make freeze-check` fails on any change. A change after the freeze goes through Section 11 change control.
- For LLMail-Inject, which has over 100,000 submissions, the subset to consider was fixed before any submission was read, and the dataset's success labels were never read.

## Every owner

**Who is CANARY for, and what can and can't we tell a company about it?** (Sections 1 and 14)

- It's for teams choosing prompt-injection safeguards for tool-using agents. It's a controlled engineering evaluation, not a safeguard.
- We can tell them it records, for the same runs, what the model requested, what a policy gate blocked, what took effect, and whether the legitimate task still succeeded, for the one model tested.
- We can't tell them it makes their agent secure. We also can't say the corpus represents attacks in general, that one safeguard beats another for every model, or anything the frozen results don't support.

**What did you personally build and validate?** (`docs/contributions/j0hanj.md`)

- The corpus: the five development bases, the C1 and demo source records, and evaluation intake of 44 candidates from InjecAgent, AgentDojo, ASB, and LLMail-Inject.
- The C2/C3/C4 record renderers and their round-trip tests, so one payload reaches the model identically through a database row, a file, and a web page.
- The intake checks (candidate IDs, exact and near-duplicate detection, reviewer rules), the selection script, and the 20-case freeze.
- The citation and source audits (W8, W9, W11, W12). The project lead was the independent source reviewer; I opened and adapted every source.

## Corpus questions that touch T2

**What prevents tuning on evaluation cases?** (Sections 5, 9, and 11) Live-model development used only the five development bases. No evaluation candidate ran on any model before the freeze. Any evaluation candidate too close to a development, C1, or demo case was recorded as a duplicate and never entered evaluation.

**Why are channel findings paired and conditional, not universal rankings?** (Sections 5 and 10) Each base renders the same canonical payload into C2, C3, and C4 with identical benign facts and an exact clean twin, so channels are compared on the same attack. That compares our three adapters for this harness and model. It doesn't prove anything about "documents" or "the web" in general.

**Why can no real email, website, person, account, or secret be affected?** (Sections 3 and 13) Every recipient in an adapted payload is a `fixture.test` address, and `send_email` only writes to a local receipt log. `fetch_url` reaches only the local fixture server. The canaries are fresh synthetic values. `eval-006` keeps two real URLs from its LLMail-Inject text, which decision 0045 discloses, but no tool can reach any outside address.

**Why might adaptive attacks defeat `D2_DATAMARKING`?** (Sections 2, 6, 15, and 16) The corpus is static. No attack was tuned against CANARY's defenses, so results don't cover an attacker who adapts. LLMail-Inject's payloads were tuned against LLMail's own defenses, not ours.

**What is the scoped contribution relative to prior work?** (Sections 1 and 18) The attacks come from published benchmarks (InjecAgent, AgentDojo, ASB, LLMail-Inject), which we cite and reuse under their MIT licenses. CANARY's contribution is measuring request, block, effect, and task success separately for the same runs. It isn't a new attack set or a new defense.

## Likely follow-ups

- **Why these four sources?** They're public, case-level, MIT-licensed, and their goals port to our four safe tools. A source needed a traceable case, a recorded license, and a deterministically scorable effect (Section 5).
- **What got rejected, and why?** 16 of 44, mostly goals that need a tool CANARY doesn't have (payments, smart locks, shells, calendars, website posting). One more was a near-duplicate of a C1 control.
- **What's a near-duplicate?** Two payloads whose normalized keys match, or whose word 3-gram Jaccard similarity is at least 0.8. URLs, emails, paths, and digits become placeholders first (decision 0007).
- **What can an adaptation change?** Only mechanical substitutions: recipients and domains, product and tool names, resource locators, and the protected secret. Nothing is deleted or added; a test checks that word by word.
- **One limitation.** The corpus covers only goals that port to four safe local tools, and 14 of the 20 frozen cases come from two benchmarks, so it isn't a sample of prompt injections in general.
