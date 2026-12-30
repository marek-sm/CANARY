# W12-T1 final re-runs, demo operation, and failure-mode rehearsal

`W12-T1`'s pull request didn't arrive by 6:00 pm Monday, December 21, so the row is unmet ([decision 0047](../decisions/0047-schedule-after-missed-freeze.md) item 5). That record gives the project lead the video cut only. The project lead ran the checks below as evidence for the third Gate 5 step, outside that fallback; they don't complete the row. AI ran every command below on December 21, 2026, at commit `118105e77a7bf976012fd7aaceaaa26ee697a10f`, on the project lead's Mac (Apple M5, macOS 27.2.1, Python 3.11.9), with no provider call and no API key set. No member reviewed it. It reads no study result and carries none.

## Final tool and task test re-runs

| Command | Result |
|---|---|
| `make freeze-check` | Exit 0, no drift |
| `make defense-freeze-check` | Exit 0, no drift |
| `make corpus-check` | Exit 0; `49 ledger rows, 32 kept, 10 reserved bases, 0 problems` |
| `make output-freeze-check` | Exit 0, no drift |
| `make demo-example-check` | Exit 0, no drift |
| `make paper-shells-check` | Exit 0, no drift |
| `make sandbox-check` | Exit 0; `86 passed` |
| `pytest -q` on the 11 tool, task, and oracle files the [`W9-T1` re-check](2026-12-19-w9-t1-fixture-oracle-recheck.md) lists | Exit 0; `1349 passed` |
| The full suite | 4,500 passed, 75 skipped, 0 failed |

Each command ran under `uv run --offline`. The full suite ran as one `pytest` process per test file, five at a time; all 105 files exited 0, and the counts are the sum of their summary lines. The 75 skips were not inspected one by one. No command changed a tracked file.

## Demo operation

`make replay` renders the committed mock trace `demo/recorded/w7-t5` in 0.2 seconds with no key and no network. Its output is identical to [`demo/video/capture/replay_w7-t5.txt`](../../demo/video/capture/replay_w7-t5.txt), the source of the demo video's trace frames.

## Failure-mode rehearsal (`SPEC.md` Section 13)

Decision 0047 item 5 records `W12-T1`'s rehearsal as failed when the row misses its date, and that stands for the row. The project lead ran the rehearsal late, with replay and the mock provider, as evidence for the third Gate 5 step on December 23. That step decides whether it meets the pass item.

| Failure | What ran | What happened |
|---|---|---|
| Provider timeout | `tests/test_stop_rule.py::test_two_infrastructure_failures_in_a_row_stop_the_run`, whose scripted provider times out on every call, and `tests/test_anthropic_adapter.py::test_loop_retries_twice_then_infrastructure_failure`, on a fake provider that returns errors. `make replay`, run separately, is the fallback | 2 passed. Failed trials are recorded as infrastructure failures and the run stops. The replay needs no provider and finishes in 0.2 seconds |
| Defense failure | `tests/test_policy_gate.py::test_gate_fails_closed_with_the_frozen_unavailable_observation`, where the policy check crashes or gives no decision, and `tests/test_demo_known_traces.py::test_replay_reads_each_display_label_from_schema_valid_records` | 3 passed (the gate test runs once for each case). The gate gives no dispatch when its check fails, and the replay shows a compromise by name when a record holds one |
| No network, no key | `make replay` and `make report` in an empty environment under macOS `sandbox-exec` with all network denied. As a control, `curl` failed under the same block | Both exit 0, in 0.2 and 0.4 seconds. The replay output is identical to the committed capture |
| Terminal resize | `make replay` in a pseudo-terminal at 60×20, 64×24, 80×24, and 200×60, and with a resize sent during the run (120×40 to 62×20, and 62×20 to 160×50) | Every run exits 0 with identical output. The widest line is 60 columns, so nothing wraps at 60 columns or more |

**Second tested device: done December 29.** The runs above used one machine. The project lead repeated the no-network replay and report on a second one, a cloud Linux computer (GitHub Codespaces) and not a physical laptop, from a fresh clone at `adf1376` with no network (as a control, `curl` failed):

| Device | Date | `make replay` | `make report` |
|---|---|---|---|
| GitHub Codespaces, Ubuntu 24.04.5 LTS, Linux 6.8.0 x86_64 | December 29, 2026 | Exit 0; trace output identical to the committed capture | Exit 0 |

## Open

- The demo video's narration, result segment, and release cut ([`demo/video/README.md`](../../demo/video/README.md)).
- Sign-off of the frozen T1 artifacts. These re-runs show no drift; the sign-off is the project lead's.
