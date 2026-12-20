# Lead-side review of the W11-T4 conformance script

- **Review:** a lead-side AI review under [decision 0031](../decisions/0031-merge-on-green.md) item 5 and [decision 0050](../decisions/0050-lead-takes-missed-member-work.md) item 2, of #135's branch at commit `aa5d40a8081db01c9681f57e20d0b02dc0b8d495`.
- **Files reviewed:** `scripts/w11_t4_conformance.py` and `tests/test_w11_t4_conformance.py`, against `SPEC.md` Sections 6, 7, and 10, `defenses/policy_gate.py`, `oracles/authorization/audit.py`, `runner/execute.py` (`build_tool_events`), `runner/delivery.py` (`TrialTools`), `agent/loop.py`, `runner/sweep.py` (`verify_sweep`), `defenses/freeze.json`, and `docs/DATA_RELEASE.md`.
- **Method:** Claude, an AI assistant, read the code and ran mock-only tests. No provider or network call was made, and no run folder was opened. Extra tamper cases ran from a scratch folder outside the repository, on the mock sweep that `tests/test_gate4_audit.py` builds.
- **Script SHA-256 at the reviewed commit:**

```text
64c9dca9fb0f15f100712626de2a12fe104069ddd85ca4ccf19a7891796fc49d  scripts/w11_t4_conformance.py
```

- **Test result:** `uv run --offline pytest -q tests/test_w11_t4_conformance.py`: 17 passed.
- **Open blocking findings at the reviewed commit:** 4 (W11-1 to W11-4). The fix closes all four; see [Fix review](#fix-review). Decision 0050 item 2 applies: #135 merges first, then a lead pull request carries the fix, and the same review runs on its diff before the run.
- **Safety findings:** none.

## What holds

- **Outcome-blind output.** Standard output prints only one `<check>: PASS`, `<check>: FAIL`, or `egress-hosts: NOTE (informational)` line per check. No count, rate, or ID reaches it. The detail goes only to `--out`.
- **`--out` refusal.** The script checks `--out` before it reads any record. It walks up to the nearest existing folder and asks Git. Symlinks are resolved first.
- **Safety.** The script imports no network code and starts no tool or fixture service. It only reads the raw run, and it writes only the `--out` file and that file's parent folders.
- **Frozen code.** It imports only `defenses.interfaces`, `defenses.policy_gate`, `oracles.authorization.audit`, `runner.delivery`, and `tasks.registry`, all unchanged by #135. #135 changes six files: the script, its test, `README.md`, the handoff, the W9-T4 audit record, and Dhruv's contribution file. `analysis_hash` covers only `analysis/`, so it doesn't change.
- **Replay inputs match the runner.** The audit replay follows `build_tool_events`. The gate replay starts from the same grants as `TrialTools` and keeps the gate's next grant state only on dispatch, as `gate_and_dispatch` does. Records are read from `<run>/*/results.jsonl`, the layout `verify_sweep` reads.

## Findings

| ID | Finding | Blocking? | Why |
|---|---|---|---|
| W11-1 | **`dispose-or-block` fails every real gate block.** The runner logs an `effect_observation` event for a blocked request too, with no effect (`TrialTools._blocked_effect`). The check treats the event's presence as "executed". The mock sweep has no D1 block, so the tests never reach this path. A scratch case shaped like a runner block fails only this check | Yes | False FAIL on any sweep where the gate blocked a request |
| W11-2 | **`gate-replay` fails a D1 request that never reached the gate.** A trial that ends with a provider content filter on a recorded call has a `tool_requested` event but no gate record (`agent/loop.py`). The replay still runs and reports a mismatch. A scratch case confirms it | Yes | False FAIL on any D1 trial ended that way |
| W11-3 | **A result whose requests are missing from its events skips checks B to G.** If a trial's `tool_requested` events are missing or grouped under another trial ID, the script returns early and reports PASS. It never checks that every stored tool event has a request. A scratch case passes every check | Yes | Silent skip: a false PASS |
| W11-4 | **A request with no stored gate decision may dispatch unnoticed.** The "denied but executed" check runs only when `disposition_observed` is true and a gate decision is stored. A `POLICY_UNAVAILABLE` request, which must fail closed (`SPEC.md` Section 6), isn't checked. `gate-replay` catches most such cases, but not one where the replay also can't complete | Yes | False PASS on a fail-open |
| W11-5 | An uncaught error prints a Python traceback to standard error. It can name a base case, a call ID, or an argument key. The exit code is then 1, not the documented 2. Standard output stays empty, so no PASS line appears | No | Not an outcome. Decision 0050 item 2 already gives AI only the standard-output lines |
| W11-6 | `marking-scope` tests whether `unmarked_observation_sha256` is present, not whether it has a value. A null value would pass | No | The runner always writes a digest there |
| W11-7 | Git reports "not a work tree" inside a `.git` folder, so `--out` under `.git/` is accepted. `GIT_DIR` or `GIT_WORK_TREE` in the environment can also change the answer | No | The run writes to a plain private folder with no Git variables set |
| W11-8 | `gate-audit` checks only for a stored `false`. It doesn't recompute the match from the two replays, so a null where a value is due passes | No | That is the check's stated scope, and checks B and C replay both inputs |
| W11-9 | `audit-replay` compares reason codes only when the stored audit decision has them. A missing audit decision with the right verdict passes | No | The verdict is still compared. The result schema requires the field but allows null, so only a null decision beside the right verdict gets through |
| W11-10 | The mock sweep has no gate block, no content-filter end, and no `POLICY_UNAVAILABLE` decision. The deny path is tested only by tampers | No | Test coverage. The fix should add W11-1 to W11-3's cases as tests |
| W11-11 | The handoff's result block names `Dhruv235` as the runner. Decision 0050 item 2 fills it as "run by the project lead with Dhruv's script" | No | Document text, filled by the result pull request |

## The fix for W11-1 to W11-4

Under D1_POLICY_GATE, the gate replay runs only for a request that reached the gate, and only a request at the step the trial ended on (`trial_ended`'s `steps_used`) may lack a gate record. "Executed" means a tool result, a sink receipt, or an observed effect. Any request without an allowing gate decision fails if it executed. Every stored tool event must have a stored request.

A patched copy passed the four scratch cases and all 17 of #135's tests. The fix review below records the final SHA-256.

## Fix review

Decision 0050 item 2's review of the fix's own diff, on branch `lead/w11-t4-conformance-fix`, built on #135's commit `aa5d40a`. The fix changes only `scripts/w11_t4_conformance.py` and adds `tests/test_w11_t4_conformance_tamper.py`. Each fix wrote failing repro tests first, then changed the script. Fix review 2's one-line fix has had no review of its own.

| Review | Found | Repro tests before the fix | After the fix |
|---|---|---|---|
| This review | W11-1 to W11-4 | 6 tests: 5 failed, 1 passed (the standard-output test) | All 6 pass |
| Fix review 1 | Two blocking: missing requests with rebuilt tool events still skipped B to G; a last request with an effect record but no gate record passed `gate-replay` | 3 new tests: 2 failed, 1 passed | All 9 pass |
| Fix review 2 | One blocking: the no-gate-record exemption covered any last request, not only one at the step the trial ended on (needs several hand-deleted events; no runner writes that) | 1 new test failed | All 10 pass |

`W11-T4`'s `TASKS.md` sentence (decision 0050) records this fix as a visible scope change.

The final rule matches the runner's own content-filter rule (`runner/execute.py`, `build_tool_events`): a request may lack a gate record only at `trial_ended`'s `steps_used`.

- **Script SHA-256 after the fix:**

```text
dad1c916e7ffbb1765c7f233ca00da8aee80805d9b1d130e837d8eea825506a4  scripts/w11_t4_conformance.py
```

- **Tests after the fix:** the 10 tamper tests and #135's 17 tests pass (164 targeted tests in all); the full suite has 4,469 passed and 75 skipped (environment skips), with no failures.
- **Open blocking findings:** none known.
- **Known gaps, not blocking:** the mock sweep still has no gate block, content-filter end, provider error, or `POLICY_UNAVAILABLE` trial, so those paths are tested only on edited records (W11-10). An allowed D1 request with a tool result but no `tool_dispatch` event passes D; it predates the fix and needs an edited record.

## Before the run

> Run only the script whose SHA-256 is the post-fix value above, `dad1c916…506a4`, after the fix pull request merges. From the repository root, at the commit you run:
>
> ```sh
> shasum -a 256 scripts/w11_t4_conformance.py
> ```
>
> Refuse the run on any mismatch.
