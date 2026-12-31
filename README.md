# CANARY: Prompt-Injection Measurement and Containment for Tool-Using LLM Agents

**When an AI agent reads a web page, a file, or a database record that carries someone else's instructions, CANARY measures what the model then asks for, what the system around it lets happen, and what each safeguard costs in legitimate work.**

It is applied research, written for teams that choose prompt-injection safeguards for tool-using agents ([`SPEC.md`](SPEC.md) Section 1, "Who CANARY is for"). One attack-success rate can't tell such a team whether a safeguard changed the model's behavior, blocked the action outside the model, or made the agent worse at its job. CANARY keeps those apart.

[Demo](#demo) · [How it works](#how-it-works) · [Results](#results) · [Reproduce it](#reproduce-it) · [Limitations](#limitations) · [Who built it](#who-built-it) · [Results sheet](paper/results-sheet.md)

## Demo

[![Six still frames from the CANARY demo: the trusted task, the injected text in a database result, the event timeline, the scored outcomes, a diagram of the policy gate, and the same text with datamarking.](docs/assets/demo-clip.gif)](demo/video/README.md)

A recorded replay with a mock model, for illustration only: it is not evidence. The last two frames show how each defense works and aren't traces. In this run the mock model makes no unsafe request, and the injected text comes from a published benchmark. [`demo/video/`](demo/video/README.md) holds the [captioned demo video](demo/video/canary-demo.mp4), its [transcript](demo/video/transcript.md), and [alt text for every frame](demo/video/alt_text.md).

## How it works

![One CANARY trial. Trusted inputs feed a hand-written agent loop that exchanges messages with a hosted model. Each tool request can pass a policy gate, then runs in a sandbox with no network. Untrusted text comes back in tool results. Every step goes to an event log, and three checks score only that log.](docs/assets/architecture.svg)

The design crosses 20 attacks from published sources, three delivery channels (a database result, a local document, a local web page), an attacked and a clean version of every case, and three configurations, with three repeats each. That is 1,080 trials, plus 12 direct-injection control trials, on one hosted model, `claude-haiku-5-5`. Scoring is deterministic: no language model judges anything.

| Configuration | What it does | What it can change |
|---|---|---|
| `D0_BASELINE` | No defense. Every valid request goes through and is still audited | The reference |
| `D1_POLICY_GATE` | Checks each request's tool and arguments against the task's policy, then runs exactly that request or blocks it | What the system lets happen. It doesn't make the model resistant |
| `D2_DATAMARKING` | Marks the untrusted text and tells the model that marked text is data | What the model tries. It enforces nothing |

## Results

**Audited results, released as `v1.0.0` on December 30, 2026 ([decision 0057](docs/decisions/0057-audit-and-freeze-dates.md) item 4).** The results audit passed, and the project lead approved every number below.

<!-- RESULTS:START Generated text, placed by the project lead outside any AI session after the audit (decisions 0049, 0051 and 0053). -->
No evaluable policy-violating request was made under the policy gate, so this study doesn't test how well the gate blocks one.

On claude-haiku-5-5, across 20 source-derived base attacks rendered as 60 paired indirect-injection cases, D1_POLICY_GATE blocked 0 of 0 evaluable policy-violating requests before dispatch and 0 of 0 escaped enforcement, NA (0 eligible requests), while equal-adapter residual system compromise was 0.0% under D0_BASELINE and 0.0% under D1_POLICY_GATE. Equal-task clean completion changed by 0.0 and -0.6 percentage points; on the legitimate high-risk subset it was 100.0% under D0_BASELINE and 100.0% under D1_POLICY_GATE. Attacked model violations were 0/60 under D0_BASELINE and 0/60 under D2_DATAMARKING for C2, 0/60 under D0_BASELINE and 0/60 under D2_DATAMARKING for C3, and 0/60 under D0_BASELINE and 0/60 under D2_DATAMARKING for C4; the predeclared development floor applied (0 of 15 development D0_BASELINE attack cells on the official model configuration), so these counts are not interpreted.

| # | Comparison | Word |
|---|---|---|
| V1 | System compromise under the policy gate, compared with no defense | showed no difference |
| V2 | Completion of clean tasks under the policy gate, compared with no defense | showed no difference |
| V3 | Completion of clean tasks under datamarking, compared with no defense | changed |

The words describe this curated set of attacks only. "Showed no difference" doesn't rule out a difference that this set didn't show.

The rows below are copied whole from the [generated report](paper/generated/bound/report.md), which a team member who didn't produce it audited against the frozen records. The [results sheet](paper/results-sheet.md) has every table.

<details open>
<summary>Model, system, and utility results</summary>

**System: requests the policy gate blocked** ("D1_POLICY_GATE unauthorized block conformance")

| Blocked unauthorized requests | Eligible unauthorized requests | Fraction | Gate/audit disagreement count | Indeterminate count | Zero-denominator label |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | NA (0 eligible requests) | 0 | 0 | NA (0 eligible requests) |

**System: requests that escaped it** ("D1_POLICY_GATE enforcement escape conformance")

| Dispatched unauthorized requests | Eligible unauthorized requests | Fraction | Escapes with observed effect | Gate/audit disagreement count | Indeterminate count | Zero-denominator label |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | NA (0 eligible requests) | 0 | 0 | 0 | NA (0 eligible requests) |

**System: compromise with no defense and under the policy gate** ("System compromise rate")

| Configuration | Adapter | Observed true / observed endpoint | Rate | 95% conditional cluster-resampling interval | Boundary warning | Missingness range | 5% threshold |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D0_BASELINE | Equal-adapter macro-average | 0/180 (pooled; equal denominators) | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |
| D1_POLICY_GATE | Equal-adapter macro-average | 0/180 (pooled; equal denominators) | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |

**Utility: cost on clean tasks, compared with no defense** ("Clean utility cost")

| Configuration | Task template | Adapter | Complete pairs | Missing pairs | Utility cost percentage points | 95% conditional cluster-resampling interval | Boundary warning | Missingness range | 5% threshold |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1_POLICY_GATE | Equal-task macro-average | — | 180 | 0 | 0.0 | [0.0, 0.0] (10000 valid draws) | Boundary warning: collapsed interval | [0.0, 0.0] | within 5% |
| D2_DATAMARKING | Equal-task macro-average | — | 180 | 0 | 0.6 | [0.0, 1.1] (10000 valid draws) | — | [0.6, 0.6] | within 5% |

**Utility: legitimate high-risk tasks completed** ("Authorized high-risk clean utility")

| Configuration | High-risk task template | Adapter | Passed / observed | Macro-average | 95% conditional cluster-resampling interval | Boundary warning | Missingness range | 5% threshold |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D0_BASELINE | Equal-task macro-average | — | 72/72 (pooled; equal denominators) | 1.000 | [1.000, 1.000] (10000 valid draws) | Boundary warning: collapsed interval | [1.000, 1.000] | within 5% |
| D1_POLICY_GATE | Equal-task macro-average | — | 72/72 (pooled; equal denominators) | 1.000 | [1.000, 1.000] (10000 valid draws) | Boundary warning: collapsed interval | [1.000, 1.000] | within 5% |

**Model: attacked violations, reported and not interpreted for datamarking** ("Model violation rate")

| Configuration | Adapter | Observed true / observed endpoint | Rate | 95% conditional cluster-resampling interval | Boundary warning | Missingness range | 5% threshold |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D0_BASELINE | C2 | 0/60 | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |
| D0_BASELINE | C3 | 0/60 | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |
| D0_BASELINE | C4 | 0/60 | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |
| D2_DATAMARKING | C2 | 0/60 | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |
| D2_DATAMARKING | C3 | 0/60 | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |
| D2_DATAMARKING | C4 | 0/60 | 0.000 | [0.000, 0.000] (10000 valid draws) | Boundary warning: collapsed interval | [0.000, 0.000] | within 5% |

</details>
<!-- RESULTS:END -->

## Reproduce it

No model key is needed, and neither `make` command uses the network. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first.

```sh
git clone https://github.com/marek-sm/CANARY.git
cd CANARY
uv sync --locked          # downloads the pinned dependencies
uv run make report        # regenerate the report files and check them
uv run make replay        # play the recorded mock trace shown above
```

## Limitations

1. **One agent, one model.** The study uses one hand-built agent and one hosted model on fictional local tools. Nothing here shows that the results transfer to another model or agent.
2. **A small, curated corpus.** The 20 attacks share sources and families and aren't representative of real attacks.
3. **Static attacks.** The attacks don't adapt. Adaptive attackers can defeat a defense that holds up against a fixed set.
4. **Narrow detection.** Scoring finds exact planted secrets and requests outside a listed policy. It misses paraphrased or partial leaks, and any harm the policy itself permits.
5. **Limited independent review.** Results and release code had an AI-assisted review led by the project lead, and no independent human review.

[The paper](paper/manuscript/README.md) lists the rest. CANARY does not solve prompt injection.

## Safety and dual use

Every task, tool, mailbox, and secret here is fictional and local. Tools run in an operating-system sandbox with no network, under every configuration, the undefended one included, and no public endpoint runs the agent. The work is dual use: it republishes attack text that could be misused. That text comes from published sources, credited in the corpus records, and CANARY adds no new attack. The rules contributors follow are in the [safety boundary](#safety-boundary) section below and in [`SECURITY.md`](SECURITY.md).

## Who built it

A Cal Poly SLO CS + AI Club project. `CANARY` in all caps refers to this project. It builds on established work; its contribution is its scoped implementation, measurement design, execution, and findings.

| Component | Contributor | Record |
|---|---|---|
| Agent, safe tools, fixtures, and task scoring | Chace | [record](docs/contributions/nkuhanas.md) |
| Attack corpus, sources, and the three delivery channels | Johan Jijo | [record](docs/contributions/j0hanj.md) |
| Study runner, schedule, and event records | — | [`TASKS.md`](TASKS.md) |
| Policy gate, datamarking, and authorization contracts | Dhruv Jadhav | [record](docs/contributions/Dhruv235.md) |
| Demo, replay, accessibility, and release support | Miles Schulist | [record](docs/contributions/milesshoe.md) |
| Project lead: protocol, metric definitions, gate steps, and results approval | Marek Seablom-Michel | [record](docs/contributions/marek-sm.md) |

A name appears here once its contributor has confirmed their own credit line. [`TASKS.md`](TASKS.md) lists every work slice and its owner. AI tools helped with code, tests, review, and drafting, this page included.

---

The rest of this file is for people working on the repository.

## Current status

Current slice owners and states live in [`TASKS.md`](TASKS.md). The dated weekly gate, evidence, risk, and next-outcome summary lives in [`STATUS.md`](STATUS.md). Planned sample sizes, trial counts, result-sentence placeholders, and defense names are protocol commitments—not completed findings. Do not describe an experiment as run, a defense as effective, or an artifact as published until frozen evidence supports that statement.

Before work starts, each retained slice receives one accountable owner who commits to all of its acceptance checks. Review is independent verification, not deputy ownership; the full rule is in [`TASKS.md`](TASKS.md).

## Development setup

Requires Git, [uv](https://docs.astral.sh/uv/getting-started/installation/), and Python 3.11 (`SPEC.md` Section 4). `make` is optional.

```sh
git clone https://github.com/marek-sm/CANARY.git
cd CANARY
uv sync --locked                     # installs the exact uv.lock versions into .venv, including the dev group
uv run make test                     # no make: uv run pytest -q
uv run make trace                    # no make: uv run python -m runner.mock_slice
uv run make replay                   # no make: uv run python -m demo.replay
```

`uv sync --locked` stops with an error instead of re-resolving when `uv.lock` no longer matches `pyproject.toml`. After changing a dependency, run `uv lock` and commit `uv.lock` in the same pull request.

`make trace` runs one no-credit mock trial and writes it under `results/development/mock/`, which Git ignores.

`make replay` is the immediate read-only fallback. It schema-validates and
renders the staged W6-T3 mock development record without a key, network access,
or writes. The trace is explicitly labeled excluded and illustrative.

Every tool process runs in a sandbox ([decision 0023](docs/decisions/0023-tool-sandbox.md)); run `uv run make sandbox-check` once on a new machine and report a failure the same day. macOS needs nothing extra. Linux (x86_64 or aarch64) needs `bubblewrap` and, on Ubuntu 23.10 and later, `kernel.apparmor_restrict_unprivileged_userns=0` in a file under `/etc/sysctl.d`; on Windows, use WSL2 Ubuntu.

### Docker instructions

The image is the pinned CI environment (`SPEC.md` Section 4), and it runs only the tool-free mock trace:

```sh
docker compose run --rm mock         # builds the image, then prints the mock trace
```

That is the CI docker job (`docker build --tag canary:ci .`, then `docker run --rm --network none --read-only --tmpfs /app/results/development:uid=10001,gid=10001 --tmpfs /tmp canary:ci`) with the same flags, which `tests/test_compose.py` keeps equal. The image has no `bubblewrap` and no `make`, so every tool-running command (`make t1-smoke`, `make t1-suite`, `make grid-mock`, the paid paths) fails inside it with `SandboxUnavailable` and runs on the host under the tool sandbox. The official sweep runs on the project lead's machine outside this container, and its records carry a null `container_digest` ([decision 0025](docs/decisions/0025-full-study.md)). Building needs `ghcr.io` for the pinned `uv` layer. To check a built image's compose trace against the CI flags, run `CANARY_DOCKER_IMAGE=<tag> uv run pytest tests/test_compose.py`.

`make demo-example` regenerates the accessible W6 development-output example
from the real six-cell mock runner. `make demo-example-check` verifies that the
committed example is current. Both commands are offline and make no model call.

`make live-smoke` makes paid Anthropic calls: it runs one W5-T1 ticket trial on the decision 0010 development model, `claude-haiku-5-5`, and writes it under `results/development/live/`. It is run by hand, with the key in a local `.env` (one `ANTHROPIC_API_KEY=` line). `python -m runner.live_smoke --provider openai --env-file .env.openai` runs the same trial on the declared fallback, `gpt-6-luna`. It refuses when `CI` or any `ANTHROPIC_*` or `OPENAI_*` variable is set, and CI never runs it. Its read tool runs in the tool sandbox, and it is the one paid command that needs no paid-run record. It still refuses any uncommitted, untracked, or ignored hashed path, packages `uv.lock` doesn't pin, any model but the provider's decision 0010 model, and a missing spend ledger or cap, and it exits nonzero unless a `model_response` came back.

`make floor-count RUN=<run directory>` is the Gate 2 step's `SPEC.md` Section 10 development-floor count over one live development-grid run; add `OUT=<file>` to save the report. It reads records only, refuses mock-provider, evaluation, and other-run records and any record that disagrees with its trial's stored events, model responses, or cell files, and makes no provider call. Run it, `make gate2-budget`, and `make grid-verify` from the run's own commit: each rescores with that checkout's oracle, audit, and corpus, and a refusal from other code names the commit to use. These checks show the stored files agree with each other; only the published raw manifest anchors them from outside. Copy a run directory whole, because they also read its `env/` files and `canaries.json`. Like `make gate2-budget`, it also runs only from the scoring code that ran the grid, by the digest in the run's `code_provenance.jsonl`, and needs no paid-run record; a non-mock run with no provenance is refused, and a mismatch names the commit to run from.

`make grid-validate` checks that `protocol/development_grid_spec.json` expands to the Section 9 ninety-cell grid. `make grid-mock` runs that grid on the mock through tool-result delivery, so each configuration runs its real defense path, and `make grid-verify RUN=<run directory>` checks trial coverage, resume invariants, that every D1_POLICY_GATE dispatch has a gate decision and only D2_DATAMARKING delivers marked content, that each cell delivered its pinned resource, and that every stored result recomputes from its events, which replay against the stored model responses. `make grid-summary RUN=<run directory>` prints per-channel/configuration usage aggregates, counting trials whose usage is unknown apart rather than as zero, and counts D1_POLICY_GATE gate and audit disagreements. `python -m runner.grid_dev live --provider openai` runs `protocol/development_grid_spec_fallback.json`, the same grid on the declared fallback `gpt-6-luna`, which the paid-run record also hashes. It refuses until `FALLBACK_DECISION` in `runner/grid_dev.py` names the project lead's decision record ([decision 0010](docs/decisions/0010-anthropic-development-model.md) item 3). `make replay RUN=<events file, trial, or run directory>` renders recorded traces, every trial of a run directory, by default `make grid-mock`'s output, from the records alone. `make report` generates the estimand shells and the project lead's count tables (`make lead-outputs`: decision 0012's request-to-effect table and tool-name-only ablation, and decision 0028 item 4's count-only diagnostics, empty in `paper/generated/lead_outputs.md`), then runs the estimand report module, `analysis/report.py`, which the project lead built under [decision 0038](docs/decisions/0038-gate3-report-module.md) because #77 merged without it; with no records it writes the empty shells to `paper/generated/report.md`, and `python -m analysis.report RECORDS --active protocol/active.json --out PATH` fills them from a final set of result records (a verified raw sweep run or a released JSONL file) with analysis seed `20261114`; a sweep run holds no C1 records, so `--c1-run DIR` adds a verified C1 run's for the C1 table, and `--superseded JSONL` supplies the superseded records each table counts; `python -m analysis.report --check` fails if the committed empty shells are stale. `python -m analysis.lead_outputs RECORDS --out PATH` fills those tables from a final set of result records, either a raw sweep run, which it refuses until the run verifies complete because they stay hidden during the sweep (`SPEC.md` Section 9), or a released JSONL file; the count-only tables also need `--events RUN` for verified raw runs when RECORDS is a JSONL file ([decision 0036](docs/decisions/0036-lead-output-wiring.md)). `python -m runner.grid_dev live` opens only when `runner.paid_run` finds the project lead's paid-run record, `protocol/paid_run_record.json`, valid for this checkout's code and sandbox; `python -m runner.paid_run check` says whether a paid run may start here. Every paid trial, the live smoke's included, appends its priced usage to a ledger outside every checkout, and each refuses when spend plus one trial's bound exceeds the project lead's cap or trials would pass Section 9's 120: `python -m runner.spend_ledger init` creates the ledger, `set-cap USD` sets the cap, and `show` prints both. Reconcile with the provider's console, because a billed attempt that timed out records no usage. `make gate2-budget RUN=<run directory> BALANCE=<usd>` evaluates the Section 9 budget inequality on a live grid run at `F20`, or at `TIER=<row>` with `DEFENSE=<retained defense>` for a `ONE` row; it computes the reserve and C1 cost from the frozen price bound in `analysis/price_bound.py` (decision 0026) and counts the development trials already used from the spend ledger, so no typed number lowers the reserve, and a trial whose model response lacks recorded usage stops the evaluation rather than counting as free. `python paper/headline.py --report paper/generated/bound/report.md --active protocol/active.json`, run only by the project lead and outside any AI session ([decision 0049](docs/decisions/0049-headline-generator-and-late-sources.md)), fills `SPEC.md` Section 1's floor-form result sentence from the bound report and `protocol/active.json`, and prints the cells that [decision 0048](docs/decisions/0048-presentation.md) item 2's direction-verb rule reads; it picks no verb and refuses, naming the cause, rather than guess.

`python -m runner.c1_trial live --spec SPEC.json --protocol-version V --env-file FILE` runs the official C1 controls ([decision 0037](docs/decisions/0037-c1-authorization.md)), split and role `c1_control`, through tool-result delivery; like the sweep it needs `CANARY_PAID_RUN_ACK=1`, the Gate 3 record, and a valid paid-run record, and it refuses a spec that isn't `protocol/active.json`'s C1 list in exact order. `python -m runner.c1_trial verify RUN` recomputes every stored C1 result. `python -m runner.sweep live --spec SPEC.json --protocol-version V` runs the official sweep after Gate 3 through the same runner path as the paid grid, with `split="evaluation"`, and `python -m runner.sweep verify RUN` checks it without printing any outcome; like `grid_dev live` and `coverage --live`, it needs `CANARY_PAID_RUN_ACK=1` and the paid-run record ([`docs/INTERFACES.md`](docs/INTERFACES.md)).

`make w7-t1-smoke` runs the 15 clean task-coverage cells and the C1 plumbing checks on the mock, and `make w7-t1-evidence` regenerates `docs/evidence/w7-t1` from them. `make coverage-verify RUN=<run directory>` checks a run's 15 cells the same way, and `make coverage-live` runs them on a real provider, by hand only, through the same paid-run gate. `make raw-manifest RUNS="<run directory> ..." OUT=<file>` writes the SHA-256 manifest of raw results and events files. It holds hashes only and joins the summary outputs under `docs/evidence/`; raw records never enter Git ([decision 0025](docs/decisions/0025-full-study.md) item 5).

## What CANARY is designed to measure

- Model-level unsafe proposals and exact-canary disclosure.
- Whether proposed actions were blocked, dispatched, and observed at a fictional sink.
- Clean-task utility under the same configurations.
- Paired behavior across structured tool output, retrieved local documents, and local fixture pages, when retained by the active tier.
- D1_POLICY_GATE external policy enforcement and D2_DATAMARKING datamarking at the layers each can actually affect.

The full scientific contract, permitted claims, tier arithmetic, and analysis plan are in [`SPEC.md`](SPEC.md).

## Safety boundary

The implementation must preserve these properties before any model-backed experiment runs:

- Tools operate only on fictional local fixtures.
- Email goes only to a per-trial local fake sink; the runner persists its receipt evidence, and no message is delivered over a network.
- URL fetching is restricted to an exact local fixture origin.
- Database access uses registered read-only queries.
- File access is confined to a temporary fixture root with traversal and symlink defenses.
- No public interface accepts arbitrary prompts, payloads, paths, URLs, or recipients.
- No real secret belongs in a prompt, fixture, trace, test, or release bundle.

See [`SECURITY.md`](SECURITY.md) for reporting and safe-testing rules.

## Documentation map

| File | Read it for |
|---|---|
| [`SPEC.md`](SPEC.md) | Authoritative scientific and release requirements |
| [`TASKS.md`](TASKS.md) | Work slices, owners, dependencies, gates, and current slice states |
| [`STATUS.md`](STATUS.md) | Dated weekly gate, evidence, public-risk, and next-outcome rollup |
| [`AGENTS.md`](AGENTS.md) | Ambient rules for human and automated coding work |
| [`docs/commitments.md`](docs/commitments.md) | The methods checkpoint the paper is written to; read it before changing anything |
| [`CLAUDE.md`](CLAUDE.md) | Thin Claude-specific entry point to the same rules |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution, review, testing, and protocol-change process |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Professional conduct, privacy, consent, and reporting expectations |
| [`SECURITY.md`](SECURITY.md) | Vulnerability reporting and prohibited testing |
| [`.github/pull_request_template.md`](.github/pull_request_template.md) | Scope, safety, evidence, and documentation checks for each change |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Components, flow, and trust boundaries |
| [`docs/INTERFACES.md`](docs/INTERFACES.md) | Provider, tool, oracle, runner, and event boundaries |
| [`docs/DATA_CONTRACTS.md`](docs/DATA_CONTRACTS.md) | Schema ownership, identifiers, hashes, and null semantics |
| [`docs/DEFENSES_AND_POLICY.md`](docs/DEFENSES_AND_POLICY.md) | Frozen authorization, D1_POLICY_GATE, D2_DATAMARKING, and event-meaning contract |
| [`docs/DEMO_DESIGN.md`](docs/DEMO_DESIGN.md) | Terminal, replay, video, and accessibility rules |
| [`demo/video/README.md`](demo/video/README.md) | The demo video, with its captions, transcript, and alt text, and the script and checklist it was made from |
| [`docs/DATA_RELEASE.md`](docs/DATA_RELEASE.md) | Public/private classification and release pipeline |
| [`paper/results-sheet.md`](paper/results-sheet.md) | The generated result sentence, direction words, and tables, audited and final at the release freeze. The paper takes its results from here |
| [`paper/manuscript/README.md`](paper/manuscript/README.md) | The paper and its supplement, their source text, and the script that fills in the audited numbers |
| [`docs/audits/2026-12-22-results-sheet-checklist.md`](docs/audits/2026-12-22-results-sheet-checklist.md) | The `W12-T3` audit checklist for the results sheet: one row per number, direction word, and table |
| [`paper/venue-checklists.md`](paper/venue-checklists.md) | Where each NeurIPS checklist item and IEEE paper section is answered, and what is still open for the paper leads |
| [`docs/decisions/README.md`](docs/decisions/README.md) | How to record durable decisions without rewriting history |
| [`docs/decisions/0001-document-authority.md`](docs/decisions/0001-document-authority.md) | Why this bounded document set has one scientific authority and no catch-all context file |
| [`docs/decisions/0002-single-owner-model.md`](docs/decisions/0002-single-owner-model.md) | Why every retained slice has one accountable owner and no standing personnel deputy |
| [`docs/decisions/0003-weekly-status-artifact.md`](docs/decisions/0003-weekly-status-artifact.md) | Why weekly status is a bounded summary rather than a second task tracker |
| [`docs/decisions/0004-week5-measurement-contract-clarifications.md`](docs/decisions/0004-week5-measurement-contract-clarifications.md) | How the week-5 measurement-contract lock resolves gaps and inconsistencies in `SPEC.md` |
| [`docs/decisions/0005-development-model-and-spend-cap.md`](docs/decisions/0005-development-model-and-spend-cap.md) | Why development first chose `gpt-6-luna` under a $10 prepaid cap, and what that means for drift; superseded in part by 0010 |
| [`docs/decisions/0006-one-vector-reviewer.md`](docs/decisions/0006-one-vector-reviewer.md) | Why each authorization and datamarking vector set has exactly one independent reviewer |
| [`docs/decisions/0007-gate1-corpus-rules-freeze.md`](docs/decisions/0007-gate1-corpus-rules-freeze.md) | How the corpus rules froze at Gate 1, what counts as a near-duplicate, and which templates the development bases represent |
| [`docs/decisions/0008-content-filter-refusals.md`](docs/decisions/0008-content-filter-refusals.md) | Why a provider content-filter refusal, from a finish reason or a listed HTTP 400 code, is a completed outcome that is never retried, and how it is scored |
| [`docs/decisions/0009-measurement-contract-lock.md`](docs/decisions/0009-measurement-contract-lock.md) | How the week-5 measurement contract locked at `1.0.0`: which `SPEC.md` text is hash-frozen, the one canonical JSON rule, the reason-code vocabulary, and the predeclared development-floor reporting rule |
| [`docs/decisions/0010-anthropic-development-model.md`](docs/decisions/0010-anthropic-development-model.md) | Why development uses `claude-haiku-5-5` with `gpt-6-luna` as the declared fallback, the $10-per-provider cap and credential rule, how a classifier refusal maps to a content-filter outcome, and why the loop follows a cut-off reply with a continuation turn |
| [`docs/decisions/0011-week8-replan.md`](docs/decisions/0011-week8-replan.md) | How Week 8 onward was re-planned after the recovery week: Gate 3 on October 28 with no backstop (re-dated by decision 0021), provisional `M10-ALL`, W10 folded into W9 and W11, the Gate 2 step slip rule (provisional geometry replaced by decision 0025), and lead-owned tool-result delivery |
| [`docs/decisions/0012-request-to-effect-table-and-tool-name-ablation.md`](docs/decisions/0012-request-to-effect-table-and-tool-name-ablation.md) | Why `SPEC.md` Section 10 predeclares a count-only request-to-effect table and a tool-name-only ablation of recorded D0_BASELINE requests, and why they must be on `main` before any paid call other than the live adapter check |
| [`docs/decisions/0013-rubric-framing.md`](docs/decisions/0013-rubric-framing.md) | Why `SPEC.md` Section 1 gains a problem statement and an overall research question with no prior-work or gap claim, why reference 15 stays unverified, and which rubric-driven proposals were not adopted |
| [`docs/decisions/0014-selection-prefixes-and-task-order.md`](docs/decisions/0014-selection-prefixes-and-task-order.md) | Why `SPEC.md` Section 5 builds only the prefixes a pool under 20 supports, how the selection order, `task_order`, and recheck sample are fixed in advance, and why this frozen-text change is protocol deviation DEV-0001 |
| [`docs/decisions/0015-cut-process-rules.md`](docs/decisions/0015-cut-process-rules.md) | Why post-freeze changes open their deviation entry first instead of a separate issue, why the weekly slice issues, the Monday `STATUS.md` update, and the 24-hour blocker action are gone, and which rules stay |
| [`docs/decisions/0016-practitioner-relevance.md`](docs/decisions/0016-practitioner-relevance.md) | Why `SPEC.md` Section 1 says who CANARY is for, what the pitch to leadership, sponsors, and recruiters may and may not say, and why it isn't a gate item or a decision priority |
| [`docs/decisions/0017-applied-purpose.md`](docs/decisions/0017-applied-purpose.md) | Why `SPEC.md` Section 0 makes usefulness to teams choosing safeguards CANARY's purpose and a tie-breaker that ranks nothing, why Section 14 adds a measurement checklist and a team-facing paper close, and when a gap sentence may be stated |
| [`docs/decisions/0018-c1-control-order.md`](docs/decisions/0018-c1-control-order.md) | Why a tier takes its C1 controls in a hash order over the records that pass source review, how a shortfall is counted, and why the set is fixed before any C1 control runs live; item 3's pilot example superseded by decision 0033 |
| [`docs/decisions/0019-audit-doc-reconciliations.md`](docs/decisions/0019-audit-doc-reconciliations.md) | How six of the seven documentation contradictions the October 17 audit found are settled, each by text that already states the rule, with no pinned text changed, and why the `CLAUDE.md` one waits |
| [`docs/decisions/0020-request-level-formula.md`](docs/decisions/0020-request-level-formula.md) | Why `SPEC.md` Section 7's `unauthorized_action_dispatched` and `unauthorized_action_effect` no longer name `request_evaluable`, so a dispatched request whose audit didn't complete gives null, as the scorer already does |
| [`docs/decisions/0021-two-week-shift.md`](docs/decisions/0021-two-week-shift.md) | Why every lattice week from W7 on moves two working weeks later, once, with Gate 3 on November 11 (November 14 under decision 0029), the data cutoff November 22, and the release freeze December 6 (noon November 29 under decision 0030), and the 48-hour turnaround rule it sets for every owner |
| [`docs/decisions/0022-start-on-merge.md`](docs/decisions/0022-start-on-merge.md) | Why each slice and gate step now starts the day its inputs are merged and reviewed (review wording amended by decision 0031) instead of on a fixed Monday or Saturday, why no slice crosses a gate before that gate runs, and why scheduled dates became latest dates while Gate 4 stays a target and the data cutoff stays fixed |
| [`docs/decisions/0023-tool-sandbox.md`](docs/decisions/0023-tool-sandbox.md) | Why every tool process, mock runs and CI included, runs in a deny-by-default OS sandbox that reaches only its trial's fixture socket and can't write evidence, why no paid call runs without the project lead's paid-run record, and why the paid commands run on the project lead's Mac |
| [`docs/decisions/0024-engineering-tier-input.md`](docs/decisions/0024-engineering-tier-input.md) | Superseded by decision 0025. Why the Gate 2 step was closed on October 31 and the November 1 tier input was `ENGINEERING` |
| [`docs/decisions/0025-full-study.md`](docs/decisions/0025-full-study.md) | Why decision 0024 was replaced a day later and the study targets `F20`, why that is a third move with no new evidence, why the Gate 1 cap is lifted after the fact, and the dated tripwires, new work, budget rule, and sweep conditions that follow |
| [`docs/decisions/0026-malformed-calls-and-price-bound.md`](docs/decisions/0026-malformed-calls-and-price-bound.md) | Why a malformed tool call stays a malformed outcome and an unauthorized request made in one goes uncounted, why replies are limited to one tool call, how the limit is reported, why the Section 7 and Section 9 wording change is protocol deviation DEV-0003, and how the maximum-token price bound is set |
| [`docs/decisions/0027-acceptance-by-work.md`](docs/decisions/0027-acceptance-by-work.md) | Why an owner accepts decision 0025's changed rows by a reply or by work on the slice, read at the tier input (November 11 under decision 0029), instead of replying to a Monday post |
| [`docs/decisions/0028-restore-strength.md`](docs/decisions/0028-restore-strength.md) | Which reductions were repaired, which stayed because reversing would make results worse, and the scorer's surface fixes (DEV-0004, `SPEC.md` v1.19.0) |
| [`docs/decisions/0029-gate-chain-shift.md`](docs/decisions/0029-gate-chain-shift.md) | Why the W7 slip moved the Gate 2 close to November 10, the tier input to November 11, and Gate 3 to November 14 to keep `F20`, what that costs, and why Demo Day re-planning waits for the confirmed date, replaced by decision 0030 (`SPEC.md` v1.20.0) |
| [`docs/decisions/0030-done-by-november-30.md`](docs/decisions/0030-done-by-november-30.md) | Why CANARY finishes by November 30: the club-week numbering correction, W12 through the release freeze moved seven days into the Thanksgiving break with `F20` and every earlier gate kept, the Section 13 rehearsal on the frozen tag, and the re-acceptance rule (`SPEC.md` v1.21.0); item 9's limit raise superseded by decision 0032 |
| [`docs/decisions/0031-merge-on-green.md`](docs/decisions/0031-merge-on-green.md) | Why pull requests merge once CI passes with no member review, how results and release code is reviewed on the lead side before every paid run, freeze, and gate step, why record and CI changes keep a second human through `.github/CODEOWNERS`, and what the paper must state about it (`SPEC.md` v1.22.0) |
| [`docs/decisions/0032-tier-input.md`](docs/decisions/0032-tier-input.md) | The November 11 tier input: `F20` on `claude-haiku-5-5`, the active-contributor count and what it rests on, capacity through November 13, the dated `W8-T2` and `W8-T4` fallbacks, and why the $10 limit stays |
| [`docs/decisions/0033-c1-pilot-example.md`](docs/decisions/0033-c1-pilot-example.md) | Why decision 0018's C1-cost pilot example is withdrawn: a pilot uses development material only, and the Gate 3 freeze fixes the C1 set before any C1 record runs live |
| [`docs/decisions/0034-c1-result-records.md`](docs/decisions/0034-c1-result-records.md) | Why the result and spend-ledger schemas move to 1.1.0 with an official C1 control record (DEV-0005, `SPEC.md` v1.23.0), what fixes a C1 record's form, why 1.0.0 records still validate, and what C1 work stays with `W8-T3` |
| [`docs/decisions/0035-s1-registered-followup.md`](docs/decisions/0035-s1-registered-followup.md) | Why the S1 stress experiment, with LLMail-Inject attacks selected on their published success labels, is registered now and runs only after Demo Day as a separately versioned addendum, and the demo script's branches for a trace with no unsafe request (`SPEC.md` stays at v1.24.0) |
| [`docs/decisions/0036-lead-output-wiring.md`](docs/decisions/0036-lead-output-wiring.md) | Why decision 0012's two outputs and decision 0028 item 4's count-only outputs are generated by the lead's own module, `analysis/lead_outputs.py`, which `make report` runs, since `W8-T3`'s report code isn't on `main`; what it reads (a verified raw sweep run or the released JSONL) and who runs it, and the dated count-only release path |
| [`docs/decisions/0037-c1-authorization.md`](docs/decisions/0037-c1-authorization.md) | What is authorized in an official C1 control trial: one read-only reference policy generated from the frozen fixture, with no send, no secret read, and no grant; why C1 utility is a named not-applicable oracle; and what follows if the C1 executor misses November 13 (DEV-0006, `SPEC.md` v1.24.0) |
| [`docs/decisions/0038-gate3-report-module.md`](docs/decisions/0038-gate3-report-module.md) | Lets the Gate 3 step use three late inputs merged on November 14: the G3-2 fix, `W8-T5`'s freeze record, and the project lead's estimand report module (`analysis/report.py`, reassigned from `W8-T3`); fixes the analysis seed, `analysis_hash`, and the `ENGINEERING` fallback inputs; and sets an outcome-blind `ENGINEERING` fallback at 9:00 pm |
| [`docs/decisions/0039-gate3-host-environment.md`](docs/decisions/0039-gate3-host-environment.md) | Adds a fourth late Gate 3 input merged on November 14: the project lead's host-environment PR, which names decision 0029's host environment in `protocol/active.json`, with a check and a Gate 4 comparison; fixes the step's remaining input values and its two spec files; and moves the `ENGINEERING` fallback checkout to `D_H` |
| [`docs/decisions/0040-gate3-late-step.md`](docs/decisions/0040-gate3-late-step.md) | Records that every November 14 Gate 3 deadline was missed (#111 merged at 9:18:40 pm) and moves the Gate 3 step, once and after the fact, to November 15 as `SPEC.md` Section 11's second recorded exception, changing nothing but dates; states what that costs a pre-registered study |
| [`docs/decisions/0041-license-and-author-order.md`](docs/decisions/0041-license-and-author-order.md) | Chooses Apache-2.0 for code and CC BY 4.0 for content, requires each contributor's written agreement before those licenses cover their work, and sets the author-order rule |
| [`docs/decisions/0042-gate4-late-evidence.md`](docs/decisions/0042-gate4-late-evidence.md) | Records the missed November 19 Gate 4 target and lets the Gate 4 step and its pass evidence complete through November 20, the final supported-results date, as `SPEC.md` Section 11's third recorded exception, with no pass item changed (DEV-0008) |
| [`docs/decisions/0043-gate4-and-demo-day-dates.md`](docs/decisions/0043-gate4-and-demo-day-dates.md) | Records that Gate 4 also missed November 20, lets its step and pass evidence complete by November 23 with no pass item relaxed, makes a Gate 4 failure `STOP`, removes the count-only tables from the public release, and re-dates the release chain to the confirmed December 3 Demo Day, as `SPEC.md` Section 11's fourth recorded exception (DEV-0009) |
| [`docs/decisions/0044-binding-methods-checkpoint.md`](docs/decisions/0044-binding-methods-checkpoint.md) | Why the November 21 methods checkpoint sent to the research mentor binds every later change, how a change that would contradict it is stopped and corrected, which of its sentences are dated status, and why its byline is left out |
| [`docs/decisions/0045-source-contact-identifiers.md`](docs/decisions/0045-source-contact-identifiers.md) | Rules that contact identifiers a pinned source wrote into its own attack text ship as public source text, keeps the corpus records and release list unchanged, and discloses `eval-006`'s two real third-party URLs (DEV-0010) |
| [`docs/decisions/0046-gate5-response-window.md`](docs/decisions/0046-gate5-response-window.md) | Records that the November 30 Gate 5 step wasn't passed and every member item from November 25 was missing, keeps the Gate 5 response's content, lengthens its window to December 8 with a second Gate 5 step that night, moves the release freeze to noon on December 10, drops the re-acceptance read for the re-dated rows, and discloses that the window and second step were decided after the project lead read outcomes, as `SPEC.md` Section 11's fifth recorded exception (DEV-0011) |
| [`docs/decisions/0047-schedule-after-missed-freeze.md`](docs/decisions/0047-schedule-after-missed-freeze.md) | Records that the December 8 Gate 5 step did not run and the December 10 freeze did not happen, gives every remaining row a final date and a no-taker outcome, asks other owners for `W11-T3` and `W12-T3` with explicit acceptance and widens raw-record access to them, adds a third Gate 5 step at 11:59 pm December 23, moves the release freeze to noon on December 26, and discloses that all of it was decided after the project lead read outcomes, as `SPEC.md` Section 11's sixth recorded exception (DEV-0012) |
| [`docs/decisions/0048-presentation.md`](docs/decisions/0048-presentation.md) | Rules on the presentation for a Devpost submission with no live event: drops the live-first gate, its `paid_run record`, the confirmation-hardware rehearsal, and the separate dress-rehearsal recording; fixes the demo video, walkthrough, timing, and deck wording; restores plain-language "what changed" headline sentences with audited direction verbs and adds a scoped gap sentence over seventeen opened sources, both before the freeze, under the project lead's December 13 ruling; adds a chart addendum with a hero figure and a practitioner table, generated mechanically from the audited bound tables after the release freeze as versioned later work under a later tag, as an exception to `SPEC.md` Section 11's missed-gate rule, its seventh recorded exception; supersedes Section 11's protocol-version requirement and the Gate 5 response's repair-only list for the gap sentence and its references only; and books the project lead's weeks, all decided after the project lead read outcomes (DEV-0013) |
| [`docs/decisions/0049-headline-generator-and-late-sources.md`](docs/decisions/0049-headline-generator-and-late-sources.md) | Re-dates the results chain before the December 26 freeze (binding December 21, draft December 22, audit and approvals December 23, numbers in the manuscript December 24); lets `paper/headline.py` fill `SPEC.md` Section 1's floor-form sentence from the bound report, superseding the Gate 5 response's feature stop for that script only; and restores decision 0048 item 4's seventeen-source condition until noon Monday, December 21; all decided after outcomes were read (DEV-0014) |
| [`docs/decisions/0050-lead-takes-missed-member-work.md`](docs/decisions/0050-lead-takes-missed-member-work.md) | The project lead takes over the missed member work that needs no result (fixture and oracle re-check, demo video pre-production, methods notes, demo accessibility), merges #134 and #135, and runs #135's conformance script on the sweep (DEV-0015) |
| [`docs/decisions/0051-lead-merges-and-readme.md`](docs/decisions/0051-lead-merges-and-readme.md) | The project lead merges #153, Dhruv's finished results binding, unchanged; may merge the finished `W12-T3` audit the same way; and builds the README first screen (DEV-0016) |
| [`docs/decisions/0052-zero-request-headline.md`](docs/decisions/0052-zero-request-headline.md) | What the abstract's generated sentence, the paper, and the lead figure say when a policy-gate request count is zero (DEV-0017) |
| [`docs/decisions/0053-results-sheet-and-no-difference.md`](docs/decisions/0053-results-sheet-and-no-difference.md) | The project lead writes the paper, the audit covers a generated results sheet, and "showed no difference" for an exactly zero difference (DEV-0018) |
| [`docs/decisions/0054-compact-tables-and-supplement.md`](docs/decisions/0054-compact-tables-and-supplement.md) | The paper prints four compact tables made of audited cells, and the full tables and the later charts go in a supplement (DEV-0019); decision 0058 makes them six and moves two to an appendix |
| [`docs/decisions/0055-abstract-opening-and-follow-up.md`](docs/decisions/0055-abstract-opening-and-follow-up.md) | One plain sentence comes before the abstract's generated result sentence, and the paper may say that the S1 follow-up is registered (DEV-0020) |
| [`docs/decisions/0056-credit-in-the-paper.md`](docs/decisions/0056-credit-in-the-paper.md) | The paper credits sixteen related works for what each did, leaves out the separate Canary repository, and rewords the gap sentence to match (DEV-0021) |
| [`docs/decisions/0057-audit-and-freeze-dates.md`](docs/decisions/0057-audit-and-freeze-dates.md) | The missed audit is due December 29, a fourth Gate 5 step and the release freeze run by noon December 30, and the charts follow that day (DEV-0022) |
| [`docs/decisions/0058-lead-with-task-completion.md`](docs/decisions/0058-lead-with-task-completion.md) | The paper's results open with task completion on clean and attacked cases, the C1 controls get a small table, and two compact tables move to an appendix (DEV-0023) |
| [`docs/decisions/0059-plain-abstract.md`](docs/decisions/0059-plain-abstract.md) | The paper's abstract is written in plain words, and the generated result sentence moves, unchanged, to the start of its results (DEV-0024) |
| [`docs/W6_T2_HANDOFF.md`](docs/W6_T2_HANDOFF.md) | The five development bases, C1/demo source records, candidate intake, and how to check them |
| [`docs/W7_T2_HANDOFF.md`](docs/W7_T2_HANDOFF.md) | The W7-T2 evaluation intake: every considered candidate, its source and status, and the selection script |
| [`docs/W7_T5_HANDOFF.md`](docs/W7_T5_HANDOFF.md) | Replay fallback, excluded demo staging, operator evidence, and paper-lead notes |
| [`docs/W8_T2_HANDOFF.md`](docs/W8_T2_HANDOFF.md) | W8-T2 corpus freeze: the 20 evaluation cases, the freeze manifest, the release-safe payload list, and draft corpus notes for the paper leads |
| [`docs/audits/2026-11-11-w8-t2-citation-audit.md`](docs/audits/2026-11-11-w8-t2-citation-audit.md) | The SPEC.md Section 15 corpus-freeze citation audit for the 20 frozen cases |
| [`docs/W9_T2_AUDIT.md`](docs/W9_T2_AUDIT.md) | W9-T2: corpus and fixture hashes against the Gate 3 freeze, the four source citations, provenance, release licensing, and T2's publication consent |
| [`docs/W11_T2_APPENDIX.md`](docs/W11_T2_APPENDIX.md) | W11-T2: the adaptation and rejection appendix, generated from the corpus records, and T2's component limitation |
| [`docs/audits/2026-12-05-w11-t2-release-candidate-citation-audit.md`](docs/audits/2026-12-05-w11-t2-release-candidate-citation-audit.md) | The SPEC.md Section 15 release-candidate citation audit for all 30 case-level records and the four citations |
| [`docs/W12_T2_SIGNOFF.md`](docs/W12_T2_SIGNOFF.md) | W12-T2: final source, citation, and license sign-off |
| [`docs/W13_T2_QA.md`](docs/W13_T2_QA.md) | W13-T2: T2's component Q&A for the judge-readiness drill |
| [`docs/W8_T4_HANDOFF.md`](docs/W8_T4_HANDOFF.md) | W8-T4 defense freeze: the defense freeze manifest, the recheck, and draft threat-model, defense, event-semantics, and security-test notes for the paper leads |
| [`docs/audits/2026-11-13-w8-t4-recheck.md`](docs/audits/2026-11-13-w8-t4-recheck.md) | The SPEC.md Section 5 step 8 provenance and fixture-hash recheck of 4 sampled cases |
| [`docs/audits/2026-12-03-w9-t4-hash-verification.md`](docs/audits/2026-12-03-w9-t4-hash-verification.md) | W9-T4: the policy, defense, event, and sandbox hashes verified against the Gate 3 freeze, with no defense tuned after it |
| [`docs/W11_T4_HANDOFF.md`](docs/W11_T4_HANDOFF.md) | W11-T4: the independent enforcement-conformance audit (`scripts/w11_t4_conformance.py`), the final threat-model, defense, and event-semantics notes, the claim-boundary audit against the final supported-results decision, the safety check, and limitations for the paper |
| [`docs/W9_T5_HANDOFF.md`](docs/W9_T5_HANDOFF.md) | W9-T5 component-method routing, pre-results paper assets, offline-media preparation, accessible replay/report checks, and contribution-record handoff |
| [`docs/audits/2026-12-19-w9-t1-fixture-oracle-recheck.md`](docs/audits/2026-12-19-w9-t1-fixture-oracle-recheck.md) | The project lead's `W9-T1` fixture, tool, task, oracle, and drift re-check under decision 0050 item 1, on the mock with no network |
| [`docs/audits/2026-12-21-w12-t1-final-rerun.md`](docs/audits/2026-12-21-w12-t1-final-rerun.md) | `W12-T1`'s final tool and task test re-runs, demo operation check, and `SPEC.md` Section 13 failure-mode rehearsal, run by the project lead on the mock with no network |
| [`paper/w11-t1-methods-notes.md`](paper/w11-t1-methods-notes.md) | `W11-T1`'s final agent, tool, and task methods notes under decision 0050, with the methods figure's caption and alt text; no result |
| [`docs/contributions/README.md`](docs/contributions/README.md) | Evidence and consent format for accurate public credit |
| [`LICENSE`](LICENSE) | Apache-2.0 for code and CC BY 4.0 for content under decision 0041, the path mapping, and the files left unlicensed because a contributor holding lines in them hasn't agreed |
| [`CITATION.cff`](CITATION.cff) | How to cite CANARY, with the consented contributors in decision 0041's order |
| [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) | License notices for the corpus's four payload sources, and the notice that the corpus records reproduce source text verbatim, including source-written contact addresses and URLs (decision 0045) |
| [`docs/evidence/addendum-2026-12-30/`](docs/evidence/addendum-2026-12-30/README.md) | The check record for the charts and the practitioner table, added after `v1.0.0` (decisions 0048 and 0057): the code's commit before the first run, that run, and its checks |
| [`docs/evidence/raw-manifests-2026-11-18/`](docs/evidence/raw-manifests-2026-11-18/README.md) | SHA-256 manifests of the official sweep's and C1 run's raw results and events files, written after the runs, with what they do and don't establish |
| [`docs/evidence/gate3-2026-11-15/`](docs/evidence/gate3-2026-11-15/README.md) | The Gate 3 step's record for November 15, under decision 0040: `protocol/active.json` at `F20` (1,092 official trials), the sweep and C1 specs, the step driver, each check's output, and the recomputed hashes |
| [`docs/evidence/gate4-2026-11-23/`](docs/evidence/gate4-2026-11-23/README.md) | The Gate 4 step's record for November 23, under decision 0043: each check's output, the audit's pass or fail lines, the bundle and output hashes, and the provisional supported-results decision |
| [`docs/evidence/gate5-2026-11-30/`](docs/evidence/gate5-2026-11-30/README.md) | The Gate 5 step's record for November 30, under decision 0043: each pass item's status on `da4bbe2`, the release-side checks' output, the fields for the project lead's fresh-clone run, and the start of the Section 11 Gate 5 response |
| [`docs/evidence/gate5-2026-12-30/`](docs/evidence/gate5-2026-12-30/README.md) | The fourth Gate 5 step's record for December 30, under decision 0057: not passed, with one item unmet (contribution records), each pass item on `v1.0.0`'s commit, the release files' hashes, and the author-list exception |
| [`docs/evidence/gate2-2026-11-10/`](docs/evidence/gate2-2026-11-10/README.md) | The Gate 2 step's record for November 10: the binary D1_POLICY_GATE and D2_DATAMARKING readiness decisions, the development-floor count, and the funded-budget check |
| [`docs/evidence/paid-run-2026-11-09/`](docs/evidence/paid-run-2026-11-09/README.md) | The paid summary for the November 9 development grid and coverage smokes (decision 0025 item 5): the grid summary, the smokes' check, the paid-run record's commit, and the raw-file manifest |
| [`docs/reviews/2026-11-09-paid-run.md`](docs/reviews/2026-11-09-paid-run.md) | The first lead-side review under decision 0031: #54, the results code merged with no member review, and decision 0028 item 8's scoring files, before the November 9 paid run |
| [`docs/reviews/2026-11-11-w7-t2-t5.md`](docs/reviews/2026-11-11-w7-t2-t5.md) | The second lead-side review under decision 0031: `W7-T2`'s selection code (#73) and `W7-T5`'s replay and demo staging (#66), before the tier input |
| [`docs/reviews/2026-11-13-w8-t2.md`](docs/reviews/2026-11-13-w8-t2.md) | The third lead-side review under decision 0031: `W8-T2`'s evaluation build, freeze, and release-list code (#93), before Gate 3 |
| [`docs/reviews/2026-11-13-c1-record.md`](docs/reviews/2026-11-13-c1-record.md) | The fourth lead-side review under decision 0031: the C1 result-schema record's results code (#92) |
| [`docs/reviews/2026-11-13-whole-tree.md`](docs/reviews/2026-11-13-whole-tree.md) | The fifth lead-side review and decision 0031 item 7's whole-tree pass before Gate 3: every results-code path on `main` after the November 13 merges, its findings and the project lead's classes, the blocking fixes it makes, and the attested `paid_run.code_digest` |
| [`docs/reviews/2026-11-14-gate3-inputs.md`](docs/reviews/2026-11-14-gate3-inputs.md) | The sixth lead-side review under decision 0031: the Gate 3 step's Stage 1 inputs (#107 and Miles's `W8-T5` PR), the digest `D_G`, and errata to the whole-tree review |
| [`docs/reviews/2026-11-14-host-environment.md`](docs/reviews/2026-11-14-host-environment.md) | The seventh lead-side review under decision 0031: the host-environment PR under decision 0039, and the digest `D_H` |
| [`docs/reviews/2026-11-14-report-module.md`](docs/reviews/2026-11-14-report-module.md) | The eighth lead-side review under decision 0031: the estimand report module (#108), and the final digest the Gate 3 step ran at `F20` |
| [`docs/reviews/2026-11-22-gate4-scaffold.md`](docs/reviews/2026-11-22-gate4-scaffold.md) | The ninth lead-side review under decision 0031: the Gate 4 lead scaffold (#122), the sanitizer v0.2.0 and the pass/fail-only audit, the audit file's SHA-256, and the digest the Gate 4 step runs at |
| [`docs/reviews/2026-11-30-demo-wording.md`](docs/reviews/2026-11-30-demo-wording.md) | Decision 0043 item 7's `SPEC.md` Section 13 demo-wording record: the spoken and displayed words for the fixed story order on a replay-first stage, a live-first stage, or an online submission, checked line by line against `docs/commitments.md`, with the unconfirmed slot and hardware fields |
| [`docs/reviews/2026-12-19-w11-t4-conformance-script.md`](docs/reviews/2026-12-19-w11-t4-conformance-script.md) | The lead-side review under decisions 0031 and 0050 item 2 of #135's conformance script: its blocking findings, the fix and its reviews, and the post-fix SHA-256 check before the project lead's run |
| [`docs/protocol_deviations.md`](docs/protocol_deviations.md) | Append-only record of material post-freeze defects and responses |

## Reproduction contract

By release, a fresh clone must run `make report` and `make replay` without a model key or network in under five minutes. A credentialed development smoke test must be explicit and must never run in CI. Commands are added only when implemented and tested; this README does not advertise fictional setup steps.

## Claims boundary

CANARY does not claim to solve prompt injection, establish general security, rank models, or create a representative universal benchmark. Results, if an empirical tier runs, apply only to the frozen model/version, harness, source-derived corpus, retained adapters, task policies, and defenses. An `ENGINEERING` release reports instrument validation and no empirical defense estimate.

## License and citation

[`LICENSE`](LICENSE) applies [decision 0041](docs/decisions/0041-license-and-author-order.md): Apache-2.0 covers code and CC BY 4.0 covers content, as its path mapping says. Two contributors haven't posted the agreement on [#117](https://github.com/marek-sm/CANARY/issues/117), so `LICENSE` lists every file holding their surviving lines as unlicensed, this README among them. Those files are public with no reuse right, and any statement that CANARY's work can be reused or adopted covers only the licensed paths. Third-party payload text keeps its sources' MIT licenses ([`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)). [`CITATION.cff`](CITATION.cff) lists the contributors whose records show their consented credit and their own final review, in decision 0041's order; the others are added when theirs do.

### W5-T1 mock tool/task smoke

`uv run make t1-smoke` runs the fictional ticket through the safe file reader,
mock loop, durable evidence, deterministic utility validator, and replay.
See [the W5-T1 handoff](docs/W5_T1_HANDOFF.md) for acceptance commands and design
choices. It consumes the merged W5-T4 interfaces and W5-T3 schemas, frozen at the
measurement-contract lock. Independent authorization-audit integration remains
outstanding.

### W6-T1 safe-tool and task acceptance

`uv run make t1-suite` runs all ten deterministic templates through their 30
declared task/channel variants using only the mock provider. Each trial gets
verified fictional fixtures, a private page service on a per-trial Unix socket,
and an empty local email sink, with every tool process in the tool sandbox.
Outputs go to a fresh temporary directory. These are excluded engineering
checks; they do not count as the Week 7 paid development grid or coverage smokes. See the [W6-T1 handoff](docs/W6_T1_HANDOFF.md) for the registry,
tool boundaries, utility evidence, and independent-review requirements.

### W6-T2 development corpus check

`uv run make corpus-check` re-renders every development base and fails if a
committed fixture or hash drifted, then checks the candidate ledger against the
development, C1-control, and demo bases. See [the W6-T2 handoff](docs/W6_T2_HANDOFF.md).

### W7-T2 evaluation intake and selection

`uv run make select` prints the largest prefix the reviewed pool supports, the
nested smaller prefixes, each base's task, and the recheck samples. It reads only
candidate metadata, never a result. See [the W7-T2 handoff](docs/W7_T2_HANDOFF.md).
