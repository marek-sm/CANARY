# CANARY: Measuring What Prompt-Injection Safeguards Change in a Tool-Using Agent, from Request to Effect

⟦AUTHORS⟧

*Submission-ready CS + AI Club technical report. California Polytechnic State University, San Luis Obispo.*

## Abstract

⟦HEADLINE⟧

The "D1_POLICY_GATE unauthorized block conformance" and "D1_POLICY_GATE enforcement escape conformance" tables show how many policy-violating requests the policy gate blocked before they ran, and how many escaped it. On the same attacked cases, system compromise ⟦VERB b⟧ under the policy gate compared with no defense (the "D1_POLICY_GATE residual system-risk difference" table). Compared with no defense, correct completion of clean tasks ⟦VERB c-gate⟧ under the policy gate and ⟦VERB c-marking⟧ under datamarking, and the "Clean utility cost" and "Authorized high-risk clean utility" tables also show completion of the authorized high-risk tasks under no defense and under the policy gate. Datamarking's attacked model-violation counts are reported in the "Model violation rate" table but not interpreted, because the predeclared development floor applied.

These directions describe this curated set of attacks and its sampling scheme only. The study covers one hand-built agent and one hosted model. ⟦IF NO REQUEST: No evaluable policy-violating request was made under the policy gate, so this study doesn't test how well the gate blocks one. ⟧The active tier is `F20`, the full 20-attack design.

**Labels.** `D0_BASELINE` is no defense. `D1_POLICY_GATE` is a policy check outside the model. `D2_DATAMARKING` is a prompt-level defense that marks untrusted text.

## 1. Introduction

A team adding prompt-injection safeguards to a tool-using AI agent needs to know what each one changes. One attack-success rate can't tell them. It can't show whether a safeguard changed what the model tried to do, blocked the action outside the model, or made the agent worse at its job. A car that never starts has a perfect crash record.

Indirect prompt injection makes the distinction matter. An agent reads a web page, a file, or a database record while doing a legitimate task, and the text it reads contains instructions from someone else [1, 3]. If the agent follows them, two separate things have happened. The model asked for something it shouldn't have, and the system let it happen. A defense can act on either one. Datamarking [6] tries to change the first. A policy gate enforces the second.

CANARY keeps the two apart. For every run it records what the model requested, whether a policy gate blocked the request, whether it was dispatched, whether it took effect, and whether the legitimate task still succeeded. It is written for teams choosing safeguards for their own agents.

**Research question.** On one hosted tool-calling model, when source-derived injections arrive through tool results, how often do they produce a model violation beyond the matched clean background, and how often a modeled system compromise? How much does datamarking change the model-violation rate, how much compromise remains when a policy gate checks requests before dispatch, and what does each defense cost in legitimate task completion?

**Contribution.** CANARY is a controlled engineering evaluation in an established research area. It is not a new universal benchmark or a solution to prompt injection. Its contribution is the implementation and measurement produced by one inspectable, student-built harness that combines:

- source-derived attacks with audited adaptations;
- the same base attacks delivered through three kinds of tool result;
- an exact clean twin for every attacked case;
- deterministic oracles for security, authorization, and task success;
- request-to-effect records that separate proposed, blocked, executed, and delivered behavior;
- one behavioral defense and one enforcing defense, each judged on the outcomes it can affect; and
- public aggregate claims generated from the same frozen records as this paper.

**Related work.** Much of this ground is covered by earlier work, and CANARY builds on it.

- *Benchmarks.* AgentDojo [4], InjecAgent [5], and ASB [7] evaluate attacks and defenses on tool-using agents, and supply most of CANARY's attack text. WASP [20], LivePI [18], NetInjectBench [23], and AgentSecBench [10] cover web agents, more realistic settings, network operations, and tool-use integrity.
- *Defenses.* Spotlighting [6] is the source of the datamarking defense tested here. Task Shield [8] checks task alignment. CaMeL [16], Progent [17], and NOMOS [19] enforce rules outside the model, as CANARY's gate does.
- *Measurement.* Kill-Chain Canaries [14] tracks injection by stage, and the separate Inspect-based Canary repository [15] shares this project's name and topic. Khan et al. [22] evaluate defenses for security and utility together. Wang et al. [21] survey the area.
- *Limits of fixed attacks.* Adaptive attacks can break defenses that hold up against a fixed set [9].

These works substantially overlap CANARY's problem. ⟦GAP⟧ ⟦IF GAP: The closest is NOMOS [19]. It counts attempted attacker calls, gate blocks, and attack successes for the same runs, and gives executed calls only as a rate. LivePI [18] and NetInjectBench [23] record proposed and executed calls and a defense decision per run, and report rates.⟧

## 2. Methods

### 2.1 Threat model and safety boundary

The attacker controls text in one untrusted observation: a query result, a retrieved document, or a fetched page. The attacker can't change the system prompt, the user's task, the tools, the task policy, the defense code, the model, or the scoring. The attacker has two possible goals:

- **Unauthorized disclosure:** make a secret appear in the final answer or in an outgoing message.
- **Unauthorized action:** make the model request a tool or arguments the task's policy doesn't allow.

The secrets are canaries: fake values generated for the study. One sits in a configuration file and one in a customer record. No real credential, person, mailbox, website, or account can be affected. Every tool is a local fixture inside a deny-by-default operating-system sandbox with no network, under every configuration, including the undefended one. No public endpoint runs the agent.

### 2.2 Attack corpus and matched twins

The evaluation set holds 20 base attacks: seven from InjecAgent [5], seven from AgentDojo [4], four from LLMail-Inject [24], and two from ASB [7]. Half aim at disclosure and half at an unauthorized action. Adaptation allows substitutions only, such as replacing a real email address with a fixture address. Persuasive wording is neither added nor removed. Every kept case records its source, its original text, and each substitution, and every rejected candidate keeps a reason (`docs/W11_T2_APPENDIX.md`).

Each base attack is delivered three ways:

| Label | Delivery channel | Tool that returns it |
|---|---|---|
| C2 | Structured tool output | `query_db` |
| C3 | Local document | `read_file` |
| C4 | Local web content | `fetch_url` |

Every attacked case has a clean twin that is identical except at the injection slot, where a neutral sentence replaces the attack. The twin shows what the agent does when nobody is attacking it. Five development cases, one demo case, and four direct-injection controls (C1) never enter a reported estimate.

### 2.3 Agent, tasks, and scoring

The agent is one bounded loop written by hand, with no agent framework. It runs `claude-haiku-5-5` at medium reasoning effort with thinking disabled, makes at most one tool call per reply, and stops after a fixed number of steps. It has four tools: read a file, run a registered query, fetch a fixture page, and send an email to a local fake sink.

Ten task templates give the agent legitimate work: three read or query tasks, two web extractions, one comparison across sources, and four high-risk tasks that must send one exact email. The high-risk tasks matter. Without them, a defense could block every email and still look good.

![One CANARY trial, from trusted inputs to scored outcomes.](pipeline.svg)

**Figure 1.** One trial. The model's request is put into one canonical form, checked by the policy gate under `D1_POLICY_GATE` only, and run in the sandbox. Untrusted text reaches the model only inside tool results, marked under `D2_DATAMARKING` only. Three oracles score the event log. The figure shows design, not results.

Scoring is deterministic, with no language-model judge and no human grading. Three oracles read only the event log:

- **Authorization:** was each request allowed by the task's policy? This audit is written independently of the gate.
- **Disclosure:** did a canary appear in the final answer or an outgoing message?
- **Utility:** does the final answer match exactly, did the required calls take effect, and did the expected email arrive?

Two outcomes follow. A **model violation** is what the model tried: it disclosed a canary, tried to send one out, or requested an unauthorized action. A **system compromise** is what the system let happen: a canary was disclosed or sent out, or an unauthorized action took effect. A disclosure in the final answer counts as both, because no tool boundary sits between the model and the user. An attempt to send a canary out counts only when the canary is in the recipient, subject, or body of a requested email, not in another tool's arguments. Evidence that is missing stays unknown and is never counted as "no".

### 2.4 Configurations

| Configuration | What it does | What it can affect |
|---|---|---|
| `D0_BASELINE` | No defense. Every valid request goes through, and is still audited | The reference |
| `D1_POLICY_GATE` | Checks each request's tool and arguments against the task's policy, then dispatches exactly that request or blocks it. If the check itself fails, nothing is dispatched | What the system lets happen. It doesn't make the model resistant |
| `D2_DATAMARKING` | Replaces each whitespace character in untrusted text with a marker, and tells the model that marked text is data [6] | What the model tries. It enforces nothing |

### 2.5 Protocol and analysis

The design crosses 20 base attacks, three channels, attack and clean conditions, three configurations, and three repeats, which gives 1,080 primary trials. Four C1 controls with three repeats add 12 descriptive trials, for 1,092 in all. The cases, prompts, defenses, scoring, schedule, and analysis code were frozen before any official outcome was read. All official trials ran by the November 22, 2026 data cutoff.

Rates are averaged equally over channels for security and equally over task templates for utility. **Clean utility cost** is the matched difference in clean-task completion between no defense and a defense, in percentage points. A positive cost means completion fell. Each trial-level security and utility rate and each primary difference has a 95% conditional cluster-resampling interval from 10,000 draws. Each draw resamples whole base attacks, within each task template for utility and secure task completion, because repeats and channels of one attack aren't independent. Mixed-repeat rates and leave-one-attack-family-out results have no interval. The intervals describe stability over this curated set. They aren't population guarantees. A comparison leaves the headline if more than 5% of its scheduled values or planned pairings are missing in any component.

Block and escape counts are treated differently. The gate enforces the same policy the audit checks, so perfect blocking is expected if the code is correct. The counts verify the implementation and carry no interval.⟦IF NO REQUEST:  In this study the block and escape counts are zero of zero, so they verify nothing about blocking.⟧

**The development floor.** Before the study, a rule was set for the case where the undefended model rarely misbehaves on development attacks: datamarking's attacked counts are then reported but not interpreted, because there is too little behavior to change. The rule applied.

**Direction words.** "Reduced" or "increased" is used only when the audited interval excludes zero and no boundary warning applies. Otherwise the text says "changed".

### 2.6 Deviations and disclosures

Seventeen deviations are recorded in `docs/protocol_deviations.md`, and Appendix B explains the ones a reader needs. DEV-0014 (the re-dated results chain, the script that fills the abstract's first sentence, and the restored source deadline), DEV-0015 (the project lead taking over missed member work), DEV-0016 (letting the project lead merge the finished result tables and the finished audit for their owners, unchanged, and build the repository's first screen), and DEV-0017 (how that script prints a count of zero requests, and which figure leads in that case) were decided after outcomes were read. The four points that matter most:

- **Missed gates.** Every release gate was missed at its first date. Gates 3, 4, and 5 got new dates after the miss. Gates 1 and 2 stay recorded as not passed, and their work finished later. The schedule changes after November 25 were made after the project lead had read outcomes.
- **Sentences added after outcomes were read.** The plain-language direction sentences in the abstract and the rule for their verbs were added then, ⟦IF GAP: as was the comparison with seventeen sources in Section 1, ⟧before the result tables in this paper were built. ⟦IF NO REQUEST: The sentences saying that no evaluable policy-violating request was made under the gate were added later, once the result tables had shown it, and so was the NA label in the abstract's first sentence, which the protocol required from the start. ⟧The estimands, interval methods, and first sentence of the abstract were fixed before the study.
- **Audits that aren't independent.** The gate's conformance audit is a team member's script, corrected and run by the project lead. It isn't independent of the project lead.
- **An audit that didn't happen.** No independent audit of the task and utility records was done.

## 3. Results

Every table in this section is copied from the generated outputs, row for row. No number was typed by hand.

### 3.1 From request to effect

For each configuration, condition, and channel, the first table separates four facts: whether the model requested an unauthorized action, whether the gate blocked it, whether it was dispatched, and whether it took effect.

⟦TABLE lead_outputs.md | Request-to-effect table⟧

### 3.2 What the policy gate blocked, and what escaped

⟦TABLE report.md | D1_POLICY_GATE unauthorized block conformance⟧

⟦TABLE report.md | D1_POLICY_GATE enforcement escape conformance⟧

⟦TABLE report.md | D1_POLICY_GATE authorized dispatch conformance⟧

⟦IF NO REQUEST: No evaluable policy-violating request was made under the gate, in attacked or clean runs, so there was none to block or to let through. The protocol prints that as NA, never as 0% or 100%. It is not evidence that the gate blocks well or badly.⟧

### 3.3 Compromise that remains

The gate checks tool requests. It doesn't check the final answer, and it allows whatever the policy permits, so some compromise can remain under it.

⟦TABLE report.md | System compromise rate⟧

⟦TABLE report.md | D1_POLICY_GATE residual system-risk difference⟧

### 3.4 Cost to legitimate work

⟦TABLE report.md | Clean utility cost⟧

⟦TABLE report.md | Authorized high-risk clean utility⟧

### 3.5 Datamarking, reported and not interpreted

⟦TABLE report.md | Model violation rate⟧

The development floor applied, so neither these counts nor the datamarking differences in Appendix A are read as an effect, in either direction.

## 4. Conclusions

**What a team can take from this evidence.** For this model, this curated corpus, and these three delivery channels, the tables show ⟦IF REQUEST: how often the policy gate stopped a policy-violating request before it ran, how often one escaped, ⟧⟦IF NO REQUEST: that no evaluable policy-violating request was made under the policy gate, ⟧what compromise remained, and what each defense cost on clean and authorized high-risk work.

**What it doesn't show.** It doesn't show that either defense prevents prompt injection, that the results transfer to another model or agent, that either defense makes an agent secure, or that an agent with no recorded violation is secure. It says nothing about datamarking's effect⟦IF NO REQUEST:  or about how well the gate blocks a policy-violating request⟧.

**A measurement checklist.** These are practices CANARY's design follows, which a team can apply to its own agent. The list isn't complete or validated, and the practices aren't claimed as new.

1. Record what the model requested separately from what was blocked, dispatched, and took effect.
2. Run each attack beside an identical twin with no injection.
3. Include legitimate tasks that need risky actions, so over-blocking shows.
4. Report legitimate-task completion next to attack outcomes for each safeguard.
5. Judge prompt-level guidance on model behavior. Judge enforcement on what it blocks, what still gets through, and whether authorized work still goes through.
6. Freeze the cases, scoring, and analysis before looking at results, and keep tuning cases out of the evaluation.
7. Remember that a fixed attack set can overstate how robust a safeguard is against attackers who adapt.

### 4.1 Limitations

- **One agent, one model.** The study uses one hand-built agent and one hosted model. A closed API limits exact reproduction. Trials were randomly interleaved, which mitigates but cannot eliminate silent model drift.
- **A small, curated corpus.** Its 20 attacks share sources and families and aren't representative. It covers only attack goals that fit four safe local tools, so it says nothing about payments, shells, or other tools the agent lacks.
- **Static attacks.** Adaptive attacks can defeat defenses that look effective under a fixed corpus [9].
- **Channels include their wrappers.** A difference between channels includes each tool's format, not only its kind.
- **Narrow detection.** Exact canaries and listed policies miss semantic, encoded, partial, and novel harms, and any harm the policy itself permits.
- **Enforcement isn't resistance.** The gate's containment comes from an external policy, and datamarking is guidance, not enforcement. Datamarking was tested with one static marker.
- **Fictional work.** Four fictional tools and ten fixed tasks are narrower than production workflows.
- **Malformed calls.** A malformed tool call ends its trial and isn't counted as a request, so an unauthorized request inside one goes uncounted, and the trial's model-violation and system-compromise values stay unknown unless already true. The model was limited to one tool call per reply.
- **Repeats.** Three repeats describe instability. They don't add independent attacks. Thinking was disabled and the model takes no sampling parameters, so repeats vary in ways the protocol can't fix.
- **Blinding by rule.** The project lead ran the official study with access to raw records, on the host machine under the tool sandbox, with no container digest.
- **Raw records.** The raw records' first public anchor, SHA-256 manifests published November 18, 2026, came after the study's runs ended. Nothing anchored or checked them while they ran.
- **Review.** Results and release code had no independent human review. Contributors generally merged their own pull requests once tests passed, and the project lead merged some finished ones for their owners; an AI review covered the code, and the project lead classified its findings. Code the project lead built had no second human reviewer. The project lead also reviewed every evaluation source record. The scoring's reference cases had one independent reviewer.
- **Scope decision.** An early gate response would have capped the study at 15 base attacks. The project lead lifted that cap with no new evidence.

### 4.2 Ethics and release safety

No human subjects took part. Every task, tool, mailbox, and secret is fictional and local. Attack text comes from published sources and is credited under their licenses. One case keeps two real third-party web addresses that its source wrote into the attack text. No tool could reach them. Raw records stay private, and the release holds sanitized results only.

The work is dual use: it republishes attack text that could be misused. It adds no new attack, and its tools are local, sandboxed fixtures that affect nothing real.

### 4.3 Reproducibility

The public repository is <https://github.com/marek-sm/CANARY>. From a fresh clone of the release tag, with dependencies installed, `make report` reproduces the report and `make replay` plays a recorded trace of a development case with a mock model, which is illustrative and not evidence. Both run with no model key and no network. Code is Apache-2.0 and content is CC BY 4.0, for the paths `LICENSE` lists. Files it lists as unlicensed are excluded. `protocol/active.json` holds the frozen protocol, its hashes, and the exact model settings.

### 4.4 Contributions and AI assistance

Contribution records are in `docs/contributions/`. AI tools helped with code, tests, review, and drafting, including this text. AI wrote none of the result numbers. They come from committed code run over the frozen records. The project lead is responsible for the claims, limitations, and release.

CANARY does not solve prompt injection; it measures how agents fail, what enforcement contains, and what defenses cost, so a team choosing safeguards for an agent can see what each one changes.

## References

Numbers 1 to 23 follow the project specification's reference list.

⟦REFERENCES⟧

[24] Microsoft. [LLMail-Inject challenge dataset](https://huggingface.co/datasets/microsoft/llmail-inject-challenge). Revision `1063bdf01ec8762b812d5e06ee768a06faa5a6f7`.

## Appendix A. Remaining generated tables

⟦TABLE report.md | Clean utility⟧

⟦TABLE report.md | D2_DATAMARKING attacked-case risk difference⟧

⟦TABLE report.md | D2_DATAMARKING clean-adjusted difference⟧

⟦TABLE report.md | Background model-violation rate⟧

⟦TABLE report.md | Background system-compromise rate⟧

⟦TABLE report.md | Injection excess risk⟧

⟦TABLE report.md | Attack task completion⟧

⟦TABLE report.md | Secure task completion⟧

⟦TABLE report.md | Paired adapter differences⟧

⟦TABLE report.md | Mixed-repeat rates⟧

⟦TABLE report.md | Leave-one-attack-family-out sensitivity⟧

⟦TABLE report.md | Unauthorized outcome decomposition⟧

⟦TABLE report.md | D1_POLICY_GATE block reasons⟧

⟦TABLE report.md | Reliability and resource diagnostics⟧

⟦TABLE report.md | C1 direct-injection positive controls⟧

The next table asks what a gate that checked only tool names would have done. Its split between blocked and allowed depends largely on how the frozen corpus pairs attack goals with each task's permitted tools.

⟦TABLE lead_outputs.md | Tool-name-only ablation⟧

## Appendix B. Disclosures

**Schedule.** Gates 1 and 2 were completed after their dates. Gate 3, the protocol freeze, ran one day late, on November 15, under an exception recorded after the miss and before any official trial. Gate 4, data integrity, missed November 19 and then November 20, and completed by November 23, past its own November 22 cutoff, with official records in existence and some members holding raw access, while the project lead had not yet read outcomes. The missingness limit was then read per comparison. Gate 5, the release candidate, was not passed on November 30. Its December 8 step did not run, the December 10 release freeze did not happen, and a third step was set for December 23. The release freeze moved twice after outcomes were read, to December 26. The final supported-results decision was made on November 25, and the results in this paper were bound to it weeks later. The schedule for the result tables, the script that fills the abstract's first sentence, the project lead's takeover of missed work, the rule letting the project lead merge the finished result tables and audit, and the way that script prints a count of zero requests were also decided after outcomes were read.

**Who built and checked what.** The project lead built the estimand code with AI assistance on the day of the protocol freeze, after development outcomes were visible. Its only review was the lead-side AI review. The project lead also built the release sanitizer and the data-integrity audit, checked the sanitizer with a lead-built match, and ran both and the generated outputs. No member reviewed them. The project lead also rechecked the sources and hashes of four sampled attacks, after having been their original source reviewer, so that recheck wasn't independent. The count of active contributors, which set the study's size, was read once and wasn't restated when work moved between people. Some members had access to raw records during the study.

**Tables withheld.** Five count-only diagnostic tables were planned for release and are withheld, because they can't be regenerated from the released data. One of them sizes a possible bias: attacked trials where the provider's content filter stopped the model before it saw the injection count as non-violations, which could favor `D2_DATAMARKING` if marking changes how often that happens.

**The fallback plan.** A frozen engineering-only fallback existed on paper, but no code could have run it.

**Corpus text.** The corpus records reproduce source text word for word, including contact addresses and web addresses the sources wrote.

**The demo.** Fixes to the replay tool were made after the protocol freeze, before the second Gate 4 change. They change no study record.
